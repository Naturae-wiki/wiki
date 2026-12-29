---
id: cell-biology/cells-in-tissues/stem-cells
title: "Stem cells"
summary: "Self-renewal and differentiation, the grades of potency, stem cell niches, and the reprogramming of adult cells."
prerequisites: [cell-biology/cell-division/mitosis, developmental-biology/patterning-and-differentiation/cell-differentiation]
tags: [cell-biology, stem-cells, self-renewal, potency, niche, reprogramming]
aliases: ["Cellule staminali", "Staminalità e potenza cellulare", "Cellule staminali pluripotenti indotte"]
references:
  - title: "The cellular niche for intestinal stem cells: a team effort"
    author: "G. Zhu, J. Hu, R. Xi"
    url: "https://doi.org/10.1186/s13619-020-00061-5"
    license: "CC-BY-4.0"
    note: "12-16 stem cells per crypt dividing about daily, 4-5 transit divisions, turnover in 3-5 days, Wnt and BMP, Paneth and mesenchymal niche cells, return of progenitors to stem cells."
  - title: "Wnt ligands influence tumour initiation by controlling the number of intestinal stem cells"
    author: "D. J. Huels, L. Bruens, M. C. Hodder, et al."
    url: "https://doi.org/10.1038/s41467-018-03426-2"
    license: "CC-BY-4.0"
    note: "Neutral drift in mouse crypts, takeover by one clone in about 2-4 months, faster when less Wnt reduces the number of stem cells."
  - title: "Stem cell"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stem_cell"
    license: "CC-BY-SA-4.0"
    note: "Two defining properties, symmetric and asymmetric division, potency, mouse (1981) and human (1998) embryonic stem cells, teratomas, bone marrow transplants."
  - title: "Induced pluripotent stem cell"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Induced_pluripotent_stem_cell"
    license: "CC-BY-SA-4.0"
    note: "Takahashi and Yamanaka 2006, 24 candidate genes reduced to four, human cells in 2007, efficiency 0.01-0.1 %, weeks needed, tumour risk, Nobel Prize of 2012."
  - title: "Biology 2e, Fertilization and Early Embryonic Development"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66678/index.cnxml"
    license: "CC-BY-4.0"
    note: "Inner cell mass as the source of embryonic stem cells, trophoblast contributing to the placenta."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The lining of your small intestine is replaced within days, and your red blood cells within months. The mature cells of both tissues have stopped dividing, so they cannot replace themselves. Behind them stands a small reserve of cells that divide, send some daughters off to specialise, and keep others in reserve. These are **stem cells**.

A bakery with sourdough works in the same way. Each day part of the dough becomes bread and part is kept as starter. If all of it is baked, tomorrow there is no bread.

## Two properties, one balance

A stem cell is defined by what it can do, not by how it looks:

- **self-renewal**: it can divide and leave daughters that are still stem cells, over many rounds;
- **differentiation**: it can also give daughters that become one or more specialised cell types.

A single division can have three outcomes: two stem cells, two cells committed to differentiate, or one of each. The last is an *asymmetric* division. It may arise because the mother distributes some proteins unequally, or because one daughter ends up away from the signals that keep it a stem cell.

Let $p$ be the probability that a daughter remains a stem cell. A division gives on average $2p$ stem cells, so after $n$ rounds the expected number is

$$
S_n = S_0\,(2p)^n .
$$

The number stays constant only if $p = \tfrac12$. This can be reached if every division is asymmetric, but also if half of the divisions give two stem cells and half give none. The balance then holds for the *population* and not for each cell.

How exact must it be? With $p = 0.51$ the population grows by a factor $1.02^{50} = 2.7$ in 50 rounds; with $p = 0.49$ it falls to $0.98^{50} = 0.36$. A value fixed in advance would not do. Something has to correct $p$ as the number changes, and in many tissues this is the niche.

## Grades of potency

**Potency** is the range of cell types that a cell can produce.

| Grade | Can form | Example in mammals |
|---|---|---|
| totipotent | the whole embryo and the embryonic part of the placenta | zygote and the cells of the first divisions |
| pluripotent | all cell types of the body | cells of the inner cell mass of the blastocyst |
| multipotent | several related types | blood-forming cells of the bone marrow, intestinal stem cells |
| unipotent | one type | muscle satellite cells |

Cells taken from the inner cell mass can be grown in culture as **embryonic stem cells**. Lines were first obtained from mice in 1981 and from human embryos in 1998.

**Adult** or tissue stem cells are normally multipotent or unipotent. They exist in many tissues, in differing numbers.

Potency has to be tested. A strict test of pluripotency in the mouse is to place the cells in an early embryo and see whether they contribute to all its tissues. A blood stem cell is tested by asking whether it can rebuild the blood of an animal whose marrow has been destroyed.

## The niche

A **niche** is the local environment that keeps stem cells as they are: neighbouring cells, extracellular matrix, and the signals they supply. Its effect is short in range. A daughter that is pushed out loses the signals and begins to differentiate. Because space in the niche is limited, the number of stem cells is limited too. This is the correction of $p$ that the formula required: when the niche has a gap, a daughter can stay; when it is full, one must leave.

The best-known mammalian example is the **crypt** of the small intestine, a pit in the lining. In the mouse it holds some 12 to 16 stem cells at its base, marked by the receptor Lgr5, wedged between **Paneth cells**.

1. Paneth cells and connective tissue cells under the epithelium secrete **Wnt** proteins, which keep the stem cells dividing. Paneth cells also carry a ligand for the receptor Notch.
2. **BMP** signals, which favour differentiation, are stronger higher up. Cells beneath the crypt base secrete BMP inhibitors.
3. Daughters that leave the base become **transit-amplifying cells**. They divide quickly, four or five times, and then stop and specialise as they move up onto the villus.
4. After a few days they are shed at the tip.

Different sources of the signals back each other up: in some experiments that removed Paneth cells, the stem cells survived.

![Left: diagram of an intestinal crypt with stem cells (dark circles) between Paneth cells (squares) at the base, transit-amplifying cells above and differentiating cells at the top; Wnt signals rise downwards and BMP upwards. Right: computed number of founder clones left in a crypt that starts with 14. Most disappear within days, and the mean approaches one over months; one crypt reaches a single clone at 48 days, another at 130.](../../../figures/cell-biology/cells-in-tissues/crypt-niche-and-neutral-drift.svg)

## Worked example: the output of a crypt

Take 14 stem cells, each dividing once a day. That gives 28 daughters, of which 14 must leave if the number is to stay constant. Each of these divides four or five times, so the crypt delivers

$$
14\times 2^4 = 224 \quad\text{to}\quad 14\times 2^5 = 448
$$

cells a day. Without the amplifying step, the same output would require 224 to 448 stem cell divisions a day, or 16 to 32 for each stem cell. The hierarchy therefore spares the long-lived cells. It lowers the number of times their DNA is copied, and with it the number of copying errors that can accumulate and the loss of telomeres (see *Cellular senescence and telomeres*). Errors in the amplifying cells matter less, since those cells are soon lost.

## Neutral drift: stem cells replace one another

In a crypt, does each of the 14 stem cells have its own unbroken line? Marking single cells with an inherited colour shows that it does not. Some coloured clones disappear, others spread, and after about 2 to 4 months a mouse crypt is descended from *one* of its earlier stem cells.

No cell needs to be better than the others for this to happen. Suppose that $N$ equal stem cells form a ring, and that each is replaced at rate $\lambda$ by the daughter of a random neighbour. All have the same chance, so the final winner is any given cell with probability $1/N = 1/14 = 7\%$. For such a random walk, the mean time until one clone fills the ring is

$$
T = \frac{N^2-1}{6\lambda}.
$$

If each cell were replaced once a day, $T$ would be $195/6 = 32$ days, too short. A time near 80 days, inside the observed range, needs $\lambda = 0.4$ per day, a replacement every two or three days. In this model, then, not every division displaces a neighbour. The figure shows a simulation with this value: the mean of 4000 crypts was 80 days, against 81 from the formula.

**Checks.** The expected size of a marked clone should not change, since nobody has an advantage. It starts at 1 cell. At the end it is 14 with probability $1/14$ and otherwise 0, again 1 on average. The formula also predicts that a smaller $N$ gives a faster takeover. When a drug that lowers the secretion of Wnt reduced the number of stem cells in mice, crypts did become clonal sooner.

The process matters for disease. Most harmful mutations are lost by chance along with their cell, but a mutation that raises the odds of replacing neighbours is more likely to take over the crypt.

## Turning the clock back

Differentiation does not normally erase genes, so in principle a mature cell still holds the instructions for the others. Two kinds of experiment showed this. In *nuclear transfer*, an egg whose own nucleus has been removed receives the nucleus of a body cell and can develop into an animal, as with Dolly the sheep. In 2006 Kazutoshi Takahashi and Shinya Yamanaka did it without an egg. Starting from 24 candidate genes, they found that four transcription factors, Oct4, Sox2, Klf4 and c-Myc, turned mouse fibroblasts into **induced pluripotent stem cells** (iPS cells). Human cells followed in 2007. Yamanaka and John Gurdon, a pioneer of nuclear transfer, shared the Nobel Prize in 2012.

The factors act on the network described in [cell differentiation](../../developmental-biology/patterning-and-differentiation/cell-differentiation.md). Together they push the cell out of its stable state until its own pluripotency genes sustain one another. The original method worked in only 0.01 to 0.1 per cent of the cells and took weeks. The cells must also be handled with care: pluripotent cells left in a graft can form tumours called *teratomas*, and c-Myc can itself act as an oncogene.

Smaller steps back happen naturally. If the stem cells of a crypt are destroyed, progenitors that had left can return and become stem cells again.

## Common mistakes and limits

- **"Stem cells always divide asymmetrically."** Many tissues are balanced only on average.
- **"Stem cells divide slowly."** Some rest for long periods, while those of the intestine divide daily.
- **"Stem cells are a fixed caste."** In several tissues being a stem cell depends partly on place.
- **"Stem cells can already repair any organ."** Transplants of blood-forming cells are long established. Many other uses are under study.
- **The model is simplified.** Real crypts are not perfect rings, and cells at the edge of the niche are lost more often than those at the centre.

## Connections

The page builds on [mitosis](../cell-division/mitosis.md) and [cell differentiation](../../developmental-biology/patterning-and-differentiation/cell-differentiation.md). *Regeneration* shows animals whose stem cells rebuild whole bodies. [Tissue regeneration and repair](../../pathology/inflammation-and-repair/tissue-regeneration-and-repair.md) compares human tissues by their capacity for renewal.
