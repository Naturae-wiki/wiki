# Brief for writers of Naturae wiki pages

Naturae is an open, English-language physics wiki whose pages are read by students and reviewed by
physicists. A page must teach the concept properly and be correct in every sentence and number.

Repo: /home/user/wiki (branch already checked out; several writers share this working tree).
- Touch only the files of your own pages (`content/<id>.md`, `figures/<area>/<section>/<name>.py` + `.svg`).
- No git commands that change anything (no add, commit, checkout, stash, reset). No Naturae MCP tools, no
  hearthbot tools, no GitHub writes, no further subagents. Scratch files go in /home/user/work/scratch/<your pages>/.

Read first: `conventions.md` (all of it, *Depth* above all), the page
`content/quantum-mechanics/postulates-and-formalism/dirac-notation.md` as the model for depth and front matter,
the figure script `figures/quantum-field-theory/canonical-quantization/free-scalar-field-modes.py`, and the
prerequisite pages of what you write (some may be being written now by another writer: then rely on the outline summary).
`python3 /home/user/work/ids.py <area>` lists ids and prerequisites; summaries are in `outline/<area>.yml`.

## Front matter
Copy `title`, `summary`, `prerequisites` exactly from the outline. `status: ai-draft`,
`generated_by: claude-opus-5-6`, `reviews: []`, 3-5 `tags`, `aliases` = the standard Italian textbook name (1-3).
`references`: only open sources you really opened and used to check something (Wikipedia is fine, CC-BY-SA-4.0; see
docs/SOURCES.md); each with a `note` under 200 characters saying what was checked. Quote notes containing ": ".

## Text
- 1,000 to 1,500 words of prose (hard minimum 850, do not go beyond 1,700). `##` sections: idea in words first,
  precise statement with symbols and units, full derivation, worked example with real numbers, checks (dimensions and a
  limiting case), common mistakes, connections.
- Write for someone who knows only the prerequisites. Full plain sentences; define every symbol and term at first use.
  No filler, no hype, no "it is easy to see". Prefer few em-dashes. State the limits of the model.
- Wording is your own; never paraphrase a source closely.
- Compute every number with a script (python, scipy, sympy are installed; use CODATA values from scipy.constants) and check
  derivations symbolically or numerically where possible. If you are unsure of a historical or experimental claim, check it
  in a source or leave it out. History: attribute carefully, give dates you have verified.
- KaTeX macros: \dd, \unit{...}, \vers{...}, \uI \uJ \uK. No Å in math (use nm). `$$` on their own lines. Decimal point.
- Links: relative `.md` paths, ONLY to pages that exist on origin/main (`git cat-file -e origin/main:content/<id>.md`)
  or that are prerequisites (direct or indirect) of the page. Name any other page in *italics* without a link.

## Figure
At least one, that shows something the text uses. Prefer a Python script that writes a small hand-built SVG with
`<text>` labels (like the model script): under 17 KB, coordinates rounded, no DOCTYPE, colours INK/RED/BLUE/GREEN and
never colour alone (dashes, markers, labels). Compute curves from the real formula. SVG text cannot use bra/ket angle
brackets U+27E8/9 in our previewer: use &lt; &gt;. White rects behind labels that cross lines. Embed as its own paragraph;
the alt text is the caption, with no square brackets in it.
Always render it and LOOK at it: `python3 -c "import cairosvg;cairosvg.svg2png(url='x.svg',write_to='x.png',scale=2,background_color='white')"`
then Read the png. Fix overlaps, clipped or tiny text. Remove the png if it is inside the repo.

## Notation shared by these pages
`k_\text{B}`, beta = 1/(k_B T), Omega = number of microstates, Z canonical and Xi grand canonical partition function,
P_i for probabilities next to momenta p_i, hats on operators only if the prerequisite pages use them (check them first).
Finished sibling pages are already in `content/`: read the ones you build on and match their symbols.

## Finish
For each page write /home/user/work/notes/<last part of the id>.txt (under 700 characters): the submission note for reviewers.
Run `python3 /home/user/work/precheck.py <id> ...` and `python3 scripts/validate.py` (ignore errors in files that are not
yours) until your pages are clean. WebFetch and WebSearch are shared by about a dozen agents: at most 1 fetch per page;
if a Wikipedia URL is refused, WebSearch for it first.
Your final message, at most 15 lines: for each page one line for the submission notes (figure, what was verified and how,
sources, anything uncertain or simplified). Nothing else.

## Checking facts without the shared fetch budget
curl from the shell reaches arXiv (`https://export.arxiv.org/abs/<id>`, `/pdf/<id>`, and the API `http://export.arxiv.org/api/query?search_query=...`,
at most one request every 3 seconds) and GitHub raw files. The open textbook OpenStax Physics (CC BY 4.0) is in raw.githubusercontent.com/openstax/osbooks-physics.
PyPI works (`pip install --target /home/user/work/scratch/pk ...`): scipy.constants has CODATA, `radioactivedecay` ICRP-107 decay data, `periodictable` and
`mendeleev` masses and moments, `particle` the PDG particle table. Prefer these over memory for measured values. arXiv papers go in
`references` only if their abstract page shows a CC BY, CC BY-SA or CC0 licence; otherwise name them in the submission note.
A measured value you cannot confirm anywhere must be marked in the note as "from memory".

## Most frequent errors in this wiki's drafts (reread for these before finishing)
1. Absolute words: "only", "nothing", "all", "the same", "never", "not X but Y". Look for one counterexample.
2. Prose that contradicts the page's own numbers ("twenty times" when the figures give fifteen). Recompute every comparison.
3. Loose size words for measured facts written from memory. Look up or compute the number, then write it.
4. The wrong cause given for a right number.
5. A condition left out (discrete spectrum, time-independent H, g = 1, semidefinite cases, collisions).
6. Signs, conventions and powers not consistent with the convention the page itself states.
7. Everyday applications added as decoration: check or drop.
8. History: who was first, "reply to", dates. Check each.
9. Rounding: last digit, and values repeated in caption, alt text and figure label.
10. Field values quoted at the wrong place or for the wrong conditions.

## Gauge-theory conventions (new pages)
Metric (+,-,-,-). D_mu = d_mu + i q A_mu (electron: q = -e, e > 0), so L = psibar(i Dslash - m)psi - F^2/4 and the vertex is -i q gamma^mu.
Non-abelian: D_mu = d_mu + i g A^a_mu T^a, Tr(T^a T^b) = delta^{ab}/2, F^a = dA^a - dA^a - g f^{abc} A^b A^c, quark-gluon vertex -i g gamma^mu T^a.
Higgs: V = -mu^2 |phi|^2 + lambda |phi|^4, <phi> = v/sqrt2, v = 246 GeV, m_h^2 = 2 lambda v^2. Dimensional regularization: d = 4 - 2 eps, MSbar.
beta(g) = mu dg/dmu. Say the convention on the page where a sign depends on it; if an existing page states another one, follow that page and report it.
Pages of a neighbouring topic may be being written at this moment by another agent: do not edit them; if a file you need is missing, write from the outline's description and put its name in italics unless it is a prerequisite.
Pages helium-atom, electric-dipole-transitions, exact-diagonalization, high-performance-computing, machine-learning-for-physics and particle-physics dark-matter are in the tree but belong to another thread and are not on main yet: read them, match them, never edit them; link to them only from pages that have them as (transitive) prerequisite.
