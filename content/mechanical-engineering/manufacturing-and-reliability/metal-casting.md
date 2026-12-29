---
id: mechanical-engineering/manufacturing-and-reliability/metal-casting
title: "Metal casting"
summary: "Filling and freezing a mould: solidification time and Chvorinov's rule, shrinkage, risers and typical defects."
prerequisites: [thermodynamics/temperature-and-heat/latent-heat, materials-engineering/microstructure-and-metals/phase-transformation-kinetics]
tags: [casting, solidification, manufacturing, foundry]
aliases: [fonderia, colata dei metalli, regola di Chvorinov]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Chvorinov's rule"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Chvorinov%27s_rule
    license: CC-BY-SA-4.0
    note: "Compared: the rule, the modulus V/A and the mould constant. Without superheat the constants agree; the article's superheat term differs from the one derived here from the heat balance."
  - title: "Metal casting"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Metal_casting
    license: CC-BY-SA-4.0
    note: "Compared: three kinds of shrinkage, 6.6% for aluminium on freezing, risers, chills, sleeves, tapered sprues, filling speed, porosity in alloys with a wide freezing range, grey cast iron."
---

Casting makes a part by pouring liquid metal into a cavity of the right shape and letting it freeze. It can produce, in one step, shapes with internal passages that would be slow or impossible to cut from a block. The difficulty lies in the freezing. Most metals take up less room as solids than as liquids, so a casting that freezes from the outside inwards ends with a hole where the last liquid was. The founder cannot prevent the shrinkage. What can be chosen is *where* the metal freezes last. The central idea of casting design is to make the part freeze first, and to place next to it a reservoir of metal, the **riser**, that freezes later, feeds the part, and is then cut off with the hole inside it.

## Filling the mould

Metal enters through a vertical channel, the *sprue*, then through a *runner* and a *gate* into the cavity. If friction is neglected, [Bernoulli's principle](../../fluid-dynamics/ideal-fluids/bernoullis-principle.md) gives the speed after a fall $h$ from the free surface: $v = \sqrt{2gh}$. For $h = 0.20\unit m$, $v = 2.0\unit{m/s}$.

The flow rate $Av$ is the same all along the sprue, so the area of the stream must shrink as it falls faster:

$$
\frac{A_2}{A_1} = \frac{v_1}{v_2} = \sqrt{\frac{h_1}{h_2}} .
$$

This is why sprues are tapered: in a straight one the stream leaves the wall and draws in air. The filling speed is a compromise. Too slow, and thin sections freeze before they are full; too fast, and turbulence folds oxide films and gas into the metal and washes sand from the mould.

## How long it takes to freeze

To freeze, the casting must lose its [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md). Consider a sand mould. Sand conducts so much worse than metal that nearly all the resistance is in the sand. Assume:

- the metal surface stays at the melting temperature $T_m$ until freezing ends;
- the mould is so thick that its far side remains at the initial temperature $T_0$;
- the mould surface is roughly flat on the scale that the heat reaches.

The mould is then a semi-infinite solid whose surface jumps to $T_m$ at $t = 0$. With conductivity $k$ in $\mathrm{W/(m\,K)}$, density $\rho_s$ and specific heat $c_s$ of the sand, and diffusivity $D = k/(\rho_sc_s)$, the theory of [transient conduction](../../energy-engineering/engineering-heat-transfer/transient-heat-conduction.md) gives the heat flux into the wall

$$
q = \frac{k(T_m - T_0)}{\sqrt{\pi Dt}} = (T_m - T_0)\sqrt{\frac{k\rho_sc_s}{\pi t}} .
$$

Integrate from $0$ to the end of freezing, $t_s$, using $\int_0^{t_s}t^{-1/2}\,\dd t = 2\sqrt{t_s}$. Through a surface $A$ passes the heat

$$
Q = 2A\,(T_m - T_0)\sqrt{\frac{k\rho_sc_s\,t_s}{\pi}} .
$$

The metal has volume $V$, density $\rho$, latent heat $L$ and liquid specific heat $c$, and is poured at $\Delta T_s$ above $T_m$ (the *superheat*). It must give up $Q = \rho V(L + c\,\Delta T_s)$. Equate the two and solve for $t_s$:

$$
\boxed{t_s = C\left(\frac VA\right)^2}, \qquad
C = \frac\pi4\left[\frac{\rho\,(L + c\,\Delta T_s)}{T_m - T_0}\right]^2\frac{1}{k\rho_sc_s} .
$$

This is **Chvorinov's rule**. The ratio $V/A$, in metres, is the *modulus* of the casting, and $A$ is the area that loses heat to the mould. The constant $C$, in $\mathrm{s/m^2}$, depends on the metal, the mould and the superheat, but not on the shape. The square has a simple origin: a heated layer in the sand grows as $\sqrt t$, so twice the heat per unit area needs four times as long.

**The constant for aluminium in sand.** Take $\rho = 2700\unit{kg/m^3}$, $L = 397\unit{kJ/kg}$, $c = 1090\unit{J/(kg\,K)}$, $T_m = 660^\circ\mathrm C$, a superheat of $50\unit K$ and $T_0 = 25^\circ\mathrm C$. For dry sand assume $k = 0.60\unit{W/(m\,K)}$, $\rho_s = 1500\unit{kg/m^3}$ and $c_s = 1150\unit{J/(kg\,K)}$. The heat released per unit volume is $2700\cdot(397\,000 + 54\,500) = 1.219\times10^9\unit{J/m^3}$, and

$$
C = \frac\pi4\left(\frac{1.219\times10^9}{635}\right)^2\frac{1}{0.60\cdot1500\cdot1150} = 2.80\times10^6\unit{s/m^2} = 280\unit{s/cm^2} ,
$$

or $4.7$ minutes per $\mathrm{cm^2}$. Foundries measure $C$ rather than calculate it, because the properties of sand vary with moisture, packing and temperature.

## Shrinkage and risers

The metal contracts three times: as a liquid cooling to $T_m$, on freezing, and as a solid cooling to room temperature. The riser supplies the first two. The third is allowed for by making the *pattern*, the model that shapes the mould, larger than the part. With a mean expansion coefficient of $24\times10^{-6}\unit{K^{-1}}$, aluminium cooling by $635\unit K$ contracts by $1.5\%$ in length, $3.0\unit{mm}$ in $200\unit{mm}$.

A riser must pass two tests.

1. **Time.** It must freeze after the part. A common margin is a modulus $1.2$ times larger, which gives $1.2^2 = 1.44$ times the freezing time.
2. **Volume.** Let $\beta$ be the fractional shrinkage of liquid and freezing metal, and $\eta$ the fraction of the riser that can flow out before it freezes. The riser, of volume $V_r$, feeds the part and itself, so $\eta V_r \ge \beta(V + V_r)$, that is

$$
V_r \ge \frac{\beta}{\eta - \beta}\,V .
$$

![Left: section, to scale, of the plate casting of the example with a riser of 100 mm diameter and height; the white cone has the volume of all the shrinkage. Right: freezing time against modulus for aluminium in sand. The casting freezes before either riser, but the smaller one holds too little metal.](../../../figures/mechanical-engineering/manufacturing-and-reliability/casting-riser-and-chvorinov.svg)

## Worked example

An aluminium plate measures $200\times150\times30\unit{mm}$.

**Freezing time.** $V = 900\unit{cm^3}$ and $A = 2(300 + 60 + 45) = 810\unit{cm^2}$, so $V/A = 1.11\unit{cm}$ and $t_s = 280\cdot1.11^2 = 345\unit s$, or $5.8$ minutes.

**Riser by time.** Use a cylinder of diameter $d$ and height $d$ standing on the plate. Its base touches hot metal and loses no heat to the sand. The volume is $\pi d^3/4$ and the cooling area $\pi d^2 + \pi d^2/4 = 5\pi d^2/4$, so its modulus is $d/5$. The requirement $d/5 = 1.2\cdot1.11 = 1.33\unit{cm}$ gives $d = 6.7\unit{cm}$ and $V_r = 233\unit{cm^3}$.

**Riser by volume.** Take $\beta = 0.065$ and, for a plain cylindrical riser, $\eta = 0.14$ (assumed values). The riser just found must supply $0.065\cdot(900 + 233) = 74\unit{cm^3}$ but can give only $0.14\cdot233 = 33\unit{cm^3}$. It would still be liquid at the right moment, but nearly empty. The volume condition needs

$$
V_r = \frac{0.065}{0.14 - 0.065}\cdot900 = 780\unit{cm^3}, \qquad d = 10.0\unit{cm} .
$$

Its modulus is $2.0\unit{cm}$ and it freezes in $18.6$ minutes, $3.2$ times as long as the plate alone. Here the volume condition decides. (The riser also covers $79\unit{cm^2}$ of the plate, which raises the modulus of the plate to $1.23\unit{cm}$ and its freezing time to $7.1$ minutes, still far below that of the riser.) An insulating sleeve helps because it keeps more of the riser liquid: with $\eta = 0.35$ the volume needed falls to $205\unit{cm^3}$.

## Typical defects

| Defect | Cause | Usual remedy |
|---|---|---|
| shrinkage cavity | last liquid isolated from a riser | riser there, or a metal *chill* to freeze it earlier |
| gas porosity | gas dissolved in the liquid comes out on freezing, or steam from the mould | degas the melt, dry and vent the mould |
| misrun, cold shut | metal freezes before filling, or two cold streams meet without fusing | hotter metal, faster filling, thicker section |
| hot tear | solid contraction hindered by the mould while the metal is still weak | softer cores, rounded corners |
| inclusions | oxide or sand carried in | calm filling, filters |

## Checks, mistakes and limits

- **Dimensions.** $\rho L/(T_m - T_0)$ is in $\mathrm{J/(m^3K)}$ and $k\rho_sc_s$ in $\mathrm{J^2/(m^4K^2s)}$. The square of the first divided by the second is in $\mathrm{s/m^2}$.
- **Shape.** Of $1000\unit{cm^3}$ of metal, a sphere has a modulus of $2.07\unit{cm}$ and freezes in $20$ minutes, a cube $1.67\unit{cm}$ and $13$ minutes.
- **Counting the wrong area.** Surfaces between casting and riser do not cool.
- **"A bigger riser is always safer."** It costs metal and melting energy, and it keeps the region under it hot, where shrinkage can then collect.
- **Using the square law for metal moulds.** In die casting the mould conducts well and the contact between metal and mould is the main resistance. With a heat transfer coefficient $h$ in $\mathrm{W/(m^2K)}$, the flux $h(T_m - T_0)$ is constant and $t_s = \rho(L + c\,\Delta T_s)V/[hA(T_m - T_0)]$, proportional to $V/A$ and not to its square.

The rule gives a time, not a structure. The size of the grains depends on how solid crystals nucleate and grow, the subject of [phase transformation kinetics](../../materials-engineering/microstructure-and-metals/phase-transformation-kinetics.md). Faster freezing generally gives finer grains. Alloys that freeze over a range of temperatures form a mush of crystals through which feeding is harder, so their pores tend to be small and scattered. Grey cast iron is an exception to simple shrinkage: the graphite that forms on freezing takes up room and compensates part of the contraction.
