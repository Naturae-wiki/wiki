---
id: structural-engineering/geotechnical-and-hydraulic-engineering/soil-phase-relations
title: "Soil classification and phase relations"
summary: "Grain size and plasticity, void ratio, water content, degree of saturation and unit weights."
prerequisites: [mechanics/newtonian-dynamics/weight]
tags: [soil-mechanics, void-ratio, water-content, unit-weight, soil-classification]
aliases: [relazioni tra le fasi del terreno, classificazione dei terreni, indice dei vuoti]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Void ratio"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Void_ratio
    license: CC-BY-SA-4.0
    note: "Definitions of void ratio and porosity, total volume as solids plus voids, and loose versus dense soils checked."
---

Fill a jar with dry sand and it looks full, yet you can still pour in a good deal of water. The water goes into the gaps between the grains. A soil is therefore not one material but three: **solid** mineral grains, **water** and **air**, the last two sharing the gaps, which are called **voids** or pores. To describe a soil we need two kinds of information. One is what the grains are like: large or small, all alike or mixed, sticky or not. The other is how the grains, water and air are packed together at this moment. The first gives the soil its name and changes little. The second is its **state**, and it changes whenever the soil is compacted, wetted or dried.

## Naming a soil: grain size and plasticity

Coarse soils are classified mainly by **grain size**. A common set of limits puts clay below $0.002\unit{mm}$, silt from there to $0.063\unit{mm}$, sand up to $2\unit{mm}$ and gravel up to $63\unit{mm}$. Some national systems use slightly different limits. Sieves sort the coarse grains, and the settling speed in water sorts the fine ones. The result is a **grading curve**: for each size $d$, the percentage of the dry mass made of finer grains.

Write $d_{10}$ for the size with 10% of the mass finer, and $d_{60}$ for the size with 60% finer. Their ratio is the **uniformity coefficient**

$$
C_u = \frac{d_{60}}{d_{10}} .
$$

A value near 1 means grains of almost one size. A large value, with a smooth curve, means a **well graded** soil, in which small grains can fill the gaps between large ones. In the right panel of the figure the uniform sand has $C_u = 0.386/0.250 = 1.5$ and the well graded one $C_u = 0.749/0.125 = 6.0$.

Fine soils behave according to how their minerals interact with water, so size alone says little. They are classified by **plasticity**, the ability to be moulded without cracking. As a clay dries it passes from a liquid slurry to a plastic paste and then to a crumbling solid. Two standard tests fix the water contents at these changes, the **liquid limit** $w_L$ and the **plastic limit** $w_P$. Their difference is the **plasticity index** $I_P = w_L - w_P$, the range of water content over which the soil is plastic. The natural water content $w$ is located in that range by the **liquidity index**

$$
I_L = \frac{w - w_P}{w_L - w_P} ,
$$

which is 0 at the plastic limit and 1 at the liquid limit. A clay with $w_L = 50\%$, $w_P = 25\%$ and $w = 30\%$ has $I_P = 25\%$ and $I_L = 0.20$: it is near the stiff end of the range.

## The three phases

Now imagine that the grains of a sample are melted into one block, with the water above it and the air on top. This **phase diagram** is the left panel of the figure. The volumes add up: $V = V_s + V_w + V_a$, for solids, water and air, and the volume of voids is $V_v = V_w + V_a$. The masses add up too, with that of the air neglected: $m = m_s + m_w$.

![Left: phase diagram of the soil sample in the worked example, with volumes to scale. Right: grading curves of two example sands. The uniform sand (dashed, squares) rises steeply, the well graded sand (solid, circles) gradually. Dotted lines mark 10% and 60% finer.](../../../figures/structural-engineering/geotechnical-and-hydraulic-engineering/phase-diagram-and-grading.svg)

Four ratios without units describe the state:

- **Void ratio** $e = V_v/V_s$, voids compared with solids. It can exceed 1.
- **Porosity** $n = V_v/V$, voids compared with the whole. It is always below 1.
- **Degree of saturation** $S = V_w/V_v$, the fraction of the voids filled with water, from 0 (dry) to 1 (saturated).
- **Water content** $w = m_w/m_s$, a ratio of masses. Its base is the *dry* mass, so it can exceed 100% in very soft or organic soils.

Void ratio and porosity carry the same information. Divide the numerator and denominator of $n = V_v/(V_s + V_v)$ by $V_s$:

$$
n = \frac{e}{1+e}, \qquad e = \frac{n}{1-n} .
$$

Engineers often prefer $e$, because when a soil is squeezed the grains hardly change volume. Then $V_s$ is constant, and a change of $e$ is directly proportional to the change of total volume.

## Linking the ratios to weight

One property of the grains is still needed: the **specific gravity** $G_s = \rho_s/\rho_w$, the density of the solid mineral divided by that of water, $\rho_w = 1000\unit{kg/m^3}$. For many sands and clays it is between about 2.6 and 2.8.

Take a sample with $V_s = 1$ in any unit of volume. By definition its voids occupy $e$, its water $Se$, and its total volume is $1 + e$. The mass of solids is $G_s\rho_w$ and that of water is $Se\rho_w$. The water content is then $w = Se\rho_w/(G_s\rho_w)$, which gives the most useful relation of the subject:

$$
S\,e = w\,G_s .
$$

The **unit weight** $\gamma$ is [weight](../../mechanics/newtonian-dynamics/weight.md) per unit volume, $\gamma = \rho g$, usually in $\mathrm{kN/m^3}$. For water $\gamma_w = 9.81\unit{kN/m^3}$. Dividing the weight of the sample, $(G_s + Se)\gamma_w$, by its volume gives

$$
\gamma = \frac{G_s + S e}{1 + e}\,\gamma_w .
$$

Two special cases have their own names. With $S = 0$ we get the **dry unit weight** $\gamma_d = G_s\gamma_w/(1+e)$, and with $S = 1$ the **saturated unit weight** $\gamma_\text{sat} = (G_s + e)\gamma_w/(1+e)$. Replacing $Se$ by $wG_s$ in the general formula gives $\gamma = G_s(1+w)\gamma_w/(1+e)$, so

$$
\gamma_d = \frac{\gamma}{1 + w} .
$$

This is how the dry unit weight is found for a damp soil. It measures the mass of grains packed into each cubic metre, and for this reason it is used to check compaction in embankments.

## Worked example

A steel ring of volume $200\unit{cm^3}$ is filled with undisturbed soil. The soil has a mass of $380\unit{g}$, and $316\unit{g}$ after drying in an oven. The grains have $G_s = 2.68$.

1. Water: $m_w = 380 - 316 = 64\unit{g}$, so $V_w = 64\unit{cm^3}$ and $w = 64/316 = 20.3\%$.
2. Solids: $V_s = 316/2.68 = 117.9\unit{cm^3}$.
3. Voids: $V_v = 200 - 117.9 = 82.1\unit{cm^3}$, of which $82.1 - 64 = 18.1\unit{cm^3}$ is air.
4. State: $e = 82.1/117.9 = 0.696$, $n = 82.1/200 = 0.410$ and $S = 64/82.1 = 0.780$.
5. Unit weights: $\rho = 380/200 = 1.90\unit{g/cm^3}$, so $\gamma = 1.90 \times 9.81 = 18.6\unit{kN/m^3}$, and $\gamma_d = 18.64/1.2025 = 15.5\unit{kN/m^3}$.

If rain filled all the voids without changing the volume, the unit weight would rise to $\gamma_\text{sat} = (2.68 + 0.696)\times 9.81/1.696 = 19.5\unit{kN/m^3}$, and the water content to $e/G_s = 26.0\%$.

**Checks.** The product $wG_s = 0.2025 \times 2.68 = 0.543$ equals $Se = 0.780 \times 0.696 = 0.543$. In the formula for $\gamma$ all ratios are pure numbers, so $\gamma$ has the units of $\gamma_w$, as it must. In the limit $e \to 0$ there are no voids, and $\gamma \to G_s\gamma_w$, the unit weight of solid mineral.

## How dense is dense? Limits and mistakes

Geometry gives a feeling for the values of $e$. Equal spheres stacked in a simple cubic pattern have $e = 6/\pi - 1 = 0.91$. In the densest possible packing they have $e = 3\sqrt2/\pi - 1 = 0.35$. Real sands need not stay between these values, because their grains are neither equal nor spherical. A sand is therefore compared with its own loosest and densest states in standard tests, through the **density index** $I_D = (e_\text{max} - e)/(e_\text{max} - e_\text{min})$.

Mistakes to avoid:

- **Dividing the water by the wet mass.** In the example this gives $64/380 = 16.8\%$ instead of $20.3\%$, and the relation $Se = wG_s$ then fails.
- **Confusing $w$ with $S$.** A soil at 26% water content can be fully saturated, as above.
- **Accepting $S > 1$.** It is impossible, and signals an error in the measured volume, in the masses or in $G_s$.
- **Reading $\gamma_d$ as the weight of a soil that has been dried.** It is the weight of solids divided by the *present* volume. A clay that really dries also shrinks.

The model has limits too. It says how much void there is, not how it is arranged. Two samples with equal $e$ can differ in permeability and strength, because pore size and grain contacts differ.

These quantities enter most later calculations. The unit weights give the stress at depth in [effective stress](effective-stress.md), the size of the pores governs [seepage through soils](seepage-through-soils.md), and the decrease of $e$ under load is the settlement studied in [consolidation of clay](consolidation-of-clay.md).
