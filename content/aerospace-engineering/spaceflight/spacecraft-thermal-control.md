---
id: aerospace-engineering/spaceflight/spacecraft-thermal-control
title: "Spacecraft thermal control"
summary: "The balance of sunlight, internal heat and radiation in vacuum, surface coatings, insulation and radiators."
prerequisites: [energy-engineering/engineering-heat-transfer/radiation-between-surfaces, aerospace-engineering/spaceflight/orbital-elements]
tags: [spaceflight, thermal-radiation, heat-transfer, radiators]
aliases: ["controllo termico dei satelliti", "bilancio termico di un satellite"]
references:
  - title: Spacecraft thermal control
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Spacecraft_thermal_control
    license: CC-BY-SA-4.0
    note: "Checked: external heat inputs, radiators with high infrared emittance and low solar absorptance rejecting 100 to 350 W per square metre, insulation, louvres, coating degradation, component limits."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A computer on a desk is cooled by the air around it. In orbit there is no air. Heat moves by conduction inside the satellite, but it can leave only as thermal radiation, apart from the rare case in which matter is thrown away. The satellite therefore warms or cools until it radiates as much as it receives and produces. The engineer cannot change the Sun or the cold of space, but can choose the surfaces: how much sunlight they absorb and how well they emit in the infrared. The aim is to keep every component within its limits, in full sunlight at maximum power and in the Earth's shadow at minimum power.

## The heat balance

Two numbers describe a surface. The **solar absorptivity** $\alpha$ is the fraction of sunlight absorbed. The **infrared emissivity** $\varepsilon$ is the emission at the satellite's own temperature, relative to a black body. They can differ widely because they belong to different wavelengths: sunlight is mostly visible and near infrared, while a body near $300\unit{K}$ emits around $10\unit{\mu m}$. At those long wavelengths $\varepsilon$ is also the fraction of infrared radiation absorbed.

For a body of uniform temperature $T$, in $\mathrm{K}$, total convex area $A$ and heat capacity $C$, in $\mathrm{J/K}$, energy conservation reads

$$
C\,\frac{\dd T}{\dd t} = \underbrace{\alpha S A_\perp}_{\text{sunlight}} + \underbrace{\alpha\,a\,S A F}_{\text{albedo}} + \underbrace{\varepsilon E A F}_{\text{Earth infrared}} + Q - \underbrace{\varepsilon\sigma A T^4}_{\text{emission}} .
$$

- $S$ is the solar flux, about $1361\unit{W/m^2}$ at the mean distance of the Earth from the Sun. It varies as the inverse square of the distance, from $1317$ to $1408\unit{W/m^2}$ over a year.
- $A_\perp$ is the area projected towards the Sun.
- **Albedo** is sunlight reflected by the Earth, a fraction $a \approx 0.3$ on average. The expression holds roughly where the satellite is above the sunlit side, and falls to zero over the night side.
- $E \approx 237\unit{W/m^2}$ is the mean infrared emission of the Earth.
- $F$ is the [view factor](../../energy-engineering/engineering-heat-transfer/radiation-between-surfaces.md) from the body to the Earth.
- $Q$ is the internal electrical power turned into heat, in $\mathrm{W}$, and $\sigma = 5.670\times10^{-8}\unit{W/(m^2\,K^4)}$.

Radiation from deep space, at about $3\unit{K}$, is negligible here.

## The ratio that sets the temperature

Consider first a sphere of radius $r$ far from any planet, with $Q = 0$. It catches sunlight on the disc $A_\perp = \pi r^2$ and emits from $A = 4\pi r^2$. In the steady state $\alpha S\pi r^2 = \varepsilon\sigma4\pi r^2T^4$, so

$$
T = \left(\frac{\alpha}{\varepsilon}\,\frac{S}{4\sigma}\right)^{1/4} .
$$

The size cancels. With $\alpha = \varepsilon$ the result is $278\unit{K}$, close to $5\,^\circ\mathrm{C}$. The left panel of the figure shows other surfaces, with illustrative properties: white paint ($\alpha = 0.20$, $\varepsilon = 0.90$), black paint ($0.95$, $0.90$) and bare polished metal ($0.10$, $0.05$). The metal absorbs half as much sunlight as the white paint and yet becomes much hotter, because it emits poorly. A shiny surface is not a cold surface.

![Left: steady temperature of a sphere in sunlight alone, without internal heat, against the ratio of solar absorptivity to infrared emissivity, with three illustrative surfaces. Right: the white sphere of the worked example over two orbits, with the heat capacity of 5 kg or 100 kg of aluminium. The heavy one hardly notices the eclipse.](../../../figures/aerospace-engineering/spaceflight/equilibrium-temperature-and-eclipse.svg)

## Radiators, insulation and heaters

**Radiators.** A flat panel that sees only space, with sunlight at angle $\beta$ from its normal, rejects a net flux $q$ of

$$
q = \varepsilon\sigma T^4 - \alpha S\cos\beta .
$$

It needs a high $\varepsilon$ and a low $\alpha$. Take $\varepsilon = 0.85$ at $293\unit{K}$, where emission is $355\unit{W/m^2}$. To reject $500\unit{W}$:

| Condition | $q$ | area |
|---|---|---|
| shaded | $355\unit{W/m^2}$ | $1.41\unit{m^2}$ |
| full Sun, new coating, $\alpha = 0.10$ | $219\unit{W/m^2}$ | $2.28\unit{m^2}$ |
| full Sun, aged coating, $\alpha = 0.25$ | $14.9\unit{W/m^2}$ | $33.4\unit{m^2}$ |

Ultraviolet light, charged particles and contamination raise $\alpha$ with time, so a design must use the end-of-life value. It also explains why radiators are placed on faces that see little Sun.

**Insulation.** The remaining surface is usually covered with **multilayer insulation**: many thin metallised films separated by vacuum. Each film is a radiation shield. For $N$ films of emissivity $e$ between surfaces of the same emissivity, there are $N + 1$ gaps, each with resistance $2/e - 1$ for unit area. The assembly acts like a single surface with effective emissivity

$$
\varepsilon^* = \frac{1}{(N+1)(2/e - 1)} .
$$

With $N = 20$ and $e = 0.05$ this is $0.0012$, a loss of $0.51\unit{W/m^2}$ from $293\unit{K}$ to a very cold outer surface. Real blankets leak considerably more, because the films touch and there are seams and holes. The result is a well-insulated box with a few chosen windows for heat.

**Control in the cold case.** A radiator sized for maximum power is too large at low power. The $2.28\unit{m^2}$ panel, in shade with only $200\unit{W}$, would fall to $207\unit{K}$. Holding it at $273\unit{K}$ would take another $411\unit{W}$ of heaters. **Louvres**, which open and close over the radiator, and variable heat pipes reduce this waste by weakening the link to space. Ordinary heat pipes carry heat from the electronics to the radiator with a small temperature drop.

## Worked example: a sphere in low orbit

A sphere of diameter $1.0\unit{m}$ orbits at radius $6871\unit{km}$, with the Sun in the plane of the orbit. The Earth has radius $6371\unit{km}$, and the internal heat is constant, $Q = 400\unit{W}$.

1. **Areas.** $A = 3.142\unit{m^2}$ and $A_\perp = 0.785\unit{m^2}$.
2. **View of the Earth.** Its disc has angular radius $\varphi = \arcsin(6371/6871) = 68.0^\circ$. A sphere emits equally in all directions, so $F$ is the fraction of all directions that the Earth fills: $F = \tfrac12(1 - \cos\varphi) = 0.313$.
3. **Hot case, white paint, between Earth and Sun.** Sunlight $0.20\cdot1361\cdot0.785 = 214\unit{W}$, albedo $80\unit{W}$, infrared $210\unit{W}$. With $Q$ the sum is $904\unit{W}$, and $T = [904/(0.90\,\sigma A)]^{1/4} = 274\unit{K}$.
4. **Cold case, in the shadow.** Only infrared and $Q$ remain, $610\unit{W}$, and $T = 248\unit{K}$.
5. **Black paint instead.** The hot case has $1015 + 381 + 210 + 400 = 2006\unit{W}$ and $T = 334\unit{K}$. The cold case is still $248\unit{K}$, because $\alpha$ plays no part in the dark. White paint narrows the range from $86$ to $26$ kelvins.

These are the steady states. Does the satellite reach them? The shadow covers the fraction $2\varphi/360^\circ = 0.378$ of an orbit of $94.5\unit{min}$, which is $35.7\unit{min}$. Small departures decay with the time constant obtained by linearising $\varepsilon\sigma AT^4$:

$$
t_c = \frac{C}{4\,\varepsilon\sigma A T^3} .
$$

At $263\unit{K}$, the mean temperature here, and with specific heat $900\unit{J/(kg\,K)}$, $5\unit{kg}$ of aluminium gives $t_c = 6.4\unit{min}$ and $100\unit{kg}$ gives $129\unit{min}$. The first nearly follows the steady values, between $-25$ and $0\,^\circ\mathrm{C}$. The second stays between $-12$ and $-8\,^\circ\mathrm{C}$. So light parts such as solar panels swing widely, while a heavy body averages over the orbit.

Batteries are among the most demanding parts, with limits of about $-5$ to $20\,^\circ\mathrm{C}$ for lithium-ion cells. This design is too cold for them. A surface partly white and partly darker, or a smaller emitting area, would raise the mean.

## Checks, mistakes and connections

- **Dimensions.** $C/(\varepsilon\sigma AT^3)$ is $\mathrm{(J/K)/(W/K)} = \mathrm{s}$.
- **Limit without the Sun.** With $S = E = 0$, $T = [Q/(\varepsilon\sigma A)]^{1/4}$: a satellite with no internal heat would cool towards the temperature of deep space.
- **"Space is cold, so satellites freeze."** Vacuum is an excellent insulator. Whether a satellite is too hot or too cold depends on the balance.
- **Using one emissivity for both bands.** Sunlight takes $\alpha$; emission and the Earth's infrared take $\varepsilon$.
- **Emitting area for sunlight.** Sunlight arrives on the projected area, and emission leaves from the whole surface.
- **One temperature for everything.** In vacuum, two parts in poor contact may differ by tens of kelvins. Detailed models use many nodes joined by [thermal resistances](../../energy-engineering/engineering-heat-transfer/thermal-resistance-networks.md).

The steady flux of $100$ to $350\unit{W/m^2}$ typical of radiators limits the electrical power a satellite can use. The [orbital elements](orbital-elements.md) and the direction of the Sun fix the time in shadow, which is absent on some orbits. Which faces see the Sun is decided by [attitude control](spacecraft-attitude-control.md). A far more violent heating, lasting seconds or minutes, awaits spacecraft that return: see [atmospheric re-entry](atmospheric-reentry.md).
