---
id: immunology/adaptive-immunity/clonal-selection
title: "Clonal selection"
summary: "The principle that each lymphocyte carries one receptor specificity and that antigen selects and expands the matching clones."
prerequisites: [immunology/antigen-presentation/antigens-and-epitopes]
tags: [immunology, adaptive-immunity, lymphocyte, clone, repertoire]
aliases: [selezione clonale, teoria della selezione clonale, espansione clonale]
references:
  - title: "Clonal selection"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Clonal_selection"
    license: "CC-BY-SA-4.0"
    note: "Postulates of the theory; history from Ehrlich, Jerne, Talmage and Burnet to the one cell, one antibody experiment of Nossal and Lederberg (1958)."
  - title: "Estimating the Diversity, Completeness, and Cross-Reactivity of the T Cell Repertoire"
    author: "V. I. Zarnitsyna, B. D. Evavold, L. N. Schoettle, J. N. Blattman, R. Antia"
    url: "https://doi.org/10.3389/fimmu.2013.00485"
    license: "CC-BY-3.0"
    note: "Possible receptors 1e15 or more, 1e11 to 1e12 human T cells, 15 to 1500 naive CD8 cells per epitope in the mouse, cross-reactivity, cells with two alpha chains."
  - title: "A disconnect between precursor frequency, expansion potential, and site-specific CD4+ T cell responses in aged mice"
    author: "N. R. Deshpande, J. L. Uhrlaub, S. S. Way, J. Nikolich-Žugich, M. S. Kuhns"
    url: "https://doi.org/10.1371/journal.pone.0198354"
    license: "CC-BY-4.0"
    note: "Median of about 600 epitope-specific CD4 precursors in adult mice and 10.5-fold expansion after immunisation."
  - title: "The Shape of the Lymphocyte Receptor Repertoire: Lessons from the B Cell Receptor"
    author: "K. J. L. Jackson, M. J. Kidd, Y. Wang, A. M. Collins"
    url: "https://doi.org/10.3389/fimmu.2013.00263"
    license: "CC-BY-3.0"
    note: "Receptors arise by random recombination, with probabilities that differ by many orders of magnitude."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
How can the immune system make an antibody against a molecule that no human being has ever met, such as one invented last year in a laboratory? One answer seems natural: the antigen acts as a mould, and the antibody is shaped around it. That answer is wrong. The right one resembles a very large locksmith's shop, where millions of keys have been cut at random before any lock is brought in. When a lock arrives, the few keys that happen to turn it are picked out and copied by the thousand. This is **clonal selection**: variety comes first, at random, and the antigen only chooses.

## The principle

A **clone** is the set of all cells descended from one cell. The theory of clonal selection makes four statements about lymphocytes.

1. **One cell, one specificity.** Each lymphocyte carries many copies of a receptor, all with the same binding site.
2. **Variety before antigen.** Receptors of different specificity arise at random while the cells develop, before they meet any foreign antigen.
3. **Selection and expansion.** Antigen activates only the cells whose receptor binds it well enough. They divide, and their daughters inherit the same specificity.
4. **Deletion of the self-reactive.** Clones whose receptor binds the body's own molecules strongly are, for the most part, eliminated or silenced early.

The whole collection of specificities present in a person is the **repertoire**. A lymphocyte that has not yet met its antigen is **naive**.

The logic is that of natural selection. Random variation arises without regard to its use, the environment favours some variants, and these multiply. The difference is that the "environment" is an infection and the process takes days.

## From one cell to a response

**Generation.** While B and T cells mature, each assembles its receptor gene by cutting and joining segments of DNA at random. That mechanism, *V(D)J recombination*, is what makes statement 2 possible. The number of receptors it could produce is far larger than any body can hold: estimates for T cells start at about $10^{15}$, while a human has $10^{11}$ to $10^{12}$ T cells. A person carries a sample of the possible repertoire, not all of it, and because the draw is random even identical twins carry largely different samples.

**Selection.** Naive lymphocytes circulate through the lymphoid organs. Nearly all of them meet nothing that fits. The rare cell that binds its epitope receives a signal through its receptor. Binding alone is usually not enough: a second signal, from a dendritic cell or a helper T cell, confirms that there is danger.

**Expansion.** The activated cell divides repeatedly. All its daughters carry the same receptor.

**Differentiation.** Most daughters become **effector cells**, which act at once: plasma cells that secrete the antibody, CD8 T cells that kill infected cells, CD4 T cells that direct others. When the antigen has gone, most of them die. A minority remain as **memory cells**, more numerous than the original naive cells and quicker to respond. That is the basis of *immunological memory*.

![Four columns. First, a repertoire of cells, each with one receptor shown as a shape: circle, triangle, square, diamond and one that reacts against self and is crossed out. Second, an antigen with a square knob touches only the cell with the square receptor. Third, that cell doubles to 2, 4 and 8 cells, all with the square. Fourth, the outcome: many effector cells, most of which die, and a few memory cells drawn with a dashed ring.](../../../figures/immunology/adaptive-immunity/clonal-selection-steps.svg)

## Worked example: why the first response is slow

In a mouse, between about 15 and 1500 naive CD8 T cells recognise a given epitope, depending on the epitope. Take 100 as a round starting number and suppose that $10^6$ effector cells are needed to control the infection. The number of doublings $n$ satisfies $100 \times 2^n = 10^6$, so

$$
n = \log_2 \frac{10^6}{100} = \log_2 10^4 = 13.3 .
$$

If one division took 12 hours, which is an assumption for the purpose of the example, this would need 6.6 days. To that must be added the time for the rare cells to find the antigen. A delay of the order of a week before a first adaptive response becomes effective is what one observes.

Now let memory cells remain, 100 times as many as the original cells, that is $10^4$. The second time

$$
n = \log_2 \frac{10^6}{10^4} = 6.6 ,
$$

which takes 3.3 days. The gain does not depend on the target of $10^6$: having $m$ times as many cells at the start always saves $\log_2 m$ divisions.

**Checks.** With 15 cells at the start $n$ would be 16.0, with 1500 it would be 9.4. A hundredfold difference in the number of precursors costs only 6.6 divisions, because growth is exponential. In the limiting case $m = 1$, no memory, nothing is saved. The model ignores deaths, and real expansion is often smaller. In adult mice, about 600 CD4 T cells specific for one epitope increased about tenfold after an immunisation, a net gain of little more than 3 doublings.

## How the idea was tested

Around 1900 Paul Ehrlich had proposed that cells carry ready-made receptors which antigen selects. When it was found that animals make antibodies against artificial chemicals, this looked impossible, and theories in which the antigen instructs the antibody took over. In 1955 Niels Jerne revived selection, but of antibody molecules. In 1957 David Talmage and Macfarlane Burnet, independently, moved selection to the cell.

The two ideas predict different things. If antigen instructs, one cell exposed to two antigens could make antibodies against both. If antigen selects, it makes one or the other. In 1958 Gustav Nossal and Joshua Lederberg examined single cells from immunised animals and found that each made antibody of one specificity. The later discovery that receptor genes are rearranged differently in each lymphocyte showed the physical basis.

The principle has practical consequences. A mixture of antibodies from many clones, as found in serum, is **polyclonal**. The product of a single clone is **monoclonal**: all its molecules are identical and bind the same epitope. A large population of lymphocytes that all carry the same receptor rearrangement suggests growth from one cell, which helps to recognise lymphoid tumours, although an expanded clone is not by itself proof of one.

## Misconceptions and limits

**"The body makes antibodies in response to the antigen's shape."** The antigen changes which cells are numerous, not what a given receptor looks like. There is one important refinement. In germinal centres the receptor genes of dividing B cells mutate, and better binders are selected again. This too is random change followed by selection; see *affinity maturation and class switching*.

**"One receptor, one antigen."** One cell has one binding site, but a site can bind several similar shapes. Such **cross-reactivity** is necessary: the number of possible foreign peptides exceeds the number of clones a body can hold. Conversely, one antigen carries many epitopes and normally selects many clones, so a natural response is polyclonal.

**"Always exactly one receptor per cell."** Some T cells express two different α chains, and so two receptors, because the second copy of the gene is not always shut off. The rule is a very good approximation rather than a law.

**"All clones are equally common."** The random joining of gene segments favours some receptors over others by many orders of magnitude, so some specificities are abundant and others may be missing.

**Deletion is incomplete.** Self-reactive clones do survive in healthy people and are held in check by other mechanisms. When these fail, the same process of selection and expansion works against the body itself.

## Place in the wiki

This page explains what happens after a lymphocyte recognises one of the [epitopes](../antigen-presentation/antigens-and-epitopes.md) described earlier. The origin of the variety is treated in *V(D)J recombination*, the removal of self-reactive clones in *central tolerance*, the signals that start the expansion in *T cell receptor and T cell activation* and *B cell activation*.
