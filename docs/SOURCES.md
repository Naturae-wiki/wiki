# Open sources used to check Naturae pages

Pages are written in our own words. An open source is listed in a page's `references` only when the page was actually checked against it (definitions, equations, numbers), with a `note` naming the section. Allowed licences: public domain, CC0, CC BY, CC BY-SA (see `schema/frontmatter.schema.json`).

## Sources in use

| Source | Licence | Machine-readable form | Covers |
|---|---|---|---|
| B. Crowell, *Light and Matter* and *Simple Nature* | CC BY-SA 3.0 | LaTeX sources on GitHub (`horvatha/lm`, mirror `npettiaux/lightandmatter`) | introductory mechanics, waves, thermodynamics, E&M, optics, modern physics |
| OpenStax, *Physics* (Urone, Hinrichs, 2020) | CC BY 4.0 | CNXML on GitHub (`openstax/osbooks-physics`) | introductory physics, algebra-based |
| OpenStax, *Chemistry 2e* (Flowers, Theopold, Langley, Robinson), **revision of 4 February 2026 only** ([commit 32c7196](https://github.com/openstax/osbooks-chemistry-bundle/tree/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a)) | CC BY 4.0 | CNXML on GitHub (`openstax/osbooks-chemistry-bundle` at that commit) | general chemistry, with data tables. Later revisions are CC BY-NC-SA and not usable; always link the commit |
| OpenStax, *Biology 2e* and *Concepts of Biology*, **revision of 3 February 2026 only** ([commit d2779c2](https://github.com/openstax/osbooks-biology-bundle/tree/d2779c2edfb435e75047325434fe2fe93d5aa120)) | CC BY 4.0 | CNXML on GitHub (`openstax/osbooks-biology-bundle` at that commit) | general biology. Later revisions are CC BY-NC-SA and not usable; always link the commit |
| Wikipedia / Wikibooks | CC BY-SA 4.0 | wikitext dumps | everything; check each article |
| H. Gray, *Anatomy of the Human Body* (20th ed., 1918) | public domain | Wikisource | gross anatomy (old terms: map them to *Terminologia Anatomica*) |
| CDC, *Principles of Epidemiology in Public Health Practice* (3rd ed.) | public domain (US government work) | HTML on cdc.gov | measures of frequency and association, study designs, surveillance, outbreak investigation |
| *WikiJournal of Medicine* | CC BY 4.0 | HTML, PDF | peer-reviewed review articles |
| PubMed Central open-access articles | per article: only CC BY, CC BY-SA or CC0 | PMC OA subset (XML) | reviews and systematic reviews; check each article's licence |

## Images

For Medicine pages only (see [figures/README.md](../figures/README.md#images-from-open-sources-medicine)). Check each file's licence on its own page.

| Source | Licence | What it has |
|---|---|---|
| H. Gray, *Anatomy of the Human Body* (1918), plates on Wikimedia Commons | public domain | about 1,200 engravings of gross anatomy; old terms to map to *Terminologia Anatomica* |
| BodyParts3D (Database Center for Life Science, Japan) | CC BY 4.0 (formerly CC BY-SA 2.1 JP: check the current licence page) | 3D models of organs, bones and muscles; renders from a script in `figures/` count as generated from code |
| Z-Anatomy | CC BY-SA 4.0 | complete 3D atlas built on BodyParts3D, for Blender |
| Servier Medical Art | CC BY 4.0 (images only) | medical drawings of organs, cells and disease; PNG only |
| *WikiJournal of Medicine*, "Medical gallery of Blausen Medical 2014" | CC BY 3.0 | colour medical illustrations, also on Commons |
| *WikiJournal of Medicine*, "Medical gallery of Mikael Häggström 2014" | CC0 | anatomy and medical diagrams |

Not usable for images: OpenStax figures (CC BY-NC-SA), Netter, Sobotta, Kenhub and other commercial atlases, and anything found through an image search without a licence on its own page.

## Not usable

Free to read does not mean free to reuse. Do not list or ingest:

- OpenStax *University Physics* and *College Physics* (now CC BY-NC-SA; *University Physics* also forbids use in LLM training or ingestion without permission);
- LibreTexts pages marked NC, MIT OpenCourseWare (CC BY-NC-SA), Likharev (CC BY-NC-SA);
- Tong's Cambridge notes ("no alterations, no monetary profit"), the Feynman Lectures (read online only), Motion Mountain (NC-ND);
- OpenStax *Anatomy and Physiology 2e*, *Microbiology* and current revisions of *Biology 2e* (now CC BY-NC-SA), and *Pharmacology for Nurses* (also forbids use in LLM training or ingestion without permission);
- StatPearls on NCBI Bookshelf (CC BY-NC-ND), WHO publications (CC BY-NC-SA 3.0 IGO), the MSD/Merck Manuals and UpToDate (all rights reserved);
- arXiv papers with the default arXiv licence (only CC BY, CC BY-SA or CC0 papers are reusable).

## Workflow for agents

1. Find the matching sections of the sources above (search the LaTeX/CNXML by keyword).
2. Read them, then write the page in original words, following `conventions.md`.
3. Add each source actually consulted to `references` with the section in `note`.
4. If no open source covers the page, leave `references` empty rather than citing a generic text.
5. Figures: a script in `figures/<same path as the page>/`, using `figures/naturae.py`, committed with its SVG.
