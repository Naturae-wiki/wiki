---
id: immunology/adaptive-immunity/helper-t-cell-subsets
title: "Helper T cells and their subsets"
summary: "CD4 T cells that direct immune responses through cytokines, and their main subsets such as Th1, Th2, Th17 and follicular helper cells."
prerequisites: [immunology/adaptive-immunity/t-cell-receptor, immunology/innate-immunity/cytokines]
tags: [immunology, t-cells, helper-t-cells, cytokines, cell-differentiation]
aliases: [linfociti T helper, linfociti T CD4, sottopopolazioni dei linfociti T helper]
references:
  - title: "CD4 T Helper Cell Subsets and Related Human Immunological Disorders"
    author: "X. Zhu, J. Zhu"
    url: "https://doi.org/10.3390/ijms21218011"
    license: "CC-BY-4.0"
    note: "Cytokines, STAT proteins and master factors of each subset, mutual repression, plasticity, history, and the human inherited disorders."
  - title: "The Role of Invariant Natural Killer T Cells in Dendritic Cell Licensing, Cross-Priming, and Memory CD8+ T Cell Generation"
    author: "C. Gottschalk, E. Mettke, C. Kurts"
    url: "https://doi.org/10.3389/fimmu.2015.00379"
    license: "CC-BY-4.0"
    note: "Help for CD8 T cells through CD40L and CD40 on the dendritic cell."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A worm in the gut, a bacterium hidden inside a macrophage and a yeast on the skin cannot be fought in the same way. The worm is too large to swallow, the hidden bacterium is out of reach of antibodies, and the yeast must be met by a crowd of neutrophils. Something has to match the weapon to the enemy.

That is the work of **helper T cells**, the T cells that carry CD4. Most of them kill nothing. They behave like the conductor of an orchestra, who makes no sound but decides who plays. A helper cell recognises a peptide on an MHC class II molecule and then gives orders, partly by touching other cells and partly by releasing [cytokines](../innate-immunity/cytokines.md). Different helper cells give different orders, and the groups that give similar orders are called **subsets**.

## How a naive cell chooses

A naive CD4 T cell is not yet committed. It needs the three signals described in [T cell receptor and T cell activation](t-cell-receptor.md): peptide with MHC, co-stimulation, and cytokines. The third signal steers the choice, in four steps.

1. **Sensing.** Dendritic cells and other innate cells detect the kind of microbe and release a matching mixture of cytokines.
2. **Relay.** Each cytokine activates particular **STAT** proteins inside the T cell.
3. **Commitment.** The STATs, together with the signal from the receptor, switch on a **master transcription factor**. This protein turns on the genes typical of one subset and holds down those of others.
4. **Reinforcement.** The cell often makes the very cytokine that favours its own subset. Interferon gamma, for example, promotes more Th1 cells, and IL-4 more Th2 cells.

| Subset | Steering signals | Master factor | Main products |
|---|---|---|---|
| **Th1** | IL-12 (STAT4), interferon gamma (STAT1) | T-bet | interferon gamma |
| **Th2** | IL-4 (STAT6), with IL-2 (STAT5) | GATA3 | IL-4, IL-5, IL-13 |
| **Th17** | IL-6 and IL-23 (STAT3), IL-1β, TGF-β | RORγt | IL-17A, IL-17F, IL-22 |
| **Tfh** | IL-6 and IL-21 (STAT3) | Bcl6 | IL-21, and CD40L on the surface |

A fifth group, *regulatory T cells*, restrains the others and has its own page.

![Top: a naive CD4 cell and four arrows. IL-12 and interferon gamma lead to Th1 with factor T-bet, which makes interferon gamma against microbes inside cells. IL-4 leads to Th2 with GATA3, which makes IL-4, IL-5 and IL-13 against worms and in allergy. IL-6, IL-23 and TGF-beta lead to Th17 with ROR gamma t, which makes IL-17 and IL-22 against bacteria and fungi outside cells. IL-6 and IL-21 lead to Tfh with Bcl6, which makes IL-21 and CD40L and helps B cells. Bottom left: in a model, factor A driven slightly more than factor B rises to 2.2 while B falls, and A stays at 2.0 after the drives are made equal. Bottom right: A stays high when B is driven at 6 and collapses when B is driven at 8.](../../../figures/immunology/adaptive-immunity/helper-t-cell-fates.svg)

## What each subset orders

- **Th1, against microbes that live inside cells.** Interferon gamma strengthens the macrophage, so that it destroys mycobacteria and similar guests it had swallowed but not killed. Th1 cells also support cytotoxic T cells against viruses.
- **Th2, against worms.** IL-5 supports eosinophils. IL-13 makes the lining of gut and airways produce more mucus. IL-4 tells B cells to switch to antibodies of the class IgE. The same programme, aimed at pollen or house dust mite, is an allergy.
- **Th17, against bacteria and fungi outside cells.** IL-17 makes local tissue cells call in neutrophils, and with IL-22 it stimulates the skin and mucosa to make antimicrobial peptides.
- **Tfh, for antibodies.** The follicular helper cell loses the homing receptor CCR7, gains **CXCR5**, and so moves into the B cell follicle of the [lymphoid organ](../antigen-presentation/lymphoid-organs.md). There, CD40L and IL-21 sustain the B cells of the germinal centre. What the B cells do with this help belongs to *B cell activation* and to *affinity maturation and class switching*.

Help also reaches CD8 T cells, often indirectly. The CD40L of a helper cell binds CD40 on a dendritic cell, which responds by showing more CD80 and CD86 and by making IL-12. The dendritic cell, now *licensed*, can activate CD8 cells better.

## Worked example: why the choice holds

Master factors repress each other. T-bet holds down GATA3 and RORγt; GATA3 represses T-bet and RORγt in turn. What does this mutual repression do? A toy model with two factors, $x$ and $y$, gives the answer. Its numbers are invented and stand for no measured quantity.

Each factor is made at a drive $a$ or $b$, set by the cytokines, is repressed by the other one, and is lost at a rate proportional to its amount. With time measured in lifetimes of a factor,

$$
\frac{\dd x}{\dd t} = \frac{a}{1+y^4} - x, \qquad
\frac{\dd y}{\dd t} = \frac{b}{1+x^4} - y .
$$

The exponent 4 makes the repression switch-like. Start both at 0.1.

**A small bias decides.** Let $a = 2.2$ and $b = 2.0$, a difference of 10 %. Solving step by step on a computer, both factors rise at first; then $x$ gets ahead, represses $y$, and is thereby freed from repression itself. At the end $x = 2.20$ and $y = 0.08$. A 10 % difference in signal has become a 27-fold difference in content.

**The choice is remembered.** Now make the drives equal, $a = b = 2$. The cell does not return to the middle: it settles at $x = 2.00$, $y = 0.12$. We can check this by hand. In a steady state $y = 2/(1+2^4) = 2/17 = 0.118$, and $x = 2/(1+0.118^4) = 2.00$. The equations are symmetric, so the mirror image, $x = 0.12$ and $y = 2.00$, is an equally good steady state. Which one the cell occupies depends on its history.

**It can be overturned.** With $x$ in command, raise $b$. At $b = 6$ the cell resists, with $x = 1.96$. At $b = 8$ it flips. In this model the limit lies near 6.8, more than three times the drive that would have been ample at the start.

**Limiting case.** Remove the repression, so that both denominators equal 1. Then $x = a$ and $y = b$: a 10 % bias stays a 10 % bias, and equal drives erase all memory. The commitment comes from the repression.

Real cells add self-reinforcing cytokines and changes to the packing of DNA, which make the state more durable still.

## What missing pieces teach

Rare inherited disorders show what each arm is needed for in people.

| Affected gene | What is weakened | Infections typically seen |
|---|---|---|
| *IL12B*, *IL12RB1*, *IFNGR1*, *IFNGR2*, *STAT1* (loss of function) | the IL-12 and interferon gamma circuit | mycobacteria |
| *IL17F*, *IL17RA* | IL-17 and its receptor | chronic candidiasis of skin and mucosa |
| *STAT3* (one form of hyper-IgE syndrome) | development of Th17 cells, among others | *Staphylococcus aureus*, *Candida* |
| *CD40LG*, *ICOS* | Tfh cells and their help | infections due to poor antibody responses |

The pattern fits the scheme: lose one arm, and the microbes that this arm handles become dangerous, including mycobacteria and yeasts that most people control.

The opposite, too much or misdirected help, also does harm. Th2 cells drive much of allergic disease; Th1 and Th17 cells take part in several autoimmune diseases; an excess of Tfh cells has been described in systemic lupus erythematosus. In untreated HIV infection the loss of CD4 cells weakens all the arms together.

## Misconceptions and limits

- *"Helper cells come in sealed boxes."* The subsets are typical patterns, first described as Th1 and Th2 in mouse cell clones in 1986, with Th17 added around 2005. Cells with mixed profiles exist. Th17 cells in particular can begin to make interferon gamma when exposed to IL-12 or IL-23. This is called **plasticity**.
- *"One cytokine, one subset."* IL-6 favours both Th17 and Tfh cells; interferon gamma also comes from NK cells and CD8 cells. A cytokine alone does not identify its source.
- *"Th1 is good and Th2 is bad."* Each protects against some threats and does harm when misplaced.
- *"CD4 cells never kill."* Some do; it is not their usual role.
- **Limits.** Much of the evidence on steering comes from cultured cells and mice. TGF-β, for instance, is used to make Th17 cells in culture, but a route without it has been reported. Further subsets, such as Th9 and Th22, have been proposed, and whether they are separate lineages is debated. The toy model shows how a switch can work, and does not describe a particular cell.

## Place in the wiki

This page follows a CD4 cell from [activation](t-cell-receptor.md) to its task, using the language of [cytokines](../innate-immunity/cytokines.md). Its CD8 counterpart is described in *cytotoxic T lymphocytes*. The help given to B cells continues in *B cell activation*, the restraint of helper cells in *regulatory T cells*, and misplaced Th2 responses in the pages on *hypersensitivity*.
