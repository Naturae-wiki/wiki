---
id: immunology/innate-immunity/natural-killer-cells
title: "Natural killer cells"
summary: "Innate lymphocytes that kill infected or abnormal cells by sensing a balance of activating and inhibitory signals."
prerequisites: [immunology/innate-immunity/immune-cell-lineages]
tags: [immunology, innate-immunity, nk-cells, missing-self, cytotoxicity]
aliases: [cellule natural killer, linfociti NK, cellule NK]
references:
  - title: "Know Thyself: NK-Cell Inhibitory Receptors Prompt Self-Tolerance, Education, and Viral Control"
    author: "W. T. Nash, J. Teoh, H. Wei, A. Gamache, M. G. Brown"
    url: "https://doi.org/10.3389/fimmu.2014.00175"
    license: "CC-BY-3.0"
    note: "Inhibitory receptors and their signal, education by self MHC class I, infections in NK deficiency, viral tactics."
  - title: "Restoring Natural Killer Cell Immunity against Multiple Myeloma in the Era of New Drugs"
    author: "G. Pittari, L. Vago, M. Festuccia, C. Bonini, D. Mudawi, L. Giaccone, B. Bruno"
    url: "https://doi.org/10.3389/fimmu.2017.01444"
    license: "CC-BY-4.0"
    note: "Missing-self recognition, KIR and NKG2A with their HLA ligands, activating receptors and stress ligands, CD16, tumour escape."
  - title: "Natural killer cell"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Natural_killer_cell"
    license: "CC-BY-SA-4.0"
    note: "Share of blood lymphocytes, CD56 and CD16 subsets, activating cytokines, uterine NK cells, response to cytomegalovirus, discovery."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Cytotoxic T cells kill infected cells that display foreign peptides on MHC class I molecules. A virus can escape them by a simple trick: it stops the cell from displaying anything. But a cell that shows nothing is itself suspicious. In a building where everyone must wear a badge, a guard need not know the face of every intruder; the missing badge is enough.

**Natural killer cells**, or NK cells, are that guard. They are lymphocytes, one of the [immune cell lineages](immune-cell-lineages.md), but they belong to innate immunity: their receptors are inherited ready-made and not assembled by *V(D)J recombination*. They were discovered in the early 1970s as cells of animals and people never immunised that could kill tumour cells in the test tube. "Natural" means just this: without earlier immunisation.

## Where they are

NK cells make up roughly 5 to 20 % of the lymphocytes in blood, and are found in the liver, spleen, bone marrow, lung and other tissues. In the laboratory they are recognised as lymphocytes that carry the marker **CD56** and lack **CD3**, the partner of the T cell receptor.

Two groups are distinguished in blood. The larger one has little CD56 and much of the antibody receptor **CD16**, and is ready to kill. The smaller one has much CD56, kills less when resting, and mainly releases *cytokines*.

## The decision: two kinds of receptor

An NK cell touches one cell after another and asks two questions at once.

**Is the badge there?** *Inhibitory receptors* recognise MHC class I molecules, the *MHC molecules* present on almost all nucleated cells.

| Inhibitory receptor | What it recognises |
|---|---|
| **KIR** family | groups of HLA-A, HLA-B or HLA-C variants, mostly HLA-C |
| **NKG2A** with CD94 | HLA-E, which displays pieces of other class I molecules |

HLA-E thus gives a summary: if class I molecules are being made in general, HLA-E is present as well.

**Are there signs of trouble?** *Activating receptors* recognise molecules that appear on cells under stress.

| Activating receptor | What it recognises |
|---|---|
| **NKG2D** | MICA, MICB and ULBP proteins, induced by infection, DNA damage or malignant change |
| **NKp46, NKp30, NKp44** | several ligands of tumours and viruses, only partly known |
| **DNAM-1** | adhesion molecules increased on stressed cells |
| **CD16** | antibodies bound to a cell |

Inside the cell the two inputs meet. Activating receptors start a chain of phosphorylations. Inhibitory receptors carry a motif called **ITIM**, which attracts phosphatases, enzymes that remove these phosphates. The inhibition is local: it stops the attack on this target, and the NK cell can kill the next one.

![Four pairs of an NK cell and a target, with bars for the assumed signals. Healthy cell: activation 2, inhibition 5, net minus 3, spared. Cell that has lost class I, as with some viruses: activation 2, inhibition 0, net plus 2, killed. Stressed cell, as in some tumours: activation 8, inhibition 5, net plus 3, killed. Red blood cell: no signals of either kind, net 0, spared.](../../../figures/immunology/innate-immunity/nk-cell-balance.svg)

## Missing self and induced self

The balance can tip in two ways.

- **Missing self.** The inhibitory signal is lost. In the 1980s Klas Kärre and colleagues found that mice rejected tumour cells *because* these lacked the class I molecules of the mouse, the reverse of what T cells do. Many viruses and tumours reduce class I to hide from T cells and so expose themselves to NK cells.
- **Induced self.** The activating signal rises, because the cell shows stress ligands. It may be strong enough to overcome normal inhibition.

T cells and NK cells therefore complement each other. T cells attack when a wrong peptide *is* displayed, NK cells when the display itself is *absent* or the cell shows signs of stress.

## How they kill

The killing method is shared with *cytotoxic T lymphocytes*.

1. The NK cell forms a tight contact with the target and moves its granules towards it.
2. The granules release **perforin**, which makes openings in the membrane, and **granzymes**, proteases that enter and set off *apoptosis*.
3. As a second route, the NK cell can bring the ligands **FasL** or **TRAIL** to death receptors on the target.

In a study of a human NK cell line published in 2019, killing by granzymes took about 20 minutes from contact and killing by death receptors about an hour. NK cells taken from blood donors that killed several targets in succession used mainly granzymes for the first ones, and more often the slower route for the last.

Through CD16, NK cells also kill cells coated with antibodies. This **antibody-dependent cellular cytotoxicity** joins the innate killer to the precision of *antibodies*, and contributes to the action of some therapeutic antibodies.

NK cells do more than kill. Activated by IL-12, IL-15 and IL-18 from macrophages and dendritic cells, they release **interferon gamma** and tumour necrosis factor. Interferon gamma strengthens macrophages and increases MHC display, days before T cells arrive in number.

## Worked example: adding the signals

Give each contact an activating score $A$ and an inhibitory score $I$, and let the NK cell kill if $A - I > 0$. All scores are invented for illustration, and are those of the figure.

| Target | $A$ | $I$ | $A - I$ | Outcome |
|---|---|---|---|---|
| Healthy cell | 2 | 5 | −3 | spared |
| Class I lost | 2 | 0 | +2 | killed |
| Stressed, class I normal | 8 | 5 | +3 | killed |
| Red blood cell | 0 | 0 | 0 | spared |

The last line is the useful check. Red blood cells carry very little class I, so if a missing badge were *sufficient*, NK cells would destroy the blood. They do not. The usual explanation is that a red cell offers hardly anything to activate them. Missing self removes the brake; it does not press the accelerator.

The table also shows how much class I must be lost. A healthy cell with $A = 2$ is killed once $I$ falls below 2, that is after a loss of more than 60 %. A cell with some stress, $A = 4$, is killed after a loss of more than 20 %. Two weak signs together can do what neither does alone.

**How many are there?** With $2.1\times10^9$ lymphocytes per litre of blood, the count used on the page about [immune cell lineages](immune-cell-lineages.md), a share of 5 to 20 % gives between 0.1 and $0.4\times10^9$ NK cells per litre. Reference ranges vary between laboratories.

## Learning what is normal

HLA genes and KIR genes lie on different chromosomes and are inherited separately. A person can therefore have a KIR without the HLA molecule that it recognises. An NK cell carrying only this receptor would find the badge missing on every healthy cell. Why does it not attack?

During its development each NK cell is adjusted to its surroundings, a process called **education** or licensing. Cells whose inhibitory receptors find their partner become fully responsive. Those that never receive an inhibitory signal remain sluggish. The setting is graded and can change if the surroundings change. Whether contact arms the cell, or lack of contact disarms it, is still debated.

## Evasion

Viruses must avoid T cells and NK cells at the same time. Human cytomegalovirus lowers HLA-A and HLA-B, which present most peptides to T cells, but supplies a peptide that keeps HLA-E at the surface, and makes a false class I molecule of its own. HIV removes HLA-A and HLA-B. It was long thought to spare HLA-C and HLA-E, and so to keep NK cells inhibited, but this rested on a laboratory strain: most strains taken from patients also lower HLA-C, and some lower HLA-E. Some tumours shed their stress ligands, which then block NKG2D from a distance.

The importance of NK cells is shown by the rare people who lack them or whose NK cells do not function: they are prone to severe infections with **herpesviruses**.

## Misconceptions and limits

- *"NK cells kill anything without class I."* They also need an activating signal, as the red cells show.
- *"NK cells are unspecific."* They lack a receptor for one antigen, but recognise defined molecules with many receptors, in different combinations from cell to cell.
- *"Innate cells have no memory."* After infection with cytomegalovirus a group of NK cells with the receptor NKG2C expands and persists. How far this resembles the memory of T cells is a matter of research.
- *"All NK cells are killers."* In early pregnancy NK cells are about 70 % of the white cells in the lining of the uterus. They kill little and are thought to help the blood vessels of the placenta to form.
- **Limits.** Adding scores is a picture and not a measured law: receptors cooperate, and cytokines shift the threshold. Mice use a different family of receptors, Ly49, in place of KIR, so results do not transfer directly.

## Place in the wiki

This page completes the cells of the [innate immune system](innate-immune-system.md). The class I molecules that NK cells check are described in *MHC molecules*, and their partner in killing in *cytotoxic T lymphocytes*. Loss of class I and stress ligands return in the pages on viruses and on tumours, and a mismatch between KIR and HLA in *allorecognition*.
