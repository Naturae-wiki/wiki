---
id: zoology/animal-diversity/arthropods
title: "Arthropods"
summary: "Jointed legs, a moulted exoskeleton and specialised segments, in the largest phylum of animals."
prerequisites: [zoology/animal-diversity/animal-body-plans]
tags: [zoology, animal-diversity, arthropods, exoskeleton, moulting, segmentation]
aliases: [artropodi, muta degli artropodi]
references:
  - title: "Biology 2e, Superphylum Ecdysozoa: Arthropods"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66399/index.cnxml"
    license: "CC-BY-4.0"
    note: "Share of described species, cuticle layers, tagmata, appendages of each subphylum, respiration, haemocoel, trilobites, larvae."
  - title: "Arthropod"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Arthropod"
    license: "CC-BY-SA-4.0"
    note: "Species numbers, cuticle and joints, steps of the moult, hydraulic leg extension in spiders, Mandibulata against Myriochelata, Hexapoda within Crustacea, largest arthropods."
  - title: "A Quantitative Analysis of Growth and Size Regulation in Manduca sexta"
    author: "L. W. Grunert, J. W. Clarke, C. Ahuja, H. Eswaran, H. F. Nijhout"
    url: "https://doi.org/10.1371/journal.pone.0127988"
    license: "CC-BY-4.0"
    note: "Dyar coefficients 1.720 (5 instars) and 1.015 (7 instars), increments that rise from instar to instar, epicuticle that cannot grow, ecdysone as trigger of the moult."
  - title: "Biology 2e, Features of the Animal Kingdom"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66577/index.cnxml"
    license: "CC-BY-4.0"
    note: "Hox genes affect the number and placement of appendages; a mutation in the fruit fly puts legs in place of antennae."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Imagine a suit of armour that is also skin, skeleton and tool kit. Plates protect the body, thin bands between them allow it to bend, and levers worked from inside move it. Along the body the same unit is repeated, each with a pair of limbs, and one unit can carry a jaw while the next carries a leg. The price is that armour does not grow, so it must be thrown away and rebuilt again and again. Most of what is peculiar about arthropods follows from this picture.

They are the largest phylum of animals. More than a million species have been described, some $80$ to $85\%$ of all known animal species, and most are insects. Estimates of the true number run to several millions.

## What makes an arthropod

In the terms of [animal body plans](animal-body-plans.md), arthropods are bilaterally symmetrical, segmented protostomes. Three features together characterise them:

- an **exoskeleton** of cuticle, made of plates joined by flexible membranes, and moulted;
- **jointed appendages**, in principle one pair per segment, though many segments have lost theirs;
- **tagmata** (singular *tagma*): groups of segments that work, and often fuse, as a unit, such as head, thorax and abdomen.

Inside, the coelom is reduced to small spaces. The main cavity is a **haemocoel**, in which blood bathes the organs; a tubular heart on the back keeps it moving. The nerve cord runs along the belly, with ganglia in the segments, and the brain lies above the gullet.

## The cuticle: plates, joints, levers

The epidermis secretes the cuticle in layers. The outermost, the **epicuticle**, is very thin, has no chitin and in land species carries wax that slows the loss of water. Beneath lies the thick **procuticle**, made of fibres of chitin, a polymer of N-acetylglucosamine, in a matrix of protein. Its outer part, the exocuticle, is hardened where chemical links form between the proteins. Many crustaceans add calcium carbonate. At the joints the hardening is absent and the cuticle stays pliable.

Stiffness thus comes from the treatment, not from chitin alone: the soft skin of a caterpillar and the wing case of a beetle both contain it.

Muscles attach to the inner face of the plates and pull across the joints. Usually a flexor and an extensor work against each other. Spiders lack extensors at some leg joints and straighten them by raising the pressure of the blood, so a dead spider curls its legs.

## How to grow inside armour

A moult is a sequence of steps, set off in the animals studied by a pulse of the steroid hormone **ecdysone** or its close relatives.

1. The epidermis separates from the old cuticle.
2. It secretes a new epicuticle, and enzymes in the gap digest the inner part of the old cuticle. Much of the material is absorbed and used again.
3. New procuticle is laid down under the new epicuticle, soft and folded.
4. The animal swallows air or water, swells, and splits the old shell along lines of weakness. It climbs out: this shedding is **ecdysis**.
5. Still inflated, it stretches the new cuticle, which then hardens. More layers are added from inside.

Until step 5 is complete the animal is soft, weak and exposed to predators and, on land, to drying. That is why many hide when they moult. The stage between two moults is an **instar**.

![Top: the limb-bearing segments of a spider, a centipede, a crayfish and an insect, lined up from the front. In the position where three of them have antennae the spider has chelicerae, and where the crayfish has jaws the spider walks. Thick lines separate tagmata. Bottom left: one moult seen in the cuticle, from intact, to loosened, to digested above a folded new layer, to shed. Bottom right: hard parts grow in steps, by 1.77 times at each moult with the numbers of the worked example, while the cube root of body mass rises smoothly between moults.](../../../figures/zoology/animal-diversity/arthropod-tagmata-and-moulting.svg)

## Worked example: how many moults to grow tenfold?

If each moult multiplies size by about the same factor, mass at a given point of the $n$th instar follows

$$
M_n = M_0\,e^{d n} ,
$$

an approximation called **Dyar's rule**; $d$ is a pure number. In well-fed caterpillars of the hornworm *Manduca sexta* at $25\,^\circ\mathrm{C}$, $d = 1.72$ was measured. Each moult then corresponds to a mass ratio of $e^{1.72} = 5.6$. If shape and density stay the same, lengths grow as the cube root of mass:

$$
e^{1.72/3} = 1.77 .
$$

A tenfold increase in length needs $n$ moults with $1.77^n = 10$, so

$$
n = \frac{\ln 10}{1.72/3} = 4.0 .
$$

**Check.** Four moults multiply the mass by $e^{4 \times 1.72} \approx 970$, close to the $10^3$ expected for ten times the length. These caterpillars do normally have five instars, separated by four moults.

**When the assumption fails.** On a poor diet at $30\,^\circ\mathrm{C}$ a few larvae took seven instars with $d = 1.02$, a factor of only $2.8$ in mass each time: smaller steps, and more of them. Even on a good diet the rule is not exact. The same study found that the increments rise systematically from one instar to the next, which a straight line on a logarithmic plot hides. Nor is the body constant between moults. A caterpillar's folded skin stretches and its mass rises, while hard parts such as the head capsule keep their size.

## Segments put to different uses

A segment is a unit that evolution can alter partly on its own. Because limbs come in a series, one pair can change its job while others go on walking. The top of the figure shows the result. Antennae, jaws, venom claws, pincers, paddles and spinnerets are, by position and development, members of one series. *Hox genes* are active in different stretches of the body and help to decide which kind of limb a segment makes.

The number of segments in a tagma also differs between lineages. "Head" therefore does not name the same set of segments everywhere, and the front tagma of a spider carries its walking legs.

## The living groups

- **Chelicerates** (spiders, scorpions, mites, horseshoe crabs): no antennae; the first limbs are **chelicerae**, pincers or fangs, followed by pedipalps and typically four pairs of legs.
- **Myriapods** (centipedes, millipedes): one pair of antennae, mandibles, and a long trunk with many legs. Millipedes have two pairs on most apparent segments, each of which is formed from two.
- **Crustaceans** (crabs, shrimps, barnacles, woodlice, copepods): two pairs of antennae, mandibles, limbs that often have two branches. Most are aquatic.
- **Hexapods** (insects and close relatives): one pair of antennae, mandibles, three pairs of legs on the thorax.

**Trilobites**, common in Palaeozoic seas, are extinct.

Molecular data show that hexapods arose *within* the crustaceans, so "crustaceans" without insects are a paraphyletic group; the whole branch is called **Pancrustacea**. Most recent work joins it with the myriapods as **Mandibulata**, named after the jaws, with chelicerates as their sister group. A minority of analyses have placed myriapods beside chelicerates instead.

Gas exchange follows habitat: gills in water, and on land book lungs or **tracheae**, air tubes that evolved more than once. These are compared in [gas exchange in animals](../comparative-physiology/gas-exchange-in-animals.md).

## Common mistakes and limits

- **"Moulting is only for growth."** It also repairs lost limbs and changes form, as when a larva becomes an adult. Many insects stop moulting as adults, while many crustaceans continue.
- **"Spiders are insects."** They belong to different branches and differ in limbs, tagmata and antennae.
- **"The exoskeleton is dead armour."** The cuticle is not made of cells, but it carries sense organs and lies on a living epidermis that maintains it.
- **"Arthropods are small because they moult."** Size has several proposed limits: support while soft, weight of the shell, oxygen supply. Their relative weight is debated. The largest living species are crustaceans, held up by water.

## Connections

The moulted cuticle is shared with *nematodes*, which keep it flexible and pressurised. Compare [the colonisation of land](../../evolutionary-biology/history-of-life/colonisation-of-land.md), where a waterproof, stiff covering proved useful, and [the Cambrian explosion](../../evolutionary-biology/history-of-life/cambrian-explosion.md), in whose fossils arthropods are prominent. *Insects* takes up the largest group, with its wings, tracheae and metamorphosis.
