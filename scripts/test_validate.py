"""Pull request rules of validate.py, run against a throwaway git repository.

Each test builds a base commit and a head commit with `make_repo` and runs `check_pr(base)`
with the environment the workflow sets (PR_AUTHOR, PR_HEAD_REF, PR_LABELS, REVIEWS_APP_LOGIN).
"""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate as v  # noqa: E402

APP = "naturae-reviews[bot]"
PAGE = "content/a/b/p.md"
OTHER = "content/a/b/q.md"
BODY = "\nSome text about $x$.\n\n```\n---\n```\n\nThe end.\n"

HEADER = "# Human reviewers.\n"


def page(status="in-review", reviews="reviews: []", body=BODY, title="P", pid="a/b/p", nl="\n"):
    lines = ["---", f"id: {pid}", f"title: {title}", "prerequisites: []", f"status: {status}",
             reviews, "---"]
    return ("\n".join(lines) + "\n" + body).replace("\n", nl)


def entry(by="naturae:mrossi", date="2026-12-01", note="checked the derivation"):
    return f"  - by: {by}\n    date: {date}\n    note: {note}"


def approved(*entries, **kw):
    return page(status="reviewed", reviews="reviews:\n" + "\n".join(entries or (entry(),)), **kw)


def reviewers_yml(gh=("MarchicaG",), site=("mrossi",)):
    out = HEADER + "reviewers:\n" + "".join(f"  - {r}\n" for r in gh)
    out += "site_reviewers:" + ("".join(f"\n  - {h}" for h in site) + "\n" if site else " []\n")
    return out


def _git(root, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com",
                    "-c", "commit.gpgsign=false", *args],
                   cwd=root, check=True, capture_output=True)


def _write(root, files):
    for path, text in files.items():
        f = root / path
        if text is None:
            f.unlink()
            continue
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(text.encode("utf-8"))


def make_repo(tmp_path, base_files, head_files):
    """A repo whose HEAD is `base_files` changed by `head_files` (None deletes a file).

    Returns the base commit's sha."""
    _git(tmp_path, "init", "-q", "-b", "main")
    _write(tmp_path, {".github/reviewers.yml": reviewers_yml(), **base_files})
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-q", "-m", "base")
    base = subprocess.run(["git", "rev-parse", "HEAD"], cwd=tmp_path, check=True,
                          capture_output=True, text=True).stdout.strip()
    _write(tmp_path, head_files)
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-q", "--allow-empty", "-m", "head")
    return base


@pytest.fixture
def check(tmp_path, monkeypatch):
    for name in ("GITHUB_REPOSITORY", "PR_NUMBER", "GH_TOKEN"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr(v, "ROOT", tmp_path)

    def run(base, author=APP, labels=(), head_ref="review/a-b-p-1", app_login=APP):
        monkeypatch.setattr(v, "errors", [])
        monkeypatch.setattr(v, "warnings", [])
        monkeypatch.setenv("PR_AUTHOR", author)
        monkeypatch.setenv("PR_HEAD_REF", head_ref)
        monkeypatch.setenv("PR_LABELS", "[" + ",".join(f'"{x}"' for x in labels) + "]")
        monkeypatch.setenv("REVIEWS_APP_LOGIN", app_login)
        v.check_pr(base)
        return [f"{f}: {m}" for f, _, m in v.errors]

    return run


def has(errs, *words):
    return any(all(w in e for w in words) for e in errs)


# --- reviews App: a review ---------------------------------------------------


def test_app_review_ok(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page()}, {PAGE: approved()})
    assert check(base) == []


def test_app_review_of_draft_with_existing_reviews_ok(tmp_path, check):
    old = page(status="in-review", reviews="reviews:\n" + entry(by="MarchicaG", date="2026-11-01"))
    new = page(status="reviewed", reviews="reviews:\n" + entry(by="MarchicaG", date="2026-11-01")
               + "\n" + entry())
    base = make_repo(tmp_path, {PAGE: old}, {PAGE: new})
    assert check(base) == []


def test_app_review_crlf_ok(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page(nl="\r\n")}, {PAGE: approved(nl="\r\n")})
    assert check(base) == []


def test_app_review_two_pages_ok(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page(), OTHER: page(pid="a/b/q")},
                     {PAGE: approved(), OTHER: approved(pid="a/b/q")})
    assert check(base) == []


def test_app_review_body_changed_fails(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page()}, {PAGE: approved(body=BODY + "More.\n")})
    assert has(check(base), PAGE, "body")


def test_app_review_two_entries_fails(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page()},
                     {PAGE: approved(entry(), entry(note="again"))})
    assert has(check(base), PAGE, "exactly one")


def test_app_review_handle_not_listed_fails(tmp_path, check):
    # Not in site_reviewers at all.
    base = make_repo(tmp_path, {PAGE: page()}, {PAGE: approved(entry(by="naturae:lbianchi"))})
    assert has(check(base), PAGE, "lbianchi", "site_reviewers")
    # Listed only in the head commit: the base branch is what counts.
    sub = tmp_path / "head-only"
    sub.mkdir()
    v.ROOT = sub
    base = make_repo(sub, {PAGE: page()},
                     {".github/reviewers.yml": reviewers_yml(site=("mrossi", "lbianchi")),
                      PAGE: approved(entry(by="naturae:lbianchi"))})
    # Changing the list makes it a list PR, where a page can only be set back to in-review.
    assert has(check(base), PAGE, "site_reviewers", "also changed: reviews")


def test_app_review_other_field_changed_fails(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page()}, {PAGE: approved(title="Q")})
    assert has(check(base), PAGE, "title")


def test_app_review_new_page_fails(tmp_path, check):
    base = make_repo(tmp_path, {}, {PAGE: approved()})
    assert has(check(base), PAGE, "existing")


def test_app_review_status_not_reviewed_fails(tmp_path, check):
    new = page(status="in-review", reviews="reviews:\n" + entry())
    base = make_repo(tmp_path, {PAGE: page()}, {PAGE: new})
    assert has(check(base), PAGE, "status")


def test_app_review_github_login_entry_fails(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page()}, {PAGE: approved(entry(by="MarchicaG"))})
    assert has(check(base), PAGE, "naturae:")


def test_app_review_bad_entry_fails(tmp_path, check):
    cases = [
        entry(date="2026-13-01"),            # not a date
        entry(date="1 Dec 2026"),            # wrong format
        entry(date="2999-01-01"),            # in the future
        entry(date="2025-12-31"),            # before site reviews existed
        entry(note="''"),                    # empty note
        entry() + "\n    extra: 1",          # unknown key
        "  - by: naturae:mrossi\n    date: 2026-12-01",  # no note
    ]
    for i, e in enumerate(cases):
        sub = tmp_path / f"c{i}"
        sub.mkdir()
        v.ROOT = sub
        base = make_repo(sub, {PAGE: page()}, {PAGE: approved(e)})
        assert has(check(base), PAGE), e


def test_app_review_old_entry_changed_fails(tmp_path, check):
    old = page(status="in-review", reviews="reviews:\n" + entry(by="MarchicaG", date="2026-11-01"))
    new = page(status="reviewed", reviews="reviews:\n" + entry(by="MarchicaG", date="2026-11-02")
               + "\n" + entry())
    base = make_repo(tmp_path, {PAGE: old}, {PAGE: new})
    assert has(check(base), PAGE)


def test_app_review_reformatted_frontmatter_fails(tmp_path, check):
    # Same YAML values, different text: quoting the title, reordering keys.
    quoted = approved().replace("title: P", 'title: "P"')
    reordered = approved().replace("title: P\nprerequisites: []", "prerequisites: []\ntitle: P")
    for i, new in enumerate([quoted, reordered]):
        sub = tmp_path / f"c{i}"
        sub.mkdir()
        v.ROOT = sub
        base = make_repo(sub, {PAGE: page()}, {PAGE: new})
        assert has(check(base), PAGE, "frontmatter"), new


def test_app_review_comment_smuggled_fails(tmp_path, check):
    plain = approved(entry(note="checked # see https://evil.example"))
    line = approved(entry() + "\n  # hidden text")
    on_status = approved().replace("status: reviewed", "status: reviewed  # hi")
    for i, new in enumerate([plain, line, on_status]):
        sub = tmp_path / f"c{i}"
        sub.mkdir()
        v.ROOT = sub
        base = make_repo(sub, {PAGE: page()}, {PAGE: new})
        assert has(check(base), PAGE, "comment"), new


def test_app_review_hash_inside_quoted_note_ok(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page()},
                     {PAGE: approved(entry(note='"checked eq. #3: fine"'))})
    assert check(base) == []


def test_app_review_duplicate_key_fails(tmp_path, check):
    dup = approved().replace("status: reviewed", "status: in-review\nstatus: reviewed")
    in_entry = approved(entry() + "\n    by: naturae:mrossi")
    for i, new in enumerate([dup, in_entry]):
        sub = tmp_path / f"c{i}"
        sub.mkdir()
        v.ROOT = sub
        base = make_repo(sub, {PAGE: page()}, {PAGE: new})
        assert has(check(base), PAGE), new


def test_app_review_second_frontmatter_block_fails(tmp_path, check):
    new = approved().replace("---\n\nSome", "---\n---\ntitle: X\n---\n\nSome", 1)
    base = make_repo(tmp_path, {PAGE: page()}, {PAGE: new})
    assert has(check(base), PAGE)


def test_app_review_other_files_fail(tmp_path, check):
    cases = [
        ({PAGE: page()}, {PAGE: approved(), "README.md": "hi\n"}, "README.md"),
        ({PAGE: page()}, {PAGE: None}, PAGE),
        ({PAGE: page()}, {PAGE: None, OTHER: page()}, OTHER),
        ({PAGE: page(), "content/a/README.md": "x\n"}, {"content/a/README.md": "y\n"}, "README.md"),
        ({PAGE: page(), "scripts/x.py": "a\n"}, {"scripts/x.py": "b\n"}, "scripts/x.py"),
    ]
    for i, (b, h, where) in enumerate(cases):
        sub = tmp_path / f"c{i}"
        sub.mkdir()
        v.ROOT = sub
        base = make_repo(sub, b, h)
        assert has(check(base), where), (b, h)


def test_app_review_mode_change_fails(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page()}, {PAGE: approved()})
    os.chmod(tmp_path / PAGE, 0o755)
    _git(tmp_path, "commit", "-q", "-am", "chmod")
    assert has(check(base), PAGE, "mode")


def test_app_review_symlink_fails(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page(), OTHER: approved(pid="a/b/q")}, {})
    (tmp_path / PAGE).unlink()
    (tmp_path / PAGE).symlink_to("q.md")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-q", "-m", "link")
    assert has(check(base), PAGE)


def test_app_empty_pr_fails(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page()}, {})
    assert has(check(base), "changes nothing")


# --- reviews App: the reviewer list ------------------------------------------


def test_app_list_add_ok(tmp_path, check):
    base = make_repo(tmp_path, {".github/reviewers.yml": reviewers_yml()},
                     {".github/reviewers.yml": reviewers_yml(site=("mrossi", "lbianchi"))})
    assert check(base, head_ref="reviewers/1") == []


def test_app_list_first_handle_ok(tmp_path, check):
    base = make_repo(tmp_path, {".github/reviewers.yml": reviewers_yml(site=())},
                     {".github/reviewers.yml": reviewers_yml(site=("mrossi",))})
    assert check(base, head_ref="reviewers/1") == []


def test_app_list_touches_reviewers_fails(tmp_path, check):
    base = make_repo(tmp_path, {".github/reviewers.yml": reviewers_yml()},
                     {".github/reviewers.yml": reviewers_yml(gh=("MarchicaG", "evil"))})
    assert has(check(base, head_ref="reviewers/1"), ".github/reviewers.yml", "reviewers")


def test_app_list_bad_changes_fail(tmp_path, check):
    cases = [
        reviewers_yml(site=("mrossi", "Bad_Handle")),          # not a handle
        reviewers_yml(site=("mrossi", "mrossi")),              # duplicate
        reviewers_yml(site=("mrossi", "naturae:x")),           # prefixed
        reviewers_yml() + "maintainers: [x]\n",                # new key
        reviewers_yml().replace(HEADER, "# Edited.\n"),       # comment changed
        reviewers_yml(),                                       # no change
        reviewers_yml(site=("mrossi",)).replace("  - mrossi", "  - mrossi  # note"),
    ]
    for i, new in enumerate(cases):
        sub = tmp_path / f"c{i}"
        sub.mkdir()
        v.ROOT = sub
        base = make_repo(sub, {".github/reviewers.yml": reviewers_yml()},
                         {".github/reviewers.yml": new + ("\n" if i == 5 else "")})
        assert has(check(base, head_ref="reviewers/1"), ".github/reviewers.yml"), new


def test_app_list_reorder_fails(tmp_path, check):
    base = make_repo(tmp_path, {".github/reviewers.yml": reviewers_yml(site=("a1b", "c2d"))},
                     {".github/reviewers.yml": reviewers_yml(site=("c2d", "a1b", "e3f"))})
    assert has(check(base, head_ref="reviewers/1"), ".github/reviewers.yml")


def test_app_list_remove_with_revert_ok(tmp_path, check):
    old = approved(entry(by="naturae:lbianchi"), entry())
    base = make_repo(tmp_path,
                     {".github/reviewers.yml": reviewers_yml(site=("mrossi", "lbianchi")), PAGE: old},
                     {".github/reviewers.yml": reviewers_yml(site=("lbianchi",)),
                      PAGE: old.replace("status: reviewed", "status: in-review")})
    assert check(base, head_ref="reviewers/1") == []


def test_app_revert_page_of_other_reviewer_fails(tmp_path, check):
    # mrossi is removed, but the page's latest review is lbianchi's.
    old = approved(entry(), entry(by="naturae:lbianchi"))
    base = make_repo(tmp_path,
                     {".github/reviewers.yml": reviewers_yml(site=("mrossi", "lbianchi")), PAGE: old},
                     {".github/reviewers.yml": reviewers_yml(site=("lbianchi",)),
                      PAGE: old.replace("status: reviewed", "status: in-review")})
    assert has(check(base, head_ref="reviewers/1"), PAGE, "latest review")


def test_app_revert_without_removal_fails(tmp_path, check):
    old = approved()
    base = make_repo(tmp_path, {PAGE: old},
                     {PAGE: old.replace("status: reviewed", "status: in-review")})
    assert has(check(base), PAGE, "must set `status: reviewed`")


def test_app_revert_changing_more_than_status_fails(tmp_path, check):
    old = approved()
    new = old.replace("status: reviewed", "status: in-review").replace("title: P", "title: Q")
    base = make_repo(tmp_path,
                     {".github/reviewers.yml": reviewers_yml(site=("mrossi", "lbianchi")), PAGE: old},
                     {".github/reviewers.yml": reviewers_yml(site=("lbianchi",)), PAGE: new})
    assert has(check(base, head_ref="reviewers/1"), PAGE, "also changed: title")


def test_app_list_with_approval_fails(tmp_path, check):
    base = make_repo(tmp_path, {".github/reviewers.yml": reviewers_yml(), PAGE: page()},
                     {".github/reviewers.yml": reviewers_yml(site=("mrossi", "lbianchi")),
                      PAGE: approved()})
    errs = check(base, head_ref="reviewers/1")
    assert has(errs, PAGE, "site_reviewers", "also changed: reviews")
    assert has(errs, PAGE, "from `status: reviewed` to `in-review`")


# --- everyone else -----------------------------------------------------------


def test_human_naturae_entry_fails(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page()}, {PAGE: approved(entry(by="naturae:x"))})
    assert has(check(base, author="MarchicaG", head_ref="review-p"), PAGE, "naturae:")


def test_human_review_still_ok(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page()}, {PAGE: approved(entry(by="MarchicaG"))})
    assert check(base, author="MarchicaG", head_ref="review-p") == []


def test_other_bot_still_ai(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page()}, {PAGE: page(body=BODY + "More.\n")})
    assert has(check(base, author="dependabot[bot]", head_ref="x"), "ai-generated")
    assert check(base, author="dependabot[bot]", head_ref="x", labels=("ai-generated",)) == []
    # ...and it can't record a site review either.
    sub = tmp_path / "review"
    sub.mkdir()
    v.ROOT = sub
    base = make_repo(sub, {PAGE: page()}, {PAGE: approved()})
    errs = check(base, author="dependabot[bot]", head_ref="x", labels=("ai-generated",))
    assert has(errs, PAGE, "naturae:")


def test_app_login_unset_means_no_app(tmp_path, check):
    base = make_repo(tmp_path, {PAGE: page()}, {PAGE: approved()})
    errs = check(base, app_login="")
    assert has(errs, "ai-generated")
    assert has(errs, PAGE)


def test_schema_by_accepts_github_logins_and_site_handles():
    schema = json.loads((Path(__file__).resolve().parent.parent / "schema" /
                         "frontmatter.schema.json").read_text(encoding="utf-8"))
    by = Draft202012Validator(schema["properties"]["reviews"]["items"]["properties"]["by"])
    for ok in ("MarchicaG", "naturae:mrossi", "naturae:m-rossi-2", "naturae:abc",
               "naturae:" + "a" * 30):
        assert by.is_valid(ok), ok
    for bad in ("naturae:MRossi", "naturae:-x", "evil:x", "naturae:", "-x", "a b", "naturae:a",
                "naturae:ab", "naturae:" + "a" * 31, "naturae:abc-"):
        assert not by.is_valid(bad), bad


@pytest.mark.parametrize("handle,ok", [
    ("a", False), ("ab", False), ("abc", True), ("a" * 30, True), ("a" * 31, False),
    ("a-b", True), ("-ab", False), ("ab-", False), ("aBc", False),
])
def test_handle_length_3_to_30(handle, ok):
    assert bool(v.HANDLE_RE.fullmatch(handle)) is ok


def test_app_short_handles_fail(tmp_path, check):
    # Even if a 2-character handle got into the list by hand, the App can't review as it...
    base = make_repo(tmp_path, {".github/reviewers.yml": reviewers_yml(site=("mrossi", "ab")),
                                PAGE: page()}, {PAGE: approved(entry(by="naturae:ab"))})
    assert has(check(base), PAGE, "naturae:<handle>")
    # ...nor add one to the list.
    sub = tmp_path / "list"
    sub.mkdir()
    v.ROOT = sub
    base = make_repo(sub, {}, {".github/reviewers.yml": reviewers_yml(site=("mrossi", "a"))})
    assert has(check(base, head_ref="reviewers/1"), ".github/reviewers.yml", "not valid handles")
