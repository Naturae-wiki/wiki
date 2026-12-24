---
id: botany/plant-physiology/phloem-transport
title: "Phloem transport"
summary: "The pressure-flow mechanism that carries sugar from sources to sinks."
prerequisites: [botany/plant-physiology/water-potential, botany/plant-structure/stems-and-secondary-growth]
tags: [botany, phloem, pressure-flow, sugar-transport, turgor]
aliases: [trasporto floematico, traslocazione, ipotesi di Münch]
references:
  - title: "Biology 2e, Transport of Water and Solutes in Plants"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66600/index.cnxml"
    license: "CC-BY-4.0"
    note: "Sources and sinks, sucrose-proton symporter, companion cells, sap up to 30% sugar, osmotic entry of water at the source and exit at the sink."
  - title: "Testing the Münch hypothesis of long distance phloem transport in plants"
    author: "Michael Knoblauch, Jan Knoblauch, Daniel L. Mullendore, Jessica A. Savage, Benjamin A. Babst, Sierra D. Beecher, Adam C. Dodgen, Kaare H. Jensen, N. Michele Holbrook"
    url: "https://doi.org/10.7554/eLife.15341"
    license: "CC-BY-4.0"
    note: "Found through PubMed. Flow equation, conductivity, viscosity, speed and turgor measured in morning glory; Münch 1930; open question for trees."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A root tip in dark soil makes no sugar, yet it grows. Its carbon was fixed in a leaf that may be metres away. Diffusion could not deliver it: with a diffusion coefficient of about $5\times10^{-10}\unit{m^2/s}$ for sucrose, the typical time $L^2/2D$ for $L = 1\unit{m}$ is $10^9\unit{s}$, some thirty years. The sugar must be carried by a moving stream.

That stream runs in the phloem. The picture to keep in mind is a hose with a porous wall. At one end sugar is pumped in, water follows by osmosis and the pressure rises. At the other end sugar is taken out, water leaves and the pressure falls. The liquid flows from the high pressure to the low one and carries the sugar with it.

## Sources, sinks and the tube between them

A **source** is an organ that exports sugar, such as a mature leaf in the light. A **sink** is one that imports it: a root, a young leaf, a growing fruit. These are roles, not fixed organs. A potato tuber is a sink while it fills and a source when it sprouts; a leaf begins life as a sink. Sources tend to supply nearby sinks, so upper leaves often feed the shoot tip and lower leaves the roots. The direction in the phloem therefore depends on where sources and sinks are, and neighbouring sieve tubes may carry sap in opposite directions.

In flowering plants the pipe is the **sieve tube**, a row of living cells called sieve elements, joined end to end by perforated walls, the **sieve plates**. A mature sieve element keeps its plasma membrane but has lost its nucleus and most of its other contents, which leaves an open path. A **companion cell** beside it, connected by many plasmodesmata, supplies proteins and energy. The membrane is essential: without it sugar would leak out and there would be no osmosis.

The sap is mostly water and sugar, up to about 30% by mass. In many species the main sugar is sucrose. It also carries amino acids, ions, hormones and RNA.

## Pressure flow, step by step

Ernst Münch proposed the mechanism in 1930.

1. **Loading.** Sucrose enters the companion cells and sieve tubes of the source. In many plants a proton pump, which uses ATP, exports $\mathrm{H^+}$, and a sucrose–$\mathrm{H^+}$ symporter uses the returning protons to bring in sucrose against its gradient. In others sucrose arrives through plasmodesmata, in some cases simply by diffusing from a more concentrated mesophyll.
2. **Water enters.** The sugar makes $\Psi_s$ of the sap very negative. Its water potential drops below that of the nearby xylem, and water crosses the membrane into the tube. Turgor $\Psi_p$ rises.
3. **Bulk flow.** The whole solution moves along the tube towards lower pressure, through the sieve plates.
4. **Unloading.** In the sink, sugar leaves the tube and is respired, built into cell walls or stored, for example as starch. This keeps its concentration low.
5. **Water leaves.** With less sugar, $\Psi_s$ is less negative; water flows out, turgor falls, and much of the water returns to the xylem.

The flow along the tube needs no extra energy on the way. The plant pays at the ends, mostly for loading, and for keeping the cells alive.

## A worked example

Take a source sieve tube with $0.80\unit{mol/L}$ of sucrose beside leaf xylem at $\Psi = -0.80\unit{MPa}$, and a sink tube with $0.40\unit{mol/L}$ beside root xylem at $-0.20\unit{MPa}$. These are illustrative values at $298\unit{K}$. Suppose that the sap is close to equilibrium with the xylem at each end, and use $\Psi_s = -RTc$ and $\Psi_p = \Psi - \Psi_s$:

| | $\Psi$ (MPa) | $\Psi_s$ (MPa) | $\Psi_p$ (MPa) |
|---|---|---|---|
| Source | −0.80 | −1.98 | +1.18 |
| Sink | −0.20 | −0.99 | +0.79 |

The pressure is higher at the source by $0.39\unit{MPa}$, and the sap flows to the sink. Now look at the total: it flows from $\Psi = -0.80$ to $\Psi = -0.20\unit{MPa}$, *towards higher water potential*. This breaks no law. Water potential decides the direction across a membrane that holds solutes back. Along the open tube solutes move with the water, so only pressure (and height) counts. The free energy needed was supplied by loading.

![Diagram with the numbers of the example. On the left the xylem, with sap rising from the sink end at minus 0.20 to the source end at minus 0.80 megapascals. On the right a sieve tube crossed by sieve plates. At the top, the source, sugar is loaded, water enters from the xylem and turgor is 1.18. At the bottom, the sink, sugar is unloaded, water returns to the xylem and turgor is 0.79. Bulk flow goes down the pressure gradient, although the total water potential is higher at the sink](../../../figures/botany/plant-physiology/pressure-flow-source-to-sink.svg)

## Is the pressure enough?

The mean speed $U$ of slow flow through a tube of length $L$ is

$$
U = \frac{k}{\eta}\,\frac{\Delta p}{L},
$$

where $\eta$ is the viscosity of the sap and $k$ the **conductivity** of the tube, in square metres. For an open cylinder of radius $r$, $k = r^2/8$. Sieve plates lower it. *Dimensions:* $\mathrm{m^2}\cdot\mathrm{Pa}/(\mathrm{Pa\,s\cdot m}) = \mathrm{m/s}$.

Continue the example with $\eta = 1.9\times10^{-3}\unit{Pa\,s}$, $U = 0.20\unit{mm/s}$ and $k = 4.0\unit{\mu m^2}$, about a third of the value $12.5\unit{\mu m^2}$ of an open tube with $r = 10\unit{\mu m}$. The gradient needed is

$$
\frac{\Delta p}{L} = \frac{\eta U}{k} = \frac{(1.9\times10^{-3})(2.0\times10^{-4})}{4.0\times10^{-12}} = 9.5\times10^4\unit{Pa/m},
$$

or $0.095\unit{MPa}$ per metre. A difference of $0.39\unit{MPa}$ thus serves about $4.1\unit{m}$. Gravity is left out: it acts on both the sap and the xylem beside it, and largely cancels.

At a mean $0.6\unit{mol/L}$ (molar mass $342\unit{g/mol}$) this speed of $0.72\unit{m/h}$ carries about $15\unit{g}$ of sucrose per hour through each square centimetre of open tube.

**Check against measurements.** Knoblauch and colleagues measured all these quantities in the vine *Ipomoea nil*, morning glory. In a plant $7.5\unit{m}$ long they found $k \approx 1\unit{\mu m^2}$, $\eta = 1.7\times10^{-3}\unit{Pa\,s}$ and $U = 123\unit{\mu m/s}$. The equation then asks for $0.21\unit{MPa}$ per metre. Measured turgor was $1.08\unit{MPa}$ in source leaves and $0.59\unit{MPa}$ in root tips, a difference of $0.49\unit{MPa}$, enough for $2.3\unit{m}$; no sink was more than $2\unit{m}$ from its nearest source.

They then removed the lower leaves of growing plants, so that the sugar had to travel much further. Source turgor rose above $2.2\unit{MPa}$, and the conductivity became five to six times larger, mainly through wider pores in the sieve plates. Both changes are what pressure flow requires.

## Other evidence

- **Girdling.** Removing a ring of bark cuts the phloem but not the wood. Sugar accumulates above the cut, where the tissue often swells, while the roots below are starved.
- **Aphids.** An aphid pushes its fine mouthparts into a single sieve tube. If the insect is cut away, sap continues to ooze from the stump: the contents are under positive pressure.
- **Wound sealing.** Damaged sieve tubes are quickly plugged by proteins and by the polysaccharide callose, which limits the loss of pressurised sap.

## Common mistakes and limits

- **"Xylem goes up, phloem goes down."** Phloem goes from source to sink, which may be upwards.
- **"Sap flows down the gradient of water potential."** The example shows the opposite; pressure drives it.
- **"Companion cells pump the sap along."** They load sugar and maintain the sieve elements. No pump pushes the stream along the tube.
- **"More sugar always means faster transport."** It raises the osmotic pressure but also the viscosity, which rises steeply in concentrated solutions.
- **Tall trees remain a hard case.** The demand for pressure grows with $L$, yet reported source turgor is lower in trees than in small herbs. Wider and longer sieve elements would help, and relays that reload sugar on the way have been proposed. The data are still scarce.
- $\Psi_s = -RTc$ underestimates the osmotic effect of concentrated sucrose, so the example gives only approximate pressures.

## Connections

The page uses the two terms of [Water potential](water-potential.md) at both ends of a tube, and explains why cutting the inner bark described in [Stems and secondary growth](../plant-structure/stems-and-secondary-growth.md) kills a tree. *Transpiration and cohesion-tension* treats the neighbouring stream, pulled under tension where this one is pushed. The sugar itself comes from *photosynthesis*, and *Plant hormones* such as auxin also influence which organs become strong sinks.
