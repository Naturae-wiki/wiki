---
id: zoology/animal-diversity/reptiles
title: "Reptiles"
summary: "Scales, amniotic eggs and the main lineages of living reptiles, and why birds belong among them."
prerequisites: [zoology/animal-diversity/amphibians]
tags: [zoology, vertebrates, reptiles, amniotic-egg, paraphyly]
aliases: ["Rettili", "Uovo amniotico", "Sauropsidi"]
references:
  - title: "Biology 2e, Reptiles"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66591/index.cnxml"
    license: "CC-BY-4.0"
    note: "Egg membranes, skin, breathing, food needs of ectotherms, skull openings, early fossils, characters of the four living groups."
  - title: "Reptile"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Reptile"
    license: "CC-BY-SA-4.0"
    note: "Species counts of 2013 (9193, 327, 25, 1), about 12,000 today, doubts on Hylonomus, origin about 310 to 320 Ma, paraphyly of the traditional class, sex determination by temperature."
  - title: "Using genes as characters and a parsimony analysis to explore the phylogenetic position of turtles"
    author: "B. Lu, W. Yang, Q. Dai, J. Fu"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3836853/"
    license: "CC-BY-4.0"
    note: "Abstract read: concatenated genes strongly support turtles as sister group of archosaurs, but single genes conflict."
  - title: "Pulmonary anatomy in the Nile crocodile and the evolution of unidirectional airflow in Archosauria"
    author: "E. R. Schachner, J. R. Hutchinson, C. Farmer"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3628916/"
    license: "CC-BY-3.0"
    note: "Abstract read: one-way airflow in crocodilian lungs, similar in pattern and anatomy to that of birds."
  - title: "Earliest amniote tracks recalibrate the timeline of tetrapod evolution"
    author: "Long et al."
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC12119326/"
    license: "CC-BY-4.0"
    note: "Checked: clawed footprints from the earliest Carboniferous of Australia, attributed to amniotes, at least 35 to 40 million years older than the previous record."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A frog keeps its skin damp and usually leaves its eggs in water. A lizard can live in a desert and bury its eggs in dry-looking sand. Two things make the difference: a skin that loses little water, and an egg that carries its own pond. The picture to keep in mind is a vertebrate that has taken the water inside. This page also shows why the word "reptile" describes a natural group only when it includes the birds.

## Amniotes: vertebrates with a new kind of egg

Reptiles, birds and mammals are the **amniotes**, named after one membrane of the egg, the amnion. The oldest skeletons of reptiles are roughly $310$ to $320$ million years old, from the Carboniferous; the small, lizard-like *Hylonomus* is usually counted among the earliest, although its exact place has been questioned. Footprints with claws from Australia, described in 2025, suggest that amniotes arose at least $35$ million years earlier, near the start of that period.

Early on the amniotes split into two branches. One, the **synapsids**, has mammals as its living members. The other, the **sauropsids**, led to all living reptiles and birds. Skulls help to tell the fossils apart. Behind the eye, synapsids have one opening for the jaw muscles on each side, and **diapsids**, the group containing most sauropsids, have two. The openings are often altered later. Living turtles have none, although most evidence places them inside the diapsids, and birds have lost the bars of bone that separated them.

## The skin: a barrier with a price

The outer skin layers of a reptile are filled with the tough protein keratin and combined with waxy lipids. The lipids do most of the waterproofing. The keratin forms the **scales**, which are folds of the skin itself, not separate plates set into it like the scales of most fishes. Some reptiles, such as crocodilians, also have bone beneath the scales.

A skin that keeps water in also hinders oxygen from entering. Amphibians take up much of their oxygen through the skin. Most reptiles rely on their lungs, which they fill by lowering the pressure around them: lizards and snakes move the ribs, crocodilians also pull back the liver like a piston, and turtles, whose ribs are part of the shell, use muscles that shift the limbs and organs.

The hard layer does not stretch easily. It is renewed by shedding, often in one piece in snakes and in patches in many lizards.

## The amniotic egg

![Section of a shelled egg, not to scale. The embryo lies in the fluid of the amnion. A stalk joins it to the yolk sac, which surrounds the yolk, and another to the allantois (dashed outline). The chorion encloses all of these. Outside it are the albumen and the shell with its pores.](../../../figures/zoology/animal-diversity/amniotic-egg-section.svg)

Four membranes grow out from the embryo:

1. The **amnion** encloses the embryo in fluid, which prevents drying and cushions shocks.
2. The **yolk sac** surrounds the yolk. Its blood vessels carry nutrients to the embryo.
3. The **allantois** begins as a bag for nitrogen waste. As it grows it is covered with vessels.
4. The **chorion** encloses the others. It fuses with the allantois into a sheet close to the shell, where oxygen enters and carbon dioxide leaves.

The shell limits water loss, but its pores let gases through. In many lizards, snakes and turtles it is flexible and takes up water from the ground; in crocodilians, many turtles and birds it is stiffened with calcium carbonate. A sealed egg cannot be fertilised from outside, so shelled eggs go with internal fertilisation.

### Why a large egg needs blood vessels

Consider a sphere of living tissue of radius $R$, without circulation, that receives oxygen only by diffusion from its surface. Let $M$ be the oxygen used per unit volume and time, $D$ the diffusion coefficient and $c(r)$ the concentration at distance $r$ from the centre. In a steady state the oxygen crossing a sphere of radius $r$ equals what is used inside it:

$$
4\pi r^2 D\,\frac{\dd c}{\dd r} = \frac{4}{3}\pi r^3 M
\quad\Rightarrow\quad
\frac{\dd c}{\dd r} = \frac{M r}{3D}.
$$

Integrating from the centre to the surface gives $c(R) - c(0) = M R^2/(6D)$. The centre just receives oxygen when $c(0) = 0$, so the largest radius is

$$
R_\text{max} = \sqrt{\frac{6 D\, c(R)}{M}} .
$$

Take $c(R) = 0.25\unit{mol/m^3}$, about that of water in contact with air, and the assumed values $D = 1.0\times10^{-9}\unit{m^2/s}$ and $M = 3\times10^{-3}\unit{mol/(m^3\,s)}$, typical in size for resting tissue. Then

$$
R_\text{max} = \sqrt{\frac{6\times 1.0\times10^{-9}\times 0.25}{3\times10^{-3}}}\unit{m} = 7.1\times10^{-4}\unit{m} \approx 0.7\unit{mm}.
$$

Units check: $(\mathrm{m^2/s})(\mathrm{mol/m^3})/(\mathrm{mol\,m^{-3}\,s^{-1}}) = \mathrm{m^2}$. A compact $10\unit{g}$ hatchling would have a radius of $13\unit{mm}$. Since the required concentration grows as $R^2$, diffusion alone would need about $360$ times the value available. A large embryo therefore needs vessels spread under the shell, and this is the work of the joined chorion and allantois. Two limits agree with the formula: when $M \to 0$, as in inert yolk, there is no limit on size, and a very small embryo needs no circulation at all.

## The living groups

The counts below are those of a 2013 tally of $9546$ species. New species are described every year, so today's totals are higher, about $12\,000$ in all.

- **Squamates** (lizards and snakes, $9193$ species, $96\,\%$). They have a mobile skull. In snakes the two halves of the lower jaw are not firmly joined in front, so the mouth can open around large prey. Snakes evolved from lizards with legs, and limbs were lost or reduced many other times, as in the slow worm. "Lizard" is thus also a name for a group minus one of its branches.
- **Tuatara** (*Sphenodon punctatus*, New Zealand; some authors have counted two species). It looks like a lizard but is the sole survivor of a separate line, the sister group of squamates.
- **Turtles** ($327$ species). The upper shell contains the backbone and ribs, so a turtle cannot leave its shell.
- **Crocodilians** ($25$ species). They have a four-chambered heart and care for their nests and young.

Reproduction varies too. Many squamates give birth to live young, some with a simple placenta. In crocodilians and many turtles the temperature of the nest, not a pair of sex chromosomes, determines the sex of the young.

Most living reptiles are ectotherms: they warm up chiefly from their surroundings. They need roughly a tenth of the food of a similar-sized mammal or bird, one reason why they do well in deserts. The balance of costs and benefits is treated in [ectothermy and endothermy](../comparative-physiology/ectothermy-and-endothermy.md).

## Why birds belong among the reptiles

A **clade** is an ancestor with *all* its descendants, as explained in [phylogenetic trees](../../evolutionary-biology/speciation-and-phylogeny/phylogenetic-trees.md). Test the traditional class Reptilia on the tree below.

![Tree of living amniotes, branch lengths not to scale. Mammals split first, at A. From R descend lizards and snakes with 9193 species, the tuatara with 1, turtles with 327, crocodilians with 25, and birds. The shaded box with the dashed bracket is the traditional class, which stops above the birds; the solid bracket is the clade, which includes them.](../../../figures/zoology/animal-diversity/reptile-tree-and-paraphyly.svg)

1. Find the last common ancestor of a lizard and a crocodile: node R.
2. List all living descendants of R: squamates, tuatara, turtles, crocodilians *and birds*.
3. Compare with the traditional class. Birds are missing, so it is not a clade but a **paraphyletic** group.

Put another way, the closest living relative of a crocodile is a pigeon, not a lizard. The path from crocodile to bird passes through C alone; the path to a lizard goes down to R.

**The check** is whether independent characters agree. Crocodilians and birds share a fully divided heart, nest building with care of the young, and air that flows in one direction through much of the lung with a similar arrangement of tubes. One-way flow by itself is weaker evidence, because some lizards have it too. Lizard-like scales, sprawling legs and ectothermy are shared by lizards and crocodiles, but they are mostly old features that birds have changed. Shared old features do not show close relationship. Fossils complete the case: *dinosaurs*, which are nearer to birds than crocodilians are, fill the gap between them.

The position of turtles is less certain. Analyses that combine thousands of genes strongly support them as sister group of crocodilians plus birds, as drawn here. Yet individual genes disagree, and one study concluded that such strong support may be overestimated. The argument about birds does not depend on it.

## Common mistakes and limits

- **"Reptiles are slimy."** Their skin is dry; amphibians have the moist, glandular one.
- **"Reptiles are half-way to mammals."** Mammals belong to the other branch of amniotes.
- **"All reptiles lay eggs on land."** Many lizards and snakes bear live young.
- **"The shell is waterproof."** It must let gas through, so it always loses some water vapour.
- **The diffusion model** assumes a uniform sphere and constant consumption. It gives an order of magnitude, not the size of a real egg.

## Connections

The page starts from the thin skin and water-bound life cycle of *amphibians*. *Birds* follows the feathered branch of this tree and *mammals* the other branch of the amniotes. The formation of the four membranes is the subject of *extraembryonic membranes*.
