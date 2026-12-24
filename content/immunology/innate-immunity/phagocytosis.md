---
id: immunology/innate-immunity/phagocytosis
title: "Phagocytosis"
summary: "How neutrophils and macrophages engulf microbes and kill them inside phagolysosomes with enzymes and reactive oxygen species."
prerequisites: [immunology/innate-immunity/immune-cell-lineages, immunology/innate-immunity/pattern-recognition-receptors]
tags: [immunology, innate-immunity, phagocytosis, macrophages, neutrophils, opsonins, phagolysosome]
aliases: [fagocitosi, fagociti, fagolisosoma]
references:
  - title: "Phagocytosis: A Fundamental Process in Immunity"
    author: "C. Rosales, E. Uribe-Querol"
    url: "https://doi.org/10.1155/2017/9042851"
    license: "CC-BY-4.0"
    note: "Size limit, receptors and opsonins, signals, cup, stages of maturation with pH, killing, dead cells, CD47, Metchnikoff."
  - title: "The Impact of Hypoxia on the Host-Pathogen Interaction between Neutrophils and Staphylococcus aureus"
    author: "N. H. Hajdamowicz, R. C. Hull, S. J. Foster, A. M. Condliffe"
    url: "https://doi.org/10.3390/ijms20225561"
    license: "CC-BY-4.0"
    note: "Granules and NADPH oxidase in neutrophils, chronic granulomatous disease, protein A and other evasion factors, need for oxygen."
  - title: "Host Cell Death and Modulation of Immune Response against Mycobacterium tuberculosis Infection"
    author: "A. Vu, I. Glassman, G. Campbell, S. Yeganyan, J. Nguyen, A. Shin, V. Venketaraman"
    url: "https://doi.org/10.3390/ijms25116255"
    license: "CC-BY-4.0"
    note: "Mycobacterium tuberculosis hinders phagosome maturation; interferon gamma promotes maturation and activates macrophages."
  - title: "Antimicrobial Activity Versus Virulence Potential of Hyaluronic Acid: Balancing Advantages and Disadvantages"
    author: "K. Korzekwa, K. Sobolewski, M. Wiciejowska, D. Augustyniak"
    url: "https://doi.org/10.3390/ijms262311549"
    license: "CC-BY-4.0"
    note: "Capsules reduce phagocytosis; in group A streptococci, less complement C3 on bacteria with more capsule."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An amoeba eats by flowing around its food and digesting it in a bubble inside its body. Some of our own cells have kept this skill and use it for defence. They wrap a microbe in a piece of their surface membrane, pull it inside, and turn the bubble into a small chamber of acid, enzymes and oxidants. This is **phagocytosis**, "cell eating".

The picture to keep in mind is a bag turned outside in. The microbe is inside the cell's outline, yet it does not lie free in the cytosol: a membrane surrounds it, unless the microbe manages to break out. The cell can therefore use poisons there that would harm it anywhere else.

## Who eats, and what

Phagocytosis is the uptake of particles larger than about $0.5\unit{\mu m}$ by a process driven by actin. Smaller things enter by other kinds of endocytosis.

The **professional phagocytes** do it with high efficiency. Among the [cells of the immune system](immune-cell-lineages.md) they are above all:

- **neutrophils**, which come from the blood in large numbers and live for a short time;
- **macrophages**, which live in the tissues, and the **monocytes** from which some of them derive;
- **dendritic cells**, which eat mainly in order to show pieces of the prey to T cells.

Fibroblasts, epithelium and endothelium can take up dead cells, but with low efficiency.

## Step 1: recognition

A phagocyte must grip its target and leave healthy cells alone. It has two ways.

**Directly.** Some receptors bind molecules of the microbe itself. **Dectin-1** binds glucans of fungal walls, and the **mannose receptor** binds sugars rich in mannose.

**Through a label.** Host proteins called **opsonins** stick to the microbe, and the phagocyte has receptors for them. The two best studied are the antibody **IgG**, held by **Fc receptors**, and fragments of [complement](complement-system.md), C3b and iC3b, held by **complement receptors**. With opsonins a few kinds of receptor suffice for a huge variety of targets, including those whose own surface offers no grip. In this way an antibody, a product of adaptive immunity, directs an innate cell.

[Toll-like receptors](pattern-recognition-receptors.md) are not phagocytic receptors. They sound the alarm and put the cell in a state in which it eats better.

## Step 2: engulfment

1. Many receptors bind neighbouring ligands on the particle and gather in clusters. One bond is not enough.
2. The cluster starts a chain of enzymes on the inner side of the membrane.
3. Actin filaments grow and push the membrane outwards around the particle, forming a **phagocytic cup**. New receptors meet new ligands as the rim advances, so that the membrane closes like a zip.
4. Actin is dismantled at the base, the rims fuse, and a **phagosome** separates from the surface. For small particles this takes a few minutes.

Inhibitory receptors oppose these signals. Many of our cells carry **CD47**, which binds a receptor on the phagocyte and says "do not eat me". The decision depends on the balance.

## Step 3: maturation

A new phagosome is almost harmless. It becomes dangerous by fusing in turn with early endosomes, late endosomes and lysosomes, while proton pumps in its membrane acidify the inside.

| Stage | pH, approximate | What is added |
|---|---|---|
| early phagosome | 6.1 to 6.5 | proton pumps begin to accumulate |
| late phagosome | 5.5 to 6.0 | more pumps, first proteases |
| **phagolysosome** | down to 4.5 | lysosomal enzymes: proteases, lysozyme, lipases |

These figures describe the general scheme, which fits macrophages best. In neutrophils, ready-made granules fuse with the phagosome, whose content has been measured to be [unusually alkaline](https://doi.org/10.3791/55107) in comparison with other phagocytes.

![Top: five steps in a phagocyte. 1, binding: opsonins on a microbe are held by receptors in the cell membrane. 2, engulfment: actin pushes the membrane round the microbe. 3, early phagosome, pH 6.1 to 6.5. 4, late phagosome, pH 5.5 to 6.0. Lysosomes then fuse with it. 5, phagolysosome, pH down to 4.5, in which enzymes and oxidants digest the microbe. Bottom: a capsule hinders recognition at step 1; protein A of Staphylococcus aureus holds IgG by the wrong end at step 1; Mycobacterium tuberculosis hinders maturation between steps 3 and 5; Listeria monocytogenes opens the phagosome before step 5 and escapes.](../../../figures/immunology/innate-immunity/phagosome-maturation.svg)

## Step 4: killing and afterwards

Several weapons act together in the closed space:

- **Reactive oxygen species.** The enzyme **NADPH oxidase**, in the phagosome membrane, passes electrons to oxygen and makes superoxide. This becomes hydrogen peroxide, from which **myeloperoxidase**, abundant in neutrophils, makes hypochlorous acid.
- **Enzymes** that cut walls, proteins and lipids.
- **Acid**, mainly in macrophages, which hinders microbes and suits the lysosomal enzymes.
- **Starvation.** Lactoferrin binds the iron that bacteria need.

In people with **chronic granulomatous disease** NADPH oxidase works poorly or not at all. Their neutrophils swallow *Staphylococcus aureus* but fail to kill it well, and they have severe infections with certain bacteria and fungi. Eating and killing are therefore separate steps. The chemistry and the inherited defects are treated in *leukocyte recruitment and phagocytosis*.

The debris has a use. Macrophages and dendritic cells load peptides from it onto MHC class II molecules and show them to helper T cells, as [antigen processing and presentation](../antigen-presentation/antigen-processing-and-presentation.md) explains. T cells that recognise them can answer with interferon gamma, which speeds up maturation of the phagosome and makes the macrophage a better killer.

## Worked example: can a cell swallow something bigger than itself?

[Cannon and Swanson](https://doi.org/10.1242/jcs.101.4.907) gave plastic beads to mouse macrophages with a mean diameter of $13.8\unit{\mu m}$. Coated with IgG, beads more than $20\unit{\mu m}$ wide were ingested. How much membrane does a bead of $20\unit{\mu m}$ need? A sphere of diameter $d$ has area $\pi d^2$ and volume $\pi d^3/6$.

- The cell, as a smooth sphere: $\pi \times 13.8^2 = 598\unit{\mu m^2}$.
- The phagosome round the bead: $\pi \times 20^2 = 1257\unit{\mu m^2}$, already 2.1 times as much.
- The outer surface afterwards. Volumes add, so the new diameter is $(13.8^3 + 20^3)^{1/3} = 22.0\unit{\mu m}$ and the area $1519\unit{\mu m^2}$.

In total about $2780\unit{\mu m^2}$ are needed, or 4.6 times the smooth sphere. Membrane can hardly stretch, so the extra must come from elsewhere: the surface of a resting cell is folded, and vesicles from inside fuse with it.

![To scale. A macrophage 13.8 micrometres wide and a bead of 20 micrometres coated with IgG become one cell 22 micrometres wide with the bead inside. Areas of smooth spheres: cell before, 598 square micrometres; phagosome around the bead, 1257; phagosome plus cell surface afterwards, 1257 plus 1519, about 2780, or 4.6 times the cell before.](../../../figures/immunology/innate-immunity/phagocytosis-membrane-budget.svg)

**Check with small prey.** A bacterium $1\unit{\mu m}$ wide needs only $\pi \times 1^2 = 3.1\unit{\mu m^2}$, so $598\unit{\mu m^2}$ would wrap about 190 of them. Ordinary bacteria are cheap to swallow. The authors found that the limit is set by the available membrane and not by the number of Fc receptors. Parasitic worms are far beyond it, and other cells attack them from outside.

## How microbes avoid it

- **Not being gripped.** A capsule hinders recognition; in group A streptococci, more capsule goes with less complement on the surface. *Staphylococcus aureus* has **protein A**, which binds IgG by its Fc part, the end that the phagocyte needs.
- **Stopping maturation.** *Mycobacterium tuberculosis* hinders the formation of the phagolysosome and can multiply inside macrophages.
- **Breaking out.** *Listeria monocytogenes* makes [listeriolysin O](https://doi.org/10.1111/cmi.12988), a pore-forming protein that works best at about pH 5.5. The acid of the phagosome thus favours the escape.
- **Resisting.** *S. aureus* makes enzymes and a pigment that neutralise oxidants.

## Misconceptions and limits

- *"Swallowed means dead."* The examples above show otherwise.
- *"Phagocytes eat only microbes."* They clear very many dying cells every day. A cell in [apoptosis](../../pathology/cell-injury/apoptosis.md) exposes the lipid phosphatidylserine, an "eat me" signal, and is usually removed without inflammation.
- *"All phagocytosis looks the same."* The zip describes Fc receptors best. Particles coated with complement were long said to sink into the cell without a cup, a view that newer microscopy has questioned.
- **Limits.** Most details come from cultured cells, often from mice, fed with coated beads or red cells. The calculation takes a cell of average size (the cells varied, $13.8 \pm 2.3\unit{\mu m}$), treats it as a smooth sphere and says nothing about speed: beads wider than $15\unit{\mu m}$ took 30 minutes.

## Place in the wiki

Élie Metchnikoff recognised the importance of the process in the 1880s, when he saw cells of starfish larvae gather around thorns he had inserted. This page follows [pattern recognition](pattern-recognition-receptors.md), which gives the alarm. *Leukocyte recruitment and phagocytosis* describes how neutrophils reach the site, [the complement system](complement-system.md) and *antibodies* supply the opsonins, and [cytokines](cytokines.md) carry the news to other cells.
