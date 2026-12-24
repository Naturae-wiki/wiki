# Brief for writers of Naturae wiki pages

You write pages for the Naturae science wiki (repo at /home/user/wiki, branch already checked out).
Several writers share this working tree at the same time, each with their own pages. So:
- create only the files of your own pages. Never touch another file. Run NO git command that changes anything (no commit, checkout, stash, add, clean).
- do not claim or submit tasks, do not use the Naturae or hearthbot tools, do not spawn agents.

## Before writing
Read once: conventions.md, figures/README.md (first half), and two model pages:
content/electromagnetism/electrostatics-in-vacuum/electric-charge.md and content/optics/wave-optics/huygens-fresnel-principle.md.
For each page look up its entry in outline/<area>.yml (title, summary, prerequisites) and which pages list it as a prerequisite (your page must set up what they need). Read the prerequisite pages that exist, to match symbols and not repeat them.

## The page: content/<id>.md
Front matter, in this order: id, title and summary (as in the outline), prerequisites (exactly as in the outline), tags (3-6), aliases (1-3 standard Italian textbook names; leave out only if identical to the title), references, status: ai-draft, generated_by: claude-opus-5-6, reviews: [].
Body: 1000 to 1600 words of prose in English, for a reader who knows the prerequisites and nothing more:
idea in words first; precise statement with every symbol and unit; full derivation with every step written out; one or two worked examples with real numbers; dimensional check and limiting cases; common mistakes and limits of the model; closing "Connections" section. Use `##` sections with concrete headings, not a fixed template. Plain, exact prose. No filler.
- Macros: \dd, \uI \uJ \uK, \vers{u}, \unit{m/s}. KaTeX strict: no Å (use nm), no Unicode symbols in math.
- Links: relative .md paths, only to pages that exist on origin/main or are direct or indirect prerequisites of your page (they will be on main first, even if another writer is writing them now). Name any other page in *italics*, without a link.
- summary: plain text, no ASCII formulas.
- references: only works actually opened and used to check the page (title, author, https url, license, note of at most 200 characters saying what was checked). Allowed licences: public domain, CC0, CC BY, CC BY-SA. Never OpenStax books under NC licences or other NC works. English Wikipedia articles are fine (author "Wikipedia contributors", license "CC-BY-SA-4.0"); find them with WebSearch, then open with WebFetch (curl can't). Budget: about 2 fetches a page, all writers share a quota of about 100 an hour; if it is refused, carry on and list it in your final message. Never invent a reference or cite one you did not open.
- The text is original: do not copy or closely paraphrase.

## Accuracy, the most important thing
Compute every number in examples with Python, never in your head. Check derivations and nontrivial identities with sympy or numerically. Check constants, dates, names and measured values against the source you opened. If a fact can't be confirmed, leave it out, or state it in weaker form and say so in the notes.

## The figure: figures/<area>/<section>/<descriptive-name>.py and .svg, same name
A Python script which computes what it draws and writes a hand-built SVG next to itself (no matplotlib, so text stays text and files stay small). Model: figures/quantum-field-theory/canonical-quantization/free-scalar-field-modes.py. Docstring says what it shows and which page uses it. Under 17 kB; round coordinates. Font size at least 13 at a width of about 660. Transparent background, ink colours of figures/naturae.py. Colour is never the only cue (dash patterns, labels). No overlapping text; put a white rect behind a label only if needed. Avoid glyphs missing from common fonts (angle brackets, set symbols).
Embed it as its own paragraph with a caption as alt text that explains what to see; no [ or ] inside the alt text.
The figure must teach something: a setup, a mechanism, a computed graph.

## Check
Run `/home/user/work/check.sh <id> [<id>...]` until it says OK. It validates and renders each figure to /home/user/work/png/<name>.png: open the PNG with Read and look at it critically (overlaps, cut labels, wrong geometry, arrows in the wrong direction). "prerequisite does not exist" or a broken link to a prerequisite is normal while another writer is still working on it; every other problem must be fixed. Put scratch scripts in /tmp under a name of your own.

For each page write /home/user/work/notes/<last-part-of-id>.txt: at most 600 characters for human reviewers: what was computed or derived and how checked, sources used, anything assumed or uncertain.

Work through your pages in the given order, finishing one before the next.
Final message: under 150 words, one line per page (id, status), plus any doubts about correctness. No page text.

## Update for the third group (this wins over the above)
- Fetch budget: 1 per page on average, chosen for the source that confirms dates, history and measured values. If the quota refuses, do not wait: use WebSearch, leave `references` out if nothing was opened, and say so in the note ("no references" in check.sh is then acceptable).
- Give assumptions explicitly where you state a result (checkers found mostly missing assumptions and claims stated too strongly).
- Drafts already in the tree: /home/user/wiki/pending-submissions-em/pages.txt. Match their symbols: \phi for the electric potential in field pages, V in circuits; \dd A for surface element; \ell for wire length; phase e^{i(kz-\omega t)} in optics and waves; s' and R positive toward the outgoing light.
- Keep figures under 12 kB where possible.
- General relativity pages use signature (-,+,+,+), as the FLRW page on main: \dd s^2 = -c^2\dd\tau^2, U\cdot U = -c^2, G_{\mu\nu} + \Lambda g_{\mu\nu} = (8\pi G/c^4) T_{\mu\nu}. Special relativity and electrodynamics pages use (+,-,-,-). State the convention on each page. Riemann as in content/geometry/differential-geometry/curvature.md. Follow the drafts in content/relativity/foundations-of-general-relativity/ and content/relativity/solutions/.
- WebFetch is exhausted for now: try once, then stop. arXiv works through curl: `curl -s "https://export.arxiv.org/api/query?id_list=<id>"` or `?search_query=all:...&max_results=3` returns abstracts (at most one request every 3 seconds). Use it to confirm recent results and values given in abstracts. An arXiv paper may go in `references` only if its licence is CC BY / CC BY-SA / CC0 (see its page); otherwise name it in the reviewer note.
