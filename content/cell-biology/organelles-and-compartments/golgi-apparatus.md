---
id: cell-biology/organelles-and-compartments/golgi-apparatus
title: "Golgi apparatus"
summary: "The stack of cisternae that modifies and sorts proteins and lipids from the endoplasmic reticulum, and the models of how cargo crosses it."
prerequisites: [cell-biology/organelles-and-compartments/endoplasmic-reticulum]
tags: [cell-biology, golgi-apparatus, glycosylation, cisternal-maturation, secretory-pathway]
aliases: [apparato di Golgi, complesso di Golgi, apparato del Golgi]
references:
  - title: "Biology 2e, The Endomembrane System and Proteins"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66452/index.cnxml"
    license: "CC-BY-4.0"
    note: "Cis and trans faces, modification and sorting, abundance in secretory cells, polysaccharides of the plant cell wall."
  - title: "A Kinetic View of Membrane Traffic Pathways Can Transcend the Classical View of Golgi Compartments"
    author: "A. Pantazopoulou, B. S. Glick"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6691344/"
    license: "CC-BY-4.0"
    note: "Stacks, ribbon and unstacked yeast Golgi, maturation model and its evidence (procollagen, imaging of yeast in 2006), COPI and AP-1 recycling, dissenting models, mannose 6-phosphate."
  - title: "Golgi apparatus"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Golgi_apparatus"
    license: "CC-BY-SA-4.0"
    note: "Golgi 1898, 4 to 8 cisternae and 40 to 100 stacks in mammals, order of the enzymes, strong and weak points of the transport models."
  - title: "N-linked glycosylation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/N-linked_glycosylation"
    license: "CC-BY-SA-4.0"
    note: "Precursor of 14 sugars, trimming of glucose and mannose, later additions in the medial and trans Golgi, high-mannose and complex types."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Proteins and lipids that leave the [endoplasmic reticulum](endoplasmic-reticulum.md) (ER) are not yet finished and not yet addressed. The Golgi apparatus does both jobs. It is a set of flattened membrane sacs that cargo crosses from one side to the other, meeting a series of enzymes on the way, before being sorted into carriers for different destinations. Picture a finishing line with a dispatch office at its end. How the cargo advances along that line, by jumping from station to station or by riding on stations that themselves move, has been argued over for decades, and the argument is a good lesson in how cell biologists test a mechanism.

## Structure: a stack with a direction

Each sac is a **cisterna**. In most eukaryotes cisternae are piled in a **stack**, typically 4 to 8 of them in mammals. The stack has two different faces. The **cis** face receives material from the ER. The **trans** face is where it leaves. Between them lie the medial cisternae, and the last cisterna with its tubules is the **trans-Golgi network**, the main sorting station.

The arrangement of stacks varies between organisms:

- in vertebrate cells, tens of stacks are joined side by side in a **ribbon** near the nucleus;
- in plants, many separate stacks are scattered through the cytoplasm;
- in the budding yeast *Saccharomyces cerevisiae* the cisternae are not stacked at all, but drift separately.

Since that yeast secretes perfectly well, stacking cannot be essential to the basic mechanism. Camillo Golgi described the organelle in nerve cells in 1898, and some of his contemporaries took it for an artefact of his staining method.

## What the enzymes do: following one sugar tree

Most Golgi enzymes cut or add sugars. They sit in the membrane with their active sites in the lumen, and are concentrated in different cisternae roughly in the order in which they act, though neighbouring distributions overlap.

Follow one N-linked glycan. The ER attached a block of 14 sugars: 3 glucose (Glc), 9 mannose (Man) and 2 N-acetylglucosamine (GlcNAc). A typical route to a two-branched "complex" glycan of an animal cell is this.

| Place | Change | Sugars left |
|---|---|---|
| ER | remove 3 Glc and 1 Man | 10 |
| cis Golgi | remove 3 Man | 7 |
| medial | add 1 GlcNAc | 8 |
| medial | remove 2 Man | 6 |
| medial | add 1 GlcNAc | 7 |
| trans | add 2 galactose | 9 |
| trans, trans-Golgi network | add 2 sialic acid | 11 |

Check the count: $14 - 3 - 1 - 3 + 1 - 2 + 1 + 2 + 2 = 11$. The final tree has 3 mannose and 4 GlcNAc, plus 2 galactose and 2 sialic acid. The order matters, because each product is the substrate of the next enzyme: the last two mannoses, for example, are removed only after the first GlcNAc has been added.

No template dictates the result, unlike the sequence of a protein. The outcome depends on which enzymes a cell has, how much of each, and whether they can reach the glycan. Copies of one protein therefore often carry different trees, and some keep a nearly untrimmed, "high-mannose" one.

The Golgi also starts and extends many O-linked sugars, attached to serine or threonine, builds the long chains of proteoglycans, adds sulfate, and completes sphingolipids such as sphingomyelin. In plants it makes pectin and hemicelluloses for the cell wall; cellulose itself is made at the plasma membrane.

## Sorting at the exit

At the trans-Golgi network cargo is divided among carriers. Three broad routes are found in many animal cells.

1. **Constitutive secretion:** carriers leave continuously and fuse with the plasma membrane, supplying it with lipids and proteins.
2. **Regulated secretion:** in specialised cells, cargo such as a hormone or a digestive enzyme is concentrated in granules, which wait for a signal.
3. **To the endosomes and lysosomes:** most soluble lysosomal enzymes of vertebrates carry a tag, **mannose 6-phosphate**, added to their glycans early in the Golgi. A receptor in the trans-Golgi network binds the tag and gathers them into vesicles coated with clathrin.

There is also traffic backwards. Vesicles with a coat called COPI return escaped ER proteins to the ER and Golgi enzymes to earlier cisternae.

## Two models of the crossing, and a third

**Vesicle transport between stable cisternae.** Each cisterna is a lasting compartment with its own enzymes. Cargo buds in a vesicle from one and fuses with the next (panel a).

**Cisternal maturation.** Carriers from the ER fuse to form a new cis cisterna. The cisterna itself advances with its cargo inside, while vesicles carry the enzymes back to younger cisternae. It thus changes from cis to medial to trans in character, and finally breaks up into carriers (panel b).

**Rapid partitioning.** The connected Golgi behaves as one pool: cargo mixes quickly through it and can leave from any level.

![Panel a: in vesicle transport, cisternae stay in place and vesicles carry cargo, shown as dots, from cis to trans. Panel b: in maturation, cisternae advance with the cargo while vesicles return enzymes, shown as squares. Panel c: fraction of a cargo pulse remaining for three models with the same mean transit time of 20 minutes: a sudden drop for maturation, a delayed S-shaped fall for five vesicle steps, an immediate exponential fall for one mixed pool.](../../../figures/cell-biology/organelles-and-compartments/golgi-transport-models.svg)

## Worked example: what each model predicts

Load a pulse of cargo into the Golgi at $t=0$ and measure the fraction $F(t)$ still there. Give every model the same mean transit time $T$, here an assumed $20\unit{min}$.

**One mixed pool.** Each molecule has a constant chance per unit time, $1/T$, of leaving, so $\dd F/\dd t = -F/T$ and $F = e^{-t/T}$.

**Hopping through $n$ cisternae.** Let $N_j$ be the fraction in cisterna $j$, with each step at rate $k$ and no steps back:

$$
\frac{\dd N_1}{\dd t} = -kN_1, \qquad \frac{\dd N_j}{\dd t} = kN_{j-1} - kN_j \quad (j \geq 2).
$$

With everything in cisterna 1 at the start, the solution is

$$
N_j = \frac{(kt)^{j-1}}{(j-1)!}\,e^{-kt}.
$$

To check, differentiate: the power gives $k\,(kt)^{j-2}e^{-kt}/(j-2)! = kN_{j-1}$, and the exponential gives $-kN_j$. Adding all cisternae,

$$
F(t) = e^{-kt}\sum_{j=0}^{n-1}\frac{(kt)^j}{j!}.
$$

Each step lasts $1/k$ on average, so $T = n/k$. For $n=5$, $k = 5/20 = 0.25\unit{min^{-1}}$.

**Ideal maturation.** All cargo rides together: $F=1$ until $t=T$, then $0$.

After $5\unit{min}$, $kt = 1.25$. The pool has already exported $1 - e^{-0.25} = 22\%$ of the cargo, the five steps only $0.9\%$, and maturation nothing. At $20\unit{min}$ the first two are much harder to tell apart, with $37\%$ and $44\%$ remaining. The early minutes discriminate best.

**Limiting cases.** With $n=1$ the hopping formula becomes the single exponential. For large $n$ the spread of transit times, $T/\sqrt{n}$, shrinks towards zero and the curve approaches the step of ideal maturation. A long lag therefore argues against one mixed pool, but it does not by itself separate many hops from maturation.

## What experiments say

- **Large cargo.** Procollagen forms rods about $300\unit{nm}$ long, too big for ordinary COPI vesicles, which are under about $100\unit{nm}$. It nevertheless crosses the stack in mammalian cells, and was seen to do so without leaving the cisternae. This favours maturation.
- **Watching single cisternae.** In *S. cerevisiae*, where cisternae are separate, two groups in 2006 filmed them with two fluorescent colours. Early Golgi proteins left a cisterna as late ones arrived in it. Later work showed cargo staying inside during the change.
- **Exit without a lag.** In some mammalian experiments cargo left with roughly exponential kinetics, as a mixed pool predicts and simple maturation does not.

Maturation has strong support and is the most widely accepted model. It may not be the whole story in every cell: tubules between cisternae could add a faster route, and other models are still defended.

## Common mistakes and limits

- **"The Golgi makes the proteins."** The chains are made on ribosomes; the Golgi modifies and sorts them.
- **"COPI vesicles prove forward transport."** Seeing vesicles does not tell their direction or content. In the maturation model they mainly carry enzymes backwards.
- **"Cis is always nearest the nucleus."** Cis and trans are defined by entry and exit, not by position in the cell.
- **"Everything leaves by vesicles to the outside."** Some cargo goes to endosomes and lysosomes, and some returns to the ER.
- **Limits of the curves.** Real cisternae mature at variable speed, cargo may move backwards, and entry is not instantaneous. All three effects blur the differences.

## Connections

The page continues the route begun in the endoplasmic reticulum, where folding is checked and the first sugars are added. *Lysosomes and peroxisomes* follows the enzymes tagged with mannose 6-phosphate to their destination. *Vesicle transport* explains the coats, Rab proteins and SNARE proteins that this page takes for granted, and *Endocytosis and exocytosis* takes up the last step, fusion with the plasma membrane.
