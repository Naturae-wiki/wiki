---
id: cell-biology/cells-in-tissues/extracellular-matrix
title: "Extracellular matrix"
summary: "Collagen, elastin, proteoglycans and basement membranes: what surrounds animal cells, its mechanics and the signals it gives."
prerequisites: [cell-biology/cells-in-tissues/cell-adhesion-and-junctions, anatomy/tissues/connective-tissue]
tags: [cell-biology, extracellular-matrix, collagen, proteoglycans, basement-membrane, mechanotransduction]
aliases: [matrice extracellulare, membrana basale, ECM]
references:
  - title: "Biology 2e, Connections between Cells and Cellular Activities"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66455/index.cnxml"
    license: "CC-BY-4.0"
    note: "Collagen as the most abundant matrix protein, interwoven proteoglycans, receptors that change shape and signal to the nucleus."
  - title: "Biology 2e, Animal Primary Tissues"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66612/index.cnxml"
    license: "CC-BY-4.0"
    note: "Fibroblasts make the fibres, collagen gives strength, elastic fibres stretch to one and a half times their length and return, chondrocytes in lacunae."
  - title: "Esophageal Cancer Development: Crucial Clues Arising from the Extracellular Matrix"
    author: "A. Palumbo, N. Meireles Da Costa, B. Pontes, F. Leite de Oliveira, M. Lohan Codeço, L. F. Ribeiro Pinto, L. E. Nasciutti"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC7072790/"
    license: "CC-BY-4.0"
    note: "Cells 2020. Lysyl oxidase cross-links between collagen molecules; zinc-dependent matrix metalloproteinases; laminins and collagen IV in basement membranes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Much of an animal's body lies outside its cells. Cartilage, tendon and the deep layer of the skin are mostly material that cells have made, exported and organised around themselves: the **extracellular matrix**. The picture to keep in mind is a building that its inhabitants never stop altering. It carries loads, it separates rooms, and its state tells the inhabitants what to do next.

[Connective tissue](../../anatomy/tissues/connective-tissue.md) describes how fibres and gel are arranged in different tissues. This page asks how cells build the matrix, why the gel resists squeezing, and how cells read what surrounds them.

## Collagen: made inside, assembled outside

A fibroblast has a problem: a collagen fibre may be far longer than the cell that makes it. The solution is to export small parts that assemble only when they are outside.

1. Ribosomes on the endoplasmic reticulum make chains in which every third amino acid of the long central part is glycine, the smallest one. No larger side chain would fit at the centre of a triple helix.
2. Some prolines and lysines receive a hydroxyl group. The enzymes need vitamin C to stay active, and hydroxyproline stabilises the helix at body temperature.
3. Three chains wind together into **procollagen**, whose loose ends prevent it from forming fibrils too early.
4. After secretion, enzymes cut off most of these ends. The molecules, now about $300\unit{nm}$ long, line up into **fibrils**.
5. The enzyme lysyl oxidase modifies certain lysines, and covalent **cross-links** form between neighbouring molecules.

This order explains the pattern of some disorders. Without vitamin C step 2 fails, and new collagen is unstable. This is scurvy, and tissues that replace their collagen quickly suffer first.

Vertebrates have more than twenty types of collagen, and not all form ropes. Type I makes the strong fibrils of tendon and bone, type II those of cartilage. Type IV builds flat networks instead.

## Elastin: recoil

**Elastin** is the main protein of elastic fibres, which can be stretched to about one and a half times their length and then return. Its chains are cross-linked but largely disordered. Stretching makes them straighter, which reduces the number of shapes they can take; the return to disorder pulls them back, much as in rubber. Arteries and lungs, which are stretched at every beat or breath, are rich in it. Collagen fibres running alongside set a limit to the stretch. Most human elastin is laid down early in life and replaced very slowly, so damage to it tends to last.

## Proteoglycans: a pressure made of ions

**Proteoglycans** are proteins carrying long chains of sugars called glycosaminoglycans. Most of these chains bear many negative charges, from sulfate and carboxylate groups. One further chain, **hyaluronan**, has no protein core and no sulfate, but is very long; in cartilage many molecules of the proteoglycan aggrecan attach along it.

The charges cannot leave, and this makes the gel swell. Suppose it contains fixed negative charge at concentration $c_F$ and is in contact with a salt solution of concentration $c$. Let $c_+$ and $c_-$ be the concentrations of small positive and negative ions inside. Two conditions hold:

$$
c_+ = c_- + c_F \quad\text{(electroneutrality)}, \qquad c_+ c_- = c^2 \quad\text{(Donnan equilibrium)}.
$$

The second says that salt is in equilibrium between gel and solution, treated as ideal. Substituting the first into the second gives $c_-^2 + c_F c_- - c^2 = 0$, whose positive root is

$$
c_- = \frac{-c_F + \sqrt{c_F^2 + 4c^2}}{2}, \qquad c_+ = \frac{c_F + \sqrt{c_F^2 + 4c^2}}{2}.
$$

The sum is $c_+ + c_- = \sqrt{c_F^2 + 4c^2}$, while the solution outside contains $2c$. The excess of ions draws water in, with an osmotic pressure

$$
\Pi = RT\left(\sqrt{c_F^2 + 4c^2} - 2c\right).
$$

**Checks.** With no fixed charge, $c_F = 0$ and $\Pi = 0$. For small charge, $c_F \ll c$, expanding the root gives $\Pi \approx RT\,c_F^2/(4c)$: doubling the charge multiplies the pressure by four, and extra salt outside weakens it. The units are right, since $\mathrm{J/mol}\times\mathrm{mol/m^3} = \mathrm{J/m^3} = \mathrm{Pa}$.

![Left, cells of an epithelium stand on a thin basement membrane, held by integrins; below lie thick collagen fibres, a thin wavy elastic fibre and brush-like proteoglycans. Right, computed swelling pressure against fixed charge in 0.15 mol/L salt: it starts flat, bends upward and passes 156 kPa at 0.20 mol/L and 233 kPa at 0.25 mol/L.](../../../figures/cell-biology/cells-in-tissues/matrix-layers-and-swelling-pressure.svg)

## Worked example: squeezing cartilage

Take a cartilage-like gel with $c_F = 0.20\unit{mol/L}$, in a salt solution of $0.15\unit{mol/L}$ at $310\unit{K}$. These are round values of a realistic size. Then $\sqrt{0.20^2 + 0.30^2} = 0.3606\unit{mol/L}$, the excess is $0.0606\unit{mol/L}$, or $60.6\unit{mol/m^3}$, and

$$
\Pi = 8.314 \times 310 \times 60.6 \approx 1.56\times10^5\unit{Pa} = 156\unit{kPa},
$$

about one and a half atmospheres. At rest the gel does not burst, because the collagen network around it is stretched until its tension balances this pressure.

Now a load presses out one fifth of the water. The charges stay behind, so $c_F$ rises to $0.20/0.80 = 0.25\unit{mol/L}$ and $\Pi$ to $233\unit{kPa}$, half as much again. The more the tissue is squeezed, the harder it pushes back; when the load goes, water returns. The two materials need each other: the gel alone would swell and disperse, and the fibres alone would fold up. When loading is rapid there is a further effect: water cannot leave quickly, and its own pressure carries much of the load.

## Basement membranes

Under epithelia, and around muscle and fat cells, lies a thin sheet often about $0.1\unit{\mu m}$ thick, the **basement membrane**. Despite the name it is not a lipid membrane. It has two linked networks: one of **laminin**, a cross-shaped protein that cells bind through integrins, and one of type IV collagen, which gives strength. Proteoglycans fill the mesh.

The sheet fastens the epithelium to the tissue below. It also tells the cells which side is their base, and hinders most cells from crossing. In the glomerulus of the kidney it forms part of the filter between blood and urine. Carcinoma cells become invasive when they cross it.

## The matrix as a signal

Cells hold the matrix through [integrins](cell-adhesion-and-junctions.md), often by way of adaptor proteins such as **fibronectin**, which binds both integrins and collagen. Three kinds of information pass this way.

- **Presence and composition.** Occupied integrins activate kinases inside the cell. Many normal cells that lose their hold stop dividing or die.
- **Stiffness.** A cell pulls on its surroundings with actin and myosin. If the matrix yields, little tension builds up; if it is stiff, tension rises, buried sites in proteins such as talin are exposed, and the adhesion grows. The resulting signals reach the nucleus and alter which genes are active. In culture, the stiffness of the support alone can shift the way some stem cells differentiate.
- **Stored messages.** Many growth factors bind to matrix proteoglycans. They can be released later, when the matrix is cut.

## Turnover

The cutting is done largely by **matrix metalloproteinases**, enzymes with a zinc ion in the active site, which are held in check by inhibitors. Growth and wound healing need both removal and new synthesis. When synthesis wins for a long time, collagen accumulates: this is **fibrosis**. It can sustain itself, because stiff matrix stimulates fibroblasts to make more. When removal wins, as in osteoarthritis, cartilage loses proteoglycans, and with them the swelling pressure computed above.

## Common mistakes and limits

- **"The matrix is inert packing."** It is made, read and remodelled by cells.
- **"Proteoglycans resist squeezing because they are hard."** They are soft; the resistance comes from ions and water held by fixed charge.
- **"Basement membrane and cell membrane are similar."** One is a protein sheet outside the cell, the other a lipid bilayer.
- **"Only animals have a matrix."** Plants, fungi and many bacteria surround their cells too, with other materials, such as cellulose in plant cell walls.
- The Donnan formula treats ions as ideal and charge as evenly spread. Real chains also repel one another at short distance, and real ions deviate from ideality, so the numbers give a size, not a prediction.

## Connections

This page adds molecules and mechanics to [connective tissue](../../anatomy/tissues/connective-tissue.md), and supplies the outer partner of the integrins of [cell adhesion and junctions](cell-adhesion-and-junctions.md). *Cell crawling* uses the matrix as the ground on which cells move. *Kinase cascades* follows signals like those of integrins inside the cell, and *Stem cells* describes niches of which the matrix is a part.
