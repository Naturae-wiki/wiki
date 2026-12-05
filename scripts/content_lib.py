"""Shared helpers for reading Naturae pages (used by validate.py and embed.py)."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
SKIP_NAMES = {"README.md"}


class _NoDatesLoader(yaml.SafeLoader):
    """SafeLoader that keeps dates as strings (2026-12-01 stays "2026-12-01")."""


_NoDatesLoader.yaml_implicit_resolvers = {
    key: [(tag, regexp) for tag, regexp in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}

_FM_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?(.*)\Z", re.S)


def parse_frontmatter(text: str) -> tuple[dict | None, str, str | None]:
    """Return (frontmatter, body, error)."""
    m = _FM_RE.match(text)
    if not m:
        return None, text, "missing frontmatter: the file must start with '---'"
    try:
        data = yaml.load(m.group(1), Loader=_NoDatesLoader)
    except yaml.YAMLError as exc:
        return None, m.group(2), f"invalid YAML in frontmatter: {exc}"
    if not isinstance(data, dict):
        return None, m.group(2), "the frontmatter must be a key: value mapping"
    return data, m.group(2), None


@dataclass
class Page:
    path: Path
    expected_id: str
    meta: dict | None
    body: str
    error: str | None = None

    @property
    def id(self) -> str:
        return (self.meta or {}).get("id", self.expected_id)


def page_id_for(path: Path) -> str:
    return path.relative_to(CONTENT).with_suffix("").as_posix()


def iter_page_paths() -> list[Path]:
    return sorted(p for p in CONTENT.rglob("*.md") if p.name not in SKIP_NAMES)


def load_page(path: Path) -> Page:
    text = path.read_text(encoding="utf-8")
    meta, body, err = parse_frontmatter(text)
    return Page(path=path, expected_id=page_id_for(path), meta=meta, body=body, error=err)


def load_pages() -> list[Page]:
    return [load_page(p) for p in iter_page_paths()]


# --- Markdown: parts to ignore (code) ----------------------------------------

_FENCE_RE = re.compile(r"^(```|~~~).*?^\1[ \t]*$", re.S | re.M)
_INLINE_CODE_RE = re.compile(r"`[^`\n]*`")


def strip_code(md: str) -> str:
    """Blank out code blocks and inline code (keeps line numbers intact)."""
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))  # noqa: E731
    md = _FENCE_RE.sub(blank, md)
    return _INLINE_CODE_RE.sub(blank, md)


# --- Math --------------------------------------------------------------------

_DISPLAY_RE = re.compile(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", re.S)
_INLINE_RE = re.compile(r"(?<![\\$])\$(?!\s)([^$\n]+?)(?<![\s\\])\$(?!\d)")


def extract_math(md: str) -> list[tuple[str, bool, int]]:
    """Return (formula, display, line) for every $...$ or $$...$$ formula."""
    md = strip_code(md)
    out: list[tuple[str, bool, int]] = []

    def line_of(pos: int) -> int:
        return md.count("\n", 0, pos) + 1

    for m in _DISPLAY_RE.finditer(md):
        out.append((m.group(1).strip(), True, line_of(m.start())))
    rest = _DISPLAY_RE.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), md)
    for m in _INLINE_RE.finditer(rest):
        out.append((m.group(1), False, line_of(m.start())))
    return out


# --- Links -------------------------------------------------------------------

_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def extract_links(md: str) -> list[tuple[str, int]]:
    md = strip_code(md)
    return [(m.group(1), md.count("\n", 0, m.start()) + 1) for m in _LINK_RE.finditer(md)]


# --- Depth and figures -------------------------------------------------------

# A figure as `figures/README.md` asks: an image from `figures/`, embedded as an image. SVG for
# figures generated from code; PNG or JPEG only for open-source images on Medicine pages.
FIGURE_EMBED_RE = re.compile(r"!\[[^\]]*\]\([^)\s]*figures/[^)\s]+\.(?:svg|png|jpe?g)\)")
_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)


def has_figure(body: str) -> bool:
    return bool(FIGURE_EMBED_RE.search(strip_code(body)))


def prose_words(body: str) -> int:
    """Words of prose in a page body: code, formulas, HTML comments and link targets are left
    out, and a word is a run of letters. naturae.wiki's check_files counts the same way, so
    keep the two in step (src/tasks/depth.rs in the site's repository)."""
    text = _COMMENT_RE.sub(" ", strip_code(body))
    out = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "\\":  # an escaped character, such as \$
            i += 2
        elif text.startswith("$$", i):
            j = text.find("$$", i + 2)
            i = n if j < 0 else j + 2
        elif c == "$":
            j = text.find("$", i + 1)
            nl = text.find("\n", i + 1)
            i = i + 1 if j < 0 or 0 <= nl < j else j + 1  # a lone $ is just a sign
        elif text.startswith("](", i):
            j = text.find(")", i + 2)
            i = n if j < 0 else j + 1
        else:
            out.append(c)
            i += 1
            continue
        out.append(" ")
    words, in_word = 0, False
    for ch in out:
        if ch.isalpha():
            words += not in_word
            in_word = True
        else:
            in_word = False
    return words


@dataclass(frozen=True)
class PageRules:
    min_words: int = 0
    require_figure: bool = False


def page_rules(root: Path = ROOT) -> PageRules:
    """`.github/page-rules.yml`; a missing file turns both rules off."""
    f = root / ".github" / "page-rules.yml"
    data = (yaml.safe_load(f.read_text(encoding="utf-8")) if f.exists() else None) or {}
    if not isinstance(data, dict):
        raise ValueError(f"{f}: must be a mapping, got {data!r}")
    return PageRules(min_words=int(data.get("min_words") or 0),
                     require_figure=bool(data.get("require_figure")))


def no_figure_ids(root: Path = ROOT) -> set[str]:
    """Pages a maintainer decided need no figure (`.github/no-figure.yml`)."""
    f = root / ".github" / "no-figure.yml"
    data = yaml.safe_load(f.read_text(encoding="utf-8")) if f.exists() else None
    if data is None:
        return set()
    if not isinstance(data, list) or not all(isinstance(a, str) for a in data):
        raise ValueError(f"{f}: must be a list of page ids (strings), got {data!r}")
    return set(data)


# --- RAG chunking ------------------------------------------------------------


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text or "section"


@dataclass
class Chunk:
    key: str
    page_id: str
    heading: str
    text: str
    meta: dict = field(default_factory=dict)


def chunk_page(page: Page) -> list[Chunk]:
    """One chunk per H2 section (plus the intro). Stable key: <id>#<section-slug>."""
    meta = page.meta or {}
    title = meta.get("title", page.id)
    sections: list[tuple[str, list[str]]] = [("", [])]
    in_fence = False
    for line in page.body.splitlines():
        if line.startswith(("```", "~~~")):
            in_fence = not in_fence
        if not in_fence and line.startswith("## "):
            sections.append((line[3:].strip(), []))
        else:
            sections[-1][1].append(line)

    chunks: list[Chunk] = []
    seen: dict[str, int] = {}
    for heading, lines in sections:
        body = "\n".join(lines).strip()
        if not body:
            continue
        slug = slugify(heading) if heading else "intro"
        seen[slug] = seen.get(slug, 0) + 1
        if seen[slug] > 1:
            slug = f"{slug}-{seen[slug]}"
        header = f"# {title}" + (f"\n## {heading}" if heading else "")
        chunks.append(Chunk(key=f"{page.id}#{slug}", page_id=page.id, heading=heading or title,
                            text=f"{header}\n\n{body}", meta=meta))
    return chunks
