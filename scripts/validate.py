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

Local use:  python scripts/validate.py [--no-katex]
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content_lib import (  # noqa: E402
    CONTENT,
    ROOT,
    SKIP_NAMES,
    Page,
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
    labels = live_labels()
    if labels is None:
        labels = set(json.loads(os.environ.get("PR_LABELS") or "[]"))

    reviewers_src = file_at(base, ".github/reviewers.yml") or ""
    reviewers = set((yaml.safe_load(reviewers_src) or {}).get("reviewers") or [])

    rules = page_rules()
    no_figure = no_figure_ids()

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
