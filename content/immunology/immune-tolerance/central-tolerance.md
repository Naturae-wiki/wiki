---
id: immunology/immune-tolerance/central-tolerance
title: "Central tolerance"
summary: "The removal or redirection of self-reactive lymphocytes during their development in the thymus and bone marrow."
prerequisites: [immunology/adaptive-immunity/t-cell-receptor, immunology/antigen-presentation/lymphoid-organs]
tags: [immunology, tolerance, thymus, negative-selection, aire]
aliases: [tolleranza centrale, selezione negativa, delezione clonale]
references:
  - title: "Theories and Quantification of Thymic Selection"
    author: "A. J. Yates"
    url: "https://doi.org/10.3389/fimmu.2014.00013"
    license: "CC-BY-3.0"
    note: "Shares of cells lost at positive and negative selection, output, residence time, debate on cortex and medulla."
  - title: "The Many Faces of Aire in Central Tolerance"
    author: "M. Laan, P. Peterson"
    url: "https://doi.org/10.3389/fimmu.2013.00326"
    license: "CC-BY-3.0"
    note: "AIRE and tissue antigens in the thymic medulla, the APECED syndrome, regulatory T cells, other tasks of Aire."
  - title: "Immunoglobulin Light Chain Gene Rearrangements, Receptor Editing and the Development of a Self-Tolerant Antibody Repertoire"
    author: "A. M. Collins, C. T. Watson"
    url: "https://doi.org/10.3389/fimmu.2018.02249"
    license: "CC-BY-4.0"
    note: "Repeated light chain rearrangement on the kappa and lambda loci; deletion or anergy if editing fails."
  - title: "Self-DNA at the Epicenter of SLE: Immunogenic Forms, Regulation, and Effects"
    author: "C. Soni, B. Reizis"
    url: "https://doi.org/10.3389/fimmu.2019.01601"
    license: "CC-BY-4.0"
    note: "Share of mature naive B cells with self-reactive receptors in healthy people and in active lupus."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The receptors of lymphocytes are made by chance, by cutting and joining gene segments. Chance does not know what belongs to the body. Among the receptors it produces, some will fit insulin, the wall of a blood vessel or the insulating sheath of a nerve. If the cells that carry them were released and activated, the body would attack itself.

The immune system does not prevent such receptors from being made. It lets them be made and then examines them, before the cell is allowed out. This examination at the place of birth, in the thymus for T cells and in the bone marrow for B cells, produces **central tolerance**. *Peripheral tolerance* is the second safety net, for the cells that slip through.

## The principle: one receptor, two meanings

A mature T cell that recognises its target strongly is *activated*. An immature one that does the same thing is *removed*. The receptor is the same; what differs is the stage of the cell. During development, binding tightly means "this is self", because self is almost all there is to meet in the thymus.

The rule has a weakness, and it explains much of what follows. A cell can be tested only against what the thymus displays. An antigen absent from the thymus is an antigen that central tolerance cannot teach.

## T cells: two tests in the thymus

![Left: the thymus in section, cortex above medulla. Of 100 cells that enter the first test in the cortex, about 78 do not bind self MHC and die unused; about 22 go on to the second test in the medulla, partly done already in the cortex; about 17 bind too tightly and die, and about 5 leave. Below: fate by strength of binding. None: death by neglect. Weak: naive T cell. Medium: often a regulatory cell. Strong: removal. Right: chance of missing one antigen against the number of medullary cells inspected, from 0 to 300, for shares of 1, 2 and 5 percent; the larger the share, the faster the fall.](../../../figures/immunology/immune-tolerance/thymic-selection.svg)

The [page on lymphoid organs](../antigen-presentation/lymphoid-organs.md) follows the path of the cells through the thymus. Here we follow the decisions.

1. **Positive selection, in the cortex.** A young cell that carries both CD4 and CD8 tries its receptor on the MHC molecules of cortical epithelial cells. If it cannot bind them at all, it receives no survival signal and dies within a few days, a *death by neglect*. Before that, it can rearrange its α chain again and so make further attempts.
2. **Choice of co-receptor.** A cell that binds MHC class I keeps CD8; one that binds class II keeps CD4.
3. **Negative selection, in cortex and medulla.** A cell that binds self peptide on MHC *too strongly* is driven into apoptosis. This is **clonal deletion**: the cell is removed together with all the descendants it would have had.
4. **Redirection.** Some cells with a fairly strong bond to self are not killed but become *regulatory T cells*, which later restrain other cells.

The two tests ask opposite questions. The first removes the useless, the second the dangerous. What leaves the thymus binds self weakly, as the [T cell receptor](../adaptive-immunity/t-cell-receptor.md) page noted: well enough to use the body's MHC, not well enough to respond to the body's own peptides.

## How can the thymus show insulin?

Insulin is made in the pancreas, thyroglobulin in the thyroid. Yet T cells must be tested against them in the chest, before they have visited either organ.

The epithelial cells of the medulla solve this by an unusual breach of discipline. They switch on thousands of genes that are normally reserved for other tissues, and present the resulting peptides. A protein called **AIRE**, the autoimmune regulator, drives a large part of this display. Any one tissue-restricted antigen is made by only about 1 to 5 % of the medullary epithelial cells at a time. Dendritic cells pick up antigens from them and widen the display.

The proof of its importance is a rare inherited disease. People with two defective copies of the *AIRE* gene develop **APECED**, also called autoimmune polyendocrine syndrome type 1. Several organs are attacked, typically the parathyroid and adrenal glands. Many patients also have persistent *Candida* infections, and carry antibodies against their own IL-17 and IL-22, the very cytokines that protect against that yeast. AIRE does more than show antigens, however. It also influences the maturation of the epithelial cells, the signals that attract thymocytes, and the formation of regulatory T cells.

## Worked example: how many survive, and what slips through

**The funnel.** Estimates, mostly from mice, say that 75 to 80 % of the cells that reach the first test fail it. Take 78 %. Of 100 cells, $100 \times 0.22 = 22$ pass. Of those, only 20 to 50 % are estimated to survive the second test. That gives

$$
22 \times 0.20 \approx 4 \quad \text{to} \quad 22 \times 0.50 = 11 .
$$

Direct counts suggest that no more than about 5 in 100 mature, which favours the lower end. The figure therefore uses 5. Such numbers depend on the method, and the shares should be read as orders of magnitude.

**The search.** Let a fraction $p$ of the medullary cells display a certain antigen, and let a T cell that recognises it inspect $n$ of them, independently. The chance that *none* of the $n$ shows the antigen is

$$
P_\text{miss} = (1-p)^n .
$$

| $p$ | $n = 100$ | $n = 200$ | $n = 300$ |
|---|---|---|---|
| 1 % | 0.37 | 0.13 | 0.049 |
| 2 % | 0.13 | 0.018 | 0.0023 |
| 5 % | 0.0059 | 0.000035 | 0.0000002 |

The range of $p$ is taken from published estimates; the values of $n$ are chosen for illustration. To push the chance of a miss below 1 % for $p = 2\,\%$, we need $n = \ln 0.01/\ln 0.98 \approx 228$ inspections. In mice, estimates of the stay in the medulla range from about 4 to 5 days up to 12, and short contacts of a minute or two with dendritic cells have been reported, so numbers of this order are conceivable.

**What a miss means.** Suppose that 20 cells per day, an invented number, reach the medulla with a receptor for this antigen. With $P_\text{miss} = 0.13$, between 2 and 3 of them leave every day. Deletion reduces the danger greatly and does not abolish it.

**Limiting cases.** If $p = 0$, then $P_\text{miss} = 1$ whatever $n$ is: this is the antigen that the thymus does not show, and the situation that a lack of AIRE creates for many antigens at once. If $p = 1$, a single contact is enough.

## B cells: a second chance

B cells are tested in the bone marrow, on whatever self molecules reach them there. A cell whose new receptor binds self strongly has an option that is prominent in B cells. It can keep its heavy chain and rearrange a light chain gene once more, replacing the faulty light chain with another. This is **receptor editing**.

The light chain loci are well suited to it. Unused V and J segments remain on either side of the first joint, there are two κ and two λ loci to go through, and each new light chain changes the binding site. If editing does not remove the self-reactivity, the cell is deleted, or it survives in the unresponsive state called **anergy**.

This control is far from complete. In healthy people about 10 to 20 % of mature naive B cells are reported to carry receptors that bind self. Usually this does no harm, because most B cell responses to proteins need the help of a T cell with a matching target. If the T cells are tolerant, the B cells mostly wait in vain.

## Misconceptions and limits

- *"Self-reactive cells are eliminated completely."* They are reduced. Healthy people have some self-reactive T cells and many self-reactive B cells in their blood.
- *"All binding to self is forbidden."* Weak binding to self MHC is *required* of every T cell. Only strong binding is punished.
- *"Negative selection happens only in the medulla."* Much of it occurs already in the cortex, against antigens present everywhere. In mice some counts even find more deletion there. The medulla is specialised in the rarer, tissue-specific antigens. How the work is divided is still debated.
- *"A person without a thymus loses tolerance at once."* The thymus shrinks from early life onwards, and T cells already tested remain in the body. Its loss in adulthood is not harmless, however: in one large hospital study, adults whose thymus had been removed had more deaths and cancers than comparable patients, and autoimmune disease was also more frequent in part of the analysis.
- *"Autoimmune disease means that the thymus has failed."* It may, as in APECED. In the common autoimmune diseases, inherited variants, environment and failures of peripheral control act together.
- **Limits.** Most measurements are from mice, often with a single artificial receptor in all T cells. The formula for $P_\text{miss}$ assumes independent contacts and certain recognition at each one, whereas real recognition is itself a matter of chance.

## Place in the wiki

This page explains the rule of [clonal selection](../adaptive-immunity/clonal-selection.md) that self-reactive clones are absent or silent. It relies on the display of peptides from [antigen processing and presentation](../antigen-presentation/antigen-processing-and-presentation.md). The cells that escape are the subject of *peripheral tolerance* and *regulatory T cells*, and the consequences of failure of *autoimmunity*. The same education on self MHC is the background of *allorecognition*, where the MHC itself is foreign.
