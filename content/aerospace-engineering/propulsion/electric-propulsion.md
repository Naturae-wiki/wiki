---
id: aerospace-engineering/propulsion/electric-propulsion
title: "Electric propulsion"
summary: "Ion and Hall thrusters: very high exhaust speed, tiny thrust, and the best exhaust speed for a given power."
prerequisites: [aerospace-engineering/propulsion/rocket-engines, electromagnetism/magnetostatics/lorentz-force]
tags: [electric-propulsion, ion-thruster, hall-thruster, spaceflight]
aliases: [propulsione elettrica, propulsore ionico, propulsore a effetto Hall]
references:
  - title: Hall-effect thruster
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hall-effect_thruster
    license: CC-BY-SA-4.0
    note: "Checked: radial field of 10 to 30 mT traps electrons but hardly bends ions, 150 to 800 V, exhaust speeds mostly 15 to 30 km/s, 83 mN at about 1.5 kW, efficiency 45 to 60 % (2009)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A chemical rocket carries its energy inside its propellant, so the energy per kilogram, and with it the exhaust speed, is limited by chemistry to a few kilometres per second. **Electric propulsion** separates the two. The propellant is only mass to throw, and the energy comes from outside it, usually from solar panels. We can then give each kilogram as much energy as we like and throw it several times faster, so that far less of it is needed. The price is time. Electrical power on a spacecraft is limited, and at a fixed power a faster jet pushes less. The thrust of a kilowatt-class thruster is comparable to the weight of a sheet or two of paper, and it must act for weeks or months.

## Power sets the thrust

Let $\dot m$ be the propellant flow (in $\mathrm{kg/s}$) and $c$ the effective exhaust speed (in $\mathrm{m/s}$). In vacuum the thrust, as for other [rocket engines](rocket-engines.md), is $F = \dot mc$. The jet carries away kinetic energy at the rate $\tfrac12\dot mc^2$. If $P$ is the electrical power (in $\mathrm{W}$) and $\eta$ the efficiency, the fraction of $P$ that ends up as useful jet power, then

$$
\eta P = \tfrac12\dot mc^2 = \tfrac12Fc \quad\Rightarrow\quad F = \frac{2\eta P}{c} .
$$

At a given power, thrust and exhaust speed are inversely proportional. With $P = 1.0\unit{kW}$, $\eta = 0.60$ and $c = 16\unit{km/s}$ the thrust is $75\unit{mN}$. Doubling $c$ halves it.

## Two ways to accelerate ions

Both thrusters described here first ionise a gas, often xenon, by electron impact. An ion of charge $q$ and mass $m_i$ that falls through a potential difference $V$ gains energy $qV$, so

$$
\tfrac12m_ic^2 = qV \quad\Rightarrow\quad c = \sqrt{\frac{2qV}{m_i}} .
$$

For singly charged xenon, $m_i = 131.3\unit{u}$, $300\unit{V}$ gives $21.0\unit{km/s}$ and $1000\unit{V}$ gives $38.3\unit{km/s}$. The effective speed is lower, because some gas leaves without being ionised and the beam spreads out.

**Gridded ion thruster.** Ions leave the plasma through holes in two closely spaced grids with a voltage $V$ across the gap $d$. Between the grids there are ions but almost no electrons, and their positive charge limits the current. Let $x$ be the distance from the first grid, $\phi$ the potential drop up to $x$ and $j$ the current density (in $\mathrm{A/m^2}$). The ions have speed $\sqrt{2q\phi/m_i}$ and charge density $j$ divided by this speed, so Gauss's law reads

$$
\frac{\dd^2\phi}{\dd x^2} = \frac{j}{\varepsilon_0}\sqrt{\frac{m_i}{2q\phi}} .
$$

The current is greatest when the field at the first grid has been cancelled completely. The solution with $\phi = 0$ and $\phi' = 0$ at $x = 0$ is $\phi = V(x/d)^{4/3}$: both sides then vary as $x^{-2/3}$. Equating coefficients, $\tfrac49V/d^2 = (j/\varepsilon_0)\sqrt{m_i/(2qV)}$, which gives **Child's law**

$$
j = \frac{4\varepsilon_0}{9}\sqrt{\frac{2q}{m_i}}\,\frac{V^{3/2}}{d^2} .
$$

The mass flow per unit area is $jm_i/q$. Multiplying by $c$,

$$
\frac FA = \frac{jm_i}{q}\sqrt{\frac{2qV}{m_i}} = \frac{8\varepsilon_0}{9}\left(\frac Vd\right)^2 .
$$

The ion mass has disappeared. For $1000\unit{V}$ across $1.0\unit{mm}$ the limit is $7.9\unit{N/m^2}$, a very small pressure.

**Hall thruster.** Here there are no grids. The gas enters an annular channel through the anode, an axial electric field $\vec E$ pushes the ions out, and a radial magnetic field $\vec B$ crosses the channel near its exit. The [Lorentz force](../../electromagnetism/magnetostatics/lorentz-force.md) bends charges on circles of radius $mv/(qB)$. With $B = 20\unit{mT}$, an electron of $20\unit{eV}$ has a radius of $0.75\unit{mm}$, while a xenon ion at $21\unit{km/s}$ has $1.4\unit{m}$, much larger than the channel. So the electrons are trapped and the ions go almost straight.

Trapped electrons cannot run to the anode. They [drift](../../plasma-physics/basic-concepts/guiding-center-drifts.md) around the annulus with velocity $\vec E\times\vec B/B^2$, forming the **Hall current** that names the device. On the way they ionise the gas, and their charge balances that of the ions. The channel stays nearly neutral, so Child's law does not apply and the thrust per unit area can be higher.

Both types need a cathode outside that sends electrons into the beam. Otherwise the spacecraft would charge negatively and pull its own ions back.

![Left: schematic section of a Hall thruster through its axis (dash-dotted). The magnetic field is radial, the electric field axial, and the electrons drift around the annulus, out of the page above and into it below. Right: payload as a percentage of the initial mass against exhaust speed, for a velocity change of 4.65 km/s, efficiency 0.60 and 20 kg of power plant per kilowatt. Each curve is for one thrusting time, and the dot marks the best speed.](../../../figures/aerospace-engineering/propulsion/hall-thruster-and-optimal-exhaust-speed.svg)

## The best exhaust speed

By the [rocket equation](../../mechanics/newtonian-dynamics/rocket-equation.md), a larger $c$ always saves propellant. But it needs more power, and solar panels and electronics have mass. Suppose the power plant has mass $m_w = \alpha P$, with $\alpha$ in $\mathrm{kg/W}$, and the thruster runs steadily for a time $t$. Then $\dot m = m_p/t$, where $m_p$ is the propellant mass, and

$$
m_w = \alpha\,\frac{m_pc^2}{2\eta t} = m_p\,\frac{c^2}{v_c^2}, \qquad v_c = \sqrt{\frac{2\eta t}{\alpha}} .
$$

The **characteristic speed** $v_c$ is the speed at which power plant and propellant weigh the same. With $m_p = m_0(1 - e^{-\Delta v/c})$, what remains of the initial mass $m_0$ for payload and structure is

$$
\frac{m_L}{m_0} = e^{-\Delta v/c} - \left(1 - e^{-\Delta v/c}\right)\frac{c^2}{v_c^2} .
$$

A small $c$ wastes mass on propellant and a large $c$ wastes it on the power plant. For $\Delta v \ll c$ we have $1 - e^{-\Delta v/c} \approx \Delta v/c$, and

$$
\frac{m_L}{m_0} \approx 1 - \Delta v\left(\frac1c + \frac{c}{v_c^2}\right) .
$$

The derivative of the bracket, $-1/c^2 + 1/v_c^2$, vanishes at $c = v_c$. The next order in $\Delta v$ shifts the best value to about $v_c - \Delta v/2$. More time allows a faster jet and a larger payload, as the figure shows.

## Worked example

A satellite of $2000\unit{kg}$ goes from a low orbit to geostationary radius in the same plane. Under a small continuous thrust along the velocity the orbit stays almost circular. Its energy per unit mass is $-v^2/2$, where $v$ is the orbital speed, and the thrust supplies power $Fv/m$. So $-v\,\dot v = Fv/m$, that is $\dot v = -F/m$: the speed *falls* at the rate at which the engine pushes. The cost is the difference of the circular speeds, $\Delta v = 7.726 - 3.075 = 4.65\unit{km/s}$, more than the $3.89\unit{km/s}$ of a [Hohmann transfer](../spaceflight/orbital-manoeuvres.md).

Take $t = 200\unit{days} = 1.728\times10^7\unit{s}$, $\eta = 0.60$ and $\alpha = 0.020\unit{kg/W}$. Then $v_c = 32.2\unit{km/s}$, and the exact maximum is at $29.8\unit{km/s}$.

| | $c = 16\unit{km/s}$ | $c = 30\unit{km/s}$ |
|---|---|---|
| propellant | $504\unit{kg}$ | $287\unit{kg}$ |
| electrical power | $6.2\unit{kW}$ | $12.5\unit{kW}$ |
| power plant | $125\unit{kg}$ | $249\unit{kg}$ |
| payload and structure | $1371\unit{kg}$ | $1464\unit{kg}$ |
| thrust | $0.47\unit{N}$ | $0.50\unit{N}$ |

The maximum is flat: about half the best speed costs $6\,\%$ of the payload and needs half the power. A chemical engine with $c = 3.1\unit{km/s}$ would leave $2000\,e^{-3.89/3.1} = 570\unit{kg}$ after the Hohmann transfer, but would arrive in $5.3$ hours.

## Checks, mistakes and connections

- **Dimensions.** $\eta t/\alpha$ is in $\mathrm{s\,W/kg} = \mathrm{m^2/s^2}$, so $v_c$ is a speed.
- **Weightless power plant.** For $\alpha\to0$, $v_c\to\infty$ and the best exhaust speed grows without limit: only propellant matters.
- **"A higher exhaust speed is always better."** It is so for propellant mass. For given power it reduces thrust, and for given time it needs a heavier power plant.
- **"The magnetic field accelerates the ions."** In a Hall thruster the electric field does. The magnetic force is perpendicular to the velocity and does no work.
- **Launching from the ground.** The initial acceleration above is $F/m \approx 2.5\times10^{-4}\unit{m/s^2}$, tens of thousands of times less than gravity. Such engines work only once the spacecraft is in orbit.

The model assumes constant power and efficiency, and a power plant with no use after the transfer. If the satellite needs the same panels for its work, part of their mass is free and the best $c$ rises. In low orbits the Earth's shadow interrupts solar power. Real thrusters also wear, because ions erode channel walls and grids. The small steady push is well suited to correcting [orbital perturbations](../spaceflight/orbital-perturbations.md), and slow spirals replace the impulsive burns assumed in [interplanetary trajectories](../spaceflight/interplanetary-trajectories.md).
