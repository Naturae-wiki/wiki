---
id: oceanography/coasts-and-sea-ice/sea-ice-formation
title: "Sea ice formation and growth"
summary: "Freezing of seawater, brine rejection, frazil and pancake ice, and the thermodynamic growth of sea ice."
prerequisites: [oceanography/seawater/seawater-composition-and-salinity, thermodynamics/temperature-and-heat/latent-heat]
tags: [sea-ice, freezing, brine-rejection, stefan-problem, polar-oceans]
aliases: [formazione del ghiaccio marino, banchisa, legge di Stefan per il ghiaccio]
references:
  - title: "Sea ice"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_ice"
    license: "CC-BY-SA-4.0"
    note: "Stages and thickness classes, frazil, grease and pancake ice, congelation growth, convection to 100-150 m, density, brine volume below 5%."
  - title: "Sea ice growth processes"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_ice_growth_processes"
    license: "CC-BY-SA-4.0"
    note: "Conductive growth law, salinity of first-year (4-6) and multiyear ice (2-3), drainage of brine, brine volume formula of Frankenstein and Garner."
  - title: "Ice"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ice"
    license: "CC-BY-SA-4.0"
    note: "Thermal conductivity 0.0053 cal/(cm s K), that is 2.2 W/(m K), and density of pure ice."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
When a lake freezes, its ice is fresh water in solid form. When the sea freezes, the crystals are again almost pure water, but the salt has to go somewhere. Some is trapped in tiny pockets of brine, and the rest sinks into the ocean below. Sea ice is therefore a mixture of ice, liquid brine, air and solid salts. It shields the cold air from the warmer ocean, and as it grows it makes the water beneath saltier.

Two questions organise this page: how the first ice appears, and how fast it thickens.

## Why salt water freezes differently

Dissolved salt lowers the freezing point. At atmospheric pressure, seawater with a [salinity](../seawater/seawater-composition-and-salinity.md) of $35\unit{g/kg}$ freezes at $-1.9\unit{^\circ C}$, and the shift is nearly proportional to salinity.

Salt also moves the temperature of maximum density. Fresh water is densest at $4\unit{^\circ C}$. A lake cooled below that keeps its coldest water on top and can freeze while the bottom is still at $4\unit{^\circ C}$. The temperature of maximum density falls faster with salinity than the freezing point does. The international equation of state (TEOS-10) gives:

| Salinity (g/kg) | maximum density (°C) | freezing (°C) |
|---|---|---|
| 0 | 4.0 | 0.0 |
| 10 | 1.8 | −0.5 |
| 20 | −0.4 | −1.1 |
| 35 | −3.8 | −1.9 |

The two curves cross near $24\unit{g/kg}$. In saltier water, which includes most of the ocean, cooling always makes the surface denser until it freezes. The cold water sinks and is replaced from below. Before ice can form, this convection must cool the upper layer, typically $100$ to $150\unit{m}$, down to the [pycnocline](../seawater/thermocline-and-pycnocline.md) where denser water stops it. A shallow, fresher surface layer freezes much sooner.

## From crystals to a sheet

The first stages depend on how rough the water is.

- **Calm water.** Thin discs a few millimetres across float on the surface, grow delicate arms, and freeze together. The result is **nilas**, a dark elastic crust up to $10\unit{cm}$ thick. Afterwards water freezes on to its underside. This is **congelation growth**, which produces long vertical crystals.
- **Rough water.** Slightly supercooled turbulent water fills with small crystals, **frazil ice**. They collect at the surface as a soupy *grease ice*. Waves press this into rounded plates with raised rims, **pancake ice**, which collide, raft over each other and finally freeze into a solid cover.
- **Under heavy snow.** The load can push the ice surface below sea level. Sea water floods the snow and freezes. This is common around Antarctica.

By thickness, observers speak of *young ice* from $10$ to $30\unit{cm}$ and *first-year ice* above that, typically up to $2\unit{m}$. Ice that survives a summer is *old ice*, typically $2$ to $4\unit{m}$ thick.

## Where the salt goes

As a crystal lattice grows it excludes ions. The salt collects in the remaining liquid, which becomes more concentrated until its freezing point equals the local temperature. The colder the ice, the smaller and saltier its **brine pockets**. An empirical fit for the brine volume fraction, with $S_i$ the ice salinity in $\mathrm{g/kg}$ and $T$ in $^\circ\mathrm{C}$ (negative), is

$$
V_b = 10^{-3}\,S_i\left(\frac{49.185}{|T|}+0.532\right).
$$

For $S_i=5$ it gives $2.7\%$ at $-10\unit{^\circ C}$ and $12.6\%$ at $-2\unit{^\circ C}$. Warm ice is porous and weak.

Brine is heavier than sea water, and drains through channels during winter; in summer meltwater flushes more of it out. First-year ice has a salinity of about $4$ to $6$ at the end of winter, multiyear ice about $2$ to $3$.

**Example: brine rejection.** Let $1\unit{m}$ of ice, with density $910\unit{kg/m^3}$ and salinity $5\unit{g/kg}$, grow from water of $34\unit{g/kg}$. The salt released per square metre is

$$
910\times\frac{34-5}{1000} = 26\unit{kg/m^2}.
$$

Mixed into a layer of $50\unit{m}$, it raises the salinity by $0.5\unit{g/kg}$ and the density by $0.4\unit{kg/m^3}$. That is a strong push in a weakly stratified polar sea, and on some Antarctic shelves it helps to produce the densest water of the world ocean: see [deep water formation](../circulation/deep-water-formation.md). When the ice melts, it returns nearly fresh water, but often somewhere else.

## Stefan's law of growth

Once a sheet exists, the ocean is separated from the cold air. To freeze one more millimetre at the base, the [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md) released there must be [conducted](../../thermodynamics/temperature-and-heat/thermal-conduction.md) up through all the ice above. The thicker the ice, the slower this is.

Let $h$ be the thickness, $T_w$ the freezing temperature at the base, $T_s<T_w$ the temperature of the upper surface, $k$ the conductivity, $\rho_i$ the density and $L$ the latent heat of fusion. Assume that

1. the temperature profile in the ice is linear (its heat capacity is neglected);
2. no heat arrives from the ocean;
3. there is no snow, and $T_s$ is known;
4. ice does not move or pile up.

In a time $\dd t$ the base advances by $\dd h$ and releases $\rho_iL\,\dd h$ per unit area, equal to the heat conducted:

$$
\rho_iL\,\frac{\dd h}{\dd t} = k\,\frac{T_w-T_s}{h}.
$$

Multiply by $h$ and integrate from $h=0$ at $t=0$:

$$
h^2 = \frac{2k}{\rho_iL}\int_0^t(T_w-T_s)\,\dd t' .
$$

The integral is the *freezing degree-days*. Thickness grows as the square root of time: four times as long for twice the ice.

**Example.** Take $k=2.2\unit{W/(m\,K)}$ and $L=334\unit{kJ/kg}$, the values of pure ice, with $\rho_i=910\unit{kg/m^3}$. Let the surface stay at $-30\unit{^\circ C}$, $28\unit{K}$ below freezing. After one day $h=0.19\unit{m}$; after $10$ days $0.59\unit{m}$; after $100$ days $1.87\unit{m}$. The last value is close to the observed upper range of first-year ice, $2\unit{m}$. The order of magnitude is right, but the close agreement is partly luck: the temperature was simply assumed, and snow and ocean heat, neglected here, slow the growth.

## Snow, air and ocean heat

The model fails first at the start: it gives infinite growth at $h=0$. In reality the surface is warmer than the air, and heat must also cross the air above it. If the surface loses $C$ watts per square metre for each kelvin of difference from the air, and snow of thickness $h_s$ and conductivity $k_s$ lies on top, the thermal resistances add. The heat flux is then $\Delta T/(h/k+R)$, with $\Delta T$ now measured to the air and

$$
R=\frac1C+\frac{h_s}{k_s},\qquad h = -kR+\sqrt{(kR)^2+\frac{2k\,\Delta T\,t}{\rho_iL}} .
$$

For $R\to0$ this returns Stefan's law. With assumed values $C=20\unit{W/(m^2\,K)}$ and no snow, the first day gives $0.11\unit{m}$ instead of $0.19$, while $100$ days give $1.76\unit{m}$. Add $10\unit{cm}$ of snow with $k_s=0.3\unit{W/(m\,K)}$, and $100$ days give only $1.21\unit{m}$. Snow conducts so poorly that $10\unit{cm}$ of it insulate like $73\unit{cm}$ of ice.

![Growth of sea ice when the air is 28 K colder than the freezing point, calculated with the formulas of the text. The three curves are Stefan's law, the same with a thermal resistance of the air, and with 10 cm of snow added from the start. Dots: values quoted in the text.](../../../figures/oceanography/coasts-and-sea-ice/stefan-growth.svg)

A heat flux $F_w$ from the ocean slows growth further and can stop it, at the thickness where conduction equals the supply. Without snow or air resistance this is $h_\text{eq}=k\,\Delta T/F_w$. For $F_w=20\unit{W/m^2}$ and $28\unit{K}$, $h_\text{eq}=3.1\unit{m}$. The ocean flux varies greatly from place to place and is one of the least certain terms.

## Common mistakes

- **Expecting ice as salty as the sea.** It keeps a small fraction of the salt, and less with age.
- **Thinking that ice grows from the top.** Once a sheet has formed, the new ice is mostly added below, apart from flooded snow.
- **Extrapolating the square root to many winters.** Summer melt, ocean heat and drift intervene; thicknesses of many metres are usually the result of ridging.
- **Confusing sea ice with icebergs**, which are pieces of glaciers made of compacted snow.

Real ice is also moved, broken and stacked by the wind: that is the subject of [sea ice dynamics and extent](sea-ice-dynamics-and-extent.md).
