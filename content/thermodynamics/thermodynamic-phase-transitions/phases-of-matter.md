---
id: thermodynamics/thermodynamic-phase-transitions/phases-of-matter
title: "Phases of matter"
summary: "Solids, liquids and gases as phases, and phase coexistence."
prerequisites: [thermodynamics/temperature-and-heat/latent-heat]
tags: [thermodynamics, phases, phase-transitions]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.3 \"Phase Change and Latent Heat\": phases and phase changes."
  - title: "Phase (matter)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Phase_(matter)"
    license: "CC-BY-SA-4.0"
    note: "Definition of a phase, the difference between phase and state of matter, coexisting liquid phases."
aliases: [stati della materia, stati di aggregazione della materia]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A glass of iced water holds one substance in two forms. The cubes are hard, the water flows, and there is a sharp surface where one ends and the other begins; above them is a third form, water vapour mixed with the air. Nothing chemical distinguishes them: each is made of the same molecules, arranged differently. A **phase** is such a form of matter, and the picture to keep in mind is of the same molecules organized in different ways, with temperature and pressure deciding which arrangement wins. This page says what counts as a phase, why the winner changes, and why the change can be delayed.

## What counts as a phase

A **phase** is a region of matter that is uniform in chemical composition and in physical properties such as density, refractive index and crystal structure, and is separated from other phases by a boundary where these properties change abruptly. The boundary is only a few molecules thick in most cases.

Two rules help in counting:

- **Separate pieces of the same kind are one phase.** Ten ice cubes in a glass are a single solid phase, since their properties per unit mass are identical.
- **Phase is a finer notion than solid, liquid or gas.** Oil and water in a bottle are both liquids, but two phases. Graphite and diamond are two solid phases of carbon, and water has more than a dozen crystalline forms of ice.

**Example.** A closed jar holds ice cubes, water and humid air: three phases. Stir in a little salt and there are still three, because the dissolved salt belongs to the liquid. Add more salt than can dissolve, and the crystals at the bottom are a fourth. Gases mix completely under ordinary conditions, so air is one phase however many gases it contains.

## Solids, liquids and gases

| Phase | Shape | Volume | Molecular picture |
|---|---|---|---|
| solid | fixed | fixed | molecules vibrate about fixed positions, often in a crystal lattice |
| liquid | takes the container's shape | nearly fixed | molecules close together but free to move past each other |
| gas | fills the container | variable | molecules far apart, moving freely between collisions |

![Molecules in a solid, a liquid and a gas of the same substance, in a plane. In the solid they vibrate about the points of a regular lattice; in the liquid they are almost as crowded but have no lasting order; in the gas they are far apart and fly freely, as the arrows show. The gas is drawn much too dense: at atmospheric pressure the distances are some ten molecular diameters.](../../../figures/thermodynamics/thermodynamic-phase-transitions/molecular-arrangements.svg)

The figure shows two different contrasts. Between solid and liquid the *density* is almost the same and the *order* is what changes. Between liquid and gas there is no order on either side, and the density is what changes, by a factor of about $1600$ for water at $100^\circ\mathrm{C}$. This is why both solids and liquids resist compression, while both liquids and gases flow.

The three familiar phases do not exhaust the possibilities. Liquid crystals flow but keep their molecules roughly aligned; helium below about $2.2\unit{K}$ becomes a superfluid; metals can be superconducting or magnetically ordered. Glass is a disordered solid that never reached the crystalline equilibrium.

## Phase transitions

A **phase transition** occurs when a change of temperature, pressure or another variable makes one phase give way to another. For the three common phases the names are melting and freezing, vaporization and condensation, sublimation (solid to gas) and deposition (gas to solid).

In all of these the two phases **coexist** at the transition while one turns into the other. The entropy and the volume jump, and a [latent heat](../temperature-and-heat/latent-heat.md) is absorbed or released. Such transitions are called **first-order**. In **continuous** transitions there is no latent heat and no coexistence; an example is iron losing its magnetism on heating through $1043\unit{K}$. The [Ehrenfest classification](ehrenfest-classification.md) treats the difference.

## Why the stable phase changes

At fixed temperature $T$ and pressure $p$, equilibrium is the minimum of the [Gibbs free energy](../thermodynamic-potentials/gibbs-free-energy.md)

$$
G = H - TS ,
$$

with $H$ the enthalpy in joules and $S$ the entropy in $\mathrm{J/K}$. The stable phase is the one with the smallest $G$ per mole. A solid has low enthalpy, because its molecules are tightly bound, and low entropy, because they are ordered. A gas has high values of both. At low $T$ the term $H$ decides and the solid wins; as $T$ grows, $-TS$ weighs more and favours the gas.

![Molar Gibbs free energy of solid, liquid and gas versus temperature at fixed pressure: the stable phase has the lowest $G$; transitions occur at the crossings.](../../../figures/thermodynamics/thermodynamic-phase-transitions/gibbs-phases.svg)

The slopes make this visible. Since $(\partial G/\partial T)_p = -S$, every curve falls, and the curve of the phase with more entropy falls faster. Two phases, 1 and 2, have equal $G$ where $\Delta H - T\,\Delta S = 0$, with $\Delta$ the difference between them, so the transition temperature is

$$
T_\text{tr} = \frac{\Delta H}{\Delta S} .
$$

**Worked example: predicting the boiling point of water.** Tables made at $25^\circ\mathrm{C}$ and $1\unit{bar}$ give, for liquid to vapour, $\Delta H = 44.0\unit{kJ/mol}$ and $\Delta S = 118.9\unit{J/(mol\,K)}$. Treating both as constant,

$$
T_\text{tr} = \frac{44\,000}{118.9} = 370\unit{K} \approx 97^\circ\mathrm{C} .
$$

The measured value at $1\unit{bar}$ is $99.6^\circ\mathrm{C}$. The small error comes from the variation of $\Delta H$ and $\Delta S$ over the $75\unit{K}$ in between. **Dimensional check:** $\mathrm{J/mol}$ divided by $\mathrm{J/(mol\,K)}$ is $\mathrm{K}$.

## Metastable phases and nucleation

Crossing the transition point does not mean that the change happens at once. Clean water can be kept liquid far below $0^\circ\mathrm{C}$, and heated above $100^\circ\mathrm{C}$ without boiling. Such a phase is **metastable**: it is not the one of lowest $G$, but there is a barrier in the way.

The barrier is the surface of the first small crystal. Let a sphere of ice of radius $r$ form in water that is $\Delta T$ below the melting temperature $T_m$. Making its surface costs energy $\gamma$ per unit area. Making its bulk gains, per unit volume, $\rho L_f\,\Delta T/T_m$, where $\rho$ is the density of ice and $L_f$ the latent heat per kilogram: this is $\Delta H - T\,\Delta S$ with $\Delta S = \Delta H/T_m$. So

$$
\Delta G(r) = 4\pi r^2\gamma - \frac43\pi r^3\,\frac{\rho L_f\,\Delta T}{T_m} .
$$

For small $r$ the first term wins and growing raises $G$. Setting $\dd(\Delta G)/\dd r = 0$ gives $8\pi r\gamma = 4\pi r^2\rho L_f\,\Delta T/T_m$, hence the **critical radius**

$$
r^* = \frac{2\gamma T_m}{\rho L_f\,\Delta T} .
$$

A crystal smaller than $r^*$ melts again; a larger one grows. With $\gamma \approx 0.03\unit{J/m^2}$, $\rho = 917\unit{kg/m^3}$, $L_f = 3.34\times10^5\unit{J/kg}$ and $\Delta T = 10\unit{K}$, $r^* \approx 5.4\unit{nm}$, a cluster of about $20\,000$ molecules, which practically never assembles by chance. At $\Delta T = 38\unit{K}$ it is only $1.4\unit{nm}$, a few hundred molecules, and pure droplets do freeze on their own near that temperature. **Limiting case:** as $\Delta T \to 0$, $r^* \to \infty$, so no transition can start exactly at $T_m$ without a seed. Dust, scratches or an existing crystal supply one, which is why everyday water freezes close to $0^\circ\mathrm{C}$.

## Common mistakes

- **"Three states, so at most three phases."** A system can hold several solid or liquid phases together.
- **"The white cloud above a kettle is water vapour."** Vapour is invisible. The cloud is liquid droplets, a different phase.
- **"The molecules themselves change."** Melting and boiling loosen the bonds *between* molecules; the bonds inside each $\mathrm{H_2O}$ stay intact.
- **"Below the freezing point, water must be ice."** Thermodynamics says which phase is stable, not how soon it appears.

## Connections

The energy absorbed in a transition is the subject of [latent heat](../temperature-and-heat/latent-heat.md). Mapping the stable phase over all temperatures and pressures gives [phase diagrams](phase-diagrams.md), and the exact criterion for coexistence is derived in [conditions for phase equilibrium](conditions-for-phase-equilibrium.md).
