---
id: zoology/animal-diversity/nematodes
title: "Nematodes"
summary: "Roundworms with a pressurised body and a cuticle that is moulted, found almost everywhere, and the model species C. elegans."
prerequisites: [zoology/animal-diversity/animal-body-plans]
tags: [zoology, animal-diversity, nematodes, model-organisms, hydrostatic-skeleton]
aliases: [nematodi, vermi cilindrici]
references:
  - title: "Biology 2e, Superphylum Ecdysozoa: Nematodes and Tardigrades"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66398/index.cnxml"
    license: "CC-BY-4.0"
    note: "Body plan, cuticle, longitudinal muscle, nerve cords, larval stages and dauer, eutely, 959 cells, 28,000 described species of which 16,000 parasitic."
  - title: "C. elegans outside the Petri dish"
    author: "L. Frézal, M.-A. Félix"
    url: "https://doi.org/10.7554/eLife.05849"
    license: "CC-BY-4.0"
    note: "Rotting fruit and stems as habitat, up to 10,000 worms, dauer transport, selfing, male frequency, first sequenced animal genome."
  - title: "Determining the biomechanics of touch sensation in C. elegans"
    author: "M. Elmi, V. M. Pawar, M. Shaw, D. Wong, H. Zhan, M. A. Srinivasan"
    url: "https://doi.org/10.1038/s41598-017-12190-0"
    license: "CC-BY-4.0"
    note: "Internal pressure up to 30 kPa in nematodes such as Ascaris; in a model of C. elegans, pressure had little effect on indentation of the body."
  - title: "Nematode"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nematode"
    license: "CC-BY-SA-4.0"
    note: "Abundance in topsoil (4.4e20), deep habitats, collagenous cuticle, muscle projections to the nerve cords, amoeboid sperm, no motile cilia, Nematomorpha as sister group."
  - title: "Caenorhabditis elegans"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Caenorhabditis_elegans"
    license: "CC-BY-SA-4.0"
    note: "959 somatic cells, 302 neurons, 131 programmed deaths, about 300 self-progeny. Its 1963 date is for Brenner's proposal, which named C. briggsae (Félix 2008, doi 10.1186/jbiol97)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Picture a garden hose, closed at both ends and filled under pressure. It is round, it is firm, and it springs back when bent. Now line it with muscles that run only lengthwise, add a second tube inside for the gut, and close the space between with fluid. That is, in outline, a nematode or roundworm. The plan is so uniform that a soil species one millimetre long and a parasite as long as a pencil look much alike, and it has been extraordinarily successful.

## Almost everywhere

About 28,000 species have been described, more than half of them parasites; parasites of people, crops and livestock have been studied most. The true number is unknown: estimates run from tens of thousands to over a million. Individuals are easier to grasp. One estimate for the topsoil of the whole Earth is $4.4 \times 10^{20}$ worms, about $80\%$ of all individual animals on land. Nematodes also live in marine and freshwater sediments, in plants and animals, and in rock fractures kilometres deep in mines. Most are aquatic in a practical sense: even in soil they move in films of water.

## The body, from outside to inside

In the terms of [animal body plans](animal-body-plans.md), nematodes are bilaterally symmetrical protostomes with three germ layers, without segments.

1. **Cuticle.** A tough, flexible layer built largely of collagen, secreted by the epidermis. It also lines the mouth, pharynx and rectum.
2. **Epidermis.** Thin, often a syncytium (one cell mass with many nuclei), thickened into cords that run along the body.
3. **Muscle.** Longitudinal fibres only, in bands. There is no circular muscle in the body wall. Oddly, the muscle cells send projections *to* the nerve cords, instead of receiving long branches from the nerves.
4. **Body cavity.** Filled with fluid and lined by mesoderm only on the outer side, hence the traditional name *pseudocoelom*.
5. **Gut.** A complete tube. A muscular pharynx pumps food in against the pressure of the body, which would otherwise squeeze the gut flat.

There are no specialised organs for respiration or circulation: in a thin body, diffusion and the movement of the fluid are enough. The sperm crawl like amoebae and have no flagellum, and moving cilia are absent throughout the body.

## Why pressure and a cuticle make a skeleton

![Left: schematic cross-section of a nematode. A thick cuticle surrounds a thin epidermis, which bulges inwards as four cords; four blocks of longitudinal muscle, M, send arms to the dorsal and ventral nerve cords; a fluid-filled cavity, C, surrounds the gut. Right: the volume that a cylinder wrapped in crossed inextensible fibres can hold, against the angle of the fibres to the long axis. It is greatest at 54.7 degrees and falls on both sides. At 75 degrees, the example in the text, shortening the body moves further down the slope.](../../../figures/zoology/animal-diversity/nematode-section-and-fibre-angle.svg)

A muscle can pull but not push, so something must stretch it again. Many worms use circular muscles for this. Nematodes have none, and rely on the cuticle and the fluid.

**Stresses in the wall.** Let $p$ be the excess pressure in a cylinder of radius $r$ and wall thickness $t \ll r$. Cut it across: the pressure pushes on the area $\pi r^2$ and is balanced by an axial stress in a ring of area $2\pi r t$. Cut a length $\ell$ in half lengthwise: the pressure pushes on $2r\ell$ and is balanced by a circumferential stress in two strips of area $t\ell$. So

$$
\sigma_\text{axial} = \frac{p\,\pi r^2}{2\pi r t} = \frac{pr}{2t},
\qquad
\sigma_\text{hoop} = \frac{p\,2r\ell}{2t\ell} = \frac{pr}{t} .
$$

The wall is loaded twice as much around the body as along it. Pressures up to $30\unit{kPa}$ are reported for large nematodes such as *Ascaris*. With illustrative values $p = 10\unit{kPa}$, $r = 2.0\unit{mm}$ and $t = 0.080\unit{mm}$, the hoop stress is $250\unit{kPa}$ and the axial stress $125\unit{kPa}$.

**Crossed fibres.** The cuticle of *Ascaris* contains layers of fibres wound in left- and right-handed spirals. Consider one turn of a fibre that cannot stretch, of length $L$, at angle $\alpha$ to the long axis. It spans a body length $L\cos\alpha$ and a circumference $2\pi r = L\sin\alpha$, so it encloses

$$
V = \pi r^2 \, L\cos\alpha = \frac{L^3}{4\pi}\,\sin^2\alpha\,\cos\alpha .
$$

The derivative vanishes where $2\sin\alpha\cos^2\alpha = \sin^3\alpha$, that is $\tan^2\alpha = 2$ and $\alpha = 54.7^\circ$. There the volume is greatest.

Suppose instead that the fibres are steeper, say $\alpha = 75^\circ$. If the muscles shorten the body by $5\%$, $\cos\alpha$ falls by $5\%$, the angle becomes $75.8^\circ$ and the volume available falls by $4.3\%$. But the contents are mostly water and hardly compress. The pressure rises, the wall is strained, and when the muscles relax the body is pushed back to its length. The cuticle and the fluid do the work of the missing circular muscles. **Check:** below $54.7^\circ$ the sign reverses. Shortening would then increase the available volume, and pressure would help the muscles instead of opposing them. In this model, a worm with longitudinal muscle only needs steep fibres.

Muscles on one side contract while those opposite are stretched, so the body bends in waves in the dorsoventral plane. Lying on its side, the worm slides along its own S-shaped track. It cannot shorten and thicken in rings as an earthworm does.

The hose has limits as a model. In a mechanical model of *C. elegans*, less than a tenth of a millimetre thick, changing the internal pressure hardly affected how the body yields to a touch; the measurements were explained by the stiffness of the tissues, outer layers and core together.

## Growth and moulting

A cuticle allows only limited growth, so nematodes moult four times: each time a new cuticle forms beneath the old one, which is then shed. The stages between hatching and adulthood are called L1 to L4. Unlike the hard plates of an arthropod, the nematode cuticle can also enlarge between moults, and some species, large parasites among them, go on growing after the last one. Moulting is shared with arthropods and a few smaller phyla. Together with molecular data it supports a single branch, the **Ecdysozoa**, in which the closest relatives of nematodes are the horsehair worms (Nematomorpha).

## *Caenorhabditis elegans*

In 1963 Sydney Brenner proposed to study a small nematode in the laboratory; he first had a close relative in mind and settled on this species soon afterwards. It is about $1\unit{mm}$ long, transparent, eats bacteria and goes from egg to adult in about three days. Its genome was the first of any animal to be sequenced.

- **A countable body.** Development follows nearly the same sequence of divisions in each individual, a condition called **eutely**. The adult hermaphrodite has $959$ somatic cells (strictly nuclei, because some cells fuse), of which $302$ are neurons: $302/959 = 31\%$. A further $131$ cells are formed and then die on schedule, so $959 + 131 = 1090$ are produced. That regular loss made the worm a key system for studying programmed cell death.
- **Selfing.** Most individuals are hermaphrodites (XX) that make some 200 to 300 sperm and then switch to eggs. Males (X0) are rare, of the order of one in a thousand in the laboratory. They arise when the X chromosomes fail to separate at meiosis, and make up half the offspring of a mating with a male. Selfing halves heterozygosity in each generation, so after ten generations $2^{-10} \approx 0.1\%$ of the initial value is left. Pure lines come almost for free.
- **Life outside the dish.** In nature it multiplies in rotting fruit and stems, where a population may reach ten thousand. When food runs out, larvae become **dauers**, a resistant stage that does not feed and can survive for months. Some hitch a ride on snails, slugs or woodlice to the next fruit.

With 300 offspring every three days or so and unlimited food, one worm would have $300^3 = 2.7 \times 10^7$ descendants in the third generation. The observed ten thousand shows how soon food runs out.

## Common mistakes and limits

- **"Nematodes are simple worms related to earthworms."** Earthworms are segmented annelids on a different branch. Rings on a nematode cuticle are surface folds, not segments.
- **"Most nematodes are parasites."** That is true of the species on the list, not necessarily of the species that exist or of the individuals in soil.
- **"*C. elegans* represents the phylum."** Most nematodes have separate males and females, and the cell count is not fixed in all of them.
- **"The pseudocoelom defines a group."** Similar cavities occur in unrelated phyla.

## Connections

The body cavity and symmetry terms come from *animal body plans*. The parasitic species, with their hosts and transmission, are treated in [helminths](../../microbiology/fungi-and-parasites/helminths.md). *Arthropods* shows the other great use of a moulted cuticle, stiffened into plates and joints. Waves of bending are compared with other gaits in [animal locomotion](../comparative-physiology/animal-locomotion.md), and halving of heterozygosity is derived in [inbreeding](../../evolutionary-biology/population-genetics/inbreeding.md).
