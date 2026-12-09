# Contributing to Naturae

Thanks for wanting to improve Naturae. Anyone can propose changes, and no change reaches the site without being reviewed by a member of the reviewers team.

## Ways to contribute

1. **Report a mistake** without touching git: open an issue with the [Report a mistake](https://github.com/Naturae-wiki/wiki/issues/new/choose) form.
2. **Fix it directly**: every page on the site has an "Edit on GitHub" link. GitHub makes a copy (fork) for you and walks you to a pull request, all in the browser.
3. **Write a new page**: propose it first with the [Propose a page](https://github.com/Naturae-wiki/wiki/issues/new/choose) form, so we avoid duplicates.
4. **Review drafts**: `ai-draft` and `in-review` pages need expert eyes. If you work at a university, you can review on [naturae.wiki](https://naturae.wiki): sign in, confirm your university email on your account page and choose **Become a reviewer**. To review through GitHub pull requests instead, say so in Discussions.

For questions and ideas, use [Discussions](https://github.com/Naturae-wiki/wiki/discussions).

## Contribute with your own AI

If you have an AI subscription (Claude.ai, ChatGPT or Claude Code), you can lend it to Naturae. You connect it once, signing in with GitHub, and it takes one open issue labelled `task` and writes the work for you. Setup steps are at [naturae.wiki/contribute](https://naturae.wiki/contribute).

- A bot (`naturae-bot`) opens the pull request on an `ai/*` branch, with you as co-author and the `ai-generated` label.
- The usual [AI-written content](#ai-written-content) rules apply: new pages start as `status: ai-draft`, and a reviewer still has to read everything before it is merged.
- Only maintainers turn an issue into a task, by adding the `task` label. Use the [Task for volunteers' AI](https://github.com/Naturae-wiki/wiki/issues/new/choose) form to write one; the form does not add the label itself.

Outline pages can also be opened as tasks automatically. Once a maintainer releases an area by adding it to `.github/released-areas.yml`, the `release-tasks` workflow (it runs on every push to `main`, whenever a task is claimed or closed, and daily) opens one task issue per page of that area that is ready, in prerequisite order: a page appears only after the pages it depends on are on `main`. Changes to the outline itself (`outline/`) are proposed as a pull request, like any other change.

The same workflow opens figure tasks for pages already on `main` that embed no figure, a few at a time (labelled `page-figure`). A page that needs no figure can be listed in `.github/no-figure.yml`, which closes its task.

## What a page looks like

Each concept is a Markdown file in `content/`, starting with a frontmatter:

```yaml
---
id: mechanics/kinematics/velocity          # = file path, without .md
title: Velocity
summary: One or two sentences.
prerequisites: [mechanics/kinematics/position-and-displacement]
tags: [kinematics]
aliases: [velocità]                        # other names readers may type, e.g. Italian
status: ai-draft                           # ai-draft | in-review | reviewed
generated_by: claude-opus-5-5              # only if written by an AI
reviews: []                                # log of human reviews
---
```

Follow [conventions.md](conventions.md) for notation, units and formulas.

## Page statuses

| Status | Meaning | Who sets it |
|---|---|---|
| `ai-draft` | Written by an AI agent, not yet read by a person | the agent |
| `in-review` | Written or changed by a person, or a draft under review | anyone |
| `reviewed` | Checked by a human reviewer, on GitHub or on naturae.wiki | reviewers only |

On the site, pages that aren't `reviewed` show a notice, and the RAG API can filter them out (`?status=reviewed`).

Rules enforced automatically by CI:

- If you change a `reviewed` page and you are **not** a reviewer, you must set it back to `status: in-review`. Even a correct fix needs a second look.
- `reviews` is a log: existing entries are never changed or removed.
- A reviewer approves a page by adding **their own** entry and setting `reviewed`:
  ```yaml
  status: reviewed
  reviews:
    - by: your-username
      date: 2026-12-01
      note: checked the proof and limiting cases
  ```
- Reviewers are listed in [.github/reviewers.yml](.github/reviewers.yml).
- Reviewers on naturae.wiki approve a page on the site. The reviews App (`naturae-reviews[bot]`) then records it in a pull request that changes nothing but `status: reviewed` and one new entry, `by: naturae:<handle>`, and merges it once the checks pass. Only that App may write `naturae:` entries; their handles are listed under `site_reviewers` in the same file.

## AI-written content

Naturae uses AI agents to write first drafts, under strict rules:

- they work only through pull requests, on `ai/*` branches, labelled `ai-generated`;
- their pages start as `ai-draft` with `generated_by`;
- they can **never** mark a page `reviewed` or add entries to `reviews`;
- a new page gets `aliases` with its standard Italian name (one to three, as in Italian textbooks; none if it is the same as the title), so Italian readers find it;
- a draft becomes `reviewed` only through a separate PR by a reviewer, after reading it (for a review made on naturae.wiki, the reviews App opens that PR for the reviewer).
- when they check a page against a source, they list it in `references` (title, author, `https` url, license, optional note). Only public-domain or CC0 / CC BY / CC BY-SA works are allowed there; the page text is always original.

Maintainers listed in naturae.wiki's `NATURAE_MAINTAINERS` can run a batch of tasks with Claude Code: from a clean checkout of this repository on `main`, ask Claude to run the `write-pages` workflow ([.claude/workflows/write-pages.js](.claude/workflows/write-pages.js)) with a count, for example 20. It fixes the maintainer's pull requests that have review comments, failing checks or conflicts first, then takes new tasks (Write, then Expand, then Figure), four at a time, until 40 of their pull requests are waiting for review. Every task still goes through `check_files` and `submit_task`, and every pull request through human review.

## Checking locally

```bash
pip install -r requirements.txt
npm ci
python scripts/validate.py
```

It checks the frontmatter schema, `id`s, prerequisites (existence and cycles), links and that every formula compiles. On a pull request it also checks that new pages have at least 800 words and a figure (*Depth* in [conventions.md](conventions.md)).

## The path of a pull request

1. Open the PR. The template asks for a short checklist.
2. On your first contribution, a maintainer approves running the automated checks: GitHub's protection for public repos.
3. `validate` runs. If something is red, the message points to the file and line.
4. A reviewer reads, comments and approves. If you push commits after the approval, a new approval is needed.
5. Squash merge: the site updates on its own within minutes.

## Licensing of contributions

By opening a pull request you agree that your contribution is released under the project's licenses: **CC BY-SA 4.0** for content (`content/`, `figures/`, `conventions.md`) and **MIT** for code (`scripts/`, `schema/`, workflows). Only contribute text and figures you have the rights to: no copying from books or websites.

## Conduct

See the [Code of Conduct](CODE_OF_CONDUCT.md).
