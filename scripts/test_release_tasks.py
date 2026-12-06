import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import release_tasks as rt  # noqa: E402


def page(pid, title, pre=()):
    return {"id": pid, "title": title, "summary": f"About {title}.", "prerequisites": list(pre)}


def write_outline(root, area, area_title, sections):
    d = root / "outline"
    d.mkdir(exist_ok=True)
    (d / f"{area}.yml").write_text(
        yaml.safe_dump({"area": area, "title": area_title, "sections": sections}), encoding="utf-8")


def write_content(root, pid):
    f = root / "content" / f"{pid}.md"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text("---\n---\n", encoding="utf-8")


def release(root, *areas):
    f = root / ".github" / "released-areas.yml"
    f.parent.mkdir(exist_ok=True)
    f.write_text(yaml.safe_dump(list(areas)), encoding="utf-8")


def issue(pid, open=True, reason=None, extra=""):
    return rt.TaskIssue(1, "t", rt.marker(pid) + "\n" + extra, open, ("outline-page",), reason)


def P(pid, area="a", pre=(), title=None):
    return rt.OutlinePage(pid, title or pid, "s", tuple(pre), area, area.upper(), "Sec")


def test_load_outline_keeps_order_and_titles(tmp_path):
    write_outline(tmp_path, "b", "Bee", [{"id": "b/s", "title": "Bs", "pages": [page("b/s/x", "X")]}])
    write_outline(tmp_path, "a", "Ay", [{"id": "a/s", "title": "As", "pages": [
        page("a/s/two", "Two"), page("a/s/one", "One", ["a/s/two"])]}])
    pages = rt.load_outline(tmp_path)
    assert [p.id for p in pages] == ["a/s/two", "a/s/one", "b/s/x"]
    assert pages[1].prerequisites == ("a/s/two",)
    assert (pages[0].area, pages[0].area_title, pages[0].section_title) == ("a", "Ay", "As")
    assert pages[2].summary == "About X."


def test_written_ids_ignores_readme(tmp_path):
    write_content(tmp_path, "a/s/one")
    (tmp_path / "content" / "README.md").write_text("x")
    (tmp_path / "content" / "a" / "README.md").write_text("x")
    assert rt.written_ids(tmp_path) == {"a/s/one"}


def test_released_areas_missing_file_is_empty(tmp_path):
    assert rt.released_areas(tmp_path) == set()
    release(tmp_path, "a", "b")
    assert rt.released_areas(tmp_path) == {"a", "b"}


def test_marker_round_trip():
    assert rt.parse_marker(rt.marker("a/s/p") + "\nbody") == "a/s/p"
    assert rt.parse_marker("no marker") is None


def test_ready_requires_released_area():
    pages = [P("a/s/x")]
    assert rt.ready_pages(pages, set(), set(), []) == []
    assert rt.ready_pages(pages, set(), {"a"}, []) == pages


def test_ready_requires_all_prerequisites_written():
    pages = [P("a/s/x", pre=["a/s/p", "a/s/q"])]
    assert rt.ready_pages(pages, {"a/s/p"}, {"a"}, []) == []
    assert rt.ready_pages(pages, {"a/s/p", "a/s/q"}, {"a"}, []) == pages


def test_ready_skips_written_page():
    assert rt.ready_pages([P("a/s/x")], {"a/s/x"}, {"a"}, []) == []


def test_ready_skips_page_with_open_issue():
    assert rt.ready_pages([P("a/s/x")], set(), {"a"}, [issue("a/s/x")]) == []


def test_ready_skips_page_with_closed_completed_issue():
    closed = issue("a/s/x", open=False, reason="completed")
    assert rt.ready_pages([P("a/s/x")], set(), {"a"}, [closed]) == []


def test_ready_allows_page_whose_issue_was_withdrawn():
    withdrawn = issue("a/s/x", open=False, reason="not_planned", extra="<!-- naturae-outline-withdrawn -->")
    assert rt.is_withdrawn(withdrawn)
    assert not rt.is_withdrawn(issue("a/s/x"))
    assert rt.ready_pages([P("a/s/x")], set(), {"a"}, [withdrawn]) == [P("a/s/x")]


def test_ready_round_robin_across_areas():
    pages = [P("a/s/a1"), P("a/s/a2"), P("a/s/a3"), P("b/s/b1", area="b")]
    got = rt.ready_pages(pages, set(), {"a", "b"}, [])
    assert [p.id for p in got] == ["a/s/a1", "b/s/b1", "a/s/a2", "a/s/a3"]


def test_released_areas_rejects_non_list(tmp_path):
    f = tmp_path / ".github" / "released-areas.yml"
    f.parent.mkdir()
    for text in ("acoustics\n", "a: 1\n", "[1, 2]\n"):
        f.write_text(text, encoding="utf-8")
        with pytest.raises(ValueError, match="list of area names"):
            rt.released_areas(tmp_path)
    f.write_text("", encoding="utf-8")
    assert rt.released_areas(tmp_path) == set()


def test_ready_round_robin_starts_with_first_area_by_name():
    pages = [P("b/s/b1", area="b"), P("a/s/a1")]
    got = rt.ready_pages(pages, set(), {"a", "b"}, [])
    assert [p.id for p in got] == ["a/s/a1", "b/s/b1"]


def test_ready_open_issue_with_withdrawn_marker_still_blocks():
    odd = issue("a/s/x", open=True, extra="<!-- naturae-outline-withdrawn -->")
    assert rt.is_withdrawn(odd)
    assert rt.ready_pages([P("a/s/x")], set(), {"a"}, [odd]) == []


def test_render_issue_title_marker_and_sections():
    pre = P("a/s/pre", title="Wave functions")
    me = P("a/s/born", pre=["a/s/pre"], title="Born approximation")
    nxt = P("a/s/next", pre=["a/s/born"], title="Partial waves")
    pages = [pre, me, nxt]
    by_id = {p.id: p for p in pages}
    title, body = rt.render_issue(me, by_id, rt.dependents(pages))
    assert title == "[task] Write: Born approximation"
    assert body.startswith("<!-- naturae-outline id=a/s/born -->\n")
    for heading in ("### Kind", "### Pages involved", "### Instructions", "### Done when"):
        assert heading in body
    assert "content/a/s/born.md" in body
    assert "Wave functions" in body and "https://naturae.wiki/a/s/pre" in body
    assert "Partial waves" in body
    assert "do not re-explain them" in body
    assert rt.parse_marker(body) == "a/s/born"


def test_render_issue_without_prerequisites_or_dependents():
    me = P("a/s/x", title="X")
    _, body = rt.render_issue(me, {"a/s/x": me}, rt.dependents([me]))
    assert "Prerequisites: none" in body


# --- sync, caps, client ---------------------------------------------------

import json  # noqa: E402
import re  # noqa: E402
import threading  # noqa: E402
from http.server import BaseHTTPRequestHandler, HTTPServer  # noqa: E402


def open_issue(n, pid, labels=("outline-page",), body_extra="", title="t"):
    return rt.TaskIssue(n, title, rt.marker(pid) + "\n" + body_extra, True, tuple(labels), None)


def rendered(pages, pid):
    by_id = {p.id: p for p in pages}
    return rt.render_issue(by_id[pid], by_id, rt.dependents(pages))


def test_sync_closes_removed_page_as_withdrawn():
    acts = rt.plan_sync([P("a/x")], set(), [open_issue(5, "a/gone")])
    assert acts == [rt.Close(5, "not_planned", "This page was removed from the outline.", True)]


def test_sync_closes_written_page_as_completed():
    acts = rt.plan_sync([P("a/x")], {"a/x"}, [open_issue(5, "a/x")])
    assert acts == [rt.Close(5, "completed", "This page now exists on main.", False)]


def test_sync_withdraws_when_prerequisite_unwritten():
    pages = [P("a/y"), P("a/x", pre=["a/y"])]
    acts = rt.plan_sync(pages, set(), [open_issue(5, "a/x")])
    assert len(acts) == 1 and acts[0].withdraw and acts[0].reason == "not_planned"
    assert "prerequisite" in acts[0].comment


def test_sync_edits_changed_summary():
    pages = [P("a/x")]
    title, body = rendered(pages, "a/x")
    same = rt.TaskIssue(1, title, body, True, ("outline-page",), None)
    assert rt.plan_sync(pages, set(), [same]) == []
    stale = rt.TaskIssue(1, title, body.replace("Summary from the outline: s", "old"), True,
                         ("outline-page",), None)
    assert rt.plan_sync(pages, set(), [stale]) == [rt.Edit(1, title, body)]


def test_sync_leaves_claimed_issue_alone():
    claimed = open_issue(5, "a/gone", labels=("outline-page", "claimed"))
    assert rt.plan_sync([P("a/x")], set(), [claimed]) == []


def _ready_setup(n):
    pages = [P(f"a/p{i}") for i in range(n)]
    by_id = {p.id: p for p in pages}
    return pages, by_id, rt.dependents(pages)


def test_release_respects_available_cap():
    pages, by_id, deps = _ready_setup(10)
    issues = [open_issue(i, f"z/{i}") for i in range(48)]
    out = rt.plan_release(pages, issues, by_id, deps, 50, 200, 100)
    assert len(out) == 2 and out[0].title == "[task] Write: a/p0"


def test_release_respects_open_cap():
    pages, by_id, deps = _ready_setup(10)
    issues = [open_issue(i, f"z/{i}", labels=("outline-page", "claimed")) for i in range(199)]
    assert len(rt.plan_release(pages, issues, by_id, deps, 50, 200, 100)) == 1


def test_release_caps_unclaimed_tasks_per_area():
    pages = [P(f"a/p{i}", "a") for i in range(5)] + [P(f"b/p{i}", "b") for i in range(5)]
    by_id = {p.id: p for p in pages}
    ready = [pages[0], pages[5], pages[1], pages[6], pages[2], pages[7], pages[3]]
    issues = [open_issue(1, "a/old"), open_issue(2, "b/old", labels=("outline-page", "claimed"))]
    out = rt.plan_release(ready, issues, by_id, rt.dependents(pages), 50, 200, 100, max_per_area=2)
    # "a" already has one unclaimed task, so it gets one more; a claimed task does not count
    assert [o.title for o in out] == ["[task] Write: a/p0", "[task] Write: b/p0", "[task] Write: b/p1"]


def test_release_per_area_cap_lets_later_areas_take_the_slots():
    pages = [P(f"a/p{i}", "a") for i in range(5)] + [P("b/p0", "b")]
    by_id = {p.id: p for p in pages}
    out = rt.plan_release(pages, [], by_id, rt.dependents(pages), 3, 200, 100, max_per_area=1)
    assert [o.title for o in out] == ["[task] Write: a/p0", "[task] Write: b/p0"]


def test_release_counts_tasks_of_pages_no_longer_in_the_outline_by_folder():
    pages = [P("a/p0", "a"), P("a/p1", "a")]
    by_id = {p.id: p for p in pages}
    out = rt.plan_release(pages, [open_issue(1, "a/gone")], by_id, rt.dependents(pages), 50, 200,
                          100, max_per_area=2)
    assert [o.title for o in out] == ["[task] Write: a/p0"]


def test_plan_run_passes_the_per_area_cap(tmp_path):
    for area in ("a", "b"):
        secs = [{"id": f"{area}/s", "title": "S",
                 "pages": [page(f"{area}/s/p{i}", f"{area.upper()}{i}") for i in range(4)]}]
        write_outline(tmp_path, area, area.upper(), secs)
    release(tmp_path, "a", "b")
    acts = rt.plan_run(tmp_path, [], 50, 200, max_per_area=2)
    assert [a.title for a in acts] == ["[task] Write: A0", "[task] Write: B0",
                                       "[task] Write: A1", "[task] Write: B1"]


def test_plan_run_truncates_to_100_writes(tmp_path):
    secs = [{"id": "a/s", "title": "S", "pages": [page(f"a/s/p{i}", f"P{i}") for i in range(80)]}]
    write_outline(tmp_path, "a", "A", secs)
    release(tmp_path, "a")
    stale = [open_issue(1000 + i, f"a/gone{i}", labels=("outline-page", "x")) for i in range(120)]
    acts = rt.plan_run(tmp_path, stale, 1000, 1000)
    # sync actions come first, so the creates are cut off; a Close is two writes
    assert len(acts) == 50 and all(isinstance(a, rt.Close) for a in acts)


class Stub:
    """Local GitHub stand-in recording every request."""

    def __init__(self, issues_by_page=None, fail_post=False, drop_labels=False):
        self.log = []
        self.pages = issues_by_page or {}
        stub = self

        class H(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def _read(self):
                n = int(self.headers.get("Content-Length") or 0)
                return json.loads(self.rfile.read(n)) if n else None

            def _send(self, obj, link=None):
                data = json.dumps(obj).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                if link:
                    self.send_header("Link", link)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def do_GET(self):
                stub.log.append(("GET", self.path, self.headers.get("Authorization"), None))
                m = re.search(r"[?&]page=(\d+)", self.path)
                page = int(m.group(1)) if m else 1
                link = None
                if page == 1 and 2 in stub.pages:
                    link = f'<http://127.0.0.1:{stub.port}/repos/o/r/issues?page=2>; rel="next"'
                self._send(stub.pages.get(page, []), link)

            def do_POST(self):
                stub.log.append(("POST", self.path, self.headers.get("Authorization"), self._read()))
                if fail_post:
                    self.send_response(500)
                    self.send_header("Content-Length", "4")
                    self.end_headers()
                    self.wfile.write(b"boom")
                    return
                labels = [] if drop_labels else [{"name": "task"}, {"name": "outline-page"}]
                self._send({"number": 99, "labels": labels})

            def do_PATCH(self):
                stub.log.append(("PATCH", self.path, self.headers.get("Authorization"), self._read()))
                self._send({})

        self.server = HTTPServer(("127.0.0.1", 0), H)
        self.port = self.server.server_address[1]
        self.url = f"http://127.0.0.1:{self.port}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def stop(self):
        self.server.shutdown()
        self.server.server_close()

    def writes(self):
        return [e for e in self.log if e[0] != "GET"]


def _gh_issue(n, pr=False):
    d = {"number": n, "title": f"t{n}", "body": rt.marker(f"a/{n}"), "state": "open",
         "labels": [{"name": "outline-page"}], "state_reason": None}
    if pr:
        d["pull_request"] = {}
    return d


def test_client_follows_link_pagination():
    p1 = [_gh_issue(i) for i in range(100)]
    p2 = [_gh_issue(100 + i, pr=(i == 0)) for i in range(51)]
    stub = Stub({1: p1, 2: p2})
    try:
        issues = rt.GitHubIssues("o/r", "tok", stub.url).outline_issues()
    finally:
        stub.stop()
    assert len(issues) == 150
    assert all(i.number != 100 for i in issues)
    assert issues[0].labels == ("outline-page",) and issues[0].open
    assert {e[2] for e in stub.log} == {"Bearer tok"}


def test_client_close_withdraw_appends_marker():
    stub = Stub()
    try:
        rt.GitHubIssues("o/r", "tok", stub.url).close(4, "not_planned", "bye", "orig body")
    finally:
        stub.stop()
    (m1, u1, _, b1), (m2, u2, _, b2) = stub.writes()
    assert (m1, u1, b1) == ("POST", "/repos/o/r/issues/4/comments", {"body": "bye"})
    assert (m2, u2) == ("PATCH", "/repos/o/r/issues/4")
    assert b2["state"] == "closed" and b2["state_reason"] == "not_planned"
    assert b2["body"].startswith("orig body") and rt.WITHDRAWN in b2["body"]


def test_client_close_completed_leaves_body():
    stub = Stub()
    try:
        rt.GitHubIssues("o/r", "tok", stub.url).close(4, "completed", "done", None)
    finally:
        stub.stop()
    assert stub.writes()[1][3] == {"state": "closed", "state_reason": "completed"}


def test_apply_writes_in_order_without_pause():
    stub = Stub()
    try:
        c = rt.GitHubIssues("o/r", "tok", stub.url)
        rt.apply([rt.Create("T", "B"), rt.Edit(3, "T3", "B3")], c, dry_run=False, pause=0)
    finally:
        stub.stop()
    assert [(m, u) for m, u, _, _ in stub.writes()] == [
        ("POST", "/repos/o/r/issues"), ("PATCH", "/repos/o/r/issues/3")]
    assert stub.writes()[0][3]["labels"] == ["task", "outline-page"]


def test_main_dry_run_writes_nothing(tmp_path, monkeypatch, capsys):
    write_outline(tmp_path, "a", "A", [{"id": "a/s", "title": "S", "pages": [page("a/s/one", "One")]}])
    release(tmp_path, "a")
    stale = _gh_issue(1)
    stale["body"] = rt.marker("a/gone")
    stub = Stub({1: [stale]})
    monkeypatch.setenv("GITHUB_TOKEN", "tok")
    monkeypatch.setenv("GITHUB_REPOSITORY", "o/r")
    monkeypatch.setenv("GITHUB_API_URL", stub.url)
    try:
        assert rt.main(["--dry-run", "--root", str(tmp_path)]) == 0
    finally:
        stub.stop()
    out = capsys.readouterr().out
    assert "close #1" in out and "create: [task] Write: One" in out
    assert stub.writes() == []


def test_plan_run_creates_at_most_50(tmp_path):
    secs = [{"id": "a/s", "title": "S", "pages": [page(f"a/s/p{i}", f"P{i}") for i in range(80)]}]
    write_outline(tmp_path, "a", "A", secs)
    release(tmp_path, "a")
    acts = rt.plan_run(tmp_path, [], 500, 500)
    assert len(acts) == 50 and all(isinstance(a, rt.Create) for a in acts)


def test_main_http_error_exits_1_and_stops(tmp_path, monkeypatch, capsys):
    write_outline(tmp_path, "a", "A", [{"id": "a/s", "title": "S", "pages": [
        page("a/s/one", "One"), page("a/s/two", "Two")]}])
    release(tmp_path, "a")
    stub = Stub({1: []}, fail_post=True)
    monkeypatch.setenv("GITHUB_TOKEN", "tok")
    monkeypatch.setenv("GITHUB_REPOSITORY", "o/r")
    monkeypatch.setenv("GITHUB_API_URL", stub.url)
    monkeypatch.setattr(rt.time, "sleep", lambda s: None)
    try:
        assert rt.main(["--root", str(tmp_path)]) == 1
    finally:
        stub.stop()
    err = capsys.readouterr().err
    assert "POST" in err and "/repos/o/r/issues" in err and "500" in err and "boom" in err
    assert len(stub.writes()) == 1


def test_client_create_without_label_is_an_error():
    stub = Stub(drop_labels=True)
    try:
        with pytest.raises(rt.GitHubError, match="outline-page"):
            rt.GitHubIssues("o/r", "tok", stub.url).create("T", "B")
    finally:
        stub.stop()


def test_apply_pauses_between_the_two_requests_of_a_close(monkeypatch):
    stub = Stub()
    events = []
    monkeypatch.setattr(rt.time, "sleep", lambda s: events.append(("sleep", s)))
    try:
        c = rt.GitHubIssues("o/r", "tok", stub.url)
        orig = c._request

        def spy(method, url, payload=None):
            events.append((method, url.rsplit("/", 1)[-1]))
            return orig(method, url, payload)

        c._request = spy
        rt.apply([rt.Close(4, "completed", "done", False)], c, dry_run=False, pause=0.5)
    finally:
        stub.stop()
    assert events == [("POST", "comments"), ("sleep", 0.5), ("PATCH", "4")]


def test_main_unreachable_server_exits_1_with_readable_error(tmp_path, monkeypatch, capsys):
    write_outline(tmp_path, "a", "A", [{"id": "a/s", "title": "S", "pages": [page("a/s/one", "One")]}])
    release(tmp_path, "a")
    stub = Stub()
    url = stub.url
    stub.stop()  # the port is now closed
    monkeypatch.setenv("GITHUB_TOKEN", "tok")
    monkeypatch.setenv("GITHUB_REPOSITORY", "o/r")
    monkeypatch.setenv("GITHUB_API_URL", url)
    assert rt.main(["--root", str(tmp_path)]) == 1
    err = capsys.readouterr().err
    assert "GitHub API error" in err and "GET" in err and "/repos/o/r/issues" in err


def test_main_warns_about_released_area_not_in_outline(tmp_path, monkeypatch, capsys):
    write_outline(tmp_path, "a", "A", [{"id": "a/s", "title": "S", "pages": [page("a/s/one", "One")]}])
    release(tmp_path, "a", "typo")
    stub = Stub({1: []})
    monkeypatch.setenv("GITHUB_TOKEN", "tok")
    monkeypatch.setenv("GITHUB_REPOSITORY", "o/r")
    monkeypatch.setenv("GITHUB_API_URL", stub.url)
    try:
        assert rt.main(["--dry-run", "--root", str(tmp_path)]) == 0
    finally:
        stub.stop()
    err = capsys.readouterr().err
    assert "'typo'" in err and "'a'" not in err


# --- figure tasks -------------------------------------------------------------------------

FIG = "![A figure](../../../figures/a/s/one.svg)"


def write_page(root, pid, title, body=""):
    f = root / "content" / f"{pid}.md"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(f"---\nid: {pid}\ntitle: {title}\n---\n\n{body}\n", encoding="utf-8")


def W(pid, area="a", fig=False, title=None):
    return rt.WrittenPage(pid, title or pid, area, fig)


def fig_issue(n, pid, open=True, reason=None, labels=("page-figure",), extra="", title="t"):
    return rt.TaskIssue(n, title, rt.figure_marker(pid) + "\n" + extra, open, tuple(labels), reason)


def test_written_pages_detect_figures_titles_and_outline_order(tmp_path):
    write_outline(tmp_path, "a", "A", [{"id": "a/s", "title": "S", "pages": [
        page("a/s/zeta", "Zeta"), page("a/s/alpha", "Alpha")]}])
    write_page(tmp_path, "a/s/alpha", "Alpha", FIG)
    write_page(tmp_path, "a/s/zeta", "Zeta", "Text only.")
    # A figure shown only as an example inside code does not count.
    write_page(tmp_path, "a/s/extra", "Extra", "```markdown\n" + FIG + "\n```")
    (tmp_path / "content" / "README.md").write_text("# Content\n" + FIG, encoding="utf-8")
    # An open-source image (Medicine) counts too; a stray file type does not.
    write_page(tmp_path, "a/s/plate", "Plate", "![Heart](../../../figures/a/s/heart.png)")
    write_page(tmp_path, "a/s/gif", "Gif", "![Loop](../../../figures/a/s/loop.gif)")
    pages = rt.written_pages(tmp_path)
    assert [(p.id, p.title, p.has_figure) for p in pages] == [
        ("a/s/zeta", "Zeta", False), ("a/s/alpha", "Alpha", True), ("a/s/extra", "Extra", False),
        ("a/s/gif", "Gif", False), ("a/s/plate", "Plate", True)]
    assert {p.area for p in pages} == {"a"}


def test_no_figure_ids_reads_list_and_rejects_non_list(tmp_path):
    assert rt.no_figure_ids(tmp_path) == set()
    f = tmp_path / ".github" / "no-figure.yml"
    f.parent.mkdir()
    f.write_text("- a/s/one\n", encoding="utf-8")
    assert rt.no_figure_ids(tmp_path) == {"a/s/one"}
    f.write_text("a/s/one: true\n", encoding="utf-8")
    with pytest.raises(ValueError, match="page ids"):
        rt.no_figure_ids(tmp_path)


def test_figure_marker_round_trip_and_kinds_do_not_mix():
    assert rt.parse_figure_marker(rt.figure_marker("a/s/x")) == "a/s/x"
    assert rt.parse_figure_marker(rt.marker("a/s/x")) is None
    assert rt.parse_marker(rt.figure_marker("a/s/x")) is None


def test_figure_ready_filters_and_takes_areas_in_turn():
    pages = [W("a/1"), W("a/2", fig=True), W("a/3"), W("a/4"), W("a/5"), W("a/6"),
             W("b/1", "b"), W("b/2", "b")]
    issues = [fig_issue(1, "a/3"),                                  # open: blocks
              fig_issue(2, "a/4", open=False, reason="completed"),  # done: blocks
              fig_issue(3, "a/5", open=False, reason="not_planned",
                        extra=rt.WITHDRAWN)]                        # withdrawn: may return
    ready = rt.figure_ready(pages, {"a/6"}, issues)
    assert [p.id for p in ready] == ["a/1", "b/1", "a/5", "b/2"]


def test_render_figure_issue():
    title, body = rt.render_figure_issue(W("mechanics/kinematics/velocity", title="Velocity"))
    assert title == "[task] Figure: Velocity"
    assert body.startswith(rt.figure_marker("mechanics/kinematics/velocity"))
    assert "### Kind\nFigure\n" in body
    assert "### Pages involved\nmechanics/kinematics/velocity\n" in body
    assert "`figures/mechanics/kinematics/<name>.py`" in body
    assert "`.github/no-figure.yml`" in body


def test_figure_sync_closes_edits_and_leaves_claims_alone():
    pages = [W("a/done", fig=True), W("a/skip"), W("a/renamed", title="New title"), W("a/same")]
    _, same_body = rt.render_figure_issue(pages[3])
    title_same, _ = rt.render_figure_issue(pages[3])
    issues = [
        fig_issue(1, "a/gone"),
        fig_issue(2, "a/done"),
        fig_issue(3, "a/skip"),
        fig_issue(4, "a/renamed"),
        fig_issue(5, "a/gone", labels=("page-figure", "claimed")),
        rt.TaskIssue(6, title_same, same_body, True, ("page-figure",), None),
        open_issue(7, "a/gone"),  # a page task: not this sync's business
    ]
    acts = rt.plan_figure_sync(pages, {"a/skip"}, issues)
    closes = {a.number: (a.reason, a.withdraw) for a in acts if isinstance(a, rt.Close)}
    assert closes == {1: ("not_planned", True), 2: ("completed", False),
                      3: ("not_planned", True)}
    edits = [a for a in acts if isinstance(a, rt.Edit)]
    assert [(e.number, e.title) for e in edits] == [(4, "[task] Figure: New title")]


def _figure_setup(root, n_outline, n_written):
    secs = [{"id": "a/s", "title": "S",
             "pages": [page(f"a/s/p{i}", f"P{i}") for i in range(n_outline)]}]
    write_outline(root, "a", "A", secs)
    release(root, "a")
    for i in range(n_written):
        write_page(root, f"a/s/w{i}", f"W{i}")


def test_plan_run_opens_figure_tasks_after_page_tasks_with_their_own_cap(tmp_path):
    _figure_setup(tmp_path, 3, 5)
    acts = rt.plan_run(tmp_path, [], 50, 200, 2)
    assert [(a.label, a.title) for a in acts] == [
        ("outline-page", "[task] Write: P0"), ("outline-page", "[task] Write: P1"),
        ("outline-page", "[task] Write: P2"),
        ("page-figure", "[task] Figure: W0"), ("page-figure", "[task] Figure: W1")]


def test_plan_run_without_a_figure_cap_opens_no_figure_tasks(tmp_path):
    _figure_setup(tmp_path, 1, 3)
    assert all(a.label == "outline-page" for a in rt.plan_run(tmp_path, [], 50, 200))


def created(acts):
    return [a.title for a in acts if isinstance(a, rt.Create)]


def test_plan_run_caps_count_each_kind_separately_and_open_together(tmp_path):
    _figure_setup(tmp_path, 3, 5)
    figures = [fig_issue(100 + i, f"a/s/w{i}") for i in range(2)]
    pages = [open_issue(200, "a/s/p0")]
    # Two unclaimed figure tasks fill a figure cap of 2; they do not use up page slots.
    acts = rt.plan_run(tmp_path, figures + pages, 50, 200, 2)
    assert created(acts) == ["[task] Write: P1", "[task] Write: P2"]
    # The open cap counts both kinds: 3 open + 1 slot left goes to a page task.
    acts = rt.plan_run(tmp_path, figures + pages, 50, 4, 5)
    assert created(acts) == ["[task] Write: P1"]


def test_plan_run_creates_at_most_50_of_both_kinds(tmp_path):
    _figure_setup(tmp_path, 30, 40)
    acts = rt.plan_run(tmp_path, [], 500, 500, 500)
    assert len(acts) == 50
    assert sum(a.label == "outline-page" for a in acts) == 30


def test_client_reads_both_labels_once_each_issue():
    stub = Stub({1: [_gh_issue(1), _gh_issue(2)]})
    try:
        issues = rt.GitHubIssues("o/r", "tok", stub.url).outline_issues()
    finally:
        stub.stop()
    assert [i.number for i in issues] == [1, 2]
    urls = [e[1] for e in stub.log]
    assert any("labels=outline-page" in u for u in urls)
    assert any("labels=page-figure" in u for u in urls)


def test_client_create_figure_checks_its_label():
    stub = Stub()
    try:
        with pytest.raises(rt.GitHubError, match="page-figure"):
            rt.GitHubIssues("o/r", "tok", stub.url).create("T", "B", "page-figure")
    finally:
        stub.stop()
    assert stub.writes()[0][3]["labels"] == ["task", "page-figure"]


# --- Expand tasks ------------------------------------------------------------

RULES = rt.PageRules(min_words=10, require_figure=True)


def exp_issue(n, pid, open=True, reason=None, labels=("page-expand",), extra="", title="t"):
    return rt.TaskIssue(n, title, rt.expand_marker(pid) + "\n" + extra, open, tuple(labels), reason)


def WW(pid, words, area="a", fig=False, title=None):
    return rt.WrittenPage(pid, title or pid, area, fig, words)


def page_rules_file(root, min_words=10):
    f = root / ".github" / "page-rules.yml"
    f.parent.mkdir(exist_ok=True)
    f.write_text(f"min_words: {min_words}\nrequire_figure: true\n", encoding="utf-8")


def test_expand_marker_round_trip_and_kinds_do_not_mix():
    assert rt.parse_expand_marker(rt.expand_marker("a/s/x")) == "a/s/x"
    assert rt.parse_expand_marker(rt.figure_marker("a/s/x")) is None
    assert rt.parse_figure_marker(rt.expand_marker("a/s/x")) is None
    assert rt.parse_marker(rt.expand_marker("a/s/x")) is None


def test_written_pages_count_words(tmp_path):
    write_page(tmp_path, "a/s/one", "One", "Three short words. $x = 1$")
    assert rt.written_pages(tmp_path)[0].words == 3


def test_expand_ready_takes_short_pages_in_turn_and_skips_busy_and_blocked():
    pages = [WW("a/1", 5), WW("a/2", 50), WW("a/3", 5), WW("a/4", 5), WW("a/5", 5),
             WW("b/1", 9, "b")]
    issues = [exp_issue(1, "a/3"),                                   # open: blocks
              exp_issue(2, "a/4", open=False, reason="not_planned",
                        extra=rt.WITHDRAWN)]                         # withdrawn: may return
    ready = rt.expand_ready(pages, 10, issues, busy={"a/5"})
    assert [p.id for p in ready] == ["a/1", "b/1", "a/4"]


def test_render_expand_issue_asks_for_a_figure_only_when_missing():
    title, body = rt.render_expand_issue(WW("a/s/v", 120, title="Velocity"), RULES)
    assert title == "[task] Expand: Velocity"
    assert body.startswith(rt.expand_marker("a/s/v"))
    assert "### Kind\nChange to existing pages\n" in body
    assert "it has 120 words of prose" in body and "at least 10" in body
    assert "figures/a/s/" in body
    _, with_fig = rt.render_expand_issue(WW("a/s/v", 120, fig=True), RULES)
    _, waived = rt.render_expand_issue(WW("a/s/v", 120), RULES, {"a/s/v"})
    assert "no figure yet" not in with_fig and "no figure yet" not in waived


def test_plan_expand_sync_closes_long_and_gone_pages_and_refreshes_text():
    pages = [WW("a/long", 20), WW("a/short", 3, title="Short")]
    issues = [exp_issue(1, "a/long"), exp_issue(2, "a/gone"), exp_issue(3, "a/short"),
              exp_issue(4, "a/gone", labels=("page-expand", "claimed"))]
    acts = rt.plan_expand_sync(pages, RULES, set(), issues)
    assert acts[0] == rt.Close(1, "completed", "This page now has 20 words of prose on main.",
                               False)
    assert acts[1].number == 2 and acts[1].withdraw
    assert isinstance(acts[2], rt.Edit) and acts[2].title == "[task] Expand: Short"
    assert len(acts) == 3


def test_figure_ready_leaves_short_and_busy_pages_to_expand_tasks():
    pages = [WW("a/1", 5), WW("a/2", 50), WW("a/3", 50)]
    assert [p.id for p in rt.figure_ready(pages, set(), [], 10, {"a/3"})] == ["a/2"]


def test_plan_run_opens_expand_tasks_between_page_and_figure_tasks(tmp_path):
    _figure_setup(tmp_path, 1, 2)  # one outline page, two short written pages without figures
    write_page(tmp_path, "a/s/long", "Long", " ".join(["word"] * 12))
    page_rules_file(tmp_path)
    acts = rt.plan_run(tmp_path, [], 50, 200, 5, max_expands_available=5)
    assert [(a.label, a.title) for a in acts] == [
        ("outline-page", "[task] Write: P0"),
        ("page-expand", "[task] Expand: W0"), ("page-expand", "[task] Expand: W1"),
        ("page-figure", "[task] Figure: Long")]
    # Without an Expand cap, short pages get no task of either kind.
    assert [a.label for a in rt.plan_run(tmp_path, [], 50, 200, 5)] == ["outline-page",
                                                                         "page-figure"]


def test_plan_run_write_tasks_carry_the_page_rules(tmp_path):
    _figure_setup(tmp_path, 1, 0)
    page_rules_file(tmp_path, 800)
    body = rt.plan_run(tmp_path, [], 50, 200)[0].body
    assert "at least 800 words of prose" in body
    assert "embeds at least one figure" in body


def test_client_reads_expand_tasks_too():
    stub = Stub({1: []})
    try:
        rt.GitHubIssues("o/r", "tok", stub.url).outline_issues()
    finally:
        stub.stop()
    assert any("labels=page-expand" in e[1] for e in stub.log)
