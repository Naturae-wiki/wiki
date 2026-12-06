import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content_lib as cl  # noqa: E402

# The site's src/tasks/depth.rs is tested with the same cases (tests/tasks_depth.rs in
# Naturae-wiki/website): keep the two in step.


def test_prose_words_counts_plain_words():
    assert cl.prose_words("The velocity of a body.\n\nIt changes.") == 7


def test_prose_words_leaves_out_math_code_comments_and_link_targets():
    body = (
        "Speed $v = \\frac{\\dd x}{\\dd t}$ is defined.\n\n"
        "$$\nE = mc^2 \\quad \\text{energy}\n$$\n\n"
        "```python\nprint('hidden words here')\n```\n\n"
        "Use `some code` and <!-- a hidden note -->\n"
        "see [velocity](../kinematics/velocity-and-speed.md).\n\n"
        "![Graph of speed](../../figures/a/speed-graph.svg)\n"
    )
    # Speed, is, defined, Use, and, see, velocity, Graph, of, speed
    assert cl.prose_words(body) == 10


def test_prose_words_lone_and_escaped_dollars_are_not_math():
    assert cl.prose_words("It costs \\$5 and more.") == 4
    assert cl.prose_words("A $ sign alone\nthen words") == 5


def test_prose_words_counts_hyphens_and_accents_as_word_breaks_only():
    assert cl.prose_words("Schrödinger's well-known equation") == 5


def test_prose_words_keeps_an_unclosed_fence_or_comment():
    assert cl.prose_words("```\nthree more words") == 3
    assert cl.prose_words("<!-- not closed") == 2


def test_has_figure():
    assert cl.has_figure("![Plot](../../figures/a/b/plot.svg)")
    assert cl.has_figure("![Heart. Public domain](../../figures/anatomy/x/heart.jpeg)")
    assert not cl.has_figure("[a link to a figure](../../figures/a/plot.svg)")
    assert not cl.has_figure("```\n![Plot](../../figures/a/plot.svg)\n```")
    assert not cl.has_figure("![Photo](https://example.org/photo.png)")
    assert not cl.has_figure("![Empty](figures/.svg)")
    assert not cl.has_figure("![Loop](../../figures/a/loop.gif)")


def test_page_rules_defaults_and_file(tmp_path):
    assert cl.page_rules(tmp_path) == cl.PageRules(min_words=0, require_figure=False)
    (tmp_path / ".github").mkdir()
    (tmp_path / ".github" / "page-rules.yml").write_text("min_words: 800\nrequire_figure: true\n")
    assert cl.page_rules(tmp_path) == cl.PageRules(min_words=800, require_figure=True)


def test_no_figure_ids(tmp_path):
    assert cl.no_figure_ids(tmp_path) == set()
    (tmp_path / ".github").mkdir()
    (tmp_path / ".github" / "no-figure.yml").write_text("- a/b/c\n")
    assert cl.no_figure_ids(tmp_path) == {"a/b/c"}
