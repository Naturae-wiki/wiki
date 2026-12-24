---
id: plasma-physics/fusion-and-space-plasmas/fusion-energy-conditions
title: "Conditions for fusion"
summary: "Reaction rates and the Lawson criterion for net energy gain from thermonuclear fusion."
prerequisites: []
tags: [plasma-physics, nuclear-fusion, lawson-criterion, triple-product, ignition, deuterium-tritium]
aliases: [criterio di Lawson, condizioni per la fusione, fusione termonucleare]
references:
  - title: "Lawson criterion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lawson_criterion"
    license: "CC-BY-SA-4.0"
    note: "Lawson's 1955 report and 1957 paper, definition of the energy confinement time, D-T triple product minimum near 14 keV."
  - title: "Nuclear fusion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nuclear_fusion"
    license: "CC-BY-SA-4.0"
    note: "D-T products and energies, optimum temperature 13.6 keV from the maximum of reactivity over T squared, definitions of Q and ignition."
  - title: "ITER"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/ITER"
    license: "CC-BY-SA-4.0"
    note: "Design goal of 500 MW of fusion power from 50 MW of heating, Q of at least 10."
  - title: "National Ignition Facility"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/National_Ignition_Facility"
    license: "CC-BY-SA-4.0"
    note: "5 December 2022 shot: 3.15 MJ of fusion energy from 2.05 MJ of laser light."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Fusing light nuclei releases energy, but only if the nuclei touch, and nuclei repel each other electrically. The only practical way to bring them together in large numbers is to make a gas so hot that its fastest nuclei can get close enough to fuse, despite the repulsion. At such temperatures the gas is a fully ionized plasma. That alone is not enough, though. A hot plasma constantly loses energy, by particles and heat leaking out and by radiation. A fusion reactor works only if the reactions put energy back in faster than it leaks out. The condition for this balance, first set out by John Lawson in a 1955 report published in 1957, is the **Lawson criterion**. It says the product of density and energy confinement time must exceed a threshold that depends on temperature. Everything in fusion research, from tokamaks to lasers, is an attempt to meet it.

## The fuel and its reaction rate

The easiest reaction is between deuterium and tritium:

$$
{}^2\mathrm{H} + {}^3\mathrm{H} \;\to\; {}^4\mathrm{He}\ (3.5\unit{MeV}) + \mathrm{n}\ (14.1\unit{MeV}).
$$

The total $E_f = 17.6\unit{MeV}$ is the mass difference between the reactants and the products, times $c^2$. Momentum conservation shares it in inverse proportion to mass, so the light neutron takes about four fifths. This split matters. The neutron is uncharged, escapes the plasma and deposits its energy in the surrounding wall. Only the alpha particle, with $E_\alpha = 3.5\unit{MeV}$, stays and heats the plasma.

The nuclei must come within a few femtometres (see [nuclear size](../../nuclear-physics/nuclear-properties/nuclear-size.md)) before the strong force takes over. At $4\unit{fm}$ the Coulomb energy of two unit charges is $0.36\unit{MeV}$. Reactions nevertheless occur at temperatures of around $10\unit{keV}$, where $1\unit{keV}$ of $k_BT$ corresponds to $1.16\times10^7\unit{K}$. Two effects allow this: quantum tunnelling through the barrier, and the high-energy tail of the [distribution of speeds](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md).

In a plasma with deuteron density $n_D$ and triton density $n_T$, the number of reactions per unit volume and time is

$$
R = n_Dn_T\,\langle\sigma v\rangle .
$$

Here $\sigma(v)$ is the cross section at relative speed $v$, and $\langle\sigma v\rangle$, the **reactivity** in $\mathrm{m^3/s}$, is its average over the Maxwell distribution of relative speeds at ion temperature $T$. For deuterium–tritium, the standard fit of Bosch and Hale (1992) gives $1.1\times10^{-22}\unit{m^3/s}$ at $10\unit{keV}$ and $2.7\times10^{-22}\unit{m^3/s}$ at $15\unit{keV}$. It rises steeply below that and peaks at about $8.9\times10^{-22}\unit{m^3/s}$ near $65\unit{keV}$. For a 50:50 mixture with total ion density $n$, $n_D = n_T = n/2$ and $R = \tfrac14n^2\langle\sigma v\rangle$.

## The power balance

Take a uniform plasma of D–T ions with density $n$, electrons with the same density (quasi-neutrality), and one temperature $T$ for both. Its thermal energy per unit volume, $\tfrac32k_BT$ for each particle of each species, is

$$
W = 3nk_BT .
$$

Energy leaks out by conduction, convection and particle loss. All of these are lumped into the **energy confinement time** $\tau_E$, defined as the energy content divided by the rate of loss, so the loss is $W/\tau_E$. Separately, the electrons radiate bremsstrahlung as they are deflected by ions. For hydrogen isotopes this loss is $P_\text{br} = C_Bn^2\sqrt{T}$, with $C_B\approx5.35\times10^{-37}\unit{W\,m^3\,keV^{-1/2}}$ and $T$ in keV.

The heating has two sources: the alpha particles, $P_\alpha = \tfrac14n^2\langle\sigma v\rangle E_\alpha$, and any external heating $P_h$. In steady state,

$$
P_h + P_\alpha = \frac{3nk_BT}{\tau_E} + P_\text{br}.
$$

The **gain** $Q$ is the fusion power, $P_f = \tfrac14n^2\langle\sigma v\rangle E_f$, divided by the external heating. Putting $P_h = P_f/Q$ and solving for $n\tau_E$,

$$
n\tau_E = \frac{3k_BT}{\tfrac14\langle\sigma v\rangle\left(E_\alpha + E_f/Q\right) - C_B\sqrt T}.
$$

**Ignition** is the limit $Q\to\infty$: the alpha particles alone keep the plasma hot. Neglecting bremsstrahlung, the condition becomes

$$
n\tau_E \ge \frac{12\,k_BT}{\langle\sigma v\rangle E_\alpha}.
$$

## The triple product and the best temperature

The right-hand side depends only on $T$. It is large at low temperature, where $\langle\sigma v\rangle$ is tiny, and large again at high temperature, where $\langle\sigma v\rangle$ stops growing while $T$ keeps rising. The minimum of $n\tau_E$ is about $1.5\times10^{20}\unit{s\,m^{-3}}$, near $26\unit{keV}$. Pressure, proportional to $nT$, is what magnets or inertia must hold. So the more useful quantity is the **triple product**:

$$
nT\tau_E \ge \frac{12\,k_B\,T^2}{\langle\sigma v\rangle E_\alpha}.
$$

It is smallest where $\langle\sigma v\rangle/T^2$ is largest, at $T = 13.5\unit{keV}$, about $1.6\times10^8\unit{K}$. With the reactivity above, the minimum value is $2.8\times10^{21}\unit{keV\,s\,m^{-3}}$, rising to $3.0\times10^{21}$ near $14\unit{keV}$ when bremsstrahlung is included. This is why fusion plasmas are designed to run at 10 to 20 keV, not at the peak of the reactivity.

Bremsstrahlung sets a floor. Alpha heating equals the radiation loss at $T = 4.3\unit{keV}$, the **ideal ignition temperature**. Below it, no confinement, however good, gives ignition.

![Left: reactivity of deuterium–tritium fusion against temperature on logarithmic axes, rising by more than three orders of magnitude between 2 and 20 keV and levelling off above 50 keV. Right: the product of density and energy confinement time needed for ignition, with and without bremsstrahlung, and for Q = 1. The ignition curve has its lowest value near 26 keV, and with bremsstrahlung it rises steeply towards 4.3 keV.](../../../figures/plasma-physics/fusion-and-space-plasmas/fusion-lawson-curves.svg)

## Worked example: a tokamak-like plasma

Take $n = 1.0\times10^{20}\unit{m^{-3}}$ and $T = 15\unit{keV}$, with $\langle\sigma v\rangle = 2.74\times10^{-22}\unit{m^3/s}$.

- Fusion power density: $P_f = \tfrac14(10^{20})^2\times2.74\times10^{-22}\times17.6\times1.602\times10^{-13}\unit{J} = 1.93\unit{MW/m^3}$.
- Alpha heating: $P_\alpha = P_f\times3.5/17.6 = 0.384\unit{MW/m^3}$.
- Bremsstrahlung: $P_\text{br} = 5.35\times10^{-37}\times10^{40}\times\sqrt{15} = 0.021\unit{MW/m^3}$, small at this temperature.
- Thermal energy: $W = 3\times10^{20}\times15\times1.602\times10^{-16}\unit{J} = 0.721\unit{MJ/m^3}$.

Ignition needs $W/\tau_E \le P_\alpha - P_\text{br}$, so $\tau_E \ge 0.721/0.363 = 1.98\unit{s}$. For $Q = 10$, the external heating is $P_f/10 = 0.193\unit{MW/m^3}$ and the requirement drops to $\tau_E \ge 1.30\unit{s}$. At $Q = 10$, alpha particles supply $0.384/(0.384+0.193) = 67\,\%$ of the heating. This matches ITER's design goal of $500\unit{MW}$ of fusion power from $50\unit{MW}$ of heating. There, the alpha particles carry $100\unit{MW}$, two thirds of the total.

## Checks

- **Dimensions.** $k_BT/(\langle\sigma v\rangle E_\alpha)$ is $\mathrm{J}/(\mathrm{m^3\,s^{-1}\cdot J}) = \mathrm{s\,m^{-3}}$, the units of $n\tau_E$.
- **Low temperature.** As $T\to0$, $\langle\sigma v\rangle$ falls faster than any power of $T$ (the tunnelling probability is exponentially small), so the required $n\tau_E$ diverges.
- **Breakeven.** At $Q = 1$ the denominator contains $E_\alpha + E_f = 21.1\unit{MeV}$ instead of $3.5\unit{MeV}$, so the requirement is about six times lower than for ignition, as the figure shows.
- **Consistency.** The minimum near $13.5\unit{keV}$ agrees with the optimum temperature usually quoted for D–T, about $14\unit{keV}$.

## Common mistakes

- **Counting the neutron as heating.** Only the $3.5\unit{MeV}$ alpha particle stays in the plasma.
- **Taking $\tau_E$ as the pulse length.** A plasma can last minutes with $\tau_E$ of seconds. $\tau_E$ measures how fast energy leaks, not how long the machine runs.
- **"Fusion needs temperatures above the Coulomb barrier."** Tunnelling and the Maxwell tail bring the working temperature down by more than an order of magnitude.
- **Equating $Q = 1$ with net electricity.** $Q$ compares fusion power with heating absorbed by the plasma. Producing the heating and converting heat to electricity both cost more. At the National Ignition Facility, the 5 December 2022 shot released $3.15\unit{MJ}$ from $2.05\unit{MJ}$ of laser light, but the lasers drew far more energy from the grid.
- **Ignoring impurities and profiles.** Heavier ions raise bremsstrahlung roughly as $Z^2$ and dilute the fuel. Real profiles peak in the centre. The uniform model gives the scale, not a design.

## Connections

The page assumes the ideas of [the plasma state](../basic-concepts/plasma-state.md): a quasi-neutral gas of ions and electrons at one temperature. The reactivity is a [Maxwell–Boltzmann](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md) average, and the thermal energy uses [equipartition](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md). The two routes to the Lawson condition each get a page. *Magnetic confinement and tokamaks* aims at moderate density, $n\sim10^{20}\unit{m^{-3}}$, held for seconds. *Inertial confinement fusion* compresses fuel to enormous density for a very short time, so that $\tau_E$ becomes the time the fuel takes to fly apart, and the criterion becomes a condition on the fuel's density times its radius.
