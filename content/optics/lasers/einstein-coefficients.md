---
id: optics/lasers/einstein-coefficients
title: Einstein coefficients
summary: Rates of absorption, spontaneous and stimulated emission and the relations among them.
prerequisites: [optics/lasers/stimulated-emission]
tags: [optics, lasers, einstein-coefficients, spontaneous-emission, rate-equations, detailed-balance]
aliases: [coefficienti di Einstein]
references:
  - title: Einstein coefficients
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Einstein_coefficients
    license: CC-BY-SA-4.0
    note: Checked the definitions and units of the coefficients, their independence of the state of the gas, the change of B with the spectral variable, and the history (Einstein 1916, Dirac 1927).
  - title: Hydrogen line
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hydrogen_line
    license: CC-BY-SA-4.0
    note: Source of the frequency (1420.4 MHz), the spontaneous emission rate of 2.9e-15 per second and the lifetime of about 11 million years.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An atom can exchange energy with light in three ways: it can absorb a photon, emit one spontaneously, or emit one because light is already present. One might expect three independent numbers, to be measured one by one for every pair of levels. Einstein discovered in 1916 that a single one is enough. If you know how fast an excited atom decays in the dark, you also know how strongly it absorbs and how strongly it can amplify.

His argument is very economical. Place the atoms in a box with thermal radiation and wait for equilibrium. The three processes must then balance exactly, at every temperature. We know how the atoms are distributed, from Boltzmann, and how the radiation is, from Planck. The three rates have to be tuned to each other, or the balance would fail at some temperature. Nothing needs to be known about how an atom actually emits. The picture to keep in mind is one of traffic between two floors: one flow going up, two going down, and a law which prescribes how many people must be on each floor.

## Definitions

A lower level 1 and an upper level 2 have energies $E_1$ and $E_2$, degeneracies $g_1$ and $g_2$ (the number of states with that energy), and populations $N_1$ and $N_2$, in atoms per cubic metre. The transition frequency is $\nu = (E_2-E_1)/h$. The spectral energy density $\rho(\nu)$ is the energy of the radiation per unit volume and unit frequency, in $\mathrm{J\,s/m^3}$. As in [stimulated emission](stimulated-emission.md), the numbers of events per unit volume and unit time are

$$
\text{absorption: } B_{12}\,\rho N_1, \qquad \text{spontaneous: } A_{21}N_2, \qquad \text{stimulated: } B_{21}\,\rho N_2 .
$$

$A_{21}$ is a rate, in $\mathrm{s^{-1}}$; $B_{12}$ and $B_{21}$ are in $\mathrm{m^3\,J^{-1}\,s^{-2}}$. These expressions assume that $\rho$ hardly varies over the width of the spectral line. The populations then obey the **rate equation**

$$
\frac{\dd N_2}{\dd t} = -\frac{\dd N_1}{\dd t} = B_{12}\,\rho N_1 - A_{21}N_2 - B_{21}\,\rho N_2 .
$$

The relations between the coefficients are

$$
g_1B_{12} = g_2B_{21}, \qquad A_{21} = \frac{8\pi h\nu^3}{c^3}\,B_{21} .
$$

## Einstein's derivation

In equilibrium at temperature $T$ the populations are constant, so the right side of the rate equation is zero. Solve it for $\rho$:

$$
\rho = \frac{A_{21}N_2}{B_{12}N_1 - B_{21}N_2} = \frac{A_{21}/B_{21}}{\dfrac{B_{12}}{B_{21}}\dfrac{N_1}{N_2} - 1} .
$$

By Boltzmann's law each state of energy $E$ has a population proportional to $e^{-E/kT}$, so

$$
\frac{N_1}{N_2} = \frac{g_1}{g_2}\,e^{h\nu/kT} \quad\Rightarrow\quad \rho = \frac{A_{21}/B_{21}}{\dfrac{g_1B_{12}}{g_2B_{21}}\,e^{h\nu/kT} - 1} .
$$

This must be the density of [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md) at every temperature.

**First relation.** As $T \to \infty$ thermal radiation at a given frequency grows without limit. The exponential tends to 1, so the denominator tends to $g_1B_{12}/(g_2B_{21}) - 1$. It must vanish, or $\rho$ would remain finite. Hence $g_1B_{12} = g_2B_{21}$.

**Second relation.** What is left is $\rho = (A_{21}/B_{21})/(e^{h\nu/kT} - 1)$. Planck's law is

$$
\rho(\nu) = \frac{8\pi h\nu^3}{c^3}\,\frac{1}{e^{h\nu/kT}-1} ,
$$

and comparing the two gives $A_{21}/B_{21} = 8\pi h\nu^3/c^3$.

**Why the result is general.** Equilibrium was used only as a tool. The coefficients describe a single atom and light of one frequency. They cannot depend on whether the box is in equilibrium, so relations found there hold for a laser, a star or a lamp as well.

**Without stimulated emission** the $-1$ in the denominator would be missing, and $\rho$ would have the form of Wien's law, which contradicts experiment at low frequency.

**In photons per mode.** The factor $8\pi\nu^2/c^3$ is the number of modes of the field per unit volume and frequency. So $A_{21}/B_{21}$ is the density that corresponds to one photon of energy $h\nu$ in each mode. If $\bar n$ is the actual mean number per mode, $B_{21}\,\rho = \bar n A_{21}$, for any broadband isotropic radiation.

## Solving the rate equation

![Left: a two-level system with equal degeneracies in equilibrium with thermal radiation of 0.5 photons per mode. The widths of the arrows are proportional to the rates: the upward one equals the sum of the two downward ones, although three quarters of the atoms are in the lower level. Right: fraction of atoms in the upper level after the radiation is switched on, for four values of the number of photons per mode. Stronger radiation acts faster, but the fraction never exceeds one half.](../../../figures/optics/lasers/einstein-rates-and-saturation.svg)

**In the dark.** With $\rho = 0$, $\dd N_2/\dd t = -A_{21}N_2$ and $N_2(t) = N_2(0)\,e^{-A_{21}t}$. The mean lifetime of the level is $\tau = 1/A_{21}$. If the atom can decay to several lower levels, the rates add: $1/\tau = \sum_i A_{2i}$.

**In constant radiation.** Let $N = N_1 + N_2$ be fixed. Using $B_{21}\,\rho = \bar nA_{21}$ and $B_{12}\,\rho = (g_2/g_1)\bar nA_{21}$,

$$
\frac{\dd N_2}{\dd t} = \frac{g_2}{g_1}\bar nA_{21}(N - N_2) - (1+\bar n)A_{21}N_2 = \frac{g_2}{g_1}\bar nA_{21}N - KN_2 ,
$$

$$
K = A_{21}\left[1 + \bar n\left(1 + \frac{g_2}{g_1}\right)\right] .
$$

Starting from $N_2 = 0$ the solution is $N_2(t) = N_2^\infty(1 - e^{-Kt})$, with

$$
\frac{N_2^\infty}{N} = \frac{(g_2/g_1)\,\bar n}{1 + \bar n(1 + g_2/g_1)} .
$$

For weak light this is proportional to $\bar n$. For $\bar n \to \infty$ it tends to $g_2/(g_1+g_2)$, that is, to $N_2/g_2 = N_1/g_1$. The transition is **saturated**: absorption and stimulated emission cancel, and the material becomes transparent. In this model, radiation at the frequency of the transition can equalize two levels but never invert them. This is why a steady *population inversion* pumped by light requires at least a third level.

## From coefficients to cross-sections

A laser beam is not isotropic broadband radiation. It is usually much narrower than the atomic line. The line is described by a normalized **line shape** $g(\nu)$, in seconds, with $\int g\,\dd\nu = 1$. An atom responds to light at $\nu$ in proportion to $g(\nu)$, so for a narrow beam of intensity $I$, with energy density $I/c$, the product $B_{21}\,\rho$ becomes $B_{21}\,g(\nu)I/c$. The photon flux of the beam is $I/(h\nu)$. The ratio of the two is the **stimulated-emission cross-section**, in $\mathrm{m^2}$:

$$
\sigma(\nu) = \frac{B_{21}\,g(\nu)\,h\nu}{c} = \frac{\lambda^2}{8\pi}\,A_{21}\,g(\nu) ,
$$

where the second relation and $\lambda = c/\nu$ were used. The gain of an inverted medium, per unit length, is $\sigma\,[N_2 - (g_2/g_1)N_1]$. For a given line shape, a transition with a long lifetime has a small cross-section.

**The atom behind the numbers.** Thermodynamics fixes the ratios, not the values. In 1927 Dirac calculated the coefficients from quantum theory. For a transition between two single states,

$$
A_{21} = \frac{16\pi^3\nu^3|\vec d|^2}{3\varepsilon_0hc^3} ,
$$

where $\vec d$ is the matrix element of the electric dipole moment between the two states, in $\mathrm{C\,m}$, and $\varepsilon_0$ the vacuum permittivity. The formula is quoted here without its proof.

## Worked examples

**The ultraviolet line of hydrogen.** For the decay from the state 2p to 1s, $\lambda = 121.6\unit{nm}$, and the exact wave functions give $|\vec d| = (128\sqrt2/243)\,ea_0 = 6.32\times10^{-30}\unit{C\,m}$, with $a_0$ the Bohr radius. The formula gives $A_{21} = 6.26\times10^8\unit{s^{-1}}$ and a lifetime of $1.6\unit{ns}$.

**A visible line.** Let $\lambda = 500\unit{nm}$ and $A_{21} = 1.0\times10^8\unit{s^{-1}}$. Then $A_{21}/B_{21} = 8\pi h/\lambda^3 = 1.33\times10^{-13}\unit{J\,s/m^3}$ and $B_{21} = 7.5\times10^{20}\unit{m^3\,J^{-1}\,s^{-2}}$. If the line is a Gaussian $1.0\unit{GHz}$ wide, $g$ at the centre is $0.94\times10^{-9}\unit{s}$, and $\sigma = 9.3\times10^{-16}\unit{m^2}$. The geometrical area of an atom is of order $10^{-20}\unit{m^2}$, almost a hundred thousand times smaller: near resonance an atom acts on light far beyond its own size.

**The radio line of hydrogen.** At $\lambda = 21.1\unit{cm}$ the ground state of hydrogen has a transition with $A_{21} = 2.9\times10^{-15}\unit{s^{-1}}$, so an isolated excited atom waits about 11 million years. Now surround it with thermal radiation at $100\unit{K}$. Since $h\nu/kT = 6.8\times10^{-4}$, $\bar n = 1470$, and the rate of emission becomes $(1+\bar n)A_{21}$: the mean wait is only $7400$ years. For visible light at the same temperature, $\bar n$ is zero for every practical purpose.

## Checks and limiting cases

- **Dimensions.** $8\pi h\nu^3/c^3$ is in $\mathrm{J\,s/m^3}$, as $A_{21}/B_{21}$ must be. $\lambda^2A_{21}g$ is an area, since $A_{21}g$ is a pure number.
- **Equilibrium recovered.** With thermal radiation, $\bar n = 1/(e^{h\nu/kT}-1)$, the steady state gives $N_2/N_1 = (g_2/g_1)\,\bar n/(1+\bar n) = (g_2/g_1)e^{-h\nu/kT}$, Boltzmann's law.
- **The narrowest line.** If only spontaneous decay to a stable lower level broadens the line, it is a Lorentzian of width $A_{21}/2\pi$, and $g = 4/A_{21}$ at the centre. Then $\sigma = \lambda^2/2\pi$: the lifetime drops out, and the cross-section depends on the wavelength alone.

## Common mistakes and limits

- **Mixing definitions of $B$.** If $\rho$ is given per unit angular frequency, $\rho_\omega = \rho/2\pi$ and $B$ is $2\pi$ times larger. If $B$ is defined through intensity rather than energy density, factors of $c$ and $4\pi$ appear. $A_{21}$ is always the same.
- **Writing $B_{12} = B_{21}$ in every case.** It holds only for $g_1 = g_2$.
- **Confusing the degeneracy $g_1$ with the line shape $g(\nu)$.** The symbols are traditional; the first is a pure number, the second a time.
- **Taking rate equations as exact.** They hold when collisions or the width of the light destroy phase memory faster than the atoms change level. An atom driven by an intense, very monochromatic laser instead oscillates between the two levels.
- **Thinking of $A_{21}$ as untouchable.** It assumes free space. Between close mirrors the modes are different, and so is the rate.

## Connections

The page completes [stimulated emission](stimulated-emission.md) with the full balance. *Population inversion* adds more levels to the rate equation to overcome the limit of equal populations. *Optical resonators* set the gain against the losses of the mirrors. *Quantization of the electromagnetic field* explains why there is a spontaneous term at all.
