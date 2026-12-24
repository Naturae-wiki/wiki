---
id: microbiology/bacteria/bacterial-cell-wall
title: "Gram-positive and gram-negative cell walls"
summary: "The peptidoglycan cell wall and the two main architectures, a thick single layer or a thin layer under an outer membrane with lipopolysaccharide."
prerequisites: [microbiology/bacteria/bacterial-cell-structure]
tags: [microbiology, bacteria, peptidoglycan, outer-membrane, lipopolysaccharide, turgor, gram-positive, gram-negative]
references:
  - title: "Peptidoglycan"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Peptidoglycan"
    license: "CC-BY-SA-4.0"
    note: "NAG and NAM strands, stem peptides, cross-links by DD-transpeptidases, thickness 20-80 nm and 7-8 nm, share of dry weight, lipid I and II, lysozyme, Mycoplasma and archaea."
  - title: "Bacterial cell structure"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bacterial_cell_structure"
    license: "CC-BY-SA-4.0"
    note: "Teichoic acids, porins, periplasm, negative surface charge, 2 nm particles passing peptidoglycan, protoplasts and spheroplasts, lysozyme-resistant S. aureus wall."
  - title: "Antimicrobial Peptides Targeting Gram-Positive Bacteria"
    author: "N. Malanovic, K. Lohner"
    url: "https://doi.org/10.3390/ph9030059"
    license: "CC-BY-4.0"
    note: "Section 3: many-layered wall of about 40-80 nm, wall and lipoteichoic acids, five-glycine bridge of S. aureus, lipid II, vancomycin, mycolic-acid layer of mycobacteria."
  - title: "Current Progress in the Structural and Biochemical Characterization of Proteins Involved in the Assembly of Lipopolysaccharide"
    author: "T. E. Bohl, H. Aihara"
    url: "https://doi.org/10.1155/2018/5319146"
    license: "CC-BY-4.0"
    note: "Asymmetric outer membrane; lipid A, core and O antigen; barrier to hydrophobic toxins, bile salts and antibiotics; lipid A as endotoxin acting on Toll-like receptor 4."
aliases: [parete batterica, parete dei batteri gram-positivi e gram-negativi, peptidoglicano]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A bacterium lives under pressure. Its cytoplasm is packed with dissolved molecules, far more concentrated than the water around it, so water keeps flowing in and pushes outwards on the membrane. A lipid membrane alone would tear. The **cell wall** is the answer: a strong net, wrapped around the whole cell, that takes the load while letting small molecules through. Think of the inner tube and the outer casing of a bicycle tyre: the tube holds the air, the casing keeps the tube from bursting.

Bacteria build the net in two main ways. In **gram-positive** cells it is thick and lies on the outside. In **gram-negative** cells it is thin and lies between two membranes, the outer of which is an additional barrier. The names come from a staining method, but what matters here is the architecture. It decides how a cell reacts to antibiotics, detergents and the immune system.

## Peptidoglycan: one giant molecule

The net is made of **peptidoglycan**, also called murein, a substance found almost only in bacteria. (The chloroplasts of a few algae, which descend from bacteria, still have a layer of it.)

- **Sugar strands.** Two sugars alternate along each strand: *N*-acetylglucosamine (**NAG**) and *N*-acetylmuramic acid (**NAM**), joined by β-1,4 bonds.
- **Stem peptides.** Each NAM carries a short chain of amino acids. In *E. coli* the order is L-alanine, D-glutamic acid, *meso*-diaminopimelic acid, D-alanine. D-amino acids are mirror images of those used in ordinary proteins.
- **Cross-links.** Stems on neighbouring strands are bonded to each other, directly in *E. coli*, or through a bridge of five glycines in *Staphylococcus aureus*.

Since strands are linked in both directions, the wall is in effect one bag-shaped molecule, the **sacculus**, as large as the cell.

**How it is made.** The building block is assembled in the cytoplasm and attached to a lipid carrier in the membrane, giving **lipid II**, which is flipped to the outer face. There, one enzyme activity adds the block to a growing sugar strand (transglycosylation), and another joins its peptide to a neighbour (**transpeptidation**). The enzymes that make the cross-links are the **penicillin-binding proteins**, named after the drug that blocks them.

![Top: cross-sections of the two envelopes, not to scale. The gram-positive envelope has a cytoplasmic membrane under a thick, many-layered peptidoglycan wall of 20 to 80 nanometres, crossed by wall teichoic acids and by lipoteichoic acids anchored in the membrane. The gram-negative envelope has a cytoplasmic membrane, a periplasm with one thin peptidoglycan layer, and an outer membrane with phospholipids inside, lipopolysaccharide outside, and porin channels. Bottom: two strands of alternating NAG and NAM joined by a peptide cross-link, which penicillins prevent; lysozyme cuts the bond between the sugars.](../../../figures/microbiology/bacteria/gram-envelopes.svg)

## The two architectures

**Gram-positive.** Many layers of peptidoglycan form a wall about $20$ to $80\unit{nm}$ thick (sources differ on the lower end); peptidoglycan makes up roughly $40$ to $90\,\%$ of its dry weight. Through it run **teichoic acids**, long chains of glycerol phosphate or ribitol phosphate. Some are bonded to NAM (**wall teichoic acids**); others are anchored in the cytoplasmic membrane by a lipid (**lipoteichoic acids**). Their phosphate groups give the surface a negative charge. There is no outer membrane.

**Gram-negative.** The peptidoglycan is only a few nanometres thick and accounts for about $10\,\%$ of the dry weight. It lies in the **periplasm**, a gel-like space between the two membranes that is rich in binding proteins and enzymes. Outside comes the **outer membrane**, a bilayer with two different faces: ordinary phospholipids in the inner leaflet, and **lipopolysaccharide** (LPS) in the outer one. LPS has three parts:

1. **lipid A**, the anchor in the membrane, which is also **endotoxin**: it stimulates Toll-like receptor 4 on host cells, and in a severe infection the reaction to it can contribute to shock;
2. the **core** oligosaccharide;
3. the **O antigen**, a repeated sugar unit that varies between strains and is used to tell them apart.

The LPS layer slows the passage of hydrophobic molecules, such as bile salts, detergents and many antibiotics, which would otherwise dissolve their way through a membrane. Small water-soluble nutrients enter through **porins**, protein channels filled with water.

| Feature | Gram-positive | Gram-negative |
|---|---|---|
| Peptidoglycan | thick, many layers | thin |
| Teichoic acids | usually present | absent |
| Outer membrane, LPS, porins | absent | present |
| Periplasm between two membranes | no | yes |

## Worked example: the load on the wall

How hard does the wall work? Model a rod as a cylinder of radius $r$, with a wall of thickness $t$ much smaller than $r$ and an excess internal pressure $p$, the **turgor**. Let $\sigma$ be the stress, the force per unit area of wall.

*Around the cylinder.* Cut a length $L$ in half along its axis. The pressure pushes the halves apart with a force $p \times 2rL$, and the wall holds them together along two cut edges, each of area $tL$:

$$
2\,\sigma_\text{hoop}\,tL = 2prL \quad\Longrightarrow\quad \sigma_\text{hoop} = \frac{pr}{t}.
$$

*Along the cylinder.* Cut across the axis. The force on the end is $p\,\pi r^2$ and the cut wall has area $2\pi r t$:

$$
\sigma_\text{axial}\,2\pi r t = p\,\pi r^2 \quad\Longrightarrow\quad \sigma_\text{axial} = \frac{pr}{2t}.
$$

For *E. coli*, take $r = 0.35\unit{\mu m}$, a hydrated wall of $t = 6\unit{nm}$, as measured by atomic force microscopy, and a turgor of $3\unit{atm} \approx 3.0\times10^{5}\unit{Pa}$:

$$
\sigma_\text{hoop} = \frac{(3.0\times10^{5}\unit{Pa})(0.35\times10^{-6}\unit{m})}{6\times10^{-9}\unit{m}} \approx 1.8\times10^{7}\unit{Pa},
$$

and half as much, $0.9\times10^{7}\unit{Pa}$, along the axis. The pull is twice as strong around the cell as along it.

**Could the membrane do it alone?** The force per unit length is $pr \approx 0.11\unit{N/m}$. In computer simulations lipid bilayers ruptured at about $0.09\unit{N/m}$, so a bare membrane would be beyond its limit.

**What thickness buys.** With the same $r$ and $p$, a gram-positive wall of $40\unit{nm}$ would carry $6.7$ times less stress; equally, at the same stress it could hold $6.7$ times the pressure.

**Checks.** Pressure times length divided by length is a pressure, as it should be. As $t \to 0$ the stress grows without limit: a wall that is thinned must fail. The model can also be tested. The same microscopy study found an elastic modulus of $2.5\times10^{7}\unit{Pa}$ for the hydrated wall. One extra atmosphere adds an axial stress of $pr/2t \approx 3.0\times10^{6}\unit{Pa}$, so the predicted stretch is $3.0/25 \approx 12\,\%$, which is the figure the authors give for the widening of the gaps between strands. The weak point is the turgor itself: published estimates for *E. coli* range from $0.3$ to $5\unit{atm}$, and all the stresses scale with it. At low turgor the outer membrane also carries a good part of the load.

## Attacking the wall

- **Penicillins and cephalosporins** bind the penicillin-binding proteins, so new cross-links are not made. The growing cell weakens and may burst. Human cells have no peptidoglycan, which explains the selectivity of these drugs.
- **Vancomycin**, a bulky molecule, binds the wall precursor instead of the enzyme and gets in the way of the next steps. An intact outer membrane largely keeps it out, one reason why it acts on gram-positive bacteria; an *E. coli* mutant with altered lipid A was more sensitive to it when grown in the cold.
- **Lysozyme**, an enzyme in tears, cuts the bond between NAM and NAG. It works better on exposed gram-positive walls, though *S. aureus* resists it by modifying its NAM.

A gram-positive cell stripped of its wall is a **protoplast**; a gram-negative one, which keeps its outer membrane, is a **spheroplast**. In a solution as concentrated as the cytoplasm both survive as spheres. In plain water they burst. That experiment shows that the wall supplies strength and shape, while life itself needs only the membrane.

## Common mistakes and limits

- **"Gram-negative means no wall."** The wall is there, only thin.
- **"Peptidoglycan is the permeability barrier."** Particles of about $2\unit{nm}$ pass through it. The barriers are the membranes.
- **"Endotoxin is secreted."** It is part of the outer membrane, released mainly when cells break up or shed membrane.
- **"Every bacterium is one or the other."** Mycoplasmas have no wall. Mycobacteria have peptidoglycan covered by a waxy layer of mycolic acids and stain poorly. Archaea have no true peptidoglycan.
- **"A gram-positive stain proves a gram-positive structure."** Stain and structure usually agree, but there are exceptions.

## Place in the wiki

This page expands one part of [bacterial cell structure](bacterial-cell-structure.md). The *Gram stain and microscopy* page explains how the two walls give two colours, *Mechanisms of antimicrobial resistance* how bacteria protect the wall-building enzymes or keep drugs out, and *Bacterial toxins* what endotoxin does in the body.
