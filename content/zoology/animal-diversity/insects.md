---
id: zoology/animal-diversity/insects
title: "Insects"
summary: "The body, flight, tracheae and life cycles of the most species-rich class of animals."
prerequisites: [zoology/animal-diversity/arthropods]
tags: [zoology, insects, tracheae, insect-flight, metamorphosis, hexapods]
aliases: [insetti, classe degli insetti, esapodi]
references:
  - title: "Biology 2e, Superphylum Ecdysozoa: Arthropods"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66399/index.cnxml"
    license: "CC-BY-4.0"
    note: "Three body regions, mouthparts, legs, wings on the second and third thoracic segments, Malpighian tubules, spiracles and tracheae, two kinds of metamorphosis, eusocial insects."
  - title: "Insect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Insect"
    license: "CC-BY-SA-4.0"
    note: "Species numbers and five largest orders, oldest flying insects, hypotheses on wing origin, direct and indirect flight, heaviest insect under 100 g, Hexapoda and the three groups outside the insects."
  - title: "Global patterns of insect diversification: towards a reconciliation of fossil and molecular evidence?"
    author: "Fabien L. Condamine, Matthew E. Clapham, Gael J. Kergoat"
    url: "https://doi.org/10.1038/srep19208"
    license: "CC-BY-4.0"
    note: "Proposed causes of insect diversity (wings, metamorphosis, small size, low extinction), rate shifts later than wings and complete metamorphosis, species numbers of the four richest orders."
  - title: "The evolution of insect metamorphosis: a developmental and endocrine view"
    author: "James W. Truman, Lynn M. Riddiford"
    url: "https://doi.org/10.1098/rstb.2019.0070"
    license: "CC-BY-4.0"
    note: "Three patterns of life cycle and their orders; silverfish are primitively wingless and moult as adults; wings become functional at the moult to the adult."
  - title: "Arthropod"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Arthropod"
    license: "CC-BY-SA-4.0"
    note: "Hexapods are nested within the crustaceans, in the group Pancrustacea, while myriapods are not."
  - title: "Structure, function and evolution of insect flight muscle"
    author: "Hiroyuki Iwamoto"
    url: "https://doi.org/10.2142/biophysics.7.21"
    license: "CC-BY-4.0"
    note: "Scaling of lift and weight, limit near 100 Hz for synchronous muscle, stretch activation, indirect flight muscles, wingbeat and nerve impulse frequencies in Drosophila, mosquitoes, midges."
  - title: "Spiracular fluttering increases oxygen uptake"
    author: "Sean D. Lawley, Michael C. Reed, H. Frederik Nijhout"
    url: "https://doi.org/10.1371/journal.pone.0232450"
    license: "CC-BY-4.0"
    note: "Diffusion coefficient of oxygen in air, tracheoles, formula for oxygen uptake with fluttering spiracles, water loss roughly proportional to the time open, role of convection."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

About a million species of insects have been described, more than half of all known animal species, and several million more may be waiting for a name. Most are only millimetres long. The idea to keep in mind is a small, armoured, walking body with an air supply that goes straight to the cells, to which wings and a divided life cycle were added in the course of evolution. This page looks at how these parts work and at what each one makes possible or limits.

## What makes an insect

Insects are [arthropods](arthropods.md): they have jointed legs, a segmented body and a cuticle that is moulted. Their body is grouped into three regions.

- The **head** carries one pair of antennae, usually a pair of compound eyes and often some simple eyes. The mouthparts are modified limbs: *mandibles*, *maxillae* and a lower lip, the *labium*, behind an upper lip. The same parts form the jaws of a beetle, the coiled tube of a butterfly and the needles of a mosquito.
- The **thorax** has three segments, each with a pair of legs. In most orders the adult also has a pair of wings on the second and on the third segment.
- The **abdomen** holds most of the gut and the reproductive organs and has no walking legs in the adult.

Inside, a tube along the back, with a heart, moves blood through an open body cavity. Malpighian tubules, attached to the gut, make urine, and the hindgut recovers much of the water. A waxy layer on the cuticle also saves water.

Six legs alone do not define the class. Springtails and two other small groups also have six legs, but their mouthparts lie inside a pocket of the head. They are usually placed beside the insects, within the **hexapods**. Molecular evidence puts hexapods inside a larger group together with the crustaceans, so insects are closer to crabs than to spiders or, probably, to centipedes.

## Breathing through tubes

Air enters by paired openings on the sides, the **spiracles**, and flows into branching tubes lined with cuticle, the **tracheae**. Their finest ends, the *tracheoles*, lie against the cells and even indent muscle fibres. In most insects the blood carries little oxygen.

How far can diffusion alone supply such a system? Consider a slab of tissue of depth $L$ with air tubes that fill a fraction $\varphi$ of its cross-section. The tissue uses oxygen at a rate $m$ (volume of gas per volume of tissue and time). At depth $x$, the flow must feed everything deeper:

$$
-D\varphi\,\frac{\dd c}{\dd x} = m\,(L - x),
$$

where $c$ is the fraction of oxygen in the air of the tubes and $D$ its diffusion coefficient. Integrate from the surface, where $c = c_0$, to the bottom:

$$
c_0 - c(L) = \frac{m}{D\varphi}\int_0^L (L-x)\,\dd x = \frac{mL^2}{2D\varphi}.
$$

The bottom just runs out of oxygen when $c(L) = 0$. The greatest depth is therefore

$$
L_\text{max} = \sqrt{\frac{2D\varphi c_0}{m}} .
$$

Check of the units: $D/m$ is $(\mathrm{cm^2/s})/(\mathrm{s^{-1}}) = \mathrm{cm^2}$, so $L_\text{max}$ is a length.

### Worked example

Take $D = 0.176\unit{cm^2/s}$, $c_0 = 0.21$ and tubes that fill 1 per cent of the section. The rates are round illustrative values. At rest, let $m = 0.3\unit{mL}$ of oxygen per $\mathrm{cm^3}$ per hour, or $8.3\times10^{-5}\unit{s^{-1}}$:

$$
L_\text{max} = \sqrt{\frac{2\times0.176\times0.01\times0.21}{8.3\times10^{-5}}}\unit{cm} = 3.0\unit{cm}.
$$

In flight, let flight muscle use $50\unit{mL}$ per $\mathrm{cm^3}$ per hour, or $0.0139\unit{s^{-1}}$. Then $L_\text{max} = 0.23\unit{cm}$.

**Reading the result.** Diffusion can serve a resting insect of ordinary size, but not the flight muscle of a large one. This agrees with observation: many large or active insects pump air through the tubes with movements of the abdomen or thorax. If the tubes were full of water, $Dc_0$ would be about $3\times10^5$ times smaller and $L_\text{max}$ about 500 times shorter, some $0.06\unit{mm}$ at rest. The *air* in the tubes is what makes the system work.

![Left: schematic insect with head, three-segmented thorax bearing three pairs of legs and two pairs of wings, and abdomen; a tracheal trunk opens at spiracles along the side. Right: greatest depth that diffusion can supply against oxygen use, on logarithmic axes, for air tubes filling 1 per cent (solid) or 10 per cent (dashed) of the section. The dots are the two cases of the example: 3.0 cm at rest and 0.23 cm in flight.](../../../figures/zoology/animal-diversity/insect-body-and-tracheal-supply.svg)

### Saving water

Open spiracles let water vapour out, and spiracles can close. Many resting insects open and shut them in rapid flutters. A diffusion model shows why this pays. Suppose that tubes $1\unit{cm}$ long are open for $0.2\unit{s}$ and closed for $1.8\unit{s}$, that is, 10 per cent of the time. Oxygen stored along the tube keeps diffusing inwards while the spiracle is shut, and the uptake is 38 per cent of that with spiracles always open. When water loss is a real threat, it falls to nearly 10 per cent. Water conservation is only one of the explanations proposed for this pattern.

## Flight

The oldest known flying insects date from about 328 to 324 Ma, long before birds or bats. Wings are outgrowths of the thorax wall, not transformed legs. Where they came from is debated: from lobes of the back plates, from structures at the base of the leg, or from both.

Dragonflies move their wings mainly with muscles attached to the wing bases. Most other insects use **indirect** flight muscles, which deform the box of the thorax. One set runs from top to bottom: it pulls the roof down and the wings go up. The other runs from front to back: it arches the roof and the wings go down.

Small wings must beat fast. For bodies of similar shape and length $\ell$, the lift at wingbeat frequency $f$ is proportional to $f^2\ell^4$ and weight to $\ell^3$. Equating them gives

$$
f \propto \ell^{-1/2}.
$$

An insect four times shorter needs roughly twice the frequency. An ordinary muscle, in which every contraction needs a nerve impulse and a cycle of calcium release and uptake, reaches its limit near $100\unit{Hz}$ if it must also deliver power. Locusts fly below this limit, with **synchronous** muscle.

Flies, bees and beetles have **asynchronous** muscle. Nerve impulses only keep calcium high. Each muscle set is then activated by being stretched, which its antagonist does at every stroke, and the thorax and wings oscillate near their natural frequency. In *Drosophila*, about 3 impulses per second accompany 185 wingbeats per second, some 60 beats per impulse. Mosquitoes reach about $500\unit{Hz}$ and some midges $1000\unit{Hz}$.

## Life cycles

An insect grows by moults, and wings become functional only at the last one or, in mayflies, at the last but one. There are three patterns.

- **Without metamorphosis:** silverfish hatch as small wingless versions of the adult and go on moulting when mature.
- **Incomplete:** in grasshoppers, cockroaches and true bugs, nymphs resemble adults and develop wings gradually, as external buds.
- **Complete:** in beetles, flies, butterflies and moths, bees, wasps and ants, a larva without external wing buds is followed by a pupa and then the adult.

Four of the five largest orders, with roughly 100,000 described species or more each, have complete metamorphosis: beetles, flies, butterflies and moths, and the bee–wasp–ant order. The fifth, the bugs, does not. Larva and adult can use different foods and places, which may have favoured diversity. But this is a correlation: in a study of insect family trees and fossils, the major rises in diversification came well after complete metamorphosis had appeared. Flight, small size, a close association with flowering plants and long persistence of lineages have also been proposed, and their shares are not settled.

## Common mistakes and limits

- **"Spiders are insects."** Spiders have eight legs and no antennae. They are arachnids.
- **"All insects have wings."** Silverfish never had winged ancestors; fleas and worker ants descend from winged ones. In flies the second pair is reduced to small balancing organs.
- **"Insects have no blood."** They do, and it carries food, hormones and defence cells.
- **"Tracheae alone keep insects small."** Long tubes do raise the cost of supplying large bodies. But pumping helps, and the weight of the cuticle, vulnerability during moults and competition with vertebrates may matter too. The heaviest adult insects known today weigh less than $100\unit{g}$.

## Connections

The page builds on [arthropods](arthropods.md), whose cuticle and segments are the raw material here. [Gas exchange in animals](../comparative-physiology/gas-exchange-in-animals.md) compares tracheae with gills and lungs, and [animal locomotion](../comparative-physiology/animal-locomotion.md) treats the cost of flight. *Metamorphosis* explains the hormones behind the pupa. Social insects return in *Kin selection*, and pollinators in *Coevolution*.
