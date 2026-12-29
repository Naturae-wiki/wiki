---
id: geology/weathering-and-sedimentary-rocks/mechanical-weathering
title: "Mechanical weathering"
summary: "Physical breakdown of rock by frost wedging, unloading, thermal stress, salt growth and roots, and the role of joints."
prerequisites: [geology/igneous-rocks-and-volcanism/rock-cycle]
tags: [weathering, frost-weathering, joints, exfoliation, thermal-stress]
aliases: ["disgregazione fisica", "degradazione meccanica delle rocce", "crioclastismo"]
references:
  - title: "Weathering"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Weathering
    license: CC-BY-SA-4.0
    note: "Checked: definition, 9.2% expansion, 14 and 4 MPa, limits of frost wedging, thermal fatigue and early experiments, pressure release, salts, roots and lichens."
  - title: "Frost weathering"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Frost_weathering
    license: CC-BY-SA-4.0
    note: "Checked: 207 MPa at -22 C, need for saturation and fast freezing, ice segregation, work of Walder and Hallet, cracking range -3 to -8 C, spalling of sandstone."
  - title: "Exfoliation joint"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Exfoliation_joint
    license: CC-BY-SA-4.0
    note: "Checked: spacing and 100 m maximum depth, Gilbert 1904, objections to unloading, role of surface-parallel compression, slope stability."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A cliff looks permanent, yet there is nearly always a heap of angular blocks at its foot. Nothing has dissolved: the blocks are the same rock as the cliff, only smaller. **Mechanical weathering** (or physical weathering) is the breaking of rock where it stands, without a change in its minerals. It needs a stress larger than the rock can bear. Rock is strong when squeezed and weak when pulled, so the effective agents are those that work inside cracks and pull them open: ice, salt, roots, and the stresses left by temperature change and by the removal of the load above.

Weathering happens in place. The removal of the fragments is [erosion](erosion-and-sediment-transport.md). In the [rock cycle](../igneous-rocks-and-volcanism/rock-cycle.md) mechanical weathering is a first step from solid rock towards sediment.

## Joints decide where rock breaks

Hardly any large rock mass is whole. It is cut by **joints**, fractures across which the two sides have moved apart slightly but have not slid. They come from cooling, folding and uplift, as explained in [joints and fractures](../structural-geology/joints-and-fractures.md). They matter here for three reasons.

- They let in water, salts and roots.
- They are ready-made weak planes. Little new rock has to be broken to free a block.
- Their spacing sets the size of the blocks. Closely jointed rock sheds small rubble, and massive granite sheds large slabs.

Breaking rock also exposes new surface. A cube of side $1\unit{m}$ has a surface of $6\unit{m^2}$. Cut into cubes of $1\unit{cm}$, the same volume has a million pieces and $10^6\times6\times10^{-4} = 600\unit{m^2}$, a hundred times more. The area grows as one over the fragment size. This is why mechanical breakdown speeds up [chemical weathering](chemical-weathering.md), which attacks surfaces.

## Frost: two ways for ice to break rock

**Expansion.** Water grows by about 9% when it freezes. If it is sealed in and cannot expand, the pressure rises along the melting curve of ice, reaching about $207\unit{MPa}$ at $-22\unit{^\circ C}$. The tensile strength of granite is about $4\unit{MPa}$, so this **frost wedging** seems more than sufficient. The conditions are rarely met, however. Ice grows freely out of an open, straight crack, and in a rock that is not almost full of water it just pushes into the air. A realistic upper limit is nearer $14\unit{MPa}$. That still breaks rock, but only where cracks are narrow, winding, saturated and frozen quickly from all sides.

**Segregation.** The second mechanism does not depend on expansion. It works step by step:

1. At the surface of ice, a film a few molecules thick stays liquid below $0\unit{^\circ C}$.
2. This film draws water through the pores from warmer, unfrozen parts of the rock.
3. The water freezes on to a lens of ice inside a crack.
4. The lens pushes the walls apart, and the crack grows.

[Thermodynamics](../../thermodynamics/thermodynamic-phase-transitions/conditions-for-phase-equilibrium.md) sets the limit. Water and ice in contact must have the same chemical potential. If the water stays at ordinary pressure, cooling by $\Delta T$ below the melting point $T_0$ favours ice by $L_f\Delta T/T_0$ per unit mass, where $L_f$ is the latent heat of fusion. An excess pressure $p$ on the ice costs $p/\rho_i$. The two balance at

$$
p = \frac{\rho_iL_f}{T_0}\,\Delta T = \frac{917\times3.34\times10^5}{273}\,\Delta T \approx 1.1\unit{MPa/K}\times\Delta T .
$$

The strength of granite is matched at about $-3.6\unit{^\circ C}$. At $-10\unit{^\circ C}$ the limit is $11\unit{MPa}$. Colder is not always better, because the films become thin and water can hardly flow. Sources place the effective range at roughly $-3$ to $-8\unit{^\circ C}$, or $-4$ to $-15\unit{^\circ C}$. The same process causes [frost heave](../geomorphology/periglacial-processes-and-permafrost.md) in soil.

Until the 1980s expansion was thought to dominate. Work by Walder and Hallet in 1985 and 1986 challenged this, and segregation is now regarded as the more important process, though expansion may still matter close to the surface and in water-filled joints.

![Left: calculated upper limits to the pressure of ice, on a logarithmic scale. The solid curve is for water sealed in a rigid cavity, the dashed one for an ice lens fed by water at ordinary pressure; the dotted line is the tensile strength of granite, 4 megapascals. Right: sketch, not to scale, of sheet joints that follow a dome and become wider apart with depth, and of a cliff whose joints cut it into blocks that collect as talus](../../../figures/geology/weathering-and-sedimentary-rocks/ice-pressure-and-joints.svg)

## Unloading and sheet joints

Granite solidifies under kilometres of rock. At $10\unit{km}$ the pressure is $\rho gz = 2700\times9.81\times10^4 = 265\unit{MPa}$. When erosion strips the cover, the rock expands. With a bulk modulus of about $50\unit{GPa}$ its volume should grow by $265/50\,000 = 0.5\%$. In 1904 Grove Karl Gilbert proposed this expansion as the origin of **sheet joints** or **exfoliation joints**, which run parallel to the ground and divide the rock like the layers of an onion. They are centimetres apart near the surface and metres apart deeper down, and are found to depths of about $100\unit{m}$.

The idea is attractive but incomplete. Such joints also occur in rock that was never deeply buried, and samples do not crack when simply unloaded. The rock also cools on the way up: $250\unit{K}$ of cooling, with a volume expansion coefficient of $2.4\times10^{-5}\unit{K^{-1}}$, shrinks it by $0.6\%$, slightly more than the swelling.

A second explanation uses compression *parallel* to the surface, left by tectonics or by the removal of vertical load. Consider a sheet of thickness $t$ on a dome of radius $R$, squeezed along the surface by a stress $\sigma$. Like a bent card pressed at its ends, it tends to spring outwards, with a force per unit area $\sigma t/R$ (for curvature in one direction). Its weight per unit area is $\rho gt$. The thickness cancels, and the sheet is pulled off its base if

$$
R < \frac{\sigma}{\rho g}.
$$

For $\sigma = 10\unit{MPa}$ this gives $R < 380\unit{m}$. Many researchers now favour surface-parallel compression, but there is no agreed general theory.

## Heat, salt and roots

**Thermal stress.** A heated surface layer cannot expand sideways, because cooler rock holds it. The resulting stress in both horizontal directions is

$$
\sigma = \frac{E\,\alpha\,\Delta T}{1-\nu},
$$

with $E$ the Young's modulus, $\alpha$ the coefficient of [linear expansion](../../thermodynamics/temperature-and-heat/thermal-expansion.md) and $\nu$ Poisson's ratio. For $E = 50\unit{GPa}$, $\alpha = 8\times10^{-6}\unit{K^{-1}}$, $\nu = 0.25$ and $\Delta T = 30\unit{K}$, $\sigma = 16\unit{MPa}$. It is compressive on heating and tensile when the surface cools below the temperature at which it was free of stress. Sudden failure, or thermal shock, is uncommon outside wildfires. More often, thousands of cycles lengthen small cracks: this is **thermal fatigue**. Daily changes fade with depth over $\sqrt{\kappa P/\pi} = 17\unit{cm}$ (with diffusivity $\kappa = 10^{-6}\unit{m^2/s}$ and period $P$ of one day), so they cannot make sheet joints tens of metres down.

**Salt.** Saline water evaporates in pores and cracks and leaves crystals. They grow by drawing in more solution, much as ice lenses do, and press on the walls. Sodium and magnesium salts are the most effective. The process is typical of dry regions and coasts, and probably helps to make the honeycomb cavities called *tafoni*.

**Life.** Roots enter joints and widen them as they thicken. Lichens pull loose single grains.

## How it is observed

Fresh angular talus below a jointed face is the plainest sign. Sensors that record cracking inside instrumented rock, laboratory freezing under controlled water supply, and gauges across joints show when cracks grow. Loose sand under the face of a porous sandstone shows that grains have been pushed off one by one.

Old experiments teach caution. In the early twentieth century small polished samples were heated and cooled many times with little effect, and thermal weathering was dismissed. But small samples expand freely in all directions and have few surface flaws, so the stress computed above never arose.

## Common mistakes and limits

- **"Water expands, so frost breaks any rock."** Without saturation and confinement the expansion does nothing.
- **"More freeze-thaw cycles always mean more damage."** An ice lens can grow during one long, steady cold spell if water is available.
- **"Insolation weathering belongs to deserts."** Any large, repeated temperature change will do, including in cold climates.
- **Treating the pressures above as forecasts.** They are upper limits. Real rock breaks at existing flaws, often below its nominal strength, and rates depend on water supply.
- **Confusing the names.** Weathering breaks rock, and erosion takes it away.

## Connections

Freed blocks move downhill by [mass wasting](../geomorphology/mass-wasting.md), and sheet joints that slope towards a valley are natural sliding planes. Cracks growing slowly under repeated load are also the subject of [fracture mechanics](../../continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md) and [fatigue of materials](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md). With chemical attack and life, the debris becomes [soil](soil-formation-and-soil-profiles.md).
