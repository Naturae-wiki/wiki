---
id: cell-biology/cells-in-tissues/cellular-senescence-and-telomeres
title: "Cellular senescence and telomeres"
summary: "Why normal cells stop dividing after a number of rounds, the shortening of chromosome ends and its repair by telomerase."
prerequisites: [cell-biology/cell-division/control-of-the-cell-cycle, cell-biology/cell-division/chromosomes-and-chromatin]
tags: [cell-biology, senescence, telomeres, telomerase, cell-cycle, ageing]
aliases: ["Senescenza cellulare", "Telomeri e telomerasi", "Limite di Hayflick"]
references:
  - title: "Telomeres: Implications for Cancer Development"
    author: "A. Bernal, L. Tusell"
    url: "https://doi.org/10.3390/ijms19010294"
    license: "CC-BY-4.0"
    note: "9-15 kb, overhang, shelterin and t-loop, 50-100 bp lost per doubling, end processing, 60 nt per extension, 4-5 damaged telomeres, p53 and Rb, crisis, telomerase and ALT in cancer, mouse knockout."
  - title: "Replication Stress at Telomeric and Mitochondrial DNA: Common Origins and Consequences on Ageing"
    author: "P. Billard, D. A. Poncet"
    url: "https://doi.org/10.3390/ijms20194959"
    license: "CC-BY-4.0"
    note: "p53-p21 and p16 pathways, SASP, damaged telomeres irrespective of length, doubts on the role of the limit in the body, removal of senescent cells in mice, dyskeratosis congenita."
  - title: "Biology 2e, DNA Replication in Eukaryotes"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66391/index.cnxml"
    license: "CC-BY-4.0"
    note: "End-replication problem, TTAGGG repeat, telomerase with its RNA template, Nobel Prize of 2009."
  - title: "Hayflick limit"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hayflick_limit"
    license: "CC-BY-SA-4.0"
    note: "40 to 60 divisions of human fetal cells in culture, mixing experiment with old male cells, earlier belief that cultured cells are immortal."
  - title: "Cellular senescence"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cellular_senescence"
    license: "CC-BY-SA-4.0"
    note: "Persistent damage response, Rb kept active, large size and beta-galactosidase, removal by natural killer cells and macrophages, roles in wounds and embryos."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Take fibroblasts from human skin or lung, give them food and room, and they divide again and again. Then, after some tens of rounds, they stop. They do not die, but no growth factor brings them back into the cycle. Something in the cells has kept a rough count.

Much of that count is kept at the ends of the chromosomes. Think of the plastic tip of a shoelace that loses a sliver each time the lace is used. The lace works perfectly until the tip is gone, and then it starts to fray. The cell notices the fraying and stops before the lace itself is damaged.

## A limit to division

For much of the twentieth century, cells in culture were thought to be potentially immortal. Leonard Hayflick and Paul Moorhead found otherwise: populations of normal human fetal cells doubled some 40 to 60 times and then stopped. Hayflick excluded a fault of the culture by mixing old male cells with young female ones. In the shared medium the old cells stopped first, so the limit lay in the cells and not in their surroundings. It is now called the **Hayflick limit**.

**Cellular senescence** is a lasting arrest of the cell cycle in a cell that stays alive and metabolically active. It differs from two other ways of not dividing:

- a *quiescent* cell (in G0) can return to the cycle when signals call it;
- a *terminally differentiated* cell, such as a neuron, has left the cycle as part of its specialisation.

When the cause is the shortening of chromosome ends, one speaks of **replicative senescence**.

## Why chromosome ends shorten

A **telomere** is the end region of a linear chromosome. In vertebrates it consists of many repeats of TTAGGG, about 9 to 15 kilobases (kb) of them in humans. The strand rich in G runs on beyond its partner as a single-stranded 3′ overhang of up to a few hundred nucleotides. Proteins of the *shelterin* complex cover the repeats and help the overhang to fold back and tuck itself into the double strand. The resulting **t-loop** hides the end, which would otherwise look like a broken chromosome.

DNA polymerases extend a strand only from its 3′ end, and need a primer to begin. Follow one end through a round of copying, with an overhang of length $h$:

1. **The daughter made by lagging-strand synthesis.** Its template is the long, G-rich strand. The last RNA primer is removed, and nothing lies beyond it from which to fill the gap. The new strand ends short, and an overhang is left.
2. **The daughter made by leading-strand synthesis.** Its template is the *shorter* strand. The copy runs to the very end and is blunt. To make an overhang again, nucleases cut back the strand that ends in 5′.

Suppose that both daughters end up with an overhang of the same length $h$. Then the double-stranded part is unchanged in the first daughter and shorter by $h$ in the second. The average loss per division is therefore

$$
\delta = \frac{0 + h}{2} = \frac{h}{2}.
$$

An overhang of 100 to 200 nucleotides gives 50 to 100 base pairs, which is the average loss measured in dividing human cells. Oxidative damage can add to the loss, so $\delta$ is not a constant of nature.

![Top: one chromosome end with a 3 prime overhang of length h is copied. The lagging daughter keeps the length of its double strand; the leading daughter is first blunt, then trimmed, and loses h. Bottom: a computed lineage with 92 telomeres starting near 10 kb. The mean falls steadily within the grey range from shortest to longest, and the fifth shortest telomere reaches the critical 2.5 kb at division 55, when the mean is still 4.5 kb. With telomerase (dashed) the mean settles near 8 kb.](../../../figures/cell-biology/cells-in-tissues/telomere-shortening-and-senescence.svg)

## From a short end to a stopped cell

1. A telomere that has become too short holds too little shelterin to keep its loop closed.
2. The exposed end is read as a double-strand break. The kinase ATM is activated and repair proteins gather there.
3. One or two such ends do not stop a human fibroblast. Observations suggest that the arrest comes when about four or five telomeres in the cell signal at once.
4. The protein **p53** is stabilised and turns on the gene for **p21**, a Cdk inhibitor. Often a second inhibitor, **p16**, accumulates as well and blocks Cdk4 and Cdk6.
5. With these kinases inhibited, the protein Rb keeps its grip on E2F, and the genes for S phase stay silent (see [control of the cell cycle](../cell-division/control-of-the-cell-cycle.md)).

At this stage enough shelterin remains to prevent the ends from being joined to one another. The signal persists because the "break" cannot be mended, and so the arrest persists too.

Senescent cells typically grow large and flat and show raised activity of a lysosomal β-galactosidase. Many release a mixture of inflammatory signals, growth factors and enzymes that digest the matrix, the **senescence-associated secretory phenotype** (SASP). No single sign is conclusive, so several are used together.

## Worked example: how many divisions?

Let the telomeres start at $L_0 = 10\unit{kb}$, lose on average $\delta = 0.1\unit{kb}$ per division, and fail at a critical length $L_\text{c} = 2.5\unit{kb}$, a value assumed for illustration. If all telomeres were equal, the number of divisions would be

$$
N = \frac{L_0 - L_\text{c}}{\delta} = \frac{10 - 2.5}{0.1} = 75 .
$$

Real telomeres are unequal, and the cell responds to the shortest. The figure follows 92 telomeres (46 chromosomes with two ends) whose starting lengths have a standard deviation of $1\unit{kb}$. At each division one end of every chromosome loses $h = 0.2\unit{kb}$ and the other nothing, by chance. After $n$ divisions one telomere has lost on average $nh/2$, with standard deviation $h\sqrt n/2$. For $n = 55$ this is $5.5 \pm 0.74\unit{kb}$. Added to the initial spread, the total standard deviation is

$$
\sqrt{1^2 + 0.74^2} = 1.25\unit{kb}.
$$

The fifth shortest of 92 lies about 1.64 standard deviations below the mean, at $10 - 5.5 - 1.64\times1.25 = 2.5\unit{kb}$. So the cell stops near division 55, not 75. In 1000 simulated lineages the median was 55, and nine in ten stopped between 51 and 59.

**Checks.** The result falls within the observed 40 to 60, although the choice of $L_\text{c}$ helped. And if $\delta \to 0$, $N$ grows without limit, as expected for cells that maintain their ends. Is the limit an obstacle to growing a body? Fifty doublings of one cell would give $2^{50} = 1.1\times10^{15}$ cells, roughly a tonne at one nanogram each. It is not: the limit matters for lineages that keep dividing through life.

## Telomerase

**Telomerase** is a reverse transcriptase that carries its own template. Its RNA component pairs with the overhang, and its protein component, TERT, copies the template onto the 3′ end; the enzyme then moves along and repeats. Ordinary lagging-strand synthesis fills in the other strand. In human cells that keep a constant telomere length, one visit adds about 60 nucleotides. This is similar to the loss per division, as a steady state requires.

The enzyme acts preferentially on *short* telomeres. That makes the length stable: long ends are extended less and shrink, short ones are extended more and grow. The dashed curve in the figure uses an assumed law of this kind.

In humans TERT is active in the germ line, in embryonic stem cells and, at a low level, in many adult stem cells, where it slows the loss without fully stopping it. In most other body cells its gene is silent. Supplying TERT to cultured human fibroblasts lets them pass the usual limit, which is strong evidence that telomere length sets it. Inherited defects of telomerase cause diseases such as *dyskeratosis congenita*, in which rapidly renewed tissues fail.

## A brake with a price

If p53 and Rb are both disabled, cells ignore the signal and go on dividing. Their telomeres shorten further until ends fuse, chromosomes are torn at mitosis, and most cells die in a **crisis**. The rare survivors have usually found a way to maintain their ends. An estimated 80 to 90 per cent of human cancers have active telomerase; most of the others copy telomeres from one another. Senescence is thus a barrier to tumours, but the disorder of a crisis can help the few cells that get through.

Senescence also has short-lived uses. Senescent cells appear in healing wounds and in parts of the embryo, and are then removed by natural killer cells and macrophages. If they stay, their secretions can harm the tissue: in mice, removing cells that express p16 delayed several signs of ageing.

## Common mistakes and limits

- **"Senescent cells are dead or dying."** They are alive, and often secrete a good deal.
- **"Only short telomeres cause senescence."** Oncogenes, oxidative stress and lasting damage of other kinds can do so, also in cells with long telomeres.
- **"The Hayflick limit sets the human lifespan."** Culture is not a body. Whether telomeres in tissues commonly become short enough is disputed; damaged telomeres that are still long may matter more. Mice without telomerase RNA showed severe defects only after several generations.
- **"Telomerase makes cells cancerous."** By itself it removes one limit. A tumour needs other changes too.

## Connections

The page joins the ends described in [chromosomes and chromatin](../cell-division/chromosomes-and-chromatin.md) to the brakes of [control of the cell cycle](../cell-division/control-of-the-cell-cycle.md). *Stem cells* explains how tissues renew themselves for decades by letting few cells divide often. The part played by unlimited division in tumours is discussed in [hallmarks of cancer](../../pathology/neoplasia/hallmarks-of-cancer.md).
