"""Open task issues for outline pages that are ready to be written, for written pages that
are too short ("Expand"), and for written pages that still have no figure.

This module holds the data types and pure functions (reading the outline and
content, the hidden issue markers, readiness, the issue text), the sync and cap
rules, a small GitHub client and the command line entry point.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, replace
from pathlib import Path

import yaml

from content_lib import (
    PageRules,
    has_figure,
    no_figure_ids,
    page_rules,
    parse_frontmatter,
    prose_words,
)

WITHDRAWN = "<!-- naturae-outline-withdrawn -->"
MARKER_RE = re.compile(r"<!-- naturae-outline id=(\S+) -->")
SITE = "https://naturae.wiki"
CLAIMED = "claimed"
OUTLINE_LABEL = "outline-page"
FIGURE_LABEL = "page-figure"
FIGURE_MARKER_RE = re.compile(r"<!-- naturae-figure id=(\S+) -->")
EXPAND_LABEL = "page-expand"
EXPAND_MARKER_RE = re.compile(r"<!-- naturae-expand id=(\S+) -->")
MAX_WRITES = 100
NO_RULES = PageRules()  # .github/page-rules.yml missing: no word or figure requirement
MAX_CREATE = 50


@dataclass(frozen=True)
class OutlinePage:
    id: str
    title: str
    summary: str
    prerequisites: tuple[str, ...]
    area: str
    area_title: str
    section_title: str


@dataclass(frozen=True)
class TaskIssue:
    number: int
    title: str
    body: str
    open: bool
    labels: tuple[str, ...]
    state_reason: str | None  # "completed" | "not_planned" | None


def load_outline(root: Path) -> list[OutlinePage]:
    pages = []
    for f in sorted((root / "outline").glob("*.yml")):
        data = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        area = data.get("area") or f.stem
        area_title = data.get("title") or area
        for sec in data.get("sections") or []:
            for p in sec.get("pages") or []:
                pages.append(OutlinePage(
                    id=p["id"], title=p["title"], summary=p.get("summary", ""),
                    prerequisites=tuple(p.get("prerequisites") or ()),
                    area=area, area_title=area_title, section_title=sec.get("title", "")))
    return pages


def written_ids(root: Path) -> set[str]:
    base = root / "content"
    return {str(p.relative_to(base).with_suffix("")) for p in base.rglob("*.md") if p.name != "README.md"}


@dataclass(frozen=True)
class WrittenPage:
    id: str
    title: str
    area: str
    has_figure: bool
    words: int = 0


def written_pages(root: Path) -> list[WrittenPage]:
    """Every page in `content/`, in outline order within each area (pages the outline does
    not list come after, by id)."""
    order = {p.id: n for n, p in enumerate(load_outline(root))}
    base = root / "content"
    out = []
    for f in base.rglob("*.md"):
        if f.name == "README.md":
            continue
        pid = str(f.relative_to(base).with_suffix(""))
        fm, body, _ = parse_frontmatter(f.read_text(encoding="utf-8"))
        title = (fm or {}).get("title") or pid.rsplit("/", 1)[-1]
        out.append(WrittenPage(id=pid, title=str(title), area=pid.split("/")[0],
                               has_figure=has_figure(body), words=prose_words(body)))
    return sorted(out, key=lambda p: (order.get(p.id, len(order)), p.id))


def _string_list(f: Path, what: str) -> set[str]:
    """A YAML list of strings; a missing or empty file is an empty set."""
    if not f.exists():
        return set()
    data = yaml.safe_load(f.read_text(encoding="utf-8"))
    if data is None:
        return set()
    if not isinstance(data, list) or not all(isinstance(a, str) for a in data):
        raise ValueError(f"{f}: must be a list of {what} (strings), got {data!r}")
    return set(data)


def released_areas(root: Path) -> set[str]:
    return _string_list(root / ".github" / "released-areas.yml", "area names")


def marker(page_id: str) -> str:
    return f"<!-- naturae-outline id={page_id} -->"


def parse_marker(body: str) -> str | None:
    m = MARKER_RE.search(body or "")
    return m.group(1) if m else None


def figure_marker(page_id: str) -> str:
    return f"<!-- naturae-figure id={page_id} -->"


def parse_figure_marker(body: str) -> str | None:
    m = FIGURE_MARKER_RE.search(body or "")
    return m.group(1) if m else None


def expand_marker(page_id: str) -> str:
    return f"<!-- naturae-expand id={page_id} -->"


def parse_expand_marker(body: str) -> str | None:
    m = EXPAND_MARKER_RE.search(body or "")
    return m.group(1) if m else None


def is_withdrawn(issue: TaskIssue) -> bool:
    return WITHDRAWN in (issue.body or "")


def dependents(pages: list[OutlinePage]) -> dict[str, list[OutlinePage]]:
    out: dict[str, list[OutlinePage]] = {}
    for p in pages:
        for pre in p.prerequisites:
            out.setdefault(pre, []).append(p)
    return out


def render_issue(page: OutlinePage, by_id: dict[str, OutlinePage],
                 deps: dict[str, list[OutlinePage]],
                 rules: PageRules = NO_RULES) -> tuple[str, str]:
    def name(pid: str) -> str:
        return by_id[pid].title if pid in by_id else pid

    if page.prerequisites:
        pre = "Prerequisites (written): " + ", ".join(
            f"[{name(q)}]({SITE}/{q}) (`{q}`)" for q in page.prerequisites)
    else:
        pre = "Prerequisites: none"
    lines = [
        marker(page.id),
        "### Kind",
        "New page",
        "",
        "### Pages involved",
        page.id,
        "",
        "### Instructions",
        f"Write the page **{page.title}** (section *{page.section_title}*, area *{page.area_title}*).",
        "",
        f"Summary from the outline: {page.summary}",
        "",
        "Write for a reader who knows the prerequisites below and nothing beyond them; link to them,",
        "do not re-explain them.",
        pre,
    ]
    later = deps.get(page.id, [])
    if later:
        lines.append("Pages that will build on this one: " + ", ".join(d.title for d in later)
                     + " (so the page sets up what they need).")
    prereq_list = "[" + ", ".join(page.prerequisites) + "]"
    lines += [
        "",
        "Follow `conventions.md`, and its *Depth* section above all: the idea in words, a precise",
        "statement, the derivation (or the mechanism), at least one worked example, a check, common",
        "mistakes, and how the page connects to the ones around it. Check facts against the open",
        "sources in `docs/SOURCES.md` and list only those actually used in `references`. Add at",
        f"least one figure: a script + SVG in `figures/{page.id.rsplit('/', 1)[0]}/` or, on a",
        "Medicine page, an openly licensed image; see `figures/README.md`.",
        "",
        "### Done when",
        f"- `content/{page.id}.md` exists with this `id`,",
        f"  `status: ai-draft`, `generated_by`, and `prerequisites` equal to {prereq_list}",
        "  (a prerequisite may be dropped if it is not really needed; none added that is not on `main`);",
        "- its `title` and `summary` match the outline (small wording fixes are fine);",
    ]
    if rules.min_words:
        lines.append(f"- it has at least {rules.min_words} words of prose, as `validate.py` counts them;")
    if rules.require_figure:
        lines.append("- it embeds at least one figure from `figures/`;")
    lines += [
        "- `validate.py` passes.",
        "",
    ]
    return f"[task] Write: {page.title}", "\n".join(lines)


def ready_pages(pages: list[OutlinePage], written: set[str], released: set[str],
                issues: list[TaskIssue]) -> list[OutlinePage]:
    blocked = _blocked(issues, parse_marker)
    return _take_turns([p for p in pages
                        if p.area in released and p.id not in written and p.id not in blocked
                        and all(q in written for q in p.prerequisites)], lambda p: p.area)


def render_figure_issue(page: WrittenPage) -> tuple[str, str]:
    folder = page.id.rsplit("/", 1)[0]
    lines = [
        figure_marker(page.id),
        "### Kind",
        "Figure",
        "",
        "### Pages involved",
        page.id,
        "",
        "### Instructions",
        f"Add a figure to **{page.title}** (`content/{page.id}.md`): the page has none yet.",
        "",
        "Read the page and pick what a picture would make clearer: a setup, a geometry, the graph",
        "of a result. One good figure is enough; add more only where each one earns its place.",
        "",
        f"Follow `figures/README.md`: the script goes in `figures/{folder}/<name>.py` and writes",
        "`<name>.svg` next to itself (commit both), and the page embeds the SVG as a paragraph of",
        "its own, with alt text that works as a caption. Change the page's text only where it",
        "refers to the figure, and leave its front matter as it is.",
        "",
        "If no figure would really help this page, release the task and say why in a comment: a",
        "maintainer can then add the page to `.github/no-figure.yml`.",
        "",
        "### Done when",
        f"- `content/{page.id}.md` embeds at least one SVG from `figures/{folder}/`;",
        "- every SVG is committed together with the script that generates it;",
        "- `validate.py` passes.",
        "",
    ]
    return f"[task] Figure: {page.title}", "\n".join(lines)


def _take_turns(pages, area) -> list:
    """`pages` reordered so areas, in name order, take turns (order within an area is kept)."""
    by_area: dict[str, list] = {}
    for p in pages:
        by_area.setdefault(area(p), []).append(p)
    queues = [by_area[a] for a in sorted(by_area)]
    out = []
    for rank in range(max(map(len, queues), default=0)):
        out += [q[rank] for q in queues if rank < len(q)]
    return out


def render_expand_issue(page: WrittenPage, rules: PageRules,
                        no_figure: set[str] = frozenset()) -> tuple[str, str]:
    folder = page.id.rsplit("/", 1)[0]
    lines = [
        expand_marker(page.id),
        "### Kind",
        "Change to existing pages",
        "",
        "### Pages involved",
        page.id,
        "",
        "### Instructions",
        f"Expand **{page.title}** (`content/{page.id}.md`): it has {page.words} words of prose, and",
        f"pages now need at least {rules.min_words}.",
        "",
        "Read the page, then rewrite and extend it so it meets *Depth* in `conventions.md`: the idea",
        "in words, a precise statement, the derivation (or the mechanism), at least one worked",
        "example, a check (a limiting case, the dimensions), common mistakes, and how it connects to",
        "the pages it builds on and the ones that use it. Add depth, not padding: every new",
        "paragraph should teach something. Keep what is right, fix what is wrong, and keep each",
        "`##` section readable on its own.",
        "",
        "Keep the page's `id`, `title` and `prerequisites`. Leave `generated_by` and `reviews` as",
        "they are; a `reviewed` page goes back to `status: in-review`. Check facts against the open",
        "sources in `docs/SOURCES.md` and add the ones you used to `references`.",
    ]
    wants_figure = rules.require_figure and not page.has_figure and page.id not in no_figure
    if wants_figure:
        lines += [
            "",
            f"The page has no figure yet: add at least one, a script + SVG in `figures/{folder}/`",
            "or, on a Medicine page, an openly licensed image (see `figures/README.md`).",
        ]
    lines += [
        "",
        "### Done when",
        f"- `content/{page.id}.md` has at least {rules.min_words} words of prose, as `validate.py`",
        "  counts them, and meets *Depth* in `conventions.md`;",
    ]
    if wants_figure:
        lines.append(f"- it embeds at least one figure from `figures/{folder}/`;")
    lines += ["- `validate.py` passes.", ""]
    return f"[task] Expand: {page.title}", "\n".join(lines)


def _blocked(issues: list[TaskIssue], parse) -> set[str]:
    """Pages with a task of one kind that is open, or closed without being withdrawn."""
    out = set()
    for i in issues:
        pid = parse(i.body)
        if pid and (i.open or not is_withdrawn(i)):
            out.add(pid)
    return out


def expand_ready(pages: list[WrittenPage], min_words: int, issues: list[TaskIssue],
                 busy: set[str] = frozenset()) -> list[WrittenPage]:
    """Written pages under `min_words` with no Expand task yet and no other open task (`busy`),
    taking areas in turn."""
    blocked = _blocked(issues, parse_expand_marker)
    return _take_turns([p for p in pages if p.words < min_words and p.id not in blocked
                        and p.id not in busy], lambda p: p.area)


def plan_expand_sync(pages: list[WrittenPage], rules: PageRules, no_figure: set[str],
                     issues: list[TaskIssue]) -> list[Edit | Close]:
    by_id = {p.id: p for p in pages}
    actions: list[Edit | Close] = []
    for i in issues:
        if not i.open or CLAIMED in i.labels:
            continue
        pid = parse_expand_marker(i.body)
        if pid is None:
            continue
        page = by_id.get(pid)
        if page is None:
            actions.append(Close(i.number, "not_planned", "This page is no longer on main.", True))
        elif page.words >= rules.min_words:
            actions.append(Close(i.number, "completed",
                                 f"This page now has {page.words} words of prose on main.", False))
        else:
            title, body = render_expand_issue(page, rules, no_figure)
            if i.title != title or not _same(i.body, body):
                actions.append(Edit(i.number, title, body))
    return actions


def figure_ready(pages: list[WrittenPage], no_figure: set[str],
                 issues: list[TaskIssue], min_words: int = 0,
                 busy: set[str] = frozenset()) -> list[WrittenPage]:
    """Written pages without a figure that have no figure task yet, taking areas in turn.
    Pages under `min_words` are left to their Expand task, which adds the figure, and pages in
    `busy` already have another open task."""
    blocked = _blocked(issues, parse_figure_marker)
    return _take_turns([p for p in pages
                        if not p.has_figure and p.id not in no_figure and p.id not in blocked
                        and p.words >= min_words and p.id not in busy], lambda p: p.area)


@dataclass(frozen=True)
class Create:
    title: str
    body: str
    label: str = OUTLINE_LABEL


@dataclass(frozen=True)
class Edit:
    number: int
    title: str
    body: str


@dataclass(frozen=True)
class Close:
    number: int
    reason: str  # "completed" | "not_planned"
    comment: str
    withdraw: bool


def _same(a: str, b: str) -> bool:
    return (a or "").replace("\r\n", "\n").strip() == b.strip()


def plan_sync(pages: list[OutlinePage], written: set[str],
              issues: list[TaskIssue], rules: PageRules = NO_RULES) -> list[Edit | Close]:
    by_id = {p.id: p for p in pages}
    deps = dependents(pages)
    actions: list[Edit | Close] = []
    for i in issues:
        if not i.open or CLAIMED in i.labels:
            continue
        pid = parse_marker(i.body)
        if pid is None:
            continue
        page = by_id.get(pid)
        if page is None:
            actions.append(Close(i.number, "not_planned",
                                 "This page was removed from the outline.", True))
        elif pid in written:
            actions.append(Close(i.number, "completed", "This page now exists on main.", False))
        elif any(q not in written for q in page.prerequisites):
            actions.append(Close(i.number, "not_planned",
                                 "A prerequisite is not written yet; this task will come back when it is.",
                                 True))
        else:
            title, body = render_issue(page, by_id, deps, rules)
            if i.title != title or not _same(i.body, body):
                actions.append(Edit(i.number, title, body))
    return actions


def plan_figure_sync(pages: list[WrittenPage], no_figure: set[str],
                     issues: list[TaskIssue]) -> list[Edit | Close]:
    by_id = {p.id: p for p in pages}
    actions: list[Edit | Close] = []
    for i in issues:
        if not i.open or CLAIMED in i.labels:
            continue
        pid = parse_figure_marker(i.body)
        if pid is None:
            continue
        page = by_id.get(pid)
        if page is None:
            actions.append(Close(i.number, "not_planned", "This page is no longer on main.", True))
        elif page.has_figure:
            actions.append(Close(i.number, "completed", "This page now has a figure on main.",
                                 False))
        elif pid in no_figure:
            actions.append(Close(i.number, "not_planned",
                                 "A maintainer decided this page needs no figure "
                                 "(`.github/no-figure.yml`).", True))
        else:
            title, body = render_figure_issue(page)
            if i.title != title or not _same(i.body, body):
                actions.append(Edit(i.number, title, body))
    return actions


def _issue_area(issue: TaskIssue, by_id: dict[str, OutlinePage]) -> str:
    """The area of a page task: its outline area, or the first folder of its id when the page
    has left the outline."""
    pid = parse_marker(issue.body) or ""
    page = by_id.get(pid)
    return page.area if page else pid.split("/", 1)[0]


def plan_release(ready: list[OutlinePage], issues: list[TaskIssue],
                 by_id: dict[str, OutlinePage], deps: dict[str, list[OutlinePage]],
                 max_available: int, max_open: int, max_create: int,
                 max_per_area: int = 0, rules: PageRules = NO_RULES) -> list[Create]:
    """New page tasks, in `ready`'s order. `max_per_area` caps the unclaimed open tasks of
    each area, so every released area keeps some tasks on the list; 0 means no such cap."""
    unclaimed = [i for i in issues if i.open and CLAIMED not in i.labels]
    open_count = sum(1 for i in issues if i.open)
    n = max(0, min(max_available - len(unclaimed), max_open - open_count, max_create))
    if not max_per_area:
        return [Create(*render_issue(p, by_id, deps, rules)) for p in ready[:n]]
    per_area: dict[str, int] = {}
    for i in unclaimed:
        a = _issue_area(i, by_id)
        per_area[a] = per_area.get(a, 0) + 1
    picked = []
    for p in ready:
        if len(picked) >= n:
            break
        if per_area.get(p.area, 0) < max_per_area:
            per_area[p.area] = per_area.get(p.area, 0) + 1
            picked.append(p)
    return [Create(*render_issue(p, by_id, deps, rules)) for p in picked]


def _after_sync(issues: list[TaskIssue], sync: list[Edit | Close]) -> list[TaskIssue]:
    closes = {a.number: a for a in sync if isinstance(a, Close)}
    out = []
    for i in issues:
        c = closes.get(i.number)
        if c is None:
            out.append(i)
            continue
        body = i.body + "\n" + WITHDRAWN if c.withdraw else i.body
        out.append(replace(i, open=False, body=body, state_reason=c.reason))
    return out


def plan_run(root: Path, issues: list[TaskIssue], max_available: int,
             max_open: int, max_figures_available: int = 0,
             max_per_area: int = 0, max_expands_available: int = 0
             ) -> list[Create | Edit | Close]:
    """Sync, then new page tasks, then new Expand tasks, then new figure tasks.
    `max_available`, `max_expands_available` and `max_figures_available` cap the unclaimed open
    tasks of each kind (0 opens none of the last two); `max_open` caps the open tasks of all
    kinds together, taken in that order. `max_per_area` caps the unclaimed page tasks of each
    area (0: no cap). `.github/page-rules.yml` sets what an Expand task asks for."""
    rules = page_rules(root)
    pages = load_outline(root)
    written = written_ids(root)
    wpages = written_pages(root)
    no_figure = no_figure_ids(root)
    sync = (plan_sync(pages, written, issues, rules)
            + plan_expand_sync(wpages, rules, no_figure, issues)
            + plan_figure_sync(wpages, no_figure, issues))
    after = _after_sync(issues, sync)
    page_issues = [i for i in after if parse_marker(i.body)]
    expand_issues = [i for i in after if parse_expand_marker(i.body)]
    figure_issues = [i for i in after if parse_figure_marker(i.body)]
    open_pages = sum(1 for i in page_issues if i.open)
    open_expands = sum(1 for i in expand_issues if i.open)
    open_figures = sum(1 for i in figure_issues if i.open)
    by_id = {p.id: p for p in pages}
    ready = ready_pages(pages, written, released_areas(root), page_issues)
    creates = plan_release(ready, page_issues, by_id, dependents(pages), max_available,
                           max_open - open_expands - open_figures, MAX_CREATE, max_per_area,
                           rules)

    def slots(cap: int, kind: list[TaskIssue]) -> int:
        available = sum(1 for i in kind if i.open and CLAIMED not in i.labels)
        open_all = open_pages + open_expands + open_figures + len(creates)
        return max(0, min(cap - available, max_open - open_all, MAX_CREATE - len(creates)))

    figure_busy = {pid for i in figure_issues if i.open and (pid := parse_figure_marker(i.body))}
    expand_busy = {pid for i in expand_issues if i.open and (pid := parse_expand_marker(i.body))}
    if rules.min_words:
        n = slots(max_expands_available, expand_issues)
        new = expand_ready(wpages, rules.min_words, expand_issues, figure_busy)[:n]
        creates += [Create(*render_expand_issue(p, rules, no_figure), label=EXPAND_LABEL)
                    for p in new]
        expand_busy |= {p.id for p in new}
    n = slots(max_figures_available, figure_issues)
    creates += [Create(*render_figure_issue(p), label=FIGURE_LABEL)
                for p in figure_ready(wpages, no_figure, figure_issues, rules.min_words,
                                      expand_busy)[:n]]
    out: list[Create | Edit | Close] = []
    writes = 0
    for a in sync + creates:
        cost = 2 if isinstance(a, Close) else 1  # a Close is a comment plus a PATCH
        if writes + cost > MAX_WRITES:
            break
        out.append(a)
        writes += cost
    return out


class GitHubError(Exception):
    def __init__(self, method: str, url: str, status: int, body: str):
        super().__init__(f"{method} {url} -> {status}: {body}")


class GitHubIssues:
    def __init__(self, repo: str, token: str, api: str = "https://api.github.com"):
        self.repo = repo
        self.token = token
        self.api = api.rstrip("/")

    def _request(self, method: str, url: str, payload: dict | None = None):
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        req = urllib.request.Request(url, data=data, method=method, headers={
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "naturae-release-tasks",
            "Content-Type": "application/json",
        })
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                body = resp.read()
                return (json.loads(body) if body else None), resp.headers.get("Link", "")
        except urllib.error.HTTPError as e:
            raise GitHubError(method, url, e.code, e.read().decode("utf-8", "replace")) from e
        except urllib.error.URLError as e:
            raise GitHubError(method, url, 0, f"request failed: {e.reason}") from e
        except OSError as e:  # socket timeouts and resets while reading the response
            raise GitHubError(method, url, 0, f"request failed: {e!r}") from e

    @staticmethod
    def _next(link: str) -> str | None:
        for part in link.split(","):
            m = re.match(r'\s*<([^>]+)>\s*;\s*rel="next"', part)
            if m:
                return m.group(1)
        return None

    def outline_issues(self, labels: tuple[str, ...] = (OUTLINE_LABEL, FIGURE_LABEL, EXPAND_LABEL)
                       ) -> list[TaskIssue]:
        """Every issue, open or closed, with any of `labels`."""
        out = []
        seen = set()
        for label in labels:
            out += self._issues_with(label, seen)
        return out

    def _issues_with(self, label: str, seen: set[int]) -> list[TaskIssue]:
        url: str | None = (f"{self.api}/repos/{self.repo}/issues"
                           f"?labels={label}&state=all&per_page=100")
        out = []
        while url:
            items, link = self._request("GET", url)
            for it in items:
                if "pull_request" in it or it["number"] in seen:
                    continue
                seen.add(it["number"])
                out.append(TaskIssue(
                    number=it["number"], title=it["title"], body=it.get("body") or "",
                    open=it["state"] == "open",
                    labels=tuple(l["name"] for l in it.get("labels", [])),
                    state_reason=it.get("state_reason")))
            url = self._next(link)
        return out

    def create(self, title: str, body: str, label: str = OUTLINE_LABEL) -> int:
        data, _ = self._request("POST", f"{self.api}/repos/{self.repo}/issues", {
            "title": title, "body": body, "labels": ["task", label]})
        names = {l.get("name") for l in data.get("labels") or []}
        if label not in names:
            raise GitHubError("POST", f"{self.api}/repos/{self.repo}/issues", 200,
                              f"issue #{data['number']} was created without the "
                              f"'{label}' label; check the token's permissions")
        return data["number"]

    def edit(self, number: int, title: str, body: str) -> None:
        self._request("PATCH", f"{self.api}/repos/{self.repo}/issues/{number}",
                      {"title": title, "body": body})

    def close(self, number: int, reason: str, comment: str, body: str | None,
              pause: float = 0.0) -> None:
        base = f"{self.api}/repos/{self.repo}/issues/{number}"
        self._request("POST", f"{base}/comments", {"body": comment})
        if pause:
            time.sleep(pause)
        payload: dict = {"state": "closed", "state_reason": reason}
        if body is not None:
            payload["body"] = body + "\n" + WITHDRAWN
        self._request("PATCH", base, payload)


def apply(actions: list[Create | Edit | Close], client, dry_run: bool, pause: float = 1.0,
          bodies: dict[int, str] | None = None) -> None:
    bodies = bodies or {}
    for n, a in enumerate(actions):
        if isinstance(a, Create):
            print(f"create: {a.title}")
        elif isinstance(a, Edit):
            print(f"edit #{a.number}: {a.title}")
        else:
            print(f"close #{a.number} ({a.reason}{', withdrawn' if a.withdraw else ''}): {a.comment}")
        if dry_run:
            continue
        if n and pause:
            time.sleep(pause)
        if isinstance(a, Create):
            client.create(a.title, a.body, a.label)
        elif isinstance(a, Edit):
            client.edit(a.number, a.title, a.body)
        else:
            client.close(a.number, a.reason, a.comment,
                         bodies.get(a.number, "") if a.withdraw else None, pause=pause)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = ap.parse_args(argv)
    dry = args.dry_run or os.environ.get("DRY_RUN", "").lower() == "true"
    client = GitHubIssues(os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_TOKEN"],
                          os.environ.get("GITHUB_API_URL", "https://api.github.com"))
    try:
        for name in sorted(released_areas(args.root) - {p.area for p in load_outline(args.root)}):
            print(f"warning: released area '{name}' is not an area of the outline", file=sys.stderr)
        issues = client.outline_issues()
        actions = plan_run(args.root, issues, int(os.environ.get("MAX_AVAILABLE", "50")),
                           int(os.environ.get("MAX_OPEN", "200")),
                           int(os.environ.get("MAX_FIGURES_AVAILABLE", "0")),
                           int(os.environ.get("MAX_AVAILABLE_PER_AREA", "0")),
                           int(os.environ.get("MAX_EXPANDS_AVAILABLE", "0")))
        if not actions:
            print("nothing to do")
        apply(actions, client, dry, bodies={i.number: i.body for i in issues})
    except GitHubError as e:
        print(f"GitHub API error: {e}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
