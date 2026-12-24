---
id: immunology/antigen-presentation/antigen-processing-and-presentation
title: "Antigen processing and presentation"
summary: "How cells cut proteins into peptides and load them onto MHC molecules, and the central role of dendritic cells in starting T cell responses."
prerequisites: [immunology/antigen-presentation/mhc-molecules, immunology/antigen-presentation/lymphoid-organs]
tags: [immunology, antigen-presentation, mhc, proteasome, dendritic-cells, cross-presentation]
aliases: [processazione e presentazione dell'antigene, presentazione dell'antigene, cellule dendritiche]
references:
  - title: "The Role of Molecular Flexibility in Antigen Presentation and T Cell Receptor-Mediated Signaling"
    author: "K. Natarajan, J. Jiang, N. A. May, M. G. Mage, L. F. Boyd, A. C. McShan, N. G. Sgourakis, A. Bax, D. H. Margulies"
    url: "https://doi.org/10.3389/fimmu.2018.01657"
    license: "CC-BY-4.0"
    note: "Steps of both pathways: proteasome, TAP, peptide loading complex, ERAP trimming; endocytic proteolysis, invariant chain, CLIP, HLA-DM."
  - title: "Major Histocompatibility Complex (MHC) Class I and MHC Class II Proteins: Conformational Plasticity in Antigen Presentation"
    author: "M. Wieczorek, E. T. Abualrous, J. Sticht, M. Álvaro-Benito, S. Stolzenberg, F. Noé, C. Freund"
    url: "https://doi.org/10.3389/fimmu.2017.00292"
    license: "CC-BY-4.0"
    note: "Cathepsins cut the invariant chain; tapasin and HLA-DM as editors that favour stable complexes; alleles differ in their need for tapasin."
  - title: "On the Role of the Immunoproteasome in Protein Homeostasis"
    author: "M. Basler, M. Groettrup"
    url: "https://doi.org/10.3390/cells10113216"
    license: "CC-BY-4.0"
    note: "Ubiquitin and proteasome; immunoproteasome induced in inflammation and present in blood-forming lineages; its effect on class I peptides."
  - title: "Antigen Presentation by MHC-Dressed Cells"
    author: "M. Nakayama"
    url: "https://doi.org/10.3389/fimmu.2014.00672"
    license: "CC-BY-4.0"
    note: "Direct presentation, cross-presentation and transfer of ready-made peptide-MHC complexes between cells."
  - title: "Endocytic Recycling of MHC Class I Molecules in Non-professional Antigen Presenting and Dendritic Cells"
    author: "S. Montealegre, P. M. van Endert"
    url: "https://doi.org/10.3389/fimmu.2018.03098"
    license: "CC-BY-4.0"
    note: "Routes proposed for cross-presentation in dendritic cells and what remains uncertain about them."
  - title: "Know Thyself: NK-Cell Inhibitory Receptors Prompt Self-Tolerance, Education, and Viral Control"
    author: "W. T. Nash, J. Teoh, H. Wei, A. Gamache, M. G. Brown"
    url: "https://doi.org/10.3389/fimmu.2014.00175"
    license: "CC-BY-3.0"
    note: "Viral proteins that block TAP, hold class I molecules back or send them for destruction."
  - title: "Dendritic cell"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dendritic_cell"
    license: "CC-BY-SA-4.0"
    note: "Immature and mature states, CD80, CD86, CD40 and CCR7, migration to nodes, cDC1 and cDC2, named by Steinman and Cohn in 1973."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A T cell never sees a whole virus. It sees a scrap of one, usually between 8 and 25 amino acids long, lying in the groove of an [MHC molecule](mhc-molecules.md). Something must have cut the protein up, carried the scrap to the right place and fitted it into the groove. That work is **antigen processing**; showing the result at the cell surface is **antigen presentation**.

Think of a customs service with two offices. One inspects samples of everything manufactured inside the country, the other samples of everything that is imported. They stamp different forms, and the forms go to different officials. Class I molecules carry the domestic samples to CD8 T cells, class II molecules carry the imports to CD4 T cells.

## Two routes, defined by where the protein is cut

What decides the class is not whether a protein is foreign, nor what kind of microbe it comes from, but the **compartment** in which it is broken down.

| | Class I route | Class II route |
|---|---|---|
| Usual source | proteins in the cytosol and nucleus | proteins taken in from outside, or from the cell's own membranes |
| Cut by | the proteasome | proteases of endosomes and lysosomes |
| Meeting place of peptide and MHC | endoplasmic reticulum | late endosomal compartment |
| Groove protected until then by | chaperones of the loading complex | the invariant chain, then CLIP |
| Editor | tapasin | HLA-DM |
| Read by | CD8 T cells | CD4 T cells |

![A cell with two routes. On the left a protein made in the cell is cut by the proteasome, step 1; the peptides enter the endoplasmic reticulum through TAP, step 2, and are loaded on class I molecules, step 3, which travel to the surface and are read by CD8 T cells. On the right a class II molecule leaves the endoplasmic reticulum with its groove plugged, step a; an ingested protein is taken up and cut in an acidic endosome, step b; there HLA-DM swaps the fragment CLIP for a peptide, step c, and the complex travels to the surface, where CD4 T cells read it.](../../../figures/immunology/antigen-presentation/class-i-and-class-ii-pathways.svg)

The figure leaves out the Golgi apparatus, through which newly made molecules of both classes pass.

## The class I route, step by step

1. **Cutting.** Proteins that are worn out, misfolded or badly made are tagged with chains of the small protein ubiquitin and fed into the **proteasome**, a barrel with its cutting sites on the inside. Out come short peptides. Most are cut further to single amino acids and reused; a few escape.
2. **Transport.** A pump in the membrane of the endoplasmic reticulum, called **TAP** (transporter associated with antigen processing), moves peptides from the cytosol to the inside.
3. **Loading.** New class I molecules wait beside TAP in the **peptide loading complex**, held by chaperones, among them **tapasin**. Peptides that are too long are trimmed at their amino-terminal end by enzymes called ERAP. Tapasin favours the exchange of loose peptides for tight ones.
4. **Release.** A molecule with a tightly bound peptide leaves the complex and travels to the surface.

The first step can be adjusted. Under the influence of interferon gamma, a signal of infection, cells replace three cutting subunits and build the **immunoproteasome**, which yields a partly different set of peptides. Cells derived from the bone marrow carry it all the time.

Many of the peptides seem to come from proteins that were never finished or never folded properly. This would explain why a cell can display fragments of a viral protein soon after infection, although the finished protein may last for days.

## The class II route, step by step

1. **Plugging.** Class II molecules are also made in the endoplasmic reticulum, among peptides meant for class I. The **invariant chain** blocks their groove and directs them to the endosomes.
2. **Uptake.** The cell takes in material by *phagocytosis* or other forms of endocytosis. A B cell does so very selectively, through its antigen receptor.
3. **Cutting.** As the compartment turns acidic, proteases called cathepsins digest both the ingested proteins and the invariant chain, of which only the fragment **CLIP** stays in the groove.
4. **Exchange.** **HLA-DM** opens the groove enough to release CLIP, and goes on releasing weakly bound peptides until a stable one is in place. The complex then moves to the surface.

## Cross-presentation: the exception that matters

A strict division would leave a gap. Suppose that a virus infects only cells of the liver. Those cells display viral peptides on class I, but they cannot start a response: a naive CD8 T cell must first be activated by a dendritic cell in a lymphoid organ. If the dendritic cell is not infected, its own class I molecules should have nothing to show.

Dendritic cells solve this by **cross-presentation**: they take up dying infected cells and load peptides from them onto class I. In one proposed route the ingested protein escapes into the cytosol and meets the proteasome; in another, cutting and loading both happen inside the endocytic compartment. How much each contributes in the body is still debated. Dendritic cells can also acquire finished peptide-MHC complexes from neighbours, a process called cross-dressing.

## Dendritic cells: from collector to teacher

Almost any nucleated cell can present on class I. Starting a new response is a different matter, and is above all the work of the **conventional dendritic cell**. It lives in two states.

- **Immature**, in the tissues. It takes up samples of its surroundings eagerly, but activates T cells poorly.
- **Mature**, after its receptors have detected microbial molecules or damage. It takes up less, brings stable peptide-MHC complexes to its surface, makes the co-stimulatory molecules **CD80** and **CD86**, and expresses the receptor **CCR7**, which guides it through lymph vessels to the T cell zone of a [lymph node](lymphoid-organs.md).

The change separates collection from teaching, in place and in time. It also attaches a statement about context: the peptide says *what* was found, the co-stimulatory molecules say *that there was danger*. A dendritic cell that presents a peptide without this second message tends to make T cells tolerant. The T cell's side of the conversation is described in *T cell receptor and T cell activation*.

Conventional dendritic cells are divided into cDC1, which are especially good at cross-presentation to CD8 T cells, and cDC2, which mainly address CD4 T cells. The preference is relative. Macrophages and B cells also carry class II, but use it mostly to obtain help from T cells that have already been activated.

## Worked example: how many copies make one signal?

In 2003 Princiotta and colleagues counted the steps of the class I route in a line of mouse cells. One cell made about $4 \times 10^6$ proteins per minute, and its $8 \times 10^5$ proteasomes each degraded about 2.5 proteins per minute. One specific peptide-MHC complex appeared for every 500 to 3000 copies of the viral protein degraded.

Suppose that a virus takes over 5 % of protein synthesis, and that 10 % of the viral copies are degraded at once. Both percentages are assumed, for illustration. The viral copies degraded per minute are

$$
4\times10^6 \times 0.05 \times 0.10 = 2\times10^4 ,
$$

which gives between $2\times10^4/3000 \approx 7$ and $2\times10^4/500 = 40$ complexes per minute. T cells can respond to very few complexes, by some estimates 1 to 10. Once the route is running, ten complexes take between $10/40$ min $= 15$ s and $10/7$ min $\approx 1.5$ min.

**Checks.** The proteasomes can handle $8\times10^5 \times 2.5 = 2\times10^6$ proteins per minute, so the viral load uses only 1 % of capacity: the assumption is not absurd. If no copy were degraded, the number of complexes would be zero, however much viral protein the cell contained. Display follows destruction, not abundance.

The time found is a lower limit, because it leaves out the minutes to hours needed for loading and transport.

## How viruses avoid being shown

Every step is a target. Human cytomegalovirus makes one protein that blocks TAP, another that holds class I molecules back in the endoplasmic reticulum, and two more that send them to be destroyed. HIV removes some class I molecules from the surface. Such evasion has a price: a cell with too little class I attracts *natural killer cells*.

## Misconceptions and limits

- *"Class I shows foreign proteins, class II bacteria."* Both show mostly the body's own proteins. The machinery does not know what is foreign.
- *"Class II shows only external proteins."* Many of its peptides come from the cell's own membrane and endosomal proteins, and the cell can deliver parts of its cytosol to lysosomes.
- *"Every peptide of a protein is presented."* Cutting, transport, trimming and the groove each select. Most candidates are lost, and prediction from sequence alone remains imperfect.
- *"Dendritic cells kill microbes."* They take them up mainly to present them; the bulk of killing by ingestion is done by neutrophils and macrophages.
- **Limits.** The rates above come from cultured cells and one model protein. Other peptides and cell types may differ widely.

## Place in the wiki

This page connects the structure of [MHC molecules](mhc-molecules.md) with the anatomy of [lymphoid organs](lymphoid-organs.md). The dendritic cell is one of the [immune cell lineages](../innate-immunity/immune-cell-lineages.md), and the signals that mature it belong to *pattern recognition receptors*. What a T cell does with the display is the subject of *T cell receptor and T cell activation*, *cytotoxic T lymphocytes* and *helper T cell subsets*.
