---
id: zoology/animal-diversity/birds
title: "Birds"
summary: "Feathers, a light skeleton, one-way lungs and high metabolism: a body built for flight."
prerequisites: [zoology/animal-diversity/reptiles]
tags: [zoology, vertebrates, birds, flight, feathers, air-sacs]
aliases: ["Uccelli", "Penne e piume", "Sacchi aerei"]
references:
  - title: "Biology 2e, Birds"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66592/index.cnxml"
    license: "CC-BY-4.0"
    note: "Feathers, flight muscles, pneumatic bones, two-breath airflow, body sizes of 2 g and 140 kg, main clades, hypotheses on flight."
  - title: "Unidirectional airflow, air sacs or the horizontal septum: what does it take to make a bird lung?"
    author: "E. R. Schachner, A. J. Moore"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC11864838/"
    license: "CC-BY-4.0"
    note: "Nearly constant lung volume, generally nine air sacs, cross-current exchange, aerodynamic valves, one-way flow in crocodilians, monitors and iguanas."
  - title: "Bird"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bird"
    license: "CC-BY-SA-4.0"
    note: "Over 11,000 species, pectoralis about 15 per cent of body mass, about 60 flightless species, share of inhaled air reaching the rear sacs."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A swallow crossing a sea has to be light, stiff, powerful and well supplied with oxygen, all at once. The picture to keep in mind is a small aircraft in which almost every part does two jobs. Feathers are both wing and coat, and air spaces run from the lungs into the bones. No engineer planned it. These features accumulated in a line of small dinosaurs, some of them well before their owners could fly.

## What makes a bird

Birds are the living branch of the theropod dinosaurs, and so belong to the clade of [reptiles](reptiles.md), with crocodilians as their nearest living relatives. More than $11\,000$ species are known, from the bee hummingbird at about $2\unit{g}$ to the ostrich at about $140\unit{kg}$, a ratio of $70\,000$ in mass.

Among living animals, feathers are found only in birds. The other usual features are a toothless beak covered with keratin, forelimbs shaped as wings, a short tail skeleton, a four-chambered heart, a high and steady body temperature, and eggs with a hard, chalky shell. Every living species lays eggs.

## Feathers: wing, coat and signal

A feather is dead keratin, grown from a pit in the skin and replaced by moulting. A central shaft carries side branches, the **barbs**, which carry finer branches, the **barbules**.

- In a **vaned feather** the barbules of neighbouring barbs hook together into a light, nearly airtight sheet.
- In **down** the barbules do not hook. The loose tuft traps still air, which conducts heat poorly.

The large feathers of the wing form the flying surface. The outer ones, the **primaries**, are attached to the hand and give most of the thrust in the downstroke. The inner ones, the **secondaries**, are attached to the forearm and provide much of the lift. How a moving surface produces lift is explained in [lift and drag](../../fluid-dynamics/viscous-fluids/lift-and-drag.md).

Feathers did not first arise as flight equipment. Simple, hair-like ones occur in fossils of dinosaurs that could not fly, where they may have served for warmth or display. Flight came later and used what was there.

## A light and stiff skeleton

Many bird bones are hollow, and some are **pneumatic**: extensions of the air sacs grow into them. Thin struts brace the inside. Which bones are filled with air varies greatly.

Why does a tube serve better than a rod? Compare the two with the same length, material and mass, hence the same cross-section area $A$. Let the tube have outer radius $R$ and inner radius $kR$, so $A = \pi R^2(1-k^2)$. Resistance to bending is proportional to the second moment of area,

$$
I = \frac{\pi}{4}\left(R^4 - k^4R^4\right) = \frac{\pi R^4}{4}(1-k^2)(1+k^2) = \frac{A^2}{4\pi}\,\frac{1+k^2}{1-k^2},
$$

where the last step uses $R^2 = A/[\pi(1-k^2)]$. For a solid rod $k=0$ and $I_0 = A^2/(4\pi)$. Therefore

$$
\frac{I}{I_0} = \frac{1+k^2}{1-k^2} .
$$

The stress at the surface under a bending load is proportional to $R/I$. The outer radius has grown by the factor $1/\sqrt{1-k^2}$, so the load that breaks the tube is larger than for the rod by

$$
\frac{I/I_0}{R/R_0} = \frac{1+k^2}{\sqrt{1-k^2}} .
$$

**Example.** For $k = 0.8$, stiffness rises by $1.64/0.36 = 4.6$ and strength by $1.64/0.6 = 2.7$, while the bone is $1.67$ times as wide. Turned round: since $I \propto A^2$, a tube *as stiff as* the rod needs only $\sqrt{0.36/1.64} = 0.47$ of its mass.

![Left: stiffness (solid line) and strength (dashed line) of a tube compared with a solid rod of the same mass, against the ratio k of inner to outer radius. Both start at 1. At k = 0.8 stiffness is 4.6 and strength 2.7 times that of the rod. Right: the three cross-sections with k = 0, 0.6 and 0.8, which contain the same area of bone.](../../../figures/zoology/animal-diversity/hollow-bone-stiffness.svg)

**Check.** At $k=0$ both ratios are $1$, as they must be. As $k \to 1$ they grow without limit, which cannot be real: a very thin wall crumples before it breaks. This is where the inner struts help.

Fusion also saves joints and muscles. The last tail vertebrae form one piece, which carries the tail fan. The collarbones are joined in the wishbone, and in most flying birds the breastbone has a deep **keel** where the flight muscles attach. The *pectoralis*, about $15\,\%$ of body mass on average, pulls the wing down. The *supracoracoideus* also lies on the breast, but its tendon runs over the shoulder like a rope over a pulley and pulls the wing up. The heavy muscles thus sit low, near the centre of mass.

## One-way lungs

In a mammal, air goes in and out of blind sacs, and each breath mixes with stale gas. A bird separates the pump from the exchanger. The lung itself hardly changes volume. Around it lie large, thin-walled **air sacs**, generally nine, which act as bellows and take up very little oxygen. Between them, air passes through parallel tubes in the lung, the **parabronchi**.

![Four panels follow one portion of air, shaded. First breath in: it travels to the rear sacs. First breath out: it is pushed from the rear sacs into the lung. Second breath in: it moves from the lung to the front sacs. Second breath out: it leaves the body. All sacs swell on breathing in and shrink on breathing out, and in both panels where air crosses the lung it moves from rear to front.](../../../figures/zoology/animal-diversity/bird-lung-two-breaths.svg)

The figure is a simplification: part of each breath in goes straight into the lung without waiting in the rear sacs. The important result remains. Fresh air crosses the main part of the lung in the same direction during *both* breathing in and breathing out. No flaps have been found that direct it. The angles and widths of the branching tubes make the air prefer one path, which is called aerodynamic valving.

Blood crosses the parabronchi roughly at right angles to the air, a **cross-current** arrangement. Blood that meets the freshest air mixes with blood that meets staler air, and the mixture can leave with a higher oxygen pressure than the exhaled air. The calculation is in [gas exchange in animals](../comparative-physiology/gas-exchange-in-animals.md).

**A test of the cause.** It is tempting to say that one-way flow arose for flight. Yet it has also been measured in crocodilians, monitor lizards and iguanas, which do not fly and are not warm-blooded. At least part of the pattern may thus be older than birds. What sets birds apart is the combination with cross-current exchange and a full separation of pump and lung.

## Living at a high rate

Birds are endotherms, usually somewhat warmer than most mammals. The cost weighs most on small ones. The line in [allometry and metabolic scaling](../comparative-physiology/allometry-and-metabolic-scaling.md), $B = 3.4\,M^{0.75}$ in watts with $M$ in kilograms, serves for a rough estimate. For a $4\unit{g}$ hummingbird, $B = 3.4\times0.004^{0.75} = 0.054\unit{W}$, or $4.7\unit{kJ}$ a day. At $39\unit{kJ}$ per gram of fat this is $0.12\unit{g}$, about $3\,\%$ of body mass every day before any movement. Flying costs many times the resting rate, and hovering is especially demanding. Many hummingbirds therefore let their temperature fall on cold nights, the torpor described in [ectothermy and endothermy](../comparative-physiology/ectothermy-and-endothermy.md).

The rest of the body fits this pace. The heart is large for the size of the animal, and its two sides are fully separate. Nitrogen waste leaves mostly as a paste of uric acid, with little water, and most birds have no urinary bladder. In most species only the left ovary develops.

## The main groups

Living birds fall into three clades: the **Palaeognathae** (ostriches, emus, kiwis and the tinamous, which can fly), the **Galloanserae** (fowl, ducks, geese) and the **Neoaves**, which contain most species. The order of branching inside Neoaves is still debated. The toothed relatives of these groups died out by the end of the Cretaceous, together with all other dinosaurs. How flight began, by gliding from trees or by flapping from the ground, is also unsettled.

## Common mistakes and limits

- **"Everything in a bird is for flight."** About $60$ living species do not fly. Penguins keep the keel and swim with their wings; ostriches have a flat breastbone.
- **"Hollow bones make the skeleton a tiny fraction of the body."** The calculation shows more stiffness *for a given mass*. It does not say how much bone a bird has.
- **"Birds breathe in with one breath and out with the next."** Each breath has both phases. It is one portion of air that needs two breaths to pass.
- **"Birds descend from bird-hipped dinosaurs."** They come from the other, lizard-hipped branch, despite the names.
- **The tube model** ignores joints, twisting and struts. Real bones are not uniform cylinders.

## Connections

This page follows one branch of the tree in [reptiles](reptiles.md). The fossils that link it to theropods are the subject of [dinosaurs and the origin of birds](../../evolutionary-biology/history-of-life/dinosaurs-and-the-origin-of-birds.md). The costs of flight are calculated in [animal locomotion](../comparative-physiology/animal-locomotion.md), and long journeys are treated in [animal migration](../animal-behaviour/animal-migration.md). *Mammals* describes the other living group of endotherms, which reached a high metabolism separately.
