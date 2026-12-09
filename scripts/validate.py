#!/usr/bin/env python3
"""Naturae content validator.

Always-on checks:
  1. frontmatter present and valid against schema/frontmatter.schema.json
  2. `id` equals the file's path inside content/
  3. prerequisites exist, no self-reference, no cycles
  4. relative links point to existing files
  5. every formula compiles with KaTeX (skip with --no-katex, or if Node is missing)

Pull request checks (on when BASE_SHA is set, as the workflow does):
  6. agent PRs (branch ai/* or author *[bot]) must carry the ai-generated label
  7. `reviews` is append-only
  8. only a human reviewer (listed in .github/reviewers.yml on the BASE branch) may
     add entries to `reviews`, and only under their own name
  9. a page touched by a PR may stay/become `reviewed` only if the same PR adds a
     review by its author; otherwise it must go back to `in-review`
 10. new pages created by an agent must be `ai-draft` with `generated_by`
 11. depth (`.github/page-rules.yml`): a new page has at least `min_words` words of prose and
     embeds a figure unless it is in `.github/no-figure.yml`; a changed page may not drop
     below `min_words` (a page already below it, or without a figure, only gets a warning)
 12. `naturae:<handle>` review entries (reviews done on naturae.wiki) come only from the
     reviews App (env REVIEWS_APP_LOGIN). Its PRs skip rules 6-11 and must be exactly one of:
     - a review: existing pages whose body is byte-identical and whose frontmatter only
       gets `status: reviewed` and one appended `{by: naturae:<h>, date, note}` entry, with
       <h> in `site_reviewers` of .github/reviewers.yml on the BASE branch;
     - a reviewer-list change: only additions to or removals from `site_reviewers`, plus
       pages set back from `reviewed` to `in-review` whose latest review is by a handle
       removed in the same PR.

Local use:  python scripts/validate.py [--no-katex]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from collections import Counter
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content_lib import (  # noqa: E402
    _FM_RE,
    CONTENT,
    ROOT,
    SKIP_NAMES,
    Page,
    _NoDatesLoader,
    extract_links,
    extract_math,
    has_figure,
    load_pages,
    no_figure_ids,
    page_rules,
    parse_frontmatter,
    prose_words,
)

AI_LABEL = "ai-generated"
errors: list[tuple[str, int | None, str]] = []
warnings: list[tuple[str, int | None, str]] = []


def rel(path: Path | str) -> str:
    p = Path(path)
    return p.relative_to(ROOT).as_posix() if p.is_absolute() else p.as_posix()


def err(path, msg: str, line: int | None = None) -> None:
    errors.append((rel(path), line, msg))


def warn(path, msg: str, line: int | None = None) -> None:
    warnings.append((rel(path), line, msg))


# --- 1-2. schema and id ------------------------------------------------------


def check_schema(pages: list[Page]) -> None:
    schema = json.loads((ROOT / "schema" / "frontmatter.schema.json").read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    for page in pages:
        if page.error:
            err(page.path, page.error, 1)
            continue
        for e in sorted(validator.iter_errors(page.meta), key=lambda e: list(e.path)):
            where = ".".join(str(p) for p in e.path) or "frontmatter"
            err(page.path, f"{where}: {e.message}", 1)
        if page.meta.get("id") != page.expected_id:
            err(page.path, f"id '{page.meta.get('id')}' does not match the path: expected '{page.expected_id}'", 1)


# --- 3. prerequisite graph ---------------------------------------------------


def check_graph(pages: list[Page]) -> None:
    by_id = {p.expected_id: p for p in pages if p.meta}
    graph: dict[str, list[str]] = {}
    for pid, page in by_id.items():
        prereqs = page.meta.get("prerequisites") or []
        if not isinstance(prereqs, list):
            continue
        graph[pid] = []
        for pre in prereqs:
            if pre == pid:
                err(page.path, "the page is a prerequisite of itself", 1)
            elif pre not in by_id:
                err(page.path, f"unknown prerequisite: '{pre}'", 1)
            else:
                graph[pid].append(pre)

    WHITE, GREY, BLACK = 0, 1, 2
    color = {n: WHITE for n in graph}
    stack: list[str] = []

    def visit(n: str) -> None:
        color[n] = GREY
        stack.append(n)
        for m in graph.get(n, []):
            if color.get(m) == GREY:
                cycle = stack[stack.index(m):] + [m]
                err(by_id[n].path, "prerequisite cycle: " + " → ".join(cycle), 1)
            elif color.get(m) == WHITE:
                visit(m)
        stack.pop()
        color[n] = BLACK

    for n in graph:
        if color[n] == WHITE:
            visit(n)


# --- 4. links ----------------------------------------------------------------


def check_links(pages: list[Page]) -> None:
    for page in pages:
        if page.error:
            continue
        offset = page.path.read_text(encoding="utf-8").count("\n") - page.body.count("\n")
        for target, line in extract_links(page.body):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            if path_part.startswith("/"):
                resolved = ROOT / path_part.lstrip("/")
            else:
                resolved = (page.path.parent / path_part).resolve()
            if not resolved.exists():
                err(page.path, f"broken link: {target}", line + offset)


# --- 5. KaTeX ----------------------------------------------------------------


def check_katex(pages: list[Page]) -> None:
    node = shutil.which("node")
    if not node or not (ROOT / "node_modules" / "katex").exists():
        msg = "KaTeX check skipped: needs Node and `npm ci`"
        if os.environ.get("CI"):
            err("scripts/validate.py", msg)
        else:
            warn("scripts/validate.py", msg)
        return
    items = []
    for page in pages:
        if page.error:
            continue
        offset = page.path.read_text(encoding="utf-8").count("\n") - page.body.count("\n")
        for expr, display, line in extract_math(page.body):
            items.append({"file": rel(page.path), "line": line + offset, "expr": expr, "display": display})
    if not items:
        return
    res = subprocess.run(
        [node, str(ROOT / "scripts" / "katex-check.mjs")],
        input=json.dumps(items), capture_output=True, text=True, cwd=ROOT,
    )
    if res.returncode != 0:
        err("scripts/katex-check.mjs", f"failed to run: {res.stderr.strip()}")
        return
    for e in json.loads(res.stdout or "[]"):
        err(e["file"], e["message"], e["line"])


# --- 6-10. pull request rules ------------------------------------------------


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def file_at(rev: str, path: str) -> str | None:
    try:
        return git("show", f"{rev}:{path}")
    except subprocess.CalledProcessError:
        return None


def live_labels() -> set[str] | None:
    """The PR's labels now, from the GitHub API; None outside CI or if the call fails.

    The event's own label list is a snapshot from when the event fired, so a label added
    right after a PR opens is missing from the run that "opened" started.
    """
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    number = os.environ.get("PR_NUMBER", "")
    token = os.environ.get("GH_TOKEN", "")
    if not (repo and number.isdigit() and token):
        return None
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/issues/{number}/labels?per_page=100",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return {label["name"] for label in json.load(r)}
    except Exception as e:  # noqa: BLE001 - any failure falls back to the event's labels
        print(f"warning: could not read live labels ({e}); using the event's", file=sys.stderr)
        return None


def check_pr(base: str) -> None:
    author = os.environ.get("PR_AUTHOR", "")
    head_ref = os.environ.get("PR_HEAD_REF", "")
    # Empty or unset: no PR is a reviews App PR (and `naturae:` entries are refused everywhere).
    reviews_app = os.environ.get("REVIEWS_APP_LOGIN", "").strip()
    if reviews_app and author == reviews_app:
        check_reviews_app_pr(base, app_diff(base))
        return

    labels = live_labels()
    if labels is None:
        labels = set(json.loads(os.environ.get("PR_LABELS") or "[]"))

    reviewers_src = file_at(base, ".github/reviewers.yml") or ""
    reviewers = set((yaml.safe_load(reviewers_src) or {}).get("reviewers") or [])

    rules = page_rules(ROOT)
    no_figure = no_figure_ids(ROOT)

    agent_pr = author.endswith("[bot]") or head_ref.startswith("ai/")
    if agent_pr and AI_LABEL not in labels:
        err(".github", f"agent PR (author '{author}', branch '{head_ref}') without the '{AI_LABEL}' label")
    is_ai = agent_pr or AI_LABEL in labels
    is_reviewer = author in reviewers and not is_ai

    # Compare base with the working tree: in CI that is the PR merge commit;
    # locally it also includes uncommitted and untracked changes.
    diff = git("diff", "--name-status", "-M", base, "--", "content/").splitlines()
    diff += [f"A\t{p}" for p in git("ls-files", "--others", "--exclude-standard", "content/").splitlines()]
    for row in diff:
        parts = row.split("\t")
        code, paths = parts[0], parts[1:]
        new_path = paths[-1]
        old_path = paths[0]
        if not new_path.endswith(".md") or Path(new_path).name in SKIP_NAMES:
            continue
        if code.startswith("D"):
            old_meta, _, _ = parse_frontmatter(file_at(base, old_path) or "")
            if old_meta and old_meta.get("status") == "reviewed":
                warn(old_path, "deletes a reviewed page: needs an explicit OK from a reviewer")
            continue

        new_meta, new_body, e = parse_frontmatter((ROOT / new_path).read_text(encoding="utf-8"))
        if e or not new_meta:
            continue  # already reported by the schema check
        old_src = None if code.startswith("A") else file_at(base, old_path)
        old_meta, old_body, _ = parse_frontmatter(old_src) if old_src else (None, "", None)
        check_depth(new_path, new_body, old_body if old_meta else None, rules, no_figure)

        old_reviews = (old_meta or {}).get("reviews") or []
        new_reviews = new_meta.get("reviews") or []
        if new_reviews[: len(old_reviews)] != old_reviews:
            err(new_path, "existing entries in `reviews` cannot be changed or removed (append-only)", 1)
            continue
        added = new_reviews[len(old_reviews):]

        if any(isinstance(r, dict) and str(r.get("by", "")).startswith(SITE_PREFIX) for r in added):
            err(new_path, f"`{SITE_PREFIX}` review entries are recorded only by the reviews App "
                          "(reviews done on naturae.wiki)", 1)

        if added:
            if not is_reviewer:
                who = "an agent PR" if is_ai else f"'{author}', who is not in .github/reviewers.yml"
                err(new_path, f"new entries in `reviews` added by {who}", 1)
            elif any(r.get("by") != author for r in added):
                err(new_path, f"new reviews must be in the PR author's name ('{author}')", 1)

        if new_meta.get("status") == "reviewed":
            if not (is_reviewer and added and all(r.get("by") == author for r in added)):
                prev = (old_meta or {}).get("status")
                if prev == "reviewed":
                    err(new_path, "reviewed page changed without a new review: set `status: in-review`", 1)
                else:
                    err(new_path, "only a reviewer can set `reviewed`, by adding their own entry to `reviews`", 1)

        if is_ai and code.startswith("A"):
            if new_meta.get("status") != "ai-draft" or not new_meta.get("generated_by"):
                err(new_path, "new pages written by an agent must have `status: ai-draft` and `generated_by`", 1)


# --- 12. the reviews App ----------------------------------------------------
#
# The reviews App merges its own PRs without a human approval, so these rules are the only
# thing between it and `main`: anything they don't explicitly allow is an error.

REVIEWERS_FILE = ".github/reviewers.yml"
SITE_PREFIX = "naturae:"
HANDLE_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,28}[a-z0-9]$")  # 3-30 characters
DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
FIRST_SITE_REVIEW = date(2026, 1, 1)  # no site review can be older than this
REGULAR_FILE = "100644"
ENTRY_KEYS = {"by", "date", "note"}
_MISSING = object()
# YAML also breaks lines at a lone \r, NEL, LS and PS; the line logic here splits on \n only.
ODD_BREAK_RE = re.compile(r"\r(?!\n)|[\x85\u2028\u2029]")


class _StrictLoader(_NoDatesLoader):
    """Like the page loader, but a repeated mapping key is an error, not "last one wins"."""


def _no_duplicate_keys(loader, node, deep=False):
    seen = set()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=True)
        try:
            dup = key in seen
            seen.add(key)
        except TypeError:
            raise yaml.constructor.ConstructorError(None, None, "unhashable key", key_node.start_mark)
        if dup:
            raise yaml.constructor.ConstructorError(None, None, f"duplicate key {key!r}",
                                                    key_node.start_mark)
    return loader.construct_mapping(node, deep=deep)


_StrictLoader.add_constructor("tag:yaml.org,2002:map", _no_duplicate_keys)


@dataclass(frozen=True)
class Change:
    status: str  # git's status letter: M, A, D, R, C, T
    old_mode: str
    new_mode: str
    old_path: str
    path: str


def app_diff(base: str) -> list[Change]:
    """Every file the PR changes, anywhere in the repo, compared base..HEAD (the PR's merge
    commit in CI). -z keeps unusual paths unquoted."""
    fields = git("diff", "--raw", "-z", "-M", "--no-color", base, "HEAD").split("\0")
    out: list[Change] = []
    i = 0
    while i < len(fields) and fields[i]:
        old_mode, new_mode, _, _, status = fields[i].lstrip(":").split()
        if status[0] in "RC":
            out.append(Change(status[0], old_mode, new_mode, fields[i + 1], fields[i + 2]))
            i += 3
        else:
            out.append(Change(status[0], old_mode, new_mode, fields[i + 1], fields[i + 1]))
            i += 2
    return out


def utc_today() -> date:
    return datetime.now(timezone.utc).date()


def blob(rev: str, path: str) -> bytes:
    """The file's exact bytes in git (cat-file applies no textconv, filters or eol changes)."""
    return subprocess.run(["git", "cat-file", "blob", f"{rev}:{path}"], cwd=ROOT,
                          capture_output=True, check=True).stdout


def _lines(text: str) -> list[str]:
    """Lines with their endings, split on "\n" only (str.splitlines also splits on \x85 etc.)."""
    return [line for line in re.split(r"(?<=\n)", text) if line]


def _strict_load(text: str):
    try:
        return yaml.load(text, Loader=_StrictLoader), None
    except yaml.YAMLError as exc:
        return None, f"invalid YAML: {exc}"


def yaml_comments(text: str) -> list[str]:
    """Every YAML comment in `text` (from `#` to the end of its line). Comments are the only
    non-blank text that no token of the YAML scanner covers, so a `#` inside a quoted string
    is not one."""
    covered = bytearray(len(text) + 1)
    for tok in yaml.scan(text, Loader=_StrictLoader):
        start, end = tok.start_mark.index, tok.end_mark.index
        covered[start:end] = b"\1" * (end - start)
    out, pos = [], 0
    for line in _lines(text):
        for j, ch in enumerate(line):
            if not covered[pos + j] and not ch.isspace():
                out.append(line[j:].rstrip("\r\n"))
                break
        pos += len(line)
    return out


_KEY_LINE_RE = re.compile(r"([A-Za-z_][A-Za-z0-9_-]*)[ \t]*:(?=[ \t\r\n]|\Z)")


def split_top_level(text: str, keys: set[str]) -> tuple[list[str], dict[str, list[str]]]:
    """Cut the top-level `key:` blocks named in `keys` out of a YAML mapping's text. Returns the
    remaining lines (endings stripped) and each block's lines. A block is its key line and the
    lines after it that start with a space, a tab or "-"."""
    others: list[str] = []
    regions: dict[str, list[str]] = {}
    current = None
    for line in _lines(text):
        if current is not None and line[:1] in (" ", "\t", "-"):
            regions[current].append(line)
            continue
        current = None
        m = _KEY_LINE_RE.match(line)
        if m and m.group(1) in keys:
            current = m.group(1)
            regions.setdefault(current, []).append(line)
        else:
            others.append(line.rstrip("\r\n"))
    return others, regions


def check_text_edit(path: str, old: str, new: str, keys: set[str], what: str) -> bool:
    """`new` may differ from `old` only inside the top-level blocks `keys`: every other line
    stays as it was, no comment is added or changed, no odd line breaks are added."""
    ok = True
    old_others, old_regions = split_top_level(old, keys)
    new_others, new_regions = split_top_level(new, keys)
    if old_others != new_others:
        err(path, f"{what} lines other than {', '.join(f'`{k}`' for k in sorted(keys))} changed: "
                  "they must stay as they are, byte for byte", 1)
        ok = False
    try:
        same_comments = Counter(yaml_comments(old)) == Counter(yaml_comments(new))
    except yaml.YAMLError as exc:
        err(path, f"invalid YAML: {exc}", 1)
        return False
    if not same_comments:
        err(path, f"comments in the {what} changed: the reviews App may not add or edit YAML comments", 1)
        ok = False
    for key, lines in new_regions.items():
        if lines != old_regions.get(key) and ODD_BREAK_RE.search("".join(lines)):
            err(path, f"`{key}` contains a line break other than \\n or \\r\\n", 1)
            ok = False
    return ok


def _split_page(path: str, text: str):
    m = _FM_RE.match(text)
    if not m:
        err(path, "missing frontmatter", 1)
        return None
    return text[:m.start(1)], m.group(1), text[m.end(1):m.start(2)], m.group(2)


def _load_pair(path: str, base: str):
    """(old text, new text) of a page, or None after reporting why."""
    try:
        return blob(base, path).decode("utf-8"), blob("HEAD", path).decode("utf-8")
    except UnicodeDecodeError:
        err(path, "not valid UTF-8", 1)
    except subprocess.CalledProcessError:
        err(path, "could not be read from git", 1)
    return None


def _page_parts(path: str, old: str, new: str):
    """Frontmatter of both versions, parsed strictly, once the body and the `---` lines are
    known to be unchanged; None after reporting why."""
    o, n = _split_page(path, old), _split_page(path, new)
    if not (o and n):
        return None
    if o[3] != n[3]:
        err(path, "the page body (everything after the frontmatter) must stay byte-identical", 1)
        return None
    if (o[0], o[2]) != (n[0], n[2]):
        err(path, "the `---` lines around the frontmatter changed", 1)
        return None
    old_meta, e1 = _strict_load(o[1])
    new_meta, e2 = _strict_load(n[1])
    if e1 or e2 or not isinstance(old_meta, dict) or not isinstance(new_meta, dict):
        err(path, f"frontmatter: {e1 or e2 or 'not a key: value mapping'}", 1)
        return None
    return o[1], n[1], old_meta, new_meta


def _changed_keys(old: dict, new: dict, allowed: set[str]) -> list[str]:
    return sorted(str(k) for k in set(old) | set(new)
                  if k not in allowed and old.get(k, _MISSING) != new.get(k, _MISSING))


def _file_problem(c: Change, allow: str) -> str | None:
    if c.status == "A":
        return "the reviews App may only change existing files: this one is added"
    if c.status == "D":
        return "the reviews App may only change existing files: this one is deleted"
    if c.status in "RC":
        how = "renamed" if c.status == "R" else "copied"
        return f"the reviews App may only change existing files in place: this one is {how} from {c.old_path}"
    if c.status != "M" or c.old_mode != REGULAR_FILE or c.new_mode != REGULAR_FILE:
        return (f"file mode or type changed ({c.old_mode} → {c.new_mode}): only regular files "
                f"({REGULAR_FILE}) may change")
    if not (c.path.startswith("content/") and c.path.endswith(".md")) or Path(c.path).name in SKIP_NAMES:
        return f"the reviews App may only change {allow}"
    return None


def _site_reviewers(path: str, text: str, where: str) -> list[str] | None:
    data, e = _strict_load(text)
    if e or not isinstance(data, dict):
        err(path, f"{where}: {e or 'not a key: value mapping'}")
        return None
    handles = data.get("site_reviewers")
    if handles is None:
        return []
    if not isinstance(handles, list) or not all(isinstance(h, str) for h in handles):
        err(path, f"{where}: `site_reviewers` must be a list of handles")
        return None
    return handles


def check_reviews_app_pr(base: str, diff: list[Change]) -> None:
    """Check 12: a PR by the reviews App records a review, or changes `site_reviewers`."""
    if not diff:
        err(".github", "the reviews App PR changes nothing")
        return
    base_src = file_at(base, REVIEWERS_FILE) or ""
    site = _site_reviewers(REVIEWERS_FILE, base_src, "on the base branch") or []

    list_change = next((c for c in diff if REVIEWERS_FILE in (c.path, c.old_path)), None)
    removed: set[str] = set()
    if list_change:
        in_place = (list_change.status == "M" and list_change.old_mode == REGULAR_FILE
                    and list_change.new_mode == REGULAR_FILE)
        if not in_place:
            err(REVIEWERS_FILE, _file_problem(list_change, "") or "must be changed in place")
        else:
            removed = check_app_reviewer_list(base, site)
    allow = ("pages (content/**/*.md) and .github/reviewers.yml" if list_change
             else "pages (content/**/*.md)")

    for c in diff:
        if c is list_change:
            continue
        problem = _file_problem(c, allow)
        if problem:
            err(c.path, problem)
            continue
        pair = _load_pair(c.path, base)
        if pair is None:
            continue
        if list_change:
            check_app_reopen(c.path, *pair, removed)
        else:
            check_app_review(c.path, *pair, set(site))


def check_app_review(path: str, old: str, new: str, site: set[str]) -> None:
    """A review: `status: reviewed` and exactly one new `naturae:` entry, nothing else."""
    parts = _page_parts(path, old, new)
    if parts is None:
        return
    old_fm, new_fm, old_meta, new_meta = parts
    changed = _changed_keys(old_meta, new_meta, {"status", "reviews"})
    if changed:
        err(path, "the reviews App may only change `status` and `reviews`; it also changed: "
                  + ", ".join(changed), 1)
    if new_meta.get("status") != "reviewed":
        err(path, "a review must set `status: reviewed`", 1)

    old_reviews = old_meta.get("reviews")
    old_reviews = [] if old_reviews is None else old_reviews
    new_reviews = new_meta.get("reviews")
    if (not isinstance(old_reviews, list) or not isinstance(new_reviews, list)
            or len(new_reviews) != len(old_reviews) + 1 or new_reviews[:-1] != old_reviews):
        err(path, "`reviews` must be the old list plus exactly one new entry", 1)
    else:
        check_site_entry(path, new_reviews[-1], site)

    if check_text_edit(path, old_fm, new_fm, {"status", "reviews"}, "frontmatter"):
        old_block = split_top_level(old_fm, {"reviews"})[1].get("reviews", [])
        new_block = split_top_level(new_fm, {"reviews"})[1].get("reviews", [])
        strip = lambda lines: [line.rstrip("\r\n") for line in lines]  # noqa: E731
        if len(old_block) > 1 and strip(new_block)[: len(old_block)] != strip(old_block):
            err(path, "the existing lines of `reviews` must stay as they are; append the new entry", 1)


def check_site_entry(path: str, entry, site: set[str]) -> None:
    if not isinstance(entry, dict) or set(entry) != ENTRY_KEYS:
        err(path, "the new review entry must have exactly `by`, `date` and `note`", 1)
        return
    by, day, note = entry["by"], entry["date"], entry["note"]
    handle = by[len(SITE_PREFIX):] if isinstance(by, str) and by.startswith(SITE_PREFIX) else None
    if handle is None or not HANDLE_RE.fullmatch(handle):
        err(path, f"the new review's `by` must be `{SITE_PREFIX}<handle>`, got {by!r}", 1)
    elif handle not in site:
        err(path, f"'{handle}' is not in `site_reviewers` in {REVIEWERS_FILE} on the base branch", 1)
    parsed = None
    if isinstance(day, str) and DATE_RE.fullmatch(day):
        try:
            parsed = date.fromisoformat(day)
        except ValueError:
            pass
    if parsed is None:
        err(path, f"the new review's `date` must be a date written YYYY-MM-DD, got {day!r}", 1)
    elif parsed > utc_today() + timedelta(days=1):
        err(path, f"the new review's `date` {day} is in the future", 1)
    elif parsed < FIRST_SITE_REVIEW:
        err(path, f"the new review's `date` {day} is before {FIRST_SITE_REVIEW.isoformat()}", 1)
    if not isinstance(note, str) or not note.strip():
        err(path, "the new review's `note` must say what was checked", 1)


def check_app_reviewer_list(base: str, old_list: list[str]) -> set[str]:
    """Only additions to or removals from `site_reviewers`. Returns the removed handles."""
    path = REVIEWERS_FILE
    pair = _load_pair(path, base)
    if pair is None:
        return set()
    old_src, new_src = pair
    old, _ = _strict_load(old_src)
    new, e = _strict_load(new_src)
    if e or not isinstance(new, dict) or not isinstance(old, dict):
        err(path, f"{e or 'not a key: value mapping'}")
        return set()
    changed = _changed_keys(old, new, {"site_reviewers"})
    if changed:
        err(path, "a reviewer-list PR may only change `site_reviewers`; it also changed: "
                  + ", ".join(changed))
    new_list = _site_reviewers(path, new_src, "in this PR")
    if new_list is None:
        return set()
    bad = [h for h in new_list if not HANDLE_RE.fullmatch(h)]
    if bad:
        err(path, f"not valid handles in `site_reviewers`: {', '.join(map(repr, bad))}")
    if len(set(new_list)) != len(new_list):
        err(path, "`site_reviewers` lists a handle twice")
    added = [h for h in new_list if h not in old_list]
    removed = {h for h in old_list if h not in new_list}
    if [h for h in new_list if h in old_list] != [h for h in old_list if h in new_list]:
        err(path, "`site_reviewers` may only gain or lose handles: keep the others in order")
    if not added and not removed:
        err(path, "the reviewer-list PR changes nothing in `site_reviewers`")
    check_text_edit(path, old_src, new_src, {"site_reviewers"}, "file")
    return removed


def check_app_reopen(path: str, old: str, new: str, removed: set[str]) -> None:
    """In a reviewer-list PR: a page reviewed last by a removed handle goes back to `in-review`."""
    parts = _page_parts(path, old, new)
    if parts is None:
        return
    old_fm, new_fm, old_meta, new_meta = parts
    changed = _changed_keys(old_meta, new_meta, {"status"})
    if changed:
        err(path, "a PR that changes `site_reviewers` may only change a page's `status`; it also changed: "
                  + ", ".join(changed), 1)
    if old_meta.get("status") != "reviewed" or new_meta.get("status") != "in-review":
        err(path, "a PR that changes `site_reviewers` may only set a page from `status: reviewed` to "
                  "`in-review`", 1)
    reviews = old_meta.get("reviews")
    last = reviews[-1] if isinstance(reviews, list) and reviews else None
    by = last.get("by") if isinstance(last, dict) else None
    if not (isinstance(by, str) and by.startswith(SITE_PREFIX) and by[len(SITE_PREFIX):] in removed):
        err(path, f"the page's latest review is by {by!r}, not by a reviewer removed in this PR", 1)
    check_text_edit(path, old_fm, new_fm, {"status"}, "frontmatter")


def check_depth(path: str, body: str, old_body: str | None, rules, no_figure: set[str]) -> None:
    """Check 11. `old_body` is None for a new page."""
    pid = Path(path).relative_to("content").with_suffix("").as_posix()
    words = prose_words(body)
    short = words < rules.min_words
    see = "see Depth in conventions.md"
    if old_body is None:
        if short:
            err(path, f"a new page needs at least {rules.min_words} words of prose, this one has "
                      f"{words} ({see})", 1)
        if rules.require_figure and not has_figure(body) and pid not in no_figure:
            err(path, "a new page needs at least one figure from figures/, embedded as an image "
                      f"(or a maintainer lists it in .github/no-figure.yml; {see})", 1)
        return
    if short:
        old_words = prose_words(old_body)
        if old_words >= rules.min_words:
            err(path, f"the page drops from {old_words} to {words} words of prose, below the "
                      f"minimum of {rules.min_words} ({see})", 1)
        else:
            warn(path, f"the page has {words} words of prose, below the minimum of "
                       f"{rules.min_words} for new pages ({see})", 1)
    if rules.require_figure and not has_figure(body) and pid not in no_figure:
        warn(path, "the page has no figure yet", 1)


# --- main --------------------------------------------------------------------


def report() -> int:
    gh = bool(os.environ.get("GITHUB_ACTIONS"))
    for kind, items in (("warning", warnings), ("error", errors)):
        for file, line, msg in items:
            if gh:
                loc = f"file={file}" + (f",line={line}" if line else "")
                print(f"::{kind} {loc}::{msg}")
            else:
                print(f"{kind.upper():7} {file}{f':{line}' if line else ''}  {msg}")
    print(f"\n{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-katex", action="store_true", help="skip compiling formulas")
    args = ap.parse_args()

    if not CONTENT.exists():
        print("content/ folder missing")
        return 1
    pages = load_pages()
    check_schema(pages)
    check_graph(pages)
    check_links(pages)
    if not args.no_katex:
        check_katex(pages)
    base = os.environ.get("BASE_SHA")
    if base:
        check_pr(base)
    print(f"{len(pages)} pages checked")
    return report()


if __name__ == "__main__":
    sys.exit(main())
