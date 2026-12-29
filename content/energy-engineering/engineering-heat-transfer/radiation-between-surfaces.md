---
id: energy-engineering/engineering-heat-transfer/radiation-between-surfaces
title: "Radiation exchange between surfaces"
summary: "View factors, grey surfaces as resistances, and radiation shields."
prerequisites: [thermodynamics/temperature-and-heat/thermal-radiation, energy-engineering/engineering-heat-transfer/thermal-resistance-networks]
tags: [heat-transfer, thermal-radiation, view-factor, radiation-shield]
aliases: [scambio termico per irraggiamento tra superfici, fattore di vista, schermi radiativi]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Fast hierarchical low-rank view factor matrices for thermal irradiance on planetary surfaces"
    author: "Samuel F. Potter, Stefano Bertone, Norbert Schörghofer, Erwan Mazarico"
    url: "https://arxiv.org/abs/2209.07632"
    license: CC-BY-4.0
    note: "Checked: view factor kernel cos cos / (pi r^2) with a visibility condition, and radiosity as emitted plus reflected flux."
---

Two warm surfaces facing each other exchange heat even across a vacuum. Each one emits [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md), and each receives part of what the other sends out. The net heat flow depends on three things: the two temperatures, how much of each surface's view is filled by the other, and how much of the arriving radiation is reflected instead of absorbed.

Reflection seems to make the problem hard, since radiation can bounce back and forth many times. There is a simple way to account for all the bounces at once. We follow the total radiation leaving each surface, and the exchange turns into a circuit of resistances.

## The view factor

The **view factor** $F_{ij}$ is the fraction of the radiation leaving surface $i$ that travels directly to surface $j$. It is a pure number between $0$ and $1$. We assume that surfaces are **diffuse**: the intensity they send out is the same in every direction. We also assume that this radiation is uniform over each surface and that the medium between them is transparent.

If a diffuse surface sends out a total $J$ in $\mathrm{W/m^2}$, its intensity is $J/\pi$ per unit solid angle and unit projected area. A small area $\dd A_i$ shows the projected area $\cos\theta_i\,\dd A_i$ in a direction at angle $\theta_i$ from its normal. Seen from it, an area $\dd A_j$ at distance $r$ fills the solid angle $\cos\theta_j\,\dd A_j/r^2$. The power travelling from one to the other is the product of the three. Integrating and dividing by the total $J_iA_i$ leaving surface $i$,

$$
F_{ij} = \frac{1}{A_i}\int_{A_i}\int_{A_j}\frac{\cos\theta_i\,\cos\theta_j}{\pi r^2}\,\dd A_j\,\dd A_i ,
$$

where only pairs of points that see each other are counted. The view factor is purely geometric. Two rules follow.

- **Reciprocity.** The double integral is unchanged when $i$ and $j$ are swapped, so $A_iF_{ij} = A_jF_{ji}$.
- **Summation.** In a closed enclosure all the radiation arrives somewhere, so $\sum_jF_{ij} = 1$. The sum includes $F_{ii}$, which is zero for a flat or convex surface but not for a concave one.

**Example.** A convex body of area $A_1$ sits inside a closed shell of area $A_2$. All its radiation reaches the shell, so $F_{12} = 1$. By reciprocity $F_{21} = A_1/A_2$, and by summation the shell sees itself with $F_{22} = 1 - A_1/A_2$. No integral was needed.

For two equal parallel discs of radius $r$ on a common axis at distance $L$, the integral gives

$$
F_{12} = \tfrac12\left(X - \sqrt{X^2 - 4}\right), \qquad X = 2 + \frac{L^2}{r^2} .
$$

At $L = r$ this is $0.38$, so $62\%$ of the radiation escapes past the other disc. Far away $X$ is large and $F_{12} \approx 1/X \approx (r/L)^2$, an inverse-square law.

![Left: view factor between two equal coaxial discs of radius r against their distance L, with the inverse-square limit; the dot marks L = r. Right: the resistance network for two grey surfaces that see nothing else, between the emissive powers of the two surfaces.](../../../figures/energy-engineering/engineering-heat-transfer/view-factor-and-radiation-network.svg)

## Grey surfaces as resistances

A **grey** surface has an emissivity $e$ that is the same at all wavelengths. With diffuse emission this makes its absorptivity equal to $e$ for any incoming radiation. An opaque surface reflects what it does not absorb, a fraction $1 - e$.

Let $G$ be the radiation arriving per unit area. The radiation leaving per unit area is the **radiosity** $J$, in $\mathrm{W/m^2}$. It is the sum of emitted and reflected parts:

$$
J = e\,\sigma T^4 + (1 - e)\,G ,
$$

with $T$ in kelvins and $\sigma = 5.670\times10^{-8}\unit{W/(m^2\,K^4)}$. The net power leaving a surface of area $A$ is what goes out minus what comes in, $P = A\,(J - G)$. For $e < 1$, solve the first equation for $G$ and substitute:

$$
P = A\left(J - \frac{J - e\sigma T^4}{1 - e}\right)
= \frac{Ae}{1 - e}\left(\sigma T^4 - J\right)
= \frac{\sigma T^4 - J}{(1 - e)/(Ae)} .
$$

This has the form of a [thermal resistance](thermal-resistance-networks.md): a difference of potentials divided by a **surface resistance** $(1 - e)/(Ae)$. The potentials are now $\sigma T^4$ and $J$ rather than temperatures, so the resistances are in $\mathrm{m^{-2}}$. For a black surface, $e = 1$, the resistance vanishes and $J = \sigma T^4$.

Between two surfaces, $i$ sends $A_iF_{ij}J_i$ to $j$ and receives $A_jF_{ji}J_j$. By reciprocity the net exchange is

$$
P_{ij} = A_iF_{ij}\,(J_i - J_j) = \frac{J_i - J_j}{1/(A_iF_{ij})} ,
$$

which defines the **space resistance** $1/(A_iF_{ij})$.

If two surfaces form a closed enclosure, the same $P$ crosses three resistances in series:

$$
P = \frac{\sigma\,(T_1^4 - T_2^4)}{\dfrac{1 - e_1}{A_1e_1} + \dfrac{1}{A_1F_{12}} + \dfrac{1 - e_2}{A_2e_2}} .
$$

Two cases are used often. For **large parallel plates** at a small distance, $A_1 = A_2 = A$ and $F_{12} = 1$, so the sum is $(1/e_1 + 1/e_2 - 1)/A$. For a **small convex body in a large enclosure**, $F_{12} = 1$ and $A_1/A_2 \to 0$. The third term is then negligible, the first two add to $1/(A_1e_1)$, and $P = e_1\sigma A_1(T_1^4 - T_2^4)$. The emissivity of the enclosure drops out, because a large cavity absorbs nearly everything after many reflections.

## Radiation shields

A **radiation shield** is a thin sheet of low emissivity placed between two surfaces. It supplies no heat of its own. In the steady state it floats at the temperature at which it passes on what it receives. In the network it adds two surface resistances and one more space resistance.

For parallel plates with emissivity $e$ and a shield with emissivity $e_s$ on both sides, each gap contributes $1/e + 1/e_s - 1$, so

$$
\frac PA = \frac{\sigma\,(T_1^4 - T_2^4)}{2\left(\dfrac1e + \dfrac1{e_s} - 1\right)} .
$$

If the shield has the same emissivity as the plates, the resistance doubles and the flow halves. With $N$ such shields there are $N + 1$ equal gaps, and the flow is divided by $N + 1$.

**Worked example.** Two large plates at $T_1 = 600\unit{K}$ and $T_2 = 300\unit{K}$ both have $e = 0.8$.

1. **Potentials.** $\sigma T_1^4 = 7348$ and $\sigma T_2^4 = 459\unit{W/m^2}$, a difference of $6889\unit{W/m^2}$. This is the flux between black plates.
2. **Without a shield.** The resistance for one square metre is $1/0.8 + 1/0.8 - 1 = 1.5$, so the flux is $6889/1.5 = 4593\unit{W/m^2}$.
3. **Radiosities.** Each surface resistance is $0.2/0.8 = 0.25$. Hence $J_1 = 7348 - 0.25\times4593 = 6200$ and $J_2 = 459 + 0.25\times4593 = 1607\unit{W/m^2}$. Their difference is $4593\unit{W/m^2}$, as the space resistance of $1$ requires.
4. **With a polished shield**, $e_s = 0.05$. Each gap has $1/0.8 + 1/0.05 - 1 = 20.25$, the total is $40.5$, and the flux is $170\unit{W/m^2}$. One sheet cuts the flow by a factor of $27$.
5. **Shield temperature.** The two gaps are equal, so $T_s^4 = (T_1^4 + T_2^4)/2$ and $T_s = 512\unit{K}$. It is well above the average of $450\unit{K}$, because the fourth powers are averaged.

## Checks, limits and common mistakes

**Dimensions.** $\sigma T^4$ is in $\mathrm{W/m^2}$ and the resistances in $\mathrm{m^{-2}}$, so the ratio is in watts. **Limiting cases.** With $e_1 = e_2 = 1$ the network reduces to $P = A_1F_{12}\,\sigma(T_1^4 - T_2^4)$. As $e_s \to 0$ the resistance of the shield grows without limit and the flow vanishes.

- **Using degrees Celsius.** The fourth powers need absolute temperatures.
- **Swapping the indices of the view factor.** $F_{12}$ and $F_{21}$ differ when the areas differ. The product $A_1F_{12}$ is the symmetric quantity.
- **Forgetting the surroundings.** If two surfaces do not enclose each other, the room or the sky is a third surface with its own node.
- **Multiplying by $e_1e_2$.** The product $e_1e_2F_{12}$ counts the first absorption and omits later reflections. For the plates above it gives $0.64$ instead of $1/1.5 = 0.67$, and the error grows for shinier surfaces.
- **Assuming a surface is grey for sunlight and infrared alike.** White paint reflects most sunlight but emits infrared well. Solar problems treat the two bands separately.
- **Ignoring other paths.** Air between plates and shield also conducts and convects. Shields work best in a vacuum.

The network is the basis of [spacecraft thermal control](../../aerospace-engineering/spaceflight/spacecraft-thermal-control.md), where radiation is the way to reject heat to space. It also explains the selective coatings of [solar thermal collectors](../../energy-engineering/renewable-energy-and-storage/solar-thermal-energy.md), and it adds a parallel path to the surface film in [resistance networks](thermal-resistance-networks.md) near room temperature.
