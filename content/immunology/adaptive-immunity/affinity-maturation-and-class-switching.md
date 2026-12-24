---
id: immunology/adaptive-immunity/affinity-maturation-and-class-switching
title: "Affinity maturation and class switching"
summary: "Germinal centre processes in which somatic hypermutation and selection raise antibody affinity and B cells switch the antibody class they make."
prerequisites: [immunology/adaptive-immunity/antibodies]
tags: [immunology, b-cells, germinal-centre, somatic-hypermutation, class-switching]
aliases: [maturazione dell'affinità, scambio di classe, ipermutazione somatica]
references:
  - title: "Mutating for Good: DNA Damage Responses During Somatic Hypermutation"
    author: "B. Pilzecker, H. Jacobs"
    url: "https://doi.org/10.3389/fimmu.2019.00438"
    license: "CC-BY-4.0"
    note: "AID turns cytosine into uracil, mutation rate from about 1e-9 to 1e-3 per base pair and division, preferred sequences, error-prone repair."
  - title: "AIDing Chromatin and Transcription-Coupled Orchestration of Immunoglobulin Class-Switch Recombination"
    author: "B. Vaidyanathan, W.-F. Yen, J. N. Pucella, J. Chaudhuri"
    url: "https://doi.org/10.3389/fimmu.2014.00120"
    license: "CC-BY-3.0"
    note: "Switch regions, transcription, breaks and joining, excised DNA, choice of class by cytokines, damage by AID outside its targets."
  - title: "Regulation of the Germinal Center Response"
    author: "M. Stebegg, S. D. Kumar, A. Silva-Cayetano, V. R. Fonseca, M. A. Linterman, L. Graca"
    url: "https://doi.org/10.3389/fimmu.2018.02469"
    license: "CC-BY-4.0"
    note: "Dark and light zone, follicular dendritic cells, selection by follicular helper T cells, follicular regulatory T cells, products."
  - title: "Plasma Cell Differentiation Pathways in Systemic Lupus Erythematosus"
    author: "S. Malkiel, A. N. Barlev, Y. Atisha-Fregoso, J. Suurmond, B. Diamond"
    url: "https://doi.org/10.3389/fimmu.2018.00427"
    license: "CC-BY-4.0"
    note: "Class switching outside germinal centres and without T cells, proliferation of selected cells, control of self-reactive cells."
  - title: "Affinity maturation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Affinity_maturation"
    license: "CC-BY-SA-4.0"
    note: "Competition for antigen on follicular dendritic cells and for T cell help; gain in affinity between first and later responses."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The antibodies made at the start of a response are the best that happened to be available, and often no more than passable. Weeks later the antibodies against the same antigen bind it more tightly, and many belong to another class. The body has improved them, although no cell knows what a better antibody looks like.

The method is the breeder's: vary, test, keep the best, repeat. B cells copy the genes of their receptor with deliberate errors, and the copies compete for a scarce antigen. This is **affinity maturation**, evolution by mutation and selection in a few weeks, inside lymph nodes and other lymphoid organs. A second and separate change gives the same binding site a new stem: **class switching**. Both start with one enzyme.

## Two changes, two parts of the gene

| | Somatic hypermutation | Class switching |
|---|---|---|
| What changes | single bases, mostly, in the variable regions | the constant region of the heavy chain |
| Chains affected | heavy and light | heavy |
| Effect | affinity goes up or down, or stays the same | function changes, binding site stays |
| Needs selection to be useful | yes | no, cytokines direct it |

Neither should be confused with [V(D)J recombination](vdj-recombination.md). That takes place before the cell meets antigen, in the bone marrow, and uses the RAG proteins. The changes described here take place after activation, in mature B cells, and use **activation-induced cytidine deaminase**, or **AID**.

## The germinal centre

A germinal centre forms in a follicle of a [lymphoid organ](../antigen-presentation/lymphoid-organs.md) some days after [B cell activation](b-cell-activation.md) with T cell help. It has two zones, and the cells travel between them.

1. **Dark zone: multiply and mutate.** The B cells divide rapidly. AID converts cytosine to uracil in the DNA of the variable regions while these are being transcribed. Repair of this damage is error-prone here, and leaves mutations. The rate rises from about $10^{-9}$ to about $10^{-3}$ per base pair and division, a factor of a million. This is **somatic hypermutation**.
2. **Light zone: test.** The cells display the mutated receptor. **Follicular dendritic cells** hold intact antigen on their long processes. A B cell with a better receptor pulls off more of it, and shows more peptide on MHC class II.
3. **Light zone: select.** Follicular [helper T cells](helper-t-cell-subsets.md) are few. B cells that show more peptide obtain more of their help. Cells that obtain too little die.
4. **Return or leave.** Many of the chosen cells go back to the dark zone, and those with more help divide more. Others leave as **memory B cells** or as plasma cells, among them most of the long-lived ones.

![Left, the germinal centre cycle. In the dark zone B cells divide and mutate their V regions at random; in the light zone they take antigen from follicular dendritic cells and compete for T cell help. Cells without help die, chosen cells go round again or leave as memory B cells or plasma cells. Top right, class switching, simplified: the DNA between two switch regions, with C mu, is cut out, and C gamma comes to lie next to the unchanged VDJ. Bottom right, share of a better clone starting from 1 percent over 16 rounds: with an advantage of 2 per round it reaches 50 percent after 6.6 rounds; with 1.2 it is still below 20 percent after 16; with no advantage it stays at 1 percent.](../../../figures/immunology/adaptive-immunity/germinal-centre-and-class-switch.svg)

Mutation does not aim at improvement. AID prefers certain short sequences, which are common in the parts that contact the antigen, but whether a mutation helps is chance. Most of the direction comes from selection.

## Class switching

On the heavy chain locus the assembled VDJ segment is followed by the constant genes in a row, with Cμ nearest. A naive B cell therefore makes IgM, and IgD as well, from the same long transcript by alternative splicing. In front of each constant gene except Cδ lies a repetitive **switch region**. The switch runs as follows.

1. Help through CD40 and cytokines activate the cell. The cytokines decide which switch region is transcribed and so opened. IL-4, for instance, opens the way to IgE.
2. AID deaminates cytosines in the switch region of Cμ and in the opened one. Repair enzymes turn the damage into breaks of both strands.
3. The two distant ends are joined, and the DNA between them is cut out.

The VDJ segment now stands next to a new constant gene. The cell makes IgG, IgA or IgE with the same binding site as before. Since DNA is lost, the cell cannot return to IgM. A further switch to a gene lying downstream is possible.

Switching does not need the germinal centre. It also occurs at sites outside the follicle, early in a response, and in certain infections without T cells.

## Worked example: mutation, selection, affinity

**How many mutations?** Take one variable region as 110 codons, 330 base pairs. Heavy and light together have 660. At $10^{-3}$ per base pair and division, the mean per division is

$$
\mu = 660 \times 10^{-3} = 0.66 .
$$

If mutations fall independently, a daughter cell has none with probability $e^{-0.66} = 0.52$. About half the cells change at every division. At the usual rate, $10^{-9}$, the mean would be $6.6\times 10^{-7}$, or one change in about 1.5 million divisions. Without AID, improvement by this route would be hopeless.

**How fast does a better clone take over?** Let its share be $s$ and its odds $s/(1-s)$. If in every round it leaves $w$ times as many descendants as its rivals, the odds are multiplied by $w$ each time. From $s_0 = 1\,\%$, the odds start at $1/99$, and half the population is reached when

$$
w^n = 99, \qquad n = \frac{\ln 99}{\ln w} .
$$

For $w = 2$ this is 6.6 rounds, and after 10 rounds the share is 91 %. For $w = 1.2$ it takes 25 rounds. The values of $w$ are invented.

**What does affinity buy?** At a free antigen concentration $L$, a site is occupied for a fraction $L/(L+K_\text{d})$ of the time. Take $L = 1\ \unit{nmol/L}$.

| $K_\text{d}$ in nmol/L | 100 | 10 | 1 | 0.1 |
|---|---|---|---|---|
| Occupied | 1.0 % | 9.1 % | 50 % | 91 % |

A hundredfold gain in affinity, from 100 to 1, corresponds to a binding energy of $RT\ln 100 = 8.314 \times 310 \times 4.61 \approx 11.9\ \unit{kJ/mol}$. That is of the order of one or a few hydrogen bonds, so a handful of mutations can suffice.

**Limiting cases.** With $w = 1$ the share stays at 1 % for ever, apart from chance: mutation without selection improves nothing. And the table shows a ceiling. The step from 100 to 10 multiplies the occupancy by 9, the step from 1 to 0.1 by less than 2. The better the antibody already is, the weaker the selection for further improvement, unless antigen becomes scarcer.

## When it fails or goes astray

- **Hyper-IgM syndromes.** People with inherited defects of CD40L or CD40, or of AID itself, switch class poorly. They have normal or high IgM and little IgG, IgA and IgE, and are prone to infections. In the CD40L form, help for other cells is missing as well.
- **Damage elsewhere.** AID sometimes acts outside the antibody genes. A break joined to the wrong partner can move a growth gene next to an antibody gene. Several B cell lymphomas arise from germinal centre cells.
- **Self-reactive mutants.** Chance can also produce a receptor for self. Lack of help and cell death remove many such cells, and follicular *regulatory T cells* restrain the reaction. This control is not perfect.

## Misconceptions and limits

- *"The antigen instructs the antibody how to change."* Mutations come first and are blind to the target. The antigen sorts them afterwards.
- *"Class switching raises affinity."* It leaves the binding site alone. The two processes often occur in the same cell, which makes them easy to confuse.
- *"IgM antibodies are never mutated."* Some memory B cells carry IgM with mutated variable regions.
- *"The winner takes all."* Several clones usually persist in a germinal centre, and cells of moderate affinity also survive. This keeps some variety, which may be useful when the microbe changes.
- **Limits.** The model has two clones, a constant advantage and no new mutations. Real advantages vary from round to round. Most measurements come from mice immunised with simple antigens. After a persistent infection germinal centres may last much longer than after a single stimulus.

## Place in the wiki

This page explains how [antibodies](antibodies.md) come to be better and more varied than those of the first response, and gives [clonal selection](clonal-selection.md) a second act with mutation. The cells that leave are the basis of *immunological memory* and of *vaccination*. The switch to IgE opens the pages on *hypersensitivity*, and the inherited defects belong to *primary immunodeficiencies*.
