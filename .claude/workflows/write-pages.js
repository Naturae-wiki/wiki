export const meta = {
  name: 'write-pages',
  description: 'Write or fix Naturae wiki pages through the task system, 4 at a time',
  whenToUse:
    'A Naturae maintainer wants a batch of wiki tasks done (new pages, expansions, figures, fixes to their open pull requests). Args: {count, dryRun, wiki}.',
  phases: [
    { title: 'Check', detail: 'the wiki checkout is clean and on an up-to-date main' },
    { title: 'Plan', detail: 'fixes first, then held tasks, then new ones, up to 40 waiting PRs' },
    { title: 'Write', detail: 'one agent per task, 4 at a time', model: 'opus' },
    { title: 'Report' },
  ],
}

// A maintainer's batch through the same task system volunteers use: every task is claimed,
// checked with check_files and submitted with submit_task, so it becomes one pull request
// that a human reviews. Needs the maintainer quota on naturae.wiki (NATURAE_MAINTAINERS),
// the naturae MCP tools signed in, `gh` and `uv`.
//
// Args: a number (the count) or {count = 10, dryRun = false, wiki = '.'}, where `wiki` is
// the path of a checkout of Naturae-wiki/wiki.

const opts = typeof args === 'number' ? { count: args } : args || {}
const COUNT = Math.max(1, Math.floor(Number(opts.count) || 10))
const DRY = Boolean(opts.dryRun)
const WIKI = opts.wiki || '.'
const LANES = 4
const MAX_WAITING = 40
const KINDS = ['[task] Write:', '[task] Expand:', '[task] Figure:']

const TOOLS =
  'The naturae MCP tools (list_tasks, my_task, claim_task, check_files, submit_task, ' +
  'release_task, read_page, read_file, search_wiki) are available: find them with ToolSearch ' +
  '(for example "my_task").'

phase('Check')
const check = await agent(
  `In the git checkout at ${WIKI} (a clone of Naturae-wiki/wiki), check that it can start a ` +
    `batch. Run \`git -C ${WIKI} status --porcelain\` (clean means no output), ` +
    `\`git -C ${WIKI} branch --show-current\` (must be main) and \`git -C ${WIKI} fetch -q origin\`. ` +
    `If it is clean and on main but behind origin/main, run \`git -C ${WIKI} pull -q --ff-only\`. ` +
    'Change nothing else. Report what you found.',
  {
    effort: 'low',
    schema: {
      type: 'object',
      properties: {
        clean: { type: 'boolean' },
        onMain: { type: 'boolean' },
        upToDate: { type: 'boolean', description: 'equal to origin/main after any pull' },
        path: { type: 'string', description: 'absolute path of the checkout' },
        detail: { type: 'string' },
      },
      required: ['clean', 'onMain', 'upToDate', 'path', 'detail'],
    },
  },
)
if (!check || !check.clean || !check.onMain || !check.upToDate) {
  const why = check ? check.detail : 'the check did not finish'
  log(`Not starting: the wiki checkout must be clean and on an up-to-date main. ${why}`)
  return { started: false, reason: why }
}
const ROOT = check.path

phase('Plan')
const state = await agent(
  `${TOOLS}\n\nCall my_task once and list_tasks once. Change nothing: do not claim, submit or ` +
    'release anything.\n\nFor every task my_task returns in state "in_review", read its pull ' +
    'request with `gh pr view <pr_url> --json headRefName,reviews,comments,commits` (and ' +
    '`gh api repos/{owner}/{repo}/pulls/<n>/comments` for inline comments) and decide needsFix. ' +
    'needsFix is true when its `validate` check failed (my_task `ci.conclusion` is "failure"), ' +
    'when my_task lists conflicts, or when there is feedback newer than the last work commit. ' +
    'The last work commit is the newest commit whose headline is not "Update from main" (the ' +
    'site adds those by itself when main moves; they are not answers to feedback). Feedback ' +
    'means, from a repository owner, member or collaborator (authorAssociation OWNER, MEMBER or ' +
    'COLLABORATOR, never the bot): a CHANGES_REQUESTED review, a review with a body, an inline ' +
    'comment or a conversation comment. A bare APPROVED or COMMENTED review with no body is not ' +
    'feedback. Otherwise needsFix is false. In `why`, say what has to be fixed, quoting the ' +
    'review points briefly. Claimed tasks have needsFix false. Give each in-review task its ' +
    'headRefName.\n\nReturn every task of mine and every open task.',
  {
    schema: {
      type: 'object',
      properties: {
        mine: {
          type: 'array',
          items: {
            type: 'object',
            properties: {
              number: { type: 'integer' },
              title: { type: 'string' },
              state: { type: 'string', enum: ['claimed', 'in_review'] },
              prUrl: { type: 'string' },
              headRefName: { type: 'string', description: "the PR's head branch" },
              needsFix: { type: 'boolean' },
              why: { type: 'string' },
            },
            required: ['number', 'title', 'state', 'needsFix'],
          },
        },
        open: {
          type: 'array',
          items: {
            type: 'object',
            properties: { number: { type: 'integer' }, title: { type: 'string' } },
            required: ['number', 'title'],
          },
        },
      },
      required: ['mine', 'open'],
    },
  },
)
if (!state) {
  log('Not starting: could not read the tasks.')
  return { started: false, reason: 'could not read the tasks' }
}

const kindRank = (title) => {
  const i = KINDS.findIndex((k) => title.startsWith(k))
  return i < 0 ? KINDS.length : i
}
const fixes = state.mine
  .filter((t) => t.state === 'in_review' && t.needsFix)
  .map((t) => ({
    number: t.number,
    title: t.title,
    kind: 'fix',
    why: t.why || '',
    prUrl: t.prUrl || '',
    branch: t.headRefName || '',
  }))
const held = state.mine
  .filter((t) => t.state === 'claimed')
  .map((t) => ({ number: t.number, title: t.title, kind: 'held' }))
const waiting = state.mine.filter((t) => t.state === 'in_review').length
const newSlots = Math.max(
  0,
  Math.min(COUNT - fixes.length - held.length, MAX_WAITING - waiting - held.length),
)
// list_tasks gives the oldest first; a stable sort keeps that order within a kind.
const fresh = state.open
  .map((t, i) => ({ number: t.number, title: t.title, kind: 'new', order: i }))
  .sort((a, b) => kindRank(a.title) - kindRank(b.title) || a.order - b.order)
const all = [...fixes, ...held, ...fresh.slice(0, newSlots)]
const batch = all.slice(0, COUNT)

if (waiting + held.length >= MAX_WAITING) {
  log(`${waiting} of your pull requests are waiting for review: no new tasks until some are merged.`)
}
for (const t of all.slice(COUNT)) log(`Left for the next batch: #${t.number} ${t.title} (${t.kind})`)
log(
  `Batch: ${fixes.length} to fix, ${held.length} held, ${batch.length - fixes.length - held.length} new; ` +
    `${waiting} waiting for review.`,
)
if (DRY) return { started: false, dryRun: true, waiting, batch }
if (!batch.length) return { started: false, waiting, results: [] }

phase('Write')
const RESULT = {
  type: 'object',
  properties: {
    number: { type: 'integer' },
    title: { type: 'string' },
    kind: { type: 'string', enum: ['fix', 'held', 'new'] },
    status: { type: 'string', enum: ['submitted', 'released', 'skipped', 'failed'] },
    pr_url: { type: 'string' },
    words: { type: 'integer', description: 'prose words of the page, as validate.py counts them' },
    figures: { type: 'integer', description: 'figures the page embeds' },
    reason: { type: 'string' },
  },
  required: ['number', 'title', 'kind', 'status'],
}

const START = {
  fix:
    'This task is in review and needs work. What to fix: {WHY}. Your worktree starts from ' +
    "main, which does not have the pull request's files: first load them with " +
    '`git -C {DIR} fetch -q origin {BRANCH}` and `git -C {DIR} checkout FETCH_HEAD -- <paths>`, ' +
    'taking the paths from `gh pr diff {PR} --name-only`. Edit those files, never the older ' +
    'versions from main. Fix every point, check, and resubmit the complete set of files of the ' +
    'pull request.',
  held:
    'You already hold this task without a pull request (an earlier batch stopped). Carry on ' +
    'from reading the rules and the pages.',
  new:
    'Claim it with claim_task and this number. If the claim is refused because someone else ' +
    'took it, stop and report status "skipped".',
}

const work = (t) => {
  const dir = `${ROOT}/.claude/batch/task-${t.number}`
  const start = START[t.kind]
    .replace('{WHY}', t.why || '')
    .replaceAll('{DIR}', `"${dir}"`)
    .replace('{BRANCH}', t.branch || '')
    .replace('{PR}', t.prUrl || '')
  return (
    `${TOOLS}\n\nYou are one of several agents in a Naturae maintainer's batch. Work on task ` +
    `#${t.number} ("${t.title}") only, with the naturae:contribute skill (load it with the ` +
    `Skill tool) and the task number ${t.number}. ${start}\n\n` +
    'Batch rules:\n' +
    `- Work in a git worktree of your own. First clear any left by an earlier batch: ` +
    `\`git -C ${ROOT} worktree remove --force "${dir}" 2>/dev/null; git -C ${ROOT} worktree prune\`, ` +
    `then \`git -C ${ROOT} worktree add --detach "${dir}" origin/main\` ` +
    '(if git reports a lock, wait a few seconds and try again). Read and write files only there, ' +
    "and only the paths this task needs under content/ and figures/.\n" +
    '- Run each figure script with `uv run --with matplotlib python <script>` to produce its SVG; ' +
    'submit the script and the SVG.\n' +
    '- Meet Depth in conventions.md and the limits in .github/page-rules.yml: depth, not padding. ' +
    'Do not invent facts or sources.\n' +
    '- Use your real model id in check_files and submit_task. Never commit, push or change ' +
    'branches: submit_task makes the pull request.\n' +
    '- If you cannot do the task well, release it with release_task and say why.\n' +
    `- When you are done, whatever happened, run \`git -C ${ROOT} worktree remove --force "${dir}"\`.\n\n` +
    'Report the task number, title, kind, status, the pull request URL, the prose words of the ' +
    'page (if scripts/content_lib.py has prose_words, count with it; otherwise leave words out), ' +
    'the number of figures the page embeds, and a short reason when it was not submitted.'
  )
}

const lanes = Array.from({ length: LANES }, (_, i) => batch.filter((_, j) => j % LANES === i))
const laneResults = await parallel(
  lanes
    .filter((lane) => lane.length)
    .map((lane) => async () => {
      const out = []
      for (const t of lane) {
        const r = await agent(work(t), {
          label: `#${t.number} ${t.kind}`,
          phase: 'Write',
          model: 'opus',
          schema: RESULT,
        })
        out.push(r || { number: t.number, title: t.title, kind: t.kind, status: 'failed', reason: 'the agent stopped' })
      }
      return out
    }),
)
const results = laneResults.filter(Boolean).flat()

phase('Report')
const opened = results.filter((r) => r.status === 'submitted' && r.kind === 'new').length
log('| Task | Kind | Status | PR | Words | Figures | Note |')
log('|---|---|---|---|---|---|---|')
for (const r of results) {
  log(
    `| #${r.number} ${r.title} | ${r.kind} | ${r.status} | ${r.pr_url || ''} | ` +
      `${r.words ?? ''} | ${r.figures ?? ''} | ${r.reason || ''} |`,
  )
}
log(`${waiting + opened} of your pull requests are now waiting for review.`)
return { started: true, waiting: waiting + opened, results }
