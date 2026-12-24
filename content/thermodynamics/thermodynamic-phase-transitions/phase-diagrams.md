---
id: thermodynamics/thermodynamic-phase-transitions/phase-diagrams
title: "Phase diagrams"
summary: "p-T and p-V diagrams with coexistence lines, triple point and critical point."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/phases-of-matter, thermodynamics/temperature-and-heat/equations-of-state]
tags: [thermodynamics, phases, phase-diagrams]
references:
  - title: "Triple point"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Triple_point"
    license: "CC-BY-SA-4.0"
    note: "Triple points of water and carbon dioxide; triple point of liquid water, ice Ih and ice III."
  - title: "Critical point (thermodynamics)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Critical_point_(thermodynamics)"
    license: "CC-BY-SA-4.0"
    note: "Critical constants of water and carbon dioxide; vanishing heat of vaporization."
aliases: [diagrammi di fase, diagramma di stato]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A block of dry ice left on a table shrinks and vanishes without leaving a puddle, while ordinary ice melts. Under enough pressure, though, carbon dioxide does become a liquid, and in a good enough vacuum water ice disappears without melting. The two substances obey the same rules but sit in different places on their maps. A **phase diagram** is that map: it shows which phase is stable at each temperature and pressure. The picture to keep in mind is a map with countries and borders, where a point is a state, a region is a phase, and a border is a set of conditions under which two phases live side by side.

## The p–T diagram

For a pure substance, the axes are the absolute temperature $T$ (in kelvins) and the pressure $p$ (in pascals). At each point the stable [phase](phases-of-matter.md) is the one with the lowest Gibbs free energy per mole. Regions of solid, liquid and gas are separated by three **coexistence curves**:

- the **sublimation curve**, between solid and gas;
- the **melting curve**, between solid and liquid;
- the **vaporization curve**, between liquid and gas. Read upwards from a temperature, it gives the *vapour pressure*; read across from a pressure, it gives the *boiling point*.

![Phase diagram of water (not to scale): the melting curve slopes to the left, the vaporization curve ends at the critical point.](../../../figures/thermodynamics/thermodynamic-phase-transitions/phase-diagram-water.svg)

Why are the borders lines and not bands? Coexistence requires the two phases to have equal free energy per mole, which is one equation for the two unknowns $T$ and $p$; choosing one fixes the other. The [Gibbs phase rule](gibbs-phase-rule.md) turns this counting into a general law, and the [Clausius–Clapeyron equation](clausius-clapeyron-equation.md) gives the slope of each border.

## Triple point and critical point

The three curves meet at the **triple point**, the only state in which solid, liquid and gas coexist. The vaporization curve stops at the **critical point** $(T_c, p_c)$.

| | triple point | critical point |
|---|---|---|
| water | $273.16\unit{K}$, $611.66\unit{Pa}$ | $647.1\unit{K}$, $22.06\unit{MPa}$ |
| carbon dioxide | $216.6\unit{K}$, $0.518\unit{MPa}$ | $304.1\unit{K}$, $7.38\unit{MPa}$ |

The triple point of water is so reproducible that it defined the kelvin until 2019.

Moving up the vaporization curve, the liquid expands and becomes less dense while the vapour becomes denser. At the critical point the two densities meet, the surface between the phases disappears and the latent heat falls to zero. Beyond it there is a single **supercritical fluid**. One can therefore go from liquid to gas without ever boiling: heat the liquid at a pressure above $p_c$, then lower the pressure at a temperature above $T_c$. The border has been walked around rather than crossed.

No such end has been found for the melting curve. A crystal has a regular pattern and a liquid has none, and a pattern is either there or not; it cannot fade away continuously, as a difference in density can.

## Reading the diagram: water and carbon dioxide

![Phase diagrams of water and carbon dioxide drawn to scale, with a logarithmic pressure axis: sublimation curves dash-dotted, melting curves dashed, vaporization curves solid. The horizontal dashed line is atmospheric pressure. It passes above the triple point of water, crossing the liquid region, but below that of carbon dioxide, which goes straight from solid to gas.](../../../figures/thermodynamics/thermodynamic-phase-transitions/water-and-co2-phase-diagrams.svg)

**Worked example: heating at one atmosphere.** Follow the horizontal line $p = 101.3\unit{kPa}$ from left to right in each panel of the figure.

- *Water.* The line lies above the triple-point pressure, by a factor $101\,325/611.66 \approx 166$. It crosses the melting curve at $273.15\unit{K}$ and the vaporization curve at $373.1\unit{K}$. Ice melts, then the water boils.
- *Carbon dioxide.* The line lies below the triple-point pressure, by a factor of about $5$. It meets only the sublimation curve, at $194.7\unit{K} = -78.5^\circ\mathrm{C}$. Dry ice turns directly into gas at that temperature.

At $20^\circ\mathrm{C}$ the vaporization curve of carbon dioxide passes through $5.7\unit{MPa}$. A cylinder at room temperature that holds both liquid and gas is therefore at $57$ times atmospheric pressure, and stays there as gas is drawn off, until the last liquid has gone. Above $31^\circ\mathrm{C}$ no pressure, however large, will produce a separate liquid.

## The slope of the melting curve

For most substances the melting curve leans to the right: squeezing favours the denser phase, which is the solid. Water is an exception. Ice floats, so the liquid is the denser phase, pressure favours it, and the curve leans to the left. The effect is small, about $0.0075\unit{K}$ per atmosphere, too small to see on the scale of the figure near ordinary pressures. It goes on until about $210\unit{MPa}$ and $-22^\circ\mathrm{C}$, where a denser form of ice takes over and the curve turns to the right. The complete diagram of water contains many more solid regions and triple points of this kind.

## The p–V diagram and the lever rule

Plotted against volume instead of temperature, each border opens into an area, because coexisting phases have the same $T$ and $p$ but different volumes. Between liquid and vapour the area is a **dome**.

![Pressure against volume per kilogram for water, both axes logarithmic. Inside the dome liquid and vapour coexist, and the isotherms at 100, 200 and 300 °C are horizontal; the critical point is at the top. The diamond marks the worked example, 1 kg of water in 0.050 cubic metres at 200 °C.](../../../figures/thermodynamics/thermodynamic-phase-transitions/water-saturation-dome.svg)

The ends of each horizontal line are the volumes per kilogram of the saturated liquid, $v_l$, and of the saturated vapour, $v_g$. A state in between is a mixture. If a fraction $x$ of the mass is vapour, the total volume per kilogram is $v = (1 - x)\,v_l + x\,v_g$, which solves to the **lever rule**

$$
x = \frac{v - v_l}{v_g - v_l} .
$$

**Worked example.** Seal $1.00\unit{kg}$ of water in a rigid $0.050\unit{m^3}$ vessel and heat it to $200^\circ\mathrm{C}$, where $v_l = 0.00116\unit{m^3/kg}$ and $v_g = 0.1272\unit{m^3/kg}$. Then

$$
x = \frac{0.0500 - 0.0012}{0.1272 - 0.0012} = 0.39 .
$$

The vessel holds $0.39\unit{kg}$ of steam and $0.61\unit{kg}$ of liquid, at the vapour pressure $1.55\unit{MPa}$. By volume the proportions are very different: the liquid fills only $0.7$ of the $50$ litres.

**Check (limits).** At $v = v_l$ the rule gives $x = 0$, all liquid; at $v = v_g$ it gives $x = 1$, all vapour. Both sides are pure numbers.

## Common mistakes and limits

- **"Water always boils at $100^\circ\mathrm{C}$."** That is one point of the vaporization curve, at one atmosphere.
- **"No liquid water below the boiling curve, so puddles cannot evaporate."** The diagram describes a pure substance at total pressure $p$. In air, what matters is the *partial* pressure of the vapour, which is usually below the vapour pressure, so puddles do evaporate.
- **"The triple point is the melting point."** For water they differ by $0.01\unit{K}$, partly from the pressure and partly from dissolved air.
- **Expecting the diagram to give rates or metastable phases.** It shows equilibrium only. Diamond persists at room conditions, although graphite is stable there.
- **Using it for mixtures.** Composition is then a further variable, and new features appear, such as eutectic points.

## Connections

The reason for the borders is in [conditions for phase equilibrium](conditions-for-phase-equilibrium.md). The diagram is a projection of the surface described in [equations of state](../temperature-and-heat/equations-of-state.md), and the [van der Waals equation](van-der-waals-equation.md) is the simplest model that reproduces the dome and its critical point.
