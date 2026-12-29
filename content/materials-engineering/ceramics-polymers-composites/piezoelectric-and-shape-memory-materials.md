---
id: materials-engineering/ceramics-polymers-composites/piezoelectric-and-shape-memory-materials
title: "Piezoelectric and shape-memory materials"
summary: "Solids that turn voltage into strain or recover their shape on heating, and how they work as sensors and actuators."
prerequisites: [materials-engineering/mechanical-behaviour/classes-of-engineering-materials, condensed-matter-physics/crystal-structure/crystal-lattices]
tags: [piezoelectricity, shape-memory, actuators, sensors, martensite]
aliases: ["materiali piezoelettrici", "leghe a memoria di forma", "materiali intelligenti"]
references:
  - title: "Piezoelectricity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Piezoelectricity"
    license: "CC-BY-SA-4.0"
    note: "Checked: direct and converse effect, 20 of the 32 crystal classes, poling, strain of about 0.1% in PZT, multilayer actuators below 150 V. Equations and shape-memory part not checked."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most solids respond to a load by stretching and to heat by expanding slightly. Some couple different kinds of response much more strongly. Squeeze a quartz crystal and electric charge appears on its faces; apply a voltage and it changes length. Bend a nickel-titanium wire, warm it, and it straightens. In both cases the solid itself is the machine: there are no gears or pistons. The two families complement each other. **Piezoelectric** materials give tiny, fast and precise movements. **Shape-memory alloys** give large, forceful and slow ones.

## Where the piezoelectric effect comes from

In a piezoelectric crystal, stress shifts positive and negative ions by different amounts and produces an electric polarisation. This is the **direct effect**, used in sensors. The **converse effect**, strain produced by a field, is used in actuators.

Symmetry decides which crystals can show it. Suppose the [crystal](../../condensed-matter-physics/crystal-structure/crystal-lattices.md) has a centre of inversion. Inversion leaves the crystal and the stress unchanged but reverses the polarisation. The same stress would then have to produce both $P$ and $-P$, so $P = 0$. A piezoelectric crystal must therefore lack a centre of inversion. Of the 32 crystal classes, 21 lack one, and 20 of these are piezoelectric.

The common ceramic PZT, lead zirconate titanate, is made of many small grains with random directions, whose effects cancel. It is **poled**: a strong field, usually applied while hot, aligns the polar regions, and much of the alignment remains. Heating above the Curie temperature destroys it.

## The coupled equations

Consider stress and field along the poling direction only. Let $\varepsilon$ be the strain, $\sigma$ the stress (tension positive), $\mathcal E$ the electric field in $\mathrm{V/m}$ and $\mathcal D$ the electric displacement, the free charge per unit area on the electrodes, in $\mathrm{C/m^2}$. For small signals

$$
\varepsilon = s\,\sigma + d\,\mathcal E, \qquad
\mathcal D = d\,\sigma + \kappa\varepsilon_0\,\mathcal E .
$$

Here $s$ is the compliance at constant field, in $\mathrm{m^2/N}$, $\kappa$ is the relative permittivity at constant stress, $\varepsilon_0 = 8.854\times10^{-12}\unit{F/m}$, and $d$ (in full, $d_{33}$) is the **piezoelectric coefficient**.

The same $d$ appears twice for a thermodynamic reason. Per unit volume, the energy supplied is $\sigma\,\dd\varepsilon + \mathcal E\,\dd\mathcal D$. At constant temperature the function $G$, equal to the free energy minus $\sigma\varepsilon + \mathcal E\mathcal D$, has $\dd G = -\varepsilon\,\dd\sigma - \mathcal D\,\dd\mathcal E$. Its mixed second derivatives are equal, so

$$
\left(\frac{\partial\varepsilon}{\partial\mathcal E}\right)_\sigma = \left(\frac{\partial\mathcal D}{\partial\sigma}\right)_{\mathcal E} = d .
$$

The units agree: $\mathrm{m/V} = \mathrm{C/N}$, because $1\unit{V\,C} = 1\unit{N\,m}$.

How good is the conversion? With no stress, a field stores electrical energy $\tfrac12\kappa\varepsilon_0\mathcal E^2$ per unit volume and creates the strain $d\,\mathcal E$, whose elastic energy is $\tfrac12(d\,\mathcal E)^2/s$. The ratio is the square of the **coupling factor**:

$$
k^2 = \frac{d^2}{s\,\kappa\varepsilon_0} .
$$

## Worked example: a piezoelectric stack

Take PZT with $d = 375\times10^{-12}\unit{m/V}$, $s = 18.8\times10^{-12}\unit{m^2/N}$ and $\kappa = 1700$. Then $k^2 = 0.50$ and $k = 0.70$.

A field of $1.5\unit{MV/m}$ is needed for a useful strain. In a block $10\unit{mm}$ long that would take $15\unit{kV}$. The solution is a stack of 100 layers of $0.1\unit{mm}$, connected electrically in parallel, which needs only $150\unit{V}$. Let the section be $1\unit{cm^2}$.

- **Free stroke:** the strain is $d\,\mathcal E = 5.6\times10^{-4}$, so the stack lengthens by $5.6\unit{\mu m}$.
- **Blocking force:** if the length is held fixed, $\varepsilon = 0$ and $\sigma = -d\,\mathcal E/s = -29.9\unit{MPa}$, a compressive force of $3.0\unit{kN}$.
- **Under load:** between these limits the relation is a straight line. Against a spring as stiff as the stack, $532\unit{N/\mu m}$, the stroke is half the free value, $2.8\unit{\mu m}$ (left panel of the figure).

As a **sensor**, a single PZT disc of $1\unit{cm^2}$ and $1\unit{mm}$ thickness under $100\unit{N}$ gives the charge $Q = dF = 37.5\unit{nC}$. Its capacitance is $\kappa\varepsilon_0A/l = 1.5\unit{nF}$, so the open-circuit voltage is $25\unit{V}$. The charge leaks away slowly, so such a sensor measures changing forces and not permanent ones.

![Left: load line of the piezoelectric stack of the example at 150 V, from the free stroke of 5.6 micrometres to the blocking force of 3.0 kN; a spring as stiff as the stack (dashed) meets it at half stroke. Right: strain of a shape-memory wire that lifts a constant load of 200 MPa, calculated with a smooth assumed transition, at the temperatures of the example on heating and at assumed ones, $30\unit{K}$ lower, on cooling; cooling (dashed) and heating (solid) follow different paths.](../../../figures/materials-engineering/ceramics-polymers-composites/piezo-load-line-and-shape-memory-loop.svg)

## How a shape-memory alloy remembers

Nickel-titanium near equal atomic proportions has two crystal structures. **Austenite**, stable when hot, is cubic. **Martensite**, stable when cold, is less symmetric. The change needs no diffusion: the atoms move together by less than one spacing, so each keeps its neighbours.

1. On cooling, each austenite crystal turns into martensite in several orientations, called variants. Neighbouring variants shear in opposite senses, and the outer shape hardly changes.
2. A stress makes the favoured variants grow at the expense of the others. The metal strains by several per cent. No ordinary plastic slip has occurred.
3. On heating, all variants return to the same austenite lattice, and with it the original shape comes back.

If the hot alloy is loaded, stress alone can create martensite, which disappears on unloading. This is **superelasticity**.

**Stress shifts the transformation.** Let $\Delta h$ be the latent heat per unit mass absorbed on heating, $\rho$ the density and $\varepsilon_t$ the extra strain of the martensite in the direction of the stress. For each phase, per unit mass, $\dd g = -\eta\,\dd T - (\varepsilon/\rho)\,\dd\sigma$, with $\eta$ its entropy. The two phases stay in equilibrium if both $g$ change equally:

$$
-\eta_A\,\dd T - \frac{\varepsilon_A}{\rho}\,\dd\sigma = -\eta_M\,\dd T - \frac{\varepsilon_M}{\rho}\,\dd\sigma .
$$

With $\varepsilon_M - \varepsilon_A = \varepsilon_t$ and $\eta_A - \eta_M = \Delta h/T_0$ at the equilibrium temperature $T_0$,

$$
\frac{\dd\sigma}{\dd T} = \frac{\rho\,\Delta h}{T_0\,\varepsilon_t} .
$$

This is the [Clausius-Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md) with stress in place of pressure. Its sign is positive: tension favours martensite, so a higher temperature is needed to remove it.

**Numbers.** With typical values $\rho = 6450\unit{kg/m^3}$, $\Delta h = 20\unit{kJ/kg}$, $T_0 = 320\unit{K}$ and $\varepsilon_t = 0.06$, the slope is $6.7\unit{MPa/K}$. A stress of $200\unit{MPa}$ raises the transformation temperatures by $30\unit{K}$. If the unloaded alloy recovers between $50$ and $65\,^\circ\mathrm C$, the loaded one does so between about $80$ and $95\,^\circ\mathrm C$.

A wire of diameter $0.5\unit{mm}$ and length $100\unit{mm}$ at this stress carries $39\unit{N}$, the weight of $4.0\unit{kg}$. A recovery of $4\%$ lifts it by $4\unit{mm}$.

## Comparing the two actuators

The work per unit volume of the wire is $200\unit{MPa}\cdot0.04 = 8\unit{MJ/m^3}$. For the stack against a constant load, the work per volume $|\sigma|\,(d\,\mathcal E - s|\sigma|)$ is greatest at half the blocking stress, $(d\,\mathcal E)^2/(4s) = 4.2\unit{kJ/m^3}$, about 1900 times less.

The stack wins in speed, since its voltage can change thousands of times a second. The wire must be heated and then cooled. Heating its $0.127\unit{g}$ by $60\unit{K}$, with specific heat $500\unit{J/(kg\,K)}$ and the latent heat, takes $6.3\unit{J}$, while the work done is $0.157\unit{J}$: an efficiency of $2.5\%$.

## Common mistakes and limits

- **"Every insulator is piezoelectric."** All dielectrics deform a little with the square of the field (electrostriction). The piezoelectric strain is linear and changes sign with the field.
- **Using the linear equations at high field.** Real PZT shows hysteresis and creep, and a strong reversed field depoles it.
- **Pulling on a ceramic stack.** PZT is brittle, so stacks are usually compressed in advance.
- **Expecting two shapes for free.** An ordinary shape-memory part remembers the hot shape. A spring or weight must deform it again when cold.
- **Ignoring fatigue and overstrain.** Too much strain causes slip that heating cannot recover, and repeated cycles change the transformation temperatures.

Both materials are used as [sensors and transducers](../../experimental-methods/instrumentation/sensors-and-transducers.md), and piezoelectric plates generate and detect [ultrasound](../../acoustics/acoustics/ultrasound.md). Their place among other solids is outlined in [classes of engineering materials](../mechanical-behaviour/classes-of-engineering-materials.md). A martensitic change of a different kind, without shape recovery, hardens steel in [heat treatment](../microstructure-and-metals/heat-treatment-of-steel.md).
