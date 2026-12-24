---
id: immunology/adaptive-immunity/cytotoxic-t-lymphocytes
title: "Cytotoxic T lymphocytes"
summary: "CD8 T cells that recognise peptide on MHC class I and kill infected or abnormal cells with perforin, granzymes and death receptors."
prerequisites: [immunology/adaptive-immunity/t-cell-receptor]
tags: [immunology, t-cells, cytotoxicity, perforin, granzymes]
aliases: [linfociti T citotossici, linfociti T CD8, CTL]
references:
  - title: "In the Crosshairs: Investigating Lytic Granules by High-Resolution Microscopy and Electrophysiology"
    author: "V. Pattu, M. Halimani, M. Ming, C. Schirra, U. Hahn, H. Bzeih, H.-F. Chang, L. Weins, E. Krause, J. Rettig"
    url: "https://doi.org/10.3389/fimmu.2013.00411"
    license: "CC-BY-3.0"
    note: "Synapse, polarisation and fusion of granules, acid pH, perforin pores, protection of the killer cell, inherited defects."
  - title: "The Role of Invariant Natural Killer T Cells in Dendritic Cell Licensing, Cross-Priming, and Memory CD8+ T Cell Generation"
    author: "C. Gottschalk, E. Mettke, C. Kurts"
    url: "https://doi.org/10.3389/fimmu.2015.00379"
    license: "CC-BY-4.0"
    note: "Cross-presentation, licensing by CD40L and CD40, need for help, contraction and memory precursors."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A virus inside a cell is out of reach of antibodies. The cell is a factory that will soon release thousands of new viruses, and the surest way to stop production is to close the factory. The body therefore keeps cells whose task is to kill its own cells, one at a time and only when they show proof of infection.

These are the **cytotoxic T lymphocytes**, or CTLs, most of which carry the co-receptor CD8. Two demands pull against each other. The kill must be certain, or the virus escapes; and it must be confined to one cell, because the healthy neighbour is touching the infected one. Most of what follows is the solution to this problem of *aim*.

## What a CTL recognises

The receptor of a CTL reads a peptide held by an **MHC class I** molecule. As described in [antigen processing and presentation](../antigen-presentation/antigen-processing-and-presentation.md), class I molecules carry samples of the proteins made *inside* a cell, and nearly every cell with a nucleus displays them. An infected cell thus reports its own infection. Tumour cells can do so too, when a mutation has altered one of their proteins.

CD8 binds class I beside the peptide and strengthens the signal. Very little is needed: as few as about three matching complexes on a target were enough to trigger killing in one study that counted single molecules, with T cells from mice.

## From naive cell to killer

A naive CD8 cell cannot kill. It is activated in a lymphoid organ by a dendritic cell that provides peptide, co-stimulation and cytokines, as on the page about the [T cell receptor](t-cell-receptor.md). Two details are special to CD8 cells.

- **Cross-presentation.** The dendritic cell is often not infected itself. It takes up remains of infected cells and moves their peptides on to its own class I molecules.
- **Help.** For many responses the dendritic cell must first be *licensed*. A CD4 cell touches its CD40 with CD40L, and the dendritic cell then shows more CD80 and CD86 and makes IL-12. The need varies: some infections excite dendritic cells strongly enough without this step.

The activated cell divides many times and fills with **lytic granules**, which it makes only now. Its daughters leave the lymph node and enter inflamed tissue. When the infection ends, most of them die, in the phase called contraction, and a minority survive as memory cells.

## The kill, step by step

![Left: section through the contact between a cytotoxic T cell, above, and an infected cell, below. The T cell receptor and CD8 meet a peptide on MHC class I. Granules move to the contact and release their contents into the gap; perforin forms a pore in the membrane of the infected cell, granzyme B enters and acts on caspase 3 and the mitochondrion, leading to apoptosis. At the side, FasL on the T cell binds Fas, which leads through caspase 8 to apoptosis. Right: damage against time with a half-life of 57 minutes. With a hit every 18 minutes it passes the invented limit of 2.2 at the third hit; with a hit every 60 minutes it stays below 1.9 in the four hits shown.](../../../figures/immunology/adaptive-immunity/cytotoxic-killing.svg)

1. **Contact.** Receptor and adhesion molecules gather in an *immunological synapse*. A ring of adhesion molecules such as LFA-1 surrounds the centre.
2. **Aiming.** The organising centre of the microtubules swings round to face the target, and the granules travel along the microtubules to the synapse. This was long thought to be a condition for firing. In human CTLs, however, some granules were seen to be released within the first minute, before the centre had turned, and killing continued when the turning was blocked.
3. **Release.** Calcium rises, the granules fuse with the membrane, and their contents enter the narrow gap between the cells.
4. **Opening.** **Perforin** binds to the membrane of the target, and many copies join into a ring-shaped pore.
5. **Entry.** **Granzymes**, enzymes that cut proteins, pass into the target. They enter through pores in the outer membrane or, by another account, after being taken up in vesicles that perforin then opens.
6. **Execution.** Granzyme B cuts and activates **caspase 3**, and cuts **Bid**, a protein that makes the mitochondria leaky. Both lead to *apoptosis*, a death in which the cell is packaged for removal and spills little.

A second route needs no granules. The CTL displays **FasL**, which binds the death receptor **Fas** on the target and activates **caspase 8**. This route is usually described as slower. It also helps to remove activated lymphocytes that are no longer needed.

CTLs release interferon gamma and tumour necrosis factor as well. Interferon gamma makes the neighbouring cells display more MHC and resist viruses, so the effect of a CTL is wider than its list of victims.

## Why the killer survives

The contents of the granules reach the CTL's own membrane too. Several protections have been described. In the granule the acid pH keeps perforin inactive. After fusion, the enzyme **cathepsin B**, now on the surface of the CTL, can cut perforin that lands there. The membrane of the CTL at the synapse is also tightly packed and hard for perforin to enter. Finally, CTLs contain **serpins** that block granzyme B. No single one of these seems to be indispensable.

## Worked example: hits that add up

Films of mouse CTLs attacking tumour cells in a collagen gel that imitates tissue, published in 2021, showed that many contacts do *not* kill. The target is injured and repairs itself. The authors estimated that the damage faded with a half-life of about 57 min, with a wide uncertainty (33 to 112 min). What does this imply?

Let each hit add 1 unit of damage, and let damage halve every $h = 57$ min. If hits arrive every $\tau$ minutes, the fraction left from one hit to the next is

$$
r = 2^{-\tau/h} .
$$

Just after the $n$-th hit the damage is the sum of what remains of all of them, a geometric series:

$$
D_n = 1 + r + r^2 + \dots + r^{\,n-1} = \frac{1-r^n}{1-r} .
$$

Suppose that the cell dies when $D$ reaches 2.2. This limit is chosen for the illustration and was not measured.

| Interval $\tau$ | $r$ | $D_1$ | $D_2$ | $D_3$ | $D_4$ | Largest possible $D$ |
|---|---|---|---|---|---|---|
| 18 min | 0.803 | 1 | 1.80 | **2.45** | | 5.09 |
| 30 min | 0.694 | 1 | 1.69 | 2.18 | **2.51** | 3.27 |
| 60 min | 0.482 | 1 | 1.48 | 1.71 | 1.83 | 1.93 |

Hits every 18 min kill at the third, every 30 min at the fourth. Hits every hour never kill, however many there are, because repair keeps pace.

**The critical interval.** For endless hits $D \to 1/(1-r)$. This reaches 2.2 only if $r \ge 1 - 1/2.2 = 0.545$, that is $\tau \le 57 \times \log_2(1/0.545) \approx 50$ min.

**Checks.** If $\tau \gg h$, then $r \to 0$ and $D = 1$: every hit starts afresh. If there is no repair, $r = 1$ and $D_n = n$: hits simply add, and even rare ones kill in the end.

The lesson is cooperation. One CTL that returns once an hour fails in this model, while three that strike the same cell at intervals of 20 min succeed ($D_3 = 2.40$). The same films indeed showed that most kills followed contacts with several CTLs. Killing in tissue is therefore sensitive to the *density* of CTLs, not just to their quality.

## When killing fails

**Inherited defects.** Mutations in the gene for perforin, or for proteins that bring granules to the membrane and fuse them, such as Munc13-4 and syntaxin 11, cause **familial haemophagocytic lymphohistiocytosis**. One might expect only severe infections. Instead there is an often lethal inflammation: the CTLs cannot remove the cells that stimulate them, so they go on releasing cytokines. Killing also serves to end the response.

**Evasion.** Many viruses and tumours reduce the display of class I. That hides them from CTLs but exposes them to *natural killer cells*, which attack where class I is missing. Other tumours carry serpins against granzyme B, or PD-L1, which engages the brake **PD-1** on the T cell.

**Exhaustion.** With antigen present for months, as in chronic infections and tumours, CTLs gradually lose functions and keep PD-1 at a high level.

**Damage.** In some viral infections, hepatitis B among them, much of the injury to the tissue is the work of CTLs and not of the virus. CTLs also take part in some autoimmune diseases and in *graft rejection*.

## Misconceptions and limits

- *"One CTL, one touch, one death."* Under favourable conditions in culture one CTL can kill several targets in succession. In tissue many contacts fail, and estimates range from about 1 to 20 kills per CTL per day.
- *"Perforin punches the cell to death."* At very high amounts it can. Usually it opens the way for granzymes.
- *"CTLs kill viruses."* They kill the cells that make them. Free viruses are left to antibodies and phagocytes.
- *"Every CD8 cell is a killer."* Naive and many memory CD8 cells are not armed until they are activated.
- **Limits.** The damage model has identical hits and one fixed limit. Real cells differ in resistance, and the half-life was measured in one line of mouse melanoma cells.

## Place in the wiki

This page completes the sequence that begins with the [T cell receptor](t-cell-receptor.md): recognition, activation, effect. The CD4 cells that help CTLs are described in *helper T cell subsets*, the innate cells that share their weapons in *natural killer cells*, and the cells left behind for the next encounter in *immunological memory*. The death they trigger is the subject of *apoptosis*.
