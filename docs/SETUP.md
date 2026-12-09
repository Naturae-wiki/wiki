# GitHub and AWS setup (for maintainers)

Everything that can't live in a file of the repo is done by hand, once. Follow the order.

## 1. The `Naturae-wiki` organization

- [ ] **Settings → Authentication security**: *Require two-factor authentication*.
- [ ] **Settings → Member privileges**: Base permissions = **Read**.
- [ ] **Teams**: create `maintainers` and `reviewers`.
- [ ] In the `wiki` repo, **Settings → Collaborators and teams**: `maintainers` with role **Admin**, `reviewers` with role **Write**. Write is needed for code owner approvals to count. Direct pushes to `main` stay blocked by the ruleset.
- [ ] In `.github/reviewers.yml`, replace the placeholder with your username.

## 2. The `wiki` repo (content)

- [ ] **Settings → General**: enable *Discussions* and *Issues*. Under *Pull Requests* keep only **Allow squash merging** and turn on *Automatically delete head branches*.
- [ ] **Discussions**: categories "Questions", "Errata", "Proposals", "Announcements".
- [ ] **Settings → Rules → Rulesets → New → Import a ruleset**, twice: import `.github/rulesets/main-review.json` and `.github/rulesets/main-checks.json`.
  - They are split so a bypass can skip the human review without skipping the checks. `main-review` asks for an approving code owner review. `main-checks` protects the branch and requires `validate`, and nobody bypasses it.
  - The *Organization admin* bypass on `main-review`, in `pull_request` mode, lets you merge your own PRs while you're the only reviewer: GitHub doesn't let you approve your own PR. You still always go through a PR and never push to `main`. Remove that bypass once there are other reviewers.
  - The `naturae-reviews` App (ID 6132675) is also on `main-review`'s bypass list, so it can merge the review PRs it opens for reviews made on naturae.wiki once `validate` passes. If you recreate the App, replace its ID in the file.
  - `validate` is pinned to GitHub Actions (integration 15368), so no App can post a fake green check. The check becomes selectable after the workflow has run once.
- [ ] **Settings → Actions → General**:
  - *Fork pull request workflows from outside collaborators*: **Require approval for all external contributors**.
  - *Workflow permissions*: **Read repository contents**, and turn off *Allow GitHub Actions to create and approve pull requests*.
- [ ] Labels: `bash scripts/setup-labels.sh`, with an authenticated GitHub CLI.
- [ ] **Projects** (org level): create "Review" with columns *AI draft → In review → Reviewed*. In the Project's *Workflows*, turn on *Auto-add to project* for PRs labelled `ai-generated` or `needs-review`.

## 3. GitHub App for agents: `naturae-agent`

**Org Settings → Developer settings → GitHub Apps → New**
- Webhook off.
- Repository permissions: *Contents* read & write, *Pull requests* read & write, *Issues* read & write, *Metadata* read. **No** administration permissions.
- Install it on `wiki` only. It goes neither in the ruleset's bypass list nor in `reviewers.yml`.
- Agents create `ai/<topic>` branches and open PRs labelled `ai-generated`. CI blocks PRs from `ai/*` branches or `*[bot]` authors that lack the label.

## 4. GitHub App for CI: `naturae-ci`

Used only by `notify-site.yml` to ping the private site repo.
- Repository permissions: *Contents* read & write (required for `repository_dispatch`), *Metadata* read.
- Install it **on the site repo only**.
- In the `wiki` repo:
  - **Variables**: `CI_APP_ID` = App ID, `SITE_REPO` = site repo name (without owner). The site repo must be in the `Naturae-wiki` org.
  - **Secrets**: `CI_APP_KEY` = the app's private key (.pem).

## 5. AWS: OIDC instead of keys

Once per account: **IAM → Identity providers → Add provider → OpenID Connect**
- Provider URL `https://token.actions.githubusercontent.com`, audience `sts.amazonaws.com`.

### Role `naturae-deploy` (used by the private site repo)

Trust policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": { "Federated": "arn:aws:iam::<ACCOUNT_ID>:oidc-provider/token.actions.githubusercontent.com" },
    "Action": "sts:AssumeRoleWithWebIdentity",
    "Condition": {
      "StringEquals": {
        "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
        "token.actions.githubusercontent.com:sub": "repo:Naturae-wiki/<SITE_REPO>:ref:refs/heads/main"
      }
    }
  }]
}
```

Permissions:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow", "Action": ["s3:ListBucket"], "Resource": "arn:aws:s3:::<SITE_BUCKET>" },
    { "Effect": "Allow", "Action": ["s3:PutObject", "s3:DeleteObject", "s3:GetObject"], "Resource": "arn:aws:s3:::<SITE_BUCKET>/*" },
    { "Effect": "Allow", "Action": ["cloudfront:CreateInvalidation"], "Resource": "arn:aws:cloudfront::<ACCOUNT_ID>:distribution/<DISTRIBUTION_ID>" }
  ]
}
```

An example workflow for the site repo is in [site-workflow-example.yml](site-workflow-example.yml).

### Role `naturae-embed` (used by `embed.yml` in this repo)

Same trust policy as above, with `sub` = `repo:Naturae-wiki/wiki:ref:refs/heads/main`.

Permissions:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow",
      "Action": ["s3vectors:PutVectors", "s3vectors:DeleteVectors", "s3vectors:ListVectors", "s3vectors:GetVectors"],
      "Resource": "arn:aws:s3vectors:<REGION>:<ACCOUNT_ID>:bucket/<VECTOR_BUCKET>/index/<VECTOR_INDEX>" },
    { "Effect": "Allow",
      "Action": ["bedrock:InvokeModel"],
      "Resource": "arn:aws:bedrock:<BEDROCK_REGION>::foundation-model/amazon.titan-embed-text-v2:0" }
  ]
}
```

S3 Vectors index: dimension 1024, cosine metric, `nonFilterableMetadataKeys: ["text"]`, so the chunk text doesn't count against the filterable-metadata limit. Before choosing `BEDROCK_REGION`, check which regions offer the embedding model.

Repo variables to set once the API is ready: `EMBED_ENABLED=true`, `AWS_EMBED_ROLE_ARN`, `AWS_REGION`, `VECTOR_BUCKET`, `VECTOR_INDEX`, `BEDROCK_REGION`, `EMBED_MODEL_ID` (optional). Try it locally first with `python scripts/embed.py --dry-run`.

## 6. A note on the private site repo

On the org's Free plan, rulesets and branch protection don't apply to private repos. That's fine while you're the only one working on it. If others join, consider the Team plan.
