---
id: botany/plant-physiology/stomata
title: "Stomata"
summary: "The pores that trade water for carbon dioxide, how guard cells open and close them, and what they respond to."
prerequisites: [botany/plant-structure/leaves, botany/plant-physiology/water-potential]
tags: [stomata, guard-cells, transpiration, gas-exchange, abscisic-acid]
aliases: ["stomi", "cellule di guardia"]
references:
  - title: "Biology 2e, Transport of Water and Solutes in Plants"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66600/index.cnxml
    license: CC-BY-4.0
    note: "Two guard cells per pore; cuticle; response to light, leaf water status and carbon dioxide; balance of uptake and water loss."
  - title: "Biology 2e, Plant Sensory Systems and Responses"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66601/index.cnxml
    license: CC-BY-4.0
    note: "Phototropins in stomatal opening; dry soil raises abscisic acid, which closes stomata; closure on bacterial infection."
  - title: "Structural and Functional Insights into the Role of Guard Cell Ion Channels in Abiotic Stress-Induced Stomatal Closure"
    author: "Hamdy Kashtoh, Kwang-Hyun Baek"
    url: https://doi.org/10.3390/plants10122774
    license: CC-BY-4.0
    note: "Proton pump and inward potassium channels in opening; anion efflux, depolarisation and outward potassium channels in closing; abscisic acid receptors, phosphatases and kinases."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A leaf needs carbon dioxide from the air, and the path that lets it in also lets water vapour out. The cuticle blocks both gases almost completely. **Stomata** are the adjustable gaps in this seal: pores in the epidermis, each between two **guard cells** that change shape as they gain or lose water. A plant cannot take up carbon dioxide through open stomata without risking water loss, but the width of the pores can be adjusted within minutes.

## Two gases, one pore

Both gases move through the pore by diffusion, each down its own gradient. Write the fluxes per unit leaf area as a conductance times a difference in mole fraction:

$$
E = g_s\,(w_i - w_a), \qquad A = \frac{g_s}{1.6}\,(c_a - c_i).
$$

Here $E$ is transpiration, $A$ is net carbon dioxide uptake, $g_s$ is the stomatal conductance to water vapour, $w_i$ and $w_a$ are the mole fractions of water vapour inside and outside the leaf, and $c_a$ and $c_i$ those of carbon dioxide. The factor $1.6$ is the ratio of the two diffusion coefficients in air: carbon dioxide is the heavier molecule and diffuses more slowly. These equations neglect the thin layer of still air on the leaf, which is added below.

The gradients are very unequal. The air spaces inside a leaf are close to saturated with vapour. At 25 °C the saturation pressure is $3.17\ \unit{kPa}$, so if the outside air is at the same temperature and 50% relative humidity, the difference is

$$
w_i - w_a = \frac{0.5 \times 3.17}{101.3} = 0.0156 .
$$

For carbon dioxide, with $420$ parts per million outside and a typical $280$ inside, the difference is only $0.00014$. The water gradient is about 110 times steeper. Dividing one equation by the other removes the conductance:

$$
\frac{E}{A} = 1.6\,\frac{w_i - w_a}{c_a - c_i} = 1.6 \times \frac{0.0156}{0.00014} \approx 180 .
$$

About 180 molecules of water leave for each molecule of carbon dioxide gained. The size and number of pores do not appear explicitly. The ratio depends on the dryness of the air, on leaf temperature, and on how far photosynthesis pulls $c_i$ down.

## How a small pore area passes so much gas

Open pores usually cover only around one per cent of the leaf surface, yet a leaf can lose water at a sizeable fraction of the rate of a wet surface. The reason is geometry. Gas approaches a small hole from all sides, so the resistance outside it is that of a short distance comparable with the pore diameter, not of a thick layer of air.

For a pore of area $a$, depth $l$ and equivalent diameter $d$, the resistance is that of the tube plus one end correction of $\pi d/8$ at each mouth. With $n$ pores per unit leaf area and molar volume of air $V_m$,

$$
g_s = \frac{n\,a\,D}{V_m\,\left(l + \pi d/4\right)} .
$$

Take $n = 150$ pores per square millimetre, an elliptical slit $14\ \unit{\mu m}$ long and $4\ \unit{\mu m}$ wide, $l = 10\ \unit{\mu m}$, $D = 2.5\times10^{-5}\ \unit{m^2/s}$ and $V_m = 0.0245\ \unit{m^3/mol}$. The area of one pore is $\pi \times 14 \times 4/4 = 44\ \unit{\mu m^2}$, equivalent to a circle with $d = 7.5\ \unit{\mu m}$. The pores then cover 0.66% of the leaf, and $g_s = 0.42\ \unit{mol.m^{-2}.s^{-1}}$. This is within the range measured on well-watered crop leaves, a few tenths of a mole per square metre per second.

![Panel A: calculated conductance to water vapour against pore width, for 150 pores per square millimetre. The solid curve is the stomata alone; the dashed curve adds a boundary layer of conductance 2 in series and flattens more at wide openings. Panel B: when conductance falls, transpiration (dashed) falls in proportion, while carbon dioxide uptake (solid) falls less at first, because the concentration inside the leaf also drops.](../../../figures/botany/plant-physiology/stomatal-conductance-and-water-cost.svg)

The still air on the leaf, the **boundary layer**, acts in series with the pores: $1/g = 1/g_s + 1/g_b$. In moving air $g_b$ is large and the stomata control the flux. In still air, or on a large leaf, $g_b$ is small, and changing the pore width changes transpiration less.

## How guard cells move

Opening is a problem of [water potential](water-potential.md) turned into shape.

1. **Protons out.** A proton pump in the guard-cell plasma membrane, driven by ATP, exports $\mathrm{H^+}$ and makes the inside more negative.
2. **Potassium in.** The negative voltage opens inward-rectifying potassium channels and pulls $\mathrm{K^+}$ into the cell. Chloride, nitrate and malate made in the cell balance the charge. Most of the solute is stored in the vacuole, and sugars can contribute too.
3. **Water in.** The solute potential falls, water enters by osmosis, and turgor rises.
4. **Shape change.** Cellulose microfibrils run around the guard cell like hoops, so it can hardly become thicker, and the pair is joined at both ends. In kidney-shaped guard cells the swelling makes the cells longer and they bow apart. In grasses the guard cells are dumbbell-shaped: the bulbous ends swell and push the straight middle parts away from each other.

The size of the effect follows from $\Psi_s = -RTc$. Adding $300\ \unit{mol/m^3}$ of potassium balanced by $150\ \unit{mol/m^3}$ of doubly charged malate adds $450\ \unit{mol/m^3}$ of particles. At 298 K the solute potential falls by $8.314 \times 298 \times 450 = 1.1\times10^{6}\ \unit{Pa}$, or $1.1\ \unit{MPa}$. At equilibrium with the same surroundings, turgor rises by about that much.

Closing is not simply the pump switching off. Anion channels open and let chloride, nitrate and malate out. The loss of negative charge depolarises the membrane, which opens outward potassium channels; potassium follows, then water, and the pore narrows.

## What the pores respond to

- **Light.** Blue light is absorbed by phototropins in the guard cells and activates the proton pump. Red light acts largely through photosynthesis, partly by lowering $c_i$.
- **Carbon dioxide.** A low internal concentration favours opening; a high one favours closing. In darkness respiration raises $c_i$, which, together with the loss of the light signal, closes most stomata.
- **Dry soil and dry leaves.** Abscisic acid accumulates. Its receptors switch off a group of phosphatases, which frees protein kinases that activate the anion channels and restrain the pump.
- **Dry air.** Stomata tend to narrow as the vapour difference between leaf and air grows, which limits the rise in transpiration.
- **Microbes.** Many leaves close their stomata on contact with bacterial molecules. Some pathogens produce compounds that reopen them.

A circadian clock also acts on guard cells, so some rhythm of opening persists for a time in constant conditions. When signals conflict, their effects combine: in a droughted plant at noon, abscisic acid usually outweighs light.

## Worked example: closing halfway

Start from $g_s = 0.30\ \unit{mol.m^{-2}.s^{-1}}$ and the gradients above. Transpiration is $0.30 \times 0.0156 = 4.7\times10^{-3}\ \unit{mol.m^{-2}.s^{-1}}$. Uptake is $(0.30/1.6)\times 140\times10^{-6} = 26\times10^{-6}\ \unit{mol.m^{-2}.s^{-1}}$.

Now halve the conductance. Transpiration halves, to $2.3\times10^{-3}\ \unit{mol.m^{-2}.s^{-1}}$. Uptake does not, because $c_i$ is free to fall. As a simple model let uptake be proportional to it, $A = k c_i$, with $k = 26.25/280 = 0.094\ \unit{mol.m^{-2}.s^{-1}}$. Setting this equal to the diffusive supply, with $g_c = g_s/1.6$, gives

$$
A = \frac{g_c\,k}{g_c + k}\,c_a .
$$

For $g_s = 0.15$ we have $g_c = 0.094$, equal to $k$, so $c_i = 210$ parts per million and $A = 20\times10^{-6}\ \unit{mol.m^{-2}.s^{-1}}$. The leaf saves 50% of its water and loses 25% of its carbon gain. The limits make sense: as $g_c \to 0$ uptake becomes $g_c c_a$, limited by the pores; for large $g_c$ it tends to $k c_a$, limited by the chloroplasts, and opening further costs water for little gain. Partial closure in dry conditions therefore improves the ratio of carbon to water.

The model leaves out respiration and the saturation of photosynthesis at high carbon dioxide, and it holds leaf temperature fixed. In a real leaf less evaporation means less cooling, and a warmer leaf has a larger $w_i$.

## Common mistakes and limits

- **"Guard cells open because they become flaccid."** In the usual case it is the reverse: high turgor opens, low turgor closes.
- **"Stomata are found only on the lower surface."** That is common in trees. Many herbs and grasses have them on both sides, and floating leaves mostly on top.
- **"Closed stomata stop water loss."** A small loss continues through the cuticle and through leaky pores.
- **"Stomata open by day in every plant."** Plants with CAM photosynthesis open them mainly at night, when the air is cooler and more humid.
- **"Transpiration is pure waste."** It cools the leaf and carries minerals in the xylem, though its rate is largely a consequence of the need for carbon dioxide.

## Connections

The position of the pores and the air spaces behind them belong to [leaves](../plant-structure/leaves.md). The vapour lost here creates the tension that lifts water in *Transpiration and cohesion-tension*. *C4 and CAM photosynthesis* change the terms of the trade: C4 leaves work at a lower $c_i$, and CAM plants move uptake to the night. The wider roles of abscisic acid are described in *Plant hormones*.
