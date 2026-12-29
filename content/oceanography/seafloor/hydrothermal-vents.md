---
id: oceanography/seafloor/hydrothermal-vents
title: "Hydrothermal vents"
summary: "Black smokers and diffuse vents at spreading ridges, vent fluid chemistry, and chemosynthetic ecosystems."
prerequisites: [geology/tectonics-and-mountain-building/mid-ocean-ridges-and-seafloor-spreading]
tags: [oceanography, hydrothermal-circulation, black-smokers, chemosynthesis, mid-ocean-ridges]
aliases: [sorgenti idrotermali, fumarole nere, camini idrotermali]
references:
  - title: "Hydrothermal vent"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hydrothermal_vent"
    license: "CC-BY-SA-4.0"
    note: "Vent temperatures and depths, critical points of saline fluids, chimney minerals, plumes, helium-3, symbiosis, 1977 and 1979 discoveries, about 500 active fields known in 2009."
  - title: "Seawater"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Seawater"
    license: "CC-BY-SA-4.0"
    note: "Magnesium concentration of seawater, 0.0528 mol/kg, used for the end-member calculation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Where the sea floor is young, the rock beneath it is hot and full of cracks. Cold seawater seeps down through the cracks, is heated near a magma chamber or hot rock, reacts with the basalt, becomes light, and rises back to the sea floor. The openings through which it leaves are **hydrothermal vents**. They are the submarine relatives of hot springs and geysers, with two differences: the water is mostly seawater, and the pressure is so high that it can be far hotter than $100\unit{^\circ C}$ without boiling.

The circulation does three things at once. It cools the new crust, it exchanges elements between rock and ocean, and it delivers chemical energy to a sea floor that no sunlight reaches.

## Circulation through the crust

Most known vents lie along [mid-ocean ridges](../../geology/tectonics-and-mountain-building/mid-ocean-ridges-and-seafloor-spreading.md), others near volcanic arcs and hotspots. As of 2009 about $500$ active fields were known, half of them seen directly and half inferred from signals in the water or from deposits. Little of the sea floor has been explored in detail, so this is a count of discoveries and not of vents.

The driving force is [buoyancy](../../fluid-dynamics/fluid-statics/buoyancy.md), as in ordinary [convection](../../thermodynamics/temperature-and-heat/convection.md). A column of hot fluid in the crust weighs less than the cold column beside it, and the pressure difference at the base pushes cold water in. Three ingredients are needed: a heat source, permeable rock, and water. When the magma solidifies, or minerals seal the cracks, the vent dies.

Two styles of outflow are common, often in the same field.

- **Focused flow** leaves through a chimney with little dilution. Its temperature may exceed $400\unit{^\circ C}$, against about $2\unit{^\circ C}$ for the surrounding water.
- **Diffuse flow** has mixed with cold seawater below the sea floor. It seeps out over a wider area, much cooler, and many vent animals live in it.

## Why the water does not boil

At depth $z$ the hydrostatic pressure, for a constant density $\rho$, is

$$
p(z) = p_a + \rho g z
$$

with $p_a$ the atmospheric pressure. With $\rho = 1025\unit{kg/m^3}$ and $g = 9.81\unit{m/s^2}$, a vent at $2600\unit{m}$ is at $26.2\unit{MPa}$, or $262\unit{bar}$. This exceeds the critical pressure of pure water, $218\unit{atm}$ or about $221\unit{bar}$, above which liquid and vapour no longer coexist for pure water.

Salt changes the answer. It moves the critical point to higher temperature and pressure: a fluid with $3.2\%$ of NaCl by mass has its critical point at $407\unit{^\circ C}$ and $298.5\unit{bar}$. Solving the formula for the depth,

$$
z = \frac{p-p_a}{\rho g} = \frac{(298.5-1.0)\times10^5\unit{Pa}}{1025\times9.81\unit{N/m^3}} \approx 2960\unit{m}
$$

which is the depth quoted in the source. At a shallower site, a fluid of this salinity can therefore still boil, giving off a dilute vapour, if it is heated enough. Above the critical pressure strong heating can also split it, by the condensation of a small amount of brine. Such **phase separation** in the crust explains why vent fluids may be fresher or saltier than seawater.

![Vent temperatures and depths compared with the critical points of water containing 0, 2.24 and 3.2 per cent NaCl by mass. The critical pressures are converted to depths with the hydrostatic formula. Temperatures and depths of the vents are those of the source; 380 °C is the first black-smoker measurement of 1979, with an uncertainty of 30 °C.](../../../figures/oceanography/seafloor/vent-critical-points.svg)

A few vents are supercritical. At Beebe, about $5000\unit{m}$ deep in the Cayman Trough, fluid with $2.3\%$ NaCl leaves steadily at $401\unit{^\circ C}$. At Sister Peak, $2996\unit{m}$ deep in the Atlantic, a brief pulse of $464\unit{^\circ C}$ was recorded. Whether supercritical flow matters for the global exchange of heat and elements is not known.

## From seawater to vent fluid

On the way down seawater loses its dissolved oxygen, nearly all its magnesium, which enters newly formed minerals, and much of its sulfate. The reactions make it acidic and reducing. Hot acidic water then leaches iron, manganese, copper and zinc from the basalt and carries hydrogen sulfide.

At the exit this fluid meets cold, oxygenated, slightly alkaline seawater. Metals and sulfide combine at once into fine dark particles, for example

$$
\mathrm{Fe^{2+} + H_2S \rightarrow FeS + 2\,H^+}
$$

and the jet looks like smoke: a **black smoker**. The chimney starts as a ring of anhydrite, $\mathrm{CaSO_4}$. This mineral is unusual in being *less* soluble in hot water, so it precipitates where seawater, rich in calcium and sulfate, is heated. Sulfides of copper, iron and zinc then fill the pores. Growth of $30\unit{cm}$ in a day has been observed. **White smokers** are generally cooler and carry pale minerals of barium, calcium and silicon. Accumulated sulfides can become [ore deposits](../../geology/resources/ore-deposits.md).

**The end-member calculation.** A sampler nearly always takes in some seawater. Let $f$ be the mass fraction of pure vent fluid in the sample. For a substance that does not react during mixing, conservation of mass gives

$$
C = f\,C_v + (1-f)\,C_s
$$

where $C$, $C_v$, $C_s$ are the concentrations in the sample, the vent fluid and seawater. Assume that the pure fluid holds no magnesium, $C_v^{\mathrm{Mg}}=0$. Then

$$
f = 1-\frac{C^{\mathrm{Mg}}}{C_s^{\mathrm{Mg}}} , \qquad
C_v = \frac{C-(1-f)\,C_s}{f}
$$

*Example.* Seawater contains $52.8\unit{mmol/kg}$ of magnesium. Suppose a sample contains $13.2\unit{mmol/kg}$ of magnesium and $9.0\unit{mmol/kg}$ of iron. Then $f = 1-0.25 = 0.75$, and since iron in seawater is negligible the vent fluid had $9.0/0.75 = 12\unit{mmol/kg}$. The size is plausible: at the unusually iron-rich Rainbow field values up to $24\unit{mmol/L}$ are reported. If iron sulfide had already settled in the bottle, the result would be too low, which is why the assumption of no reaction must be checked.

## Plumes in the deep ocean

The hot jet entrains seawater and rises. With equal specific heats, energy conservation gives the same mixing law for temperature, $T - T_s = f(T_v-T_s)$. A fluid $350\unit{K}$ above its surroundings, diluted $10^4$ times, is only $0.035\unit{K}$ warmer than seawater.

The deep ocean is stably stratified, so the plume finally reaches water of its own density and spreads sideways. How high does it go? After strong dilution only two quantities matter: the buoyancy flux $B$, in $\mathrm{m^4/s^3}$, and the buoyancy frequency $N$ of the ocean, in $\mathrm{s^{-1}}$. The only length they can form is

$$
h \sim \left(\frac{B}{N^3}\right)^{1/4}, \qquad B = \frac{g\,\alpha H}{\rho\,c_p}
$$

with $H$ the heat output in watts and $\alpha$ the thermal expansion coefficient of the cold seawater. Take illustrative values: a flow of $1\unit{kg/s}$, with $c_p\approx4000\unit{J/(kg\,K)}$ and $350\unit{K}$ of excess, gives $H = 1.4\unit{MW}$. With $\alpha\approx10^{-4}\unit{K^{-1}}$ and $N\approx10^{-3}\unit{s^{-1}}$, $B = 3.3\times10^{-4}\unit{m^4/s^3}$ and $h\approx24\unit{m}$, times a constant of a few units found in experiments. So the rise is of the order of $100\unit{m}$. It grows only as the fourth root of the heat output.

Plumes are how vents are found. Ships tow instruments that look for warm, cloudy water with excess manganese, iron or methane. A particularly good tracer is helium-3: the excess found in plumes comes from the Earth's interior and does not react, so it changes by dilution alone and can be followed for thousands of kilometres. Part of the iron also travels far, bound to organic matter or as very small particles, and contributes to the supply of [iron and trace metals](../ocean-chemistry-and-life/iron-and-trace-metals-in-the-ocean.md).

## Life without light

In 1977 geologists diving in the submersible *Alvin* at the Galápagos Rift found dense animal communities around warm springs. Black smokers were seen two years later on the East Pacific Rise. The density of organisms can be $10^4$ to $10^5$ times that of the surrounding sea floor.

The base of the food web is **chemosynthesis**. Bacteria and archaea obtain energy by oxidising substances of the vent fluid and use it to fix carbon. A schematic reaction is

$$
\mathrm{CO_2 + 4\,H_2S + O_2 \rightarrow CH_2O + 4\,S + 3\,H_2O}
$$

where $\mathrm{CH_2O}$ stands for organic matter. The energy exists because vent fluid and seawater are out of equilibrium, so the organisms live where the two mix. The giant tube worm *Riftia* has, as an adult, no mouth or gut: its haemoglobin carries both oxygen and sulfide to symbiotic bacteria inside its body.

That life may have begun at vents, especially alkaline ones, is a hypothesis under debate. Natural proton gradients and mineral catalysts speak for it; the instability of organic molecules at high temperature and the lack of wet and dry cycles are objections.

## Common mistakes

- **"The smoke is ash or gas."** It consists of mineral particles that form on contact with cold water.
- **"Vent life does not depend on the Sun."** The oxygen in the reaction above comes from photosynthesis at the surface. Some microbes use hydrogen and carbon dioxide and need no oxygen, but the animals do.
- **"The water comes from the magma."** It is mostly recirculated seawater, with a magmatic contribution that varies from site to site.

The same circulation on land and in the crust is treated in [hydrothermal systems](../../geology/resources/hydrothermal-systems.md). Its deposits are part of the hydrogenous fraction of [marine sediments](marine-sediments.md).
