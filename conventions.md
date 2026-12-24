# Naturae conventions

Writing and notation rules for every page. If a page needs something that isn't here, open an issue labelled `notation` before inventing a new symbol.

## Pages

- **One page = one concept.** If a page grows beyond 4–5 sections, it is probably two concepts.
- **`id` = path** of the file inside `content/`, without `.md`, lowercase with hyphens: `mechanics/kinematics/velocity`. Never change it after publishing: links, the concept graph and the RAG API depend on it. If an id really must change, add `old-id: new-id` to [redirects.yml](redirects.yml) in the same pull request, so old links keep working.
- **Minimal prerequisites:** only the pages *really* needed to understand this one, not everything related.
- Sections use `##` headings. Each section must stand on its own: it becomes a chunk for the RAG API.
- Internal links use paths relative to the `.md` file, e.g. `[velocity](velocity.md)`, so they also work on GitHub.
- **`references`** (optional) lists only the sources actually used to check the page, never a generic reading list. Allowed licenses: public domain, CC0, CC BY, CC BY-SA. Words stay ours: facts and equations can be checked against a source, sentences are not copied or closely paraphrased.
- Language: English (British or American spelling, but consistent within a page).

## Depth

A page is the place a reader learns the concept properly, not a summary of it. Every page:

- **Starts with the idea in words**: what the concept is for and the picture to keep in mind,
  before any formula.
- **States it precisely**: the definition, law or theorem, with every symbol named and its units.
- **Shows where it comes from**: the derivation or proof, every step written out (see *Rigour and
  checks*). A Medicine page explains the mechanism step by step instead.
- **Works at least one example** with real numbers (or, in Medicine, a concrete case) that a
  reader can follow and check.
- **Checks the result**: a limiting case, a dimensional check, or what happens when an assumption
  fails.
- **Names the common mistakes and misconceptions**, and the limits of the model.
- **Has at least one figure** where a picture helps, which is almost always: a setup, a graph of
  the result, a diagram of the mechanism (see *Figures*).
- **Places itself in the wiki**: what it builds on, and what later pages use it for.

As a guide that is **800 to 1,500 words** of prose. New pages must have at least **800**, counted
by `validate.py` without front matter, code, formulas or link targets, and must embed a figure
unless the page is listed in [.github/no-figure.yml](.github/no-figure.yml). Both limits live in
[.github/page-rules.yml](.github/page-rules.yml). Written pages below the limit get an automatic
"Expand" task.

## Formulas (KaTeX)

- Inline `$...$`, display `$$...$$` on their own lines.
- A literal dollar sign is written `\$`.
- Available macros (defined in `katex-macros.json`, shared by validation and the site):

| Macro | Result | Use |
|---|---|---|
| `\dd` | $\mathrm{d}$ | differential: `\frac{\dd x}{\dd t}` |
| `\uI`, `\uJ`, `\uK` | $\hat\imath, \hat\jmath, \hat k$ | Cartesian unit vectors |
| `\vers{u}` | $\hat u$ | generic unit vector |
| `\unit{m/s}` | $\,\mathrm{m/s}$ | unit after a number |

## Notation

- Vectors: `\vec r`; magnitude `|\vec r|`, or `r` when unambiguous.
- Time derivatives: `\dot x`, `\ddot x`, or `\frac{\dd x}{\dd t}`.
- Finite changes: `\Delta`.
- Descriptive subscripts in upright text: `\vec v_\text{avg}`.
- Quantities: $t$ time, $\vec r$ position, $\vec v$ velocity, $\vec a$ acceleration, $m$ mass, $\vec F$ force, $\vec p$ momentum, $E$ energy, $T$ absolute temperature.
- Dimensions in square brackets: $[L]$, $[M]$, $[T]$, $[\Theta]$.

## Units

- SI units, set upright (`\mathrm{}` or `\unit{}`), separated from the number by a thin space.
- Decimal separator: **point**, e.g. `9.81\unit{m/s^2}`.

## Rigour and checks

- Every important result gets a **dimensional check** and, where possible, a **limiting case** (e.g. $\theta \to 0$, $m \to \infty$).
- In proofs, no "it is easy to see": if a step isn't obvious, write it out.
- Numerical examples have explicit units and numbers anyone can check.

## Medicine

Medicine pages explain how the body, disease and drugs work. They are not medical advice, and the site says so on every Medicine page.

- **No advice to the reader.** No doses, dosing schedules, treatment choices or "you should" about a reader's own health. Name drug classes and mechanisms, not regimens.
- **Drugs by their international nonproprietary name** (`ibuprofen`, `metformin`), never by brand.
- **Anatomy** uses the English terms of *Terminologia Anatomica* and the anatomical position for directions (anterior, proximal, …).
- **Units:** SI as above, with the clinical exceptions readers expect: blood pressure in $\mathrm{mmHg}$, concentrations in $\mathrm{mmol/L}$. A reference range gives its units and says that ranges vary between laboratories and populations.
- **Evidence:** a claim that a treatment works, or how much, needs a source in `references` (a systematic review or an open guideline), not a single study. Mechanisms and textbook facts follow the usual rule.
- **Images:** anatomy is hard to draw from code. A Medicine page may embed an openly licensed image (a Gray's plate, a BodyParts3D render, …) with its credit in the caption; see [figures/README.md](figures/README.md#images-from-open-sources-medicine).
- **People:** describe conditions, not people defined by them ("a person with epilepsy").

## Chemistry

- **Formulas** are set upright in math: `$\mathrm{H_2O}$`, `$\mathrm{SO_4^{2-}}$`, `$\mathrm{[Fe(CN)_6]^{4-}}$`, `$\mathrm{^{13}C}$`. The `\ce` command is not available. In titles, summaries and figure text use names or Unicode (H₂O).
- **Equations:** `\rightarrow` for a reaction, `\rightleftharpoons` for an equilibrium; states of matter as `\mathrm{(s)}`, `\mathrm{(l)}`, `\mathrm{(g)}`, `\mathrm{(aq)}` where they matter.
- **Names** follow IUPAC, with the common name when textbooks use it (`ethanoic acid (acetic acid)`), and the spellings `sulfur`, `aluminium` and `caesium`.
- **Units:** concentrations in $\mathrm{mol/L}$, molar energies in $\mathrm{kJ/mol}$, pressures of gases in $\mathrm{bar}$ or $\mathrm{Pa}$.
- **Standard states:** $p^\circ = 1\ \mathrm{bar}$ and $c^\circ = 1\ \mathrm{mol/L}$, marked with `^\circ`, with the temperature given. Equilibrium constants are dimensionless: concentrations and pressures in them are divided by the standard value.
- **Electrochemistry:** electrode potentials are reduction potentials against the standard hydrogen electrode, and $E_\text{cell} = E_\text{cathode} - E_\text{anode}$.
- **Safety:** explain principles, structures and mechanisms. No preparation procedures for toxic, explosive or controlled substances.

## Engineering

- **Imaginary unit:** `\mathrm{j}` in circuits, signals and control pages, because $i$ is a current there. Say so once on the page.
- **Transforms:** Laplace variable $s = \sigma + \mathrm{j}\omega$, one-sided transform; angular frequency $\omega$ in $\mathrm{rad/s}$, frequency $f$ in $\mathrm{Hz}$. State whether a spectrum is one-sided or two-sided.
- **Alternating quantities** are root-mean-square values unless the page says peak. Gains in decibels are $20\log_{10}$ of an amplitude ratio and $10\log_{10}$ of a power ratio.
- **Stresses:** tension is positive, in $\mathrm{MPa}$ ($1\ \mathrm{MPa} = 1\ \mathrm{N/mm^2}$). In soil mechanics compression is positive, and the page says so.
- **Heat and work:** heat given to a system and work done by it are positive.
- **Codes and standards:** explain the principle and name the standard if useful. Do not present a page as a design rule: values from codes are examples and vary by country and edition.
- **Safety:** explain how hazards arise and how protection works. No instructions for working on live circuits or for making weapons.

## Biology

- **Names of organisms:** the scientific name in italics, genus with a capital, in full at first mention (*Drosophila melanogaster*, then *D. melanogaster*), with the common name when there is one. Groups above the genus are not in italics.
- **Genes and proteins:** gene symbols in italics (*bicoid*), proteins upright (Bicoid). Alleles in formulas as `$A$`, `$a$`, with frequencies $p$ and $q$.
- **Ages:** `Ma` and `Ga` for dates in millions and billions of years before present, `Myr` for durations.
- **Evolution:** no goals and no ladder: living species are not "more evolved" than one another, and traits do not arise "in order to" do something.
- **Uncertainty:** where biologists disagree (origin of life, branches of the tree, causes of extinctions) the page says so and gives the main positions.
- **Safety:** principles and mechanisms only, no laboratory protocols.

## Figures

- Generated from code in `figures/` (see `figures/README.md`), never hand-drawn or downloaded from the web. One exception: Medicine pages may use an image from an open source, under the rules in [figures/README.md](figures/README.md#images-from-open-sources-medicine).
- Lightweight SVGs, no colour as the only carrier of information.
