---
id: immunology/transplant-immunology/allorecognition
title: "Allorecognition"
summary: "How T cells recognise foreign MHC molecules from another individual of the same species, directly or after antigen processing."
prerequisites: [immunology/antigen-presentation/mhc-molecules, immunology/adaptive-immunity/t-cell-receptor]
tags: [immunology, transplantation, mhc, t-cells, alloantigens]
aliases: [alloriconoscimento, riconoscimento allogenico, alloreattività]
references:
  - title: "Allorecognition by T Lymphocytes and Allograft Rejection"
    author: "J. Marino, J. Paster, G. Benichou"
    url: "https://doi.org/10.3389/fimmu.2016.00582"
    license: "CC-BY-4.0"
    note: "Three pathways, share of responding T cells, two models of alloreactivity, minor antigens, cross-reactive memory, cornea and skin."
  - title: "T cell Allorecognition Pathways in Solid Organ Transplantation"
    author: "J. H. Y. Siu, V. Surendrakumar, J. A. Richards, G. J. Pettigrew"
    url: "https://doi.org/10.3389/fimmu.2018.02548"
    license: "CC-BY-4.0"
    note: "Duration of the direct and indirect responses, linked help and cell clusters, alloantibodies, limits of the evidence."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A kidney from another person is not an infection. It carries no microbe and harms nothing. Yet without treatment the immune system usually attacks it, and with a violence that many real infections do not provoke. No ancestor of ours was ever selected for rejecting kidneys, so the reaction must be a by-product of something else.

It is a by-product of the way T cells see. They are trained to read peptides on the body's *own* MHC molecules. Shown the MHC molecules of someone else, a surprisingly large share of them responds as if to an infected cell. Recognising the tissue of another individual of the same species as foreign is called **allorecognition**. The molecules recognised are **alloantigens**, and a graft between two such individuals is an **allograft**.

## Why MHC molecules are the main target

The [MHC molecules](../antigen-presentation/mhc-molecules.md) meet three conditions at once. They differ greatly between people. They are present on almost every nucleated cell. And they are exactly what T cell receptors are built to touch.

Proteins that differ by a single amino acid can be alloantigens as well. Peptides cut from them, shown on an MHC molecule, are **minor histocompatibility antigens**. This is why a graft from a brother or sister with identical HLA molecules can still be recognised, though usually less strongly. Only the graft of an identical twin escapes nearly completely.

## Three routes

![Top: three contacts, with recipient molecules in blue and donor molecules in red. Direct: the T cell of the recipient meets a whole donor MHC molecule on a donor dendritic cell. Indirect: it meets a piece of donor MHC held in the recipient's own MHC molecule on a recipient dendritic cell. Semi-direct: it meets a whole donor MHC molecule that has been moved to a recipient dendritic cell. Bottom: number of responding cells against rounds of division on a logarithmic scale, starting from 100 000, 10 000 and 100 cells out of a million; the smallest group needs about 10 rounds to reach the number at which the largest begins.](../../../figures/immunology/transplant-immunology/allorecognition-routes.svg)

**Direct.** The graft contains dendritic cells of the donor. After the operation they leave it and travel to the lymph nodes or spleen of the recipient. There the recipient's T cells meet *intact* donor MHC molecules, with the donor's peptides in them, on the donor's own cells. CD8 cells respond to class I, CD4 cells to class II. The donor dendritic cells are not replaced and soon disappear, so in the main this route is strong and early.

**Indirect.** Donor cells die or shed fragments. The recipient's dendritic cells take these up, cut the donor MHC molecules into peptides and show the peptides on their *own* MHC molecules, mostly class II. Nothing unusual happens here: the donor's HLA is treated as any other foreign protein would be, by the ordinary route of [antigen processing](../antigen-presentation/antigen-processing-and-presentation.md). As long as the graft is there, it supplies material, so this route can last for years.

**Semi-direct.** Cells can hand over pieces of membrane, by contact or in small vesicles. A recipient dendritic cell that has received intact donor MHC molecules displays them on its surface, and is said to be *cross-dressed*. It can then stimulate the same T cells as the direct route, although it belongs to the recipient.

| | Direct | Indirect | Semi-direct |
|---|---|---|---|
| Presenting cell | donor | recipient | recipient |
| What is seen | whole donor MHC | peptide of donor protein on own MHC | whole donor MHC |
| Share of T cells able to respond | very large | small, as for a microbe | very large |
| Duration | mostly the first weeks | as long as the graft remains | not established |

## Why so many T cells respond

It seems a paradox. T cells were selected in the thymus for the body's own MHC molecules. Why should they recognise foreign ones at all, and why 1 to 10 % of them, when a peptide of a microbe is recognised by far fewer? Three ideas contribute.

1. **Foreign is still similar.** MHC molecules of different people have the same shape. A receptor that fits one weakly has a fair chance of fitting another. And the thymus has never removed the cells that bind the *foreign* form too strongly, because it was not there to be tested.
2. **Many new peptides.** A foreign MHC molecule has different pockets and so holds a different set of peptides from the same ordinary proteins. Each pair of peptide and foreign MHC is a new shape. One foreign molecule thus offers thousands of different targets, each for other T cells. This is the *multiple binary complex* model.
3. **High density.** When a T cell looks for a microbial peptide, only a small share of the MHC molecules carries it, around 150 per cell in one estimate. If a T cell recognises the foreign part of the MHC molecule itself, whatever the peptide, then *every* copy on the donor cell counts, and even a weak binder is triggered. This is the *high determinant density* model.

The last two do not exclude each other. Crystal structures show receptors lying on foreign MHC in much the same way as on self MHC, touching the peptide too, which has been taken to favour the second idea.

**Memory adds to this.** Some T cells that remember a virus also happen to fit a foreign HLA molecule. A well-studied example: in people with HLA-B8, memory cells directed at a peptide of the Epstein-Barr virus also recognise HLA-B\*44:02. A person can thus have memory cells against a donor whom they have never met.

## Worked example: what the numbers mean

Take a lymph node holding one million naive T cells, a round number.

- If between 1 and 10 % respond to intact foreign MHC, that is **10 000 to 100 000** cells.
- If 1 in 10 000 responds to the peptides of the indirect route, that is **100** cells.

T cells multiply by doubling. After $g$ rounds of division a group of $N_0$ cells counts $N_0\,2^g$. For the smaller group to reach the starting size of the larger, it needs

$$
g = \log_2 \frac{N_\text{large}}{N_\text{small}} .
$$

With $10\,000/100 = 100$, $g = 6.6$ rounds; with $100\,000/100 = 1000$, $g = 10.0$ rounds. If a round takes between 8 and 12 hours, values assumed here for illustration, the head start is worth about 2 to 5 days.

**Check.** If both groups are equal, $g = \log_2 1 = 0$.

**What the numbers do not say.** A head start of a few days cannot explain what happens after years. By then the donor dendritic cells are gone, whereas the indirect route is still being fed. Size favours the direct route early, duration the indirect route late.

## Different routes, different damage

Recognition alone does not harm a graft; it starts the processes described in *graft rejection*. The route influences which of them follow.

- A CD8 cell activated by the **direct** (or semi-direct) route has learnt to recognise whole donor class I. That molecule is on the cells of the graft, so the CD8 cell can kill them.
- A CD4 cell activated by the **indirect** route sees donor peptide only on the *recipient's* MHC. The cells of the graft do not carry this, so it cannot attack them directly. Its power lies in helping. A B cell that binds donor HLA takes it up and shows the very same peptide, and so obtains help to make **donor-specific antibodies**.
- The **semi-direct** route could solve a puzzle. Help works best when the CD4 and the CD8 cell meet at the same dendritic cell. One recipient cell that shows both the whole donor molecule and pieces of it can bring the two together.

It is often taught that the direct route causes acute rejection and the indirect route chronic rejection. As a first orientation this is useful, but the evidence behind it is thinner than its fame suggests, and both routes probably contribute early.

The tissue matters too. The cornea normally contains no dendritic cells rich in class II and lies in a site with restrained immunity. In animal studies it provoked mainly the indirect route in CD4 cells, whereas skin activated both strongly.

## Misconceptions and limits

- *"A perfect HLA match means no recognition."* Minor antigens remain.
- *"Only T cells recognise foreign tissue."* Antibodies against blood groups or HLA may be present beforehand. *Natural killer cells* can react when a donor cell lacks the class I molecules that hold them back.
- *"Recognition always runs from recipient to graft."* If the graft contains many mature T cells, as a bone marrow graft does, they can recognise the recipient: *graft-versus-host disease*.
- **Limits.** The share of 1 to 10 % comes from laboratory tests and varies with the method and the pair of individuals. The three routes were worked out largely in rodents kept in clean surroundings, which have far fewer memory T cells than adult humans. How much the semi-direct route contributes in patients is not known; some mouse studies suggest that much of what is called direct recognition is in fact semi-direct.

## Place in the wiki

This page combines the variety of [MHC molecules](../antigen-presentation/mhc-molecules.md) with the way the [T cell receptor](../adaptive-immunity/t-cell-receptor.md) reads them. It is the basis for *histocompatibility matching*, which tries to reduce the differences, for *graft rejection* and for *graft-versus-host disease*. The training of T cells on self MHC is described in *central tolerance*.
