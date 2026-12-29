---
id: geology/igneous-rocks-and-volcanism/magma-properties-and-viscosity
title: Magma properties and viscosity
summary: "Temperature, silica and volatile content of magmas, and how polymerisation and crystals set a viscosity spanning many orders of magnitude."
prerequisites: [geology/igneous-rocks-and-volcanism/origin-of-magma, fluid-dynamics/complex-fluids-and-microfluidics/rheology]
tags: [geology, magma, viscosity, silicate-melts, volcanology]
aliases: [proprietà dei magmi, viscosità del magma]
references:
  - title: Magma
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Magma
    license: CC-BY-SA-4.0
    note: "Checked silica classes, temperatures, viscosities, densities, water contents, oxide analyses, NBO/T ranges, yield stress and the 60 percent crystal limit."
  - title: Viscosity
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Viscosity
    license: CC-BY-SA-4.0
    note: "Checked the Arrhenius form for melts, Einstein's formula for dilute suspensions and its limits, and the viscosity of water."
  - title: "Vogel–Fulcher–Tammann equation"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Vogel%E2%80%93Fulcher%E2%80%93Tammann_equation
    license: CC-BY-SA-4.0
    note: "Checked the three-parameter formula and its use for liquids approaching the glass transition."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A basalt lava can run downhill faster than a person walks. A rhyolite lava can pile up over its own vent as a steep dome. Both are molten silicate rock, and their temperatures differ by a few hundred degrees at most, yet the second may be ten million times more viscous than the first. This page explains where such a large range comes from. The short answer is that a silicate melt is a partly connected network of silicon and oxygen. The more connected the network and the colder the melt, the harder it is to make it flow. Crystals and dissolved water then shift the result up or down.

## What a magma is made of

**Magma** is molten or partly molten rock below the surface; once it flows out it is called **lava**. It generally has up to three phases: a silicate **melt**, suspended **crystals**, and **gas bubbles**, which form when pressure falls and dissolved gases come out of solution. Most magmas carry some crystals, so their temperature lies between the **solidus**, where the last melt freezes, and the **liquidus**, where the last crystal melts (see [origin of magma](origin-of-magma.md)).

Compositions are given as mass percentages of oxides. Silica, $\mathrm{SiO_2}$, defines four classes:

| Class | $\mathrm{SiO_2}$ (wt%) | Example | Eruption temperature | Viscosity ($\mathrm{Pa\,s}$) |
|---|---|---|---|---|
| ultramafic | below 45 | komatiite | about $1600\unit{^\circ C}$ (inferred) | 0.1 to 1 (inferred) |
| mafic | 45 to 52 | basalt | 1100 to $1200\unit{^\circ C}$ | 10 to 100 |
| intermediate | 52 to 63 | andesite | 850 to $1100\unit{^\circ C}$ | about 3500 at $1200\unit{^\circ C}$ |
| felsic | above 63 | rhyolite | from about $800\unit{^\circ C}$ | $10^5$ at $1200\unit{^\circ C}$, $10^8$ at $800\unit{^\circ C}$ |

These are typical values, and individual magmas depart from them. No komatiite erupts today, so its entries are reconstructed from old rocks. Density follows composition too, above all iron content: about 2650 to $2800\unit{kg/m^3}$ for basaltic magma and 2180 to $2250\unit{kg/m^3}$ for rhyolitic magma.

The main dissolved volatile is usually water, followed by carbon dioxide and sulfur dioxide. Mid-ocean ridge basalts contain only 0.1 to 0.2 wt% water, arc basalts 2 to 4 wt%, and rhyolites up to about 7 wt%. Pressure keeps water dissolved, so a lava that has reached the surface has lost nearly all of it.

## Polymerisation: counting the bridges

In the melt, as in [silicate minerals](../minerals/silicate-mineral-structures.md), each silicon sits inside a tetrahedron of four oxygens. An oxygen shared by two tetrahedra is a **bridging oxygen**; one bonded to a single tetrahedron is **non-bridging**. To flow, the melt must break and remake bridges. So the useful number is the count of non-bridging oxygens (NBO) per tetrahedral ion (T), written NBO/T. It is 0 for a complete network, such as molten silica, and 4 for isolated tetrahedra.

It can be computed from a chemical analysis. Let $N_\mathrm{O}$ and $N_\mathrm{T}$ be the moles of oxygen and of tetrahedral ions, and suppose every oxygen touches one or two tetrahedra. Counting oxygens, $N_\mathrm{O} = N_\text{BO} + N_\text{NBO}$. Counting tetrahedron corners, $4N_\mathrm{T} = 2N_\text{BO} + N_\text{NBO}$. Eliminating $N_\text{BO}$,

$$
\frac{\mathrm{NBO}}{\mathrm{T}} = \frac{2N_\mathrm{O} - 4N_\mathrm{T}}{N_\mathrm{T}} .
$$

**Example.** Take silicon and aluminium as the tetrahedral ions, a common simplification that works when enough sodium, potassium or calcium is present to balance the charge of aluminium. In $100\unit{g}$ of a rhyolite with 73.2 wt% silica, a full analysis gives $N_\mathrm{T} = 1.493\unit{mol}$ and $N_\mathrm{O} = 3.028\unit{mol}$, so NBO/T $= 0.06$. For an andesite with 60.0 wt% silica the same count gives 0.42, and for a tholeiitic magma with 53.8 wt%, classed as basalt in the source although it lies just above the $52\%$ limit of the table, it gives 0.71. The usual ranges are 0.02 to 0.2, 0.3 to 0.5 and 0.6 to 0.9. The rhyolite has only about one non-bridging oxygen for every eighteen tetrahedra; the basalt has roughly two for every three.

Ions that build the network are **network formers**; ions such as $\mathrm{Mg^{2+}}$, $\mathrm{Fe^{2+}}$ and $\mathrm{Ca^{2+}}$ that end its links are mostly **network modifiers**. The same language is used for [glass](../../inorganic-chemistry/solid-state-chemistry/silicates-and-glass.md). Water is a powerful modifier: it turns an $\mathrm{Si{-}O{-}Si}$ bridge into two $\mathrm{Si{-}OH}$ ends. A few per cent of water therefore lowers the viscosity of a rhyolite drastically, and losing it during ascent makes the melt stiffen even if the temperature hardly changes.

## Temperature

Heat helps bonds to break. Over a limited range the viscosity $\eta$ of a melt follows the [Arrhenius](../../physical-chemistry/chemical-kinetics/arrhenius-equation.md) form

$$
\eta = A\,e^{E/RT},
$$

with $R$ the gas constant, $T$ the absolute temperature and $E$ an activation energy. From the two rhyolite values in the table, a factor 1000 between $T_1 = 1473\unit{K}$ and $T_2 = 1073\unit{K}$,

$$
E = \frac{R\ln 1000}{1/T_2 - 1/T_1} = 2.3\times10^5\unit{J/mol} .
$$

At $1000\unit{^\circ C}$ this gives $\eta \approx 2\times10^6\unit{Pa\,s}$. Cooling from 1000 to $900\unit{^\circ C}$ raises the viscosity about 6 times, and from 900 to $800\unit{^\circ C}$ about 9 times. Over a wider range the plot of $\ln\eta$ against $1/T$ bends, and the empirical Vogel–Fulcher–Tammann equation, $\eta = \eta_0\,e^{B/(T - T_0)}$ with fitted constants $\eta_0$, $B$ and $T_0$, does better, because it rises more steeply as the glass transition is approached.

![Left: typical viscosities of magmas; the rhyolite curve is an Arrhenius law drawn through its two end points, and each step of the vertical scale is a factor 1000. Right: effect of suspended crystals on the viscosity, from a common semi-empirical law with maximum packing 0.6 (solid) and from Einstein's dilute formula (dashed)](../../../figures/geology/igneous-rocks-and-volcanism/magma-viscosity-ranges.svg)

## Crystals and yield stress

Rigid crystals cannot shear, so the melt between them must shear more. For a volume fraction $\phi$ of spheres well below 0.1, Einstein's result is $\eta_\text{eff} = \eta(1 + \tfrac52\phi)$. For crowded suspensions a widely used semi-empirical law is

$$
\eta_\text{eff} = \eta\left(1 - \frac{\phi}{\phi_m}\right)^{-5\phi_m/2},
$$

where $\phi_m$ is the fraction at which the particles lock. For small $\phi$ it reduces to Einstein's formula. With $\phi_m = 0.6$ the viscosity rises by a factor 2.8 at $\phi = 0.3$ and 15 at $\phi = 0.5$. At about 60% crystals a magma stops behaving like a fluid and becomes a **crystal mush**. Real crystals are plates and needles, which can touch and lock at lower fractions.

Crystal-rich magma also tends to have a **yield stress**: it moves only if pushed hard enough, like toothpaste, as described in [rheology](../../fluid-dynamics/complex-fluids-and-microfluidics/rheology.md). This is one reason why lava flows stop on a slope and keep steep fronts.

## What the numbers mean in the field

A wide sheet of thickness $h$ and density $\rho$ flowing steadily down a slope of angle $\theta$ has mean speed $u = \rho g h^2\sin\theta/(3\eta)$, if it is Newtonian and laminar. Take a slope of $2^\circ$.

- Basalt, $h = 1\unit{m}$, $\rho = 2700\unit{kg/m^3}$, $\eta = 100\unit{Pa\,s}$: $u = 3\unit{m/s}$. The [Reynolds number](../../fluid-dynamics/viscous-fluids/reynolds-number.md) $\rho uh/\eta$ is about 80, so laminar flow is a fair assumption.
- Rhyolite, $h = 1\unit{m}$, $\rho = 2200\unit{kg/m^3}$, $\eta = 10^8\unit{Pa\,s}$: $u = 80\unit{m}$ per *year*. It would freeze long before getting anywhere. With $h = 30\unit{m}$ the speed becomes $200\unit{m}$ per day.

Because $u \propto h^2/\eta$, a viscous lava advances only as a thick flow or a dome. This is seen in the shapes of volcanoes, and measured speeds and thicknesses of lava flows can be turned round to estimate $\eta$. Laboratory viscometers and samples from lava lakes give direct values.

**Limits.** Magma is viscoelastic. Its melt relaxes stress in a time of about $\eta/G$, where $G \sim 10^{10}\unit{Pa}$ is a typical shear modulus of silicate melts. That is $0.01\unit{s}$ at $\eta = 10^8\unit{Pa\,s}$ and $100\unit{s}$ at $10^{12}\unit{Pa\,s}$. If it is strained by more than about 1% within this time it breaks like glass, which matters for explosive eruptions.

## Common mistakes

- **"Rhyolite is viscous because it is cool."** Temperature explains part of it. At the same $1200\unit{^\circ C}$ rhyolite is still at least a thousand times more viscous than basalt, because of its network.
- **Confusing viscosity with density.** Rhyolite melt is far stiffer than basalt melt, but less dense.
- **Treating the viscosity as a constant.** One magma can change by orders of magnitude as it cools, crystallises and loses water on the way up.
- **Reading silica as the whole story.** Alkalis, water and crystals can outweigh a difference of several per cent of silica.

## Connections

Viscosity and gas together decide between quiet and violent activity in [volcanic eruption styles](volcanic-eruption-styles.md) and shape the [volcano types](volcano-types-and-landforms.md). It controls whether crystals can sink, which drives [magmatic differentiation](magmatic-differentiation.md), and whether they can grow at all, which is recorded in [igneous textures](igneous-textures.md).
