---
id: botany/plant-physiology/transpiration-and-cohesion-tension
title: "Transpiration and cohesion-tension"
summary: "How evaporation from leaves pulls water up the xylem of tall trees, the tensions involved, and cavitation."
prerequisites: [botany/plant-physiology/water-potential, botany/plant-structure/stems-and-secondary-growth]
tags: [botany, transpiration, xylem, cohesion-tension, embolism]
aliases: [traspirazione, teoria della coesione-tensione]
references:
  - title: "Biology 2e, Transport of Water and Solutes in Plants"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66600/index.cnxml"
    license: "CC-BY-4.0"
    note: "Cohesion-tension mechanism, leaf tension near 2 MPa, redwoods near 116 m, cavitation and embolism. Its gravity term, ten times too large, is not used."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A suction pump at the top of a pipe cannot lift water more than about ten metres. It only removes air, and the atmosphere does the pushing: one atmosphere supports a column of about $10\unit{m}$. Yet the tallest coast redwoods (*Sequoia sempervirens*) are close to $116\unit{m}$ high, and water reaches their top leaves. No organ in the trunk pumps it there.

The explanation is that the water is not pushed from below but *pulled* from above, like a rope. Evaporation in the leaves pulls on the upper end, and the water holds together all the way down to the roots. The **cohesion-tension theory** describes this rope: what pulls it, how hard, and what happens when it breaks.

## Three statements

**Transpiration** is the loss of water vapour from a plant, mostly through the stomata of its leaves. The theory says:

1. evaporation from wet cell walls in the leaf lowers the pressure of the water left behind;
2. *cohesion*, the attraction between water molecules, and *adhesion* to the walls transmit this low pressure through continuous columns of water in the xylem;
3. the resulting gradient of pressure draws water up from the roots and into them from the soil.

The pressure in the xylem commonly falls below zero. We measure pressure $P$ relative to the atmosphere, so a perfect vacuum has $P = -0.1\unit{MPa}$. A value of $-1\unit{MPa}$ is not "a better vacuum": the liquid is stretched, as a solid can be. This state is called **tension**. A gas cannot have it; a liquid can, as long as no bubble grows in it.

## How evaporation makes tension

Inside a leaf, the walls of the mesophyll cells border on air spaces. Water fills the tiny gaps between the cellulose fibres and ends there in curved surfaces, or menisci. When water evaporates, each meniscus retreats a little and curves more. Surface tension $\gamma$ then holds the liquid behind it at a lower pressure. For a pore of radius $r$ with a fully wetted wall,

$$
P = -\frac{2\gamma}{r} .
$$

With $\gamma = 0.072\unit{N/m}$, a tension of $2\unit{MPa}$ needs $r = 2(0.072)/(2\times10^6) = 7.2\times10^{-8}\unit{m}$, or $0.07\unit{\mu m}$. Gaps in a cell wall are generally smaller than this, so the wall can hold such a tension without being emptied.

Compare the vessel itself. Capillary rise in an open tube of radius $25\unit{\mu m}$ is only $2\gamma/(\rho g r) = 0.59\unit{m}$. Wide vessels carry the water, but the menisci that support it are in the leaf.

The energy comes from the difference between wet leaf and dry air, maintained by sunlight and weather. The living cells spend no ATP on lifting the water, although the plant had to build the pipes.

## How much tension a tree needs

In a vessel, two things lower the pressure with height $h$: the weight of the column and friction. For smooth flow at mean speed $v$ in a tube of diameter $d$, Poiseuille's law gives a frictional gradient $32\eta v/d^2$, where $\eta$ is the viscosity. If neither varies along the stem,

$$
P(h) = P_0 - \rho g h - \frac{32\,\eta v}{d^2}\,h ,
$$

with $P_0$ the pressure at the base. *Dimensions:* $\eta v/d^2$ is $(\mathrm{Pa\,s})(\mathrm{m/s})/\mathrm{m^2} = \mathrm{Pa/m}$.

**Example.** Take a tree $30\unit{m}$ high with $P_0 = -0.30\unit{MPa}$, vessels with $d = 60\unit{\mu m}$, sap at $v = 2.0\unit{mm/s}$, and $\eta = 1.0\times10^{-3}\unit{Pa\,s}$. These are illustrative values.

- Weight: $\rho g = 998\times9.81 = 9.8\times10^3\unit{Pa/m}$, or $0.29\unit{MPa}$ over $30\unit{m}$.
- Friction: $32(1.0\times10^{-3})(2.0\times10^{-3})/(60\times10^{-6})^2 = 1.8\times10^4\unit{Pa/m}$, or $0.53\unit{MPa}$.
- At the top: $P = -0.30-0.29-0.53 = -1.13\unit{MPa}$, after rounding only at the end.

Friction here is an underestimate, because real sap also crosses the pits between one conduit and the next, which can add a resistance similar to that of the tubes.

**Check.** When stomata close at night, $v \to 0$ and the friction term vanishes. If $P_0$ stays the same, the pressure at the top rises to $-0.59\unit{MPa}$, but not to zero: the column still hangs. For a tree of $116\unit{m}$ the weight alone costs $1.14\unit{MPa}$, so even a still column in moist soil is under considerable tension. A leaf tension of about $2\unit{MPa}$, a typical textbook figure, is therefore of the right size.

![Two computed graphs. Left: xylem pressure against height in the model 30 metre tree. Both lines start at minus 0.3 megapascals at the base. Without flow, dashed, the pressure falls to minus 0.59 at the top through weight alone; at midday, solid, friction takes it to minus 1.13. Right: an illustrative vulnerability curve, an S-shaped rise in the percentage of conductance lost as the pressure becomes more negative. Dotted guides mark P50, the pressure at which half is lost, here minus 2.5 megapascals](../../../figures/botany/plant-physiology/xylem-pressure-and-embolism.svg)

## Wide pipes and strong walls

The factor $1/d^2$ makes width valuable. At the same speed, doubling $d$ cuts the frictional gradient to a quarter. At the same gradient, it makes the speed four times greater; since the cross-section is also four times larger, one tube carries $16$ times the flow.

Tension also pulls the walls inwards. The lignified thickenings of tracheids and vessel elements resist collapse, as the rings of a vacuum-cleaner hose do. Conducting cells are dead and empty when mature, which leaves an open path for the sap.

## Cavitation: when the rope breaks

Water under tension is **metastable**: it would have a lower free energy with a bubble large enough to grow. The sudden appearance of such a bubble is **cavitation**. The bubble expands, first with vapour and then with air coming out of solution, and the conduit is left blocked by gas: an **embolism**. It no longer carries water.

In drought, bubbles are thought to enter mainly by *air-seeding*. Neighbouring conduits are separated at the pits by a porous membrane. If one is full of air and the other under tension, menisci in the pores hold the air back until the pressure difference exceeds $4\gamma/D$ for the widest pore, of diameter $D$ (the contact angle is again taken as zero). For $D = 0.1\unit{\mu m}$ this is $2.9\unit{MPa}$. The same membranes thus normally confine an embolism to one conduit and, beyond a threshold, let it spread. Freezing is a second cause: ice expels dissolved air as bubbles, which may grow on thawing.

Species are compared by $P_{50}$, the xylem pressure at which half of the conductance is lost. The danger is a feedback. Fewer working conduits must carry the same flow, so friction rises, tension increases and more conduits fail. Closing the stomata reduces the flow and interrupts this loop, at the cost of less carbon dioxide for photosynthesis.

An embolism is not necessarily fatal. Sap goes round it through other conduits, new wood adds new ones, and in some plants pressure from the roots can refill conduits at night. How often refilling happens while the xylem is still under tension is debated.

## Common mistakes and limits

- **"Capillarity lifts water up the trunk."** It supports the column at the menisci in the leaf; in the vessels it would give well under a metre.
- **"Roots push the water up."** Some plants do develop positive root pressure, mostly when transpiration is low, but it is generally too small to supply tall trees by day.
- **"The water potential difference drives flow in a vessel."** Along an open conduit, flow follows pressure and height. Xylem sap is dilute, so its solutes matter little.
- **"Leaf and air differ by 95 MPa, so the xylem does too."** Air at 50% humidity is at $-95\unit{MPa}$, but nearly all of that drop occurs in the vapour path out of the leaf, where resistance is greatest.
- The model tree has one diameter and one speed. Real conduits narrow towards the top, and flow divides among branches.

## Connections

The page applies the pressure and gravity terms of [Water potential](water-potential.md) to the wood described in [Stems and secondary growth](../plant-structure/stems-and-secondary-growth.md). *Stomata* explains the valves that set the rate of transpiration. *Phloem transport* describes the other pipeline, which works under positive pressure and draws its water from the xylem.
