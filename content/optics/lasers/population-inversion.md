---
id: optics/lasers/population-inversion
title: Population inversion
summary: A non-equilibrium state with more atoms in the upper than in the lower level, needed for optical gain.
prerequisites: [optics/lasers/einstein-coefficients]
tags: [optics, lasers, population-inversion, optical-gain, optical-pumping, rate-equations]
aliases: [inversione di popolazione]
references:
  - title: Population inversion
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Population_inversion
    license: CC-BY-SA-4.0
    note: Checked the limit of equal populations with two levels, the need to excite half of the atoms in a three-level laser, the advantage of four levels, and Maiman's ruby laser of 1960 as a three-level one.
  - title: Nd:YAG laser
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nd:YAG_laser
    license: CC-BY-SA-4.0
    note: Source of the neodymium density at 1 % doping (1.38e20 per cubic centimetre), the lifetime of 230 microseconds, the pump band at 790-820 nm and the 1064 nm line.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A photon passing through a gas of atoms may be absorbed by one in the lower level, or duplicated by one in the upper level. Per atom, the two events are equally likely if the two levels contain equally many states. Whether a beam grows or fades is therefore a matter of counting: it grows if it meets more atoms ready to emit than atoms ready to absorb. That condition is called **population inversion**.

It never happens by itself. In matter at any temperature the lower levels are the fuller ones, and heating only makes the difference smaller. Inversion needs a supply of energy that puts atoms in the upper level faster than they fall, and a path that does not pass directly between the two laser levels. The picture to keep in mind is a tank with a small hole, high above the ground. A pump lifts water into it from below. How full the tank gets depends on the flow of the pump and on the size of the hole, that is, on how long atoms stay up.

## The condition for gain

Take a lower laser level with population $N_1$ and an upper one with $N_2$, in atoms per cubic metre, and degeneracies $g_1$, $g_2$. A beam of intensity $I$, in $\mathrm{W/m^2}$, travels along $z$ at the frequency $\nu$ of the transition. With the cross-section $\sigma$, in $\mathrm{m^2}$, defined in [Einstein coefficients](einstein-coefficients.md), and the photon flux $I/h\nu$, each atom in level 2 emits at the rate $\sigma I/h\nu$ and each atom in level 1 absorbs at the rate $(g_2/g_1)\sigma I/h\nu$. In a slice $\dd z$ the beam gains

$$
\dd I = h\nu\left(\sigma N_2 - \frac{g_2}{g_1}\sigma N_1\right)\frac{I}{h\nu}\,\dd z = \gamma I\,\dd z, \qquad \gamma = \sigma\,\Delta N, \qquad \Delta N = N_2 - \frac{g_2}{g_1}N_1 .
$$

If $\gamma$, in $\mathrm{m^{-1}}$, does not depend on $I$, then $I(z) = I(0)\,e^{\gamma z}$. The beam is amplified if $\Delta N > 0$, that is

$$
\frac{N_2}{g_2} > \frac{N_1}{g_1} .
$$

With unequal degeneracies, the comparison is between populations *per state*. Spontaneous emission into the direction of the beam has been neglected.

**Equilibrium excludes it.** Boltzmann's law gives $(N_2/g_2)/(N_1/g_1) = e^{-h\nu/kT}$, which is less than 1 for every positive $T$. For red light of $694\unit{nm}$ at $300\unit{K}$ the exponent is $69$ and the ratio is $10^{-30}$. Even at $5000\unit{K}$ it is $0.016$. An inverted pair of levels can formally be given a *negative* temperature, by solving the law for $T$. This is only another way to say that it is not in equilibrium with anything ordinary.

**Two levels are not enough.** Light tuned to the transition drives atoms up and down at equal rates per state. Solving the rate equation showed that $N_2/g_2$ approaches $N_1/g_1$ and never passes it. This holds for steady pumping described by rates. A short coherent pulse can invert a two-level atom, but not maintain it so.

## Three levels

Add a level 3 above the laser levels. The pump takes atoms from the ground level 1 to 3. From there they fall rapidly to 2, usually without emitting light, and in 2 they wait. Level 2 should be **metastable**, with a long lifetime $\tau$.

Assume that

- the fall $3\to2$ is so fast that $N_3 \approx 0$, and it always ends in 2;
- $g_1 = g_2$, and level 2 decays only to 1;
- there is no laser light yet.

Let $W$, in $\mathrm{s^{-1}}$, be the **pump rate**, the probability per unit time that an atom in the ground level is excited. With $N = N_1 + N_2$ constant,

$$
\frac{\dd N_2}{\dd t} = WN_1 - \frac{N_2}{\tau} .
$$

In the steady state $N_2 = W\tau N_1$, and since $N_1 = N/(1+W\tau)$,

$$
\frac{\Delta N}{N} = \frac{N_2-N_1}{N} = \frac{W\tau-1}{W\tau+1} .
$$

Inversion requires $W\tau > 1$. The pump must excite atoms faster than they decay, until *more than half of all the atoms* are in the upper level. Below this the material absorbs its own laser light. The reason is that the lower laser level is the ground level, which starts full.

**How long it takes.** If a constant pump is switched on at $t = 0$, putting $N_1 = N - N_2$ in the rate equation gives an exponential approach with rate $W + 1/\tau$:

$$
N_2(t) = N\,\frac{W\tau}{1+W\tau}\left(1 - e^{-(1+W\tau)t/\tau}\right) .
$$

Setting $N_2 = N/2$ and solving for the exponential, transparency is reached at

$$
t_\text{tr} = \frac{\tau}{1+W\tau}\,\ln\frac{2W\tau}{W\tau-1} .
$$

![Left: pumping schemes with three and four levels; the vertical positions are schematic. In the first the laser transition ends in the full ground level, in the second in a level which empties quickly. Right: the steady inversion for ideal schemes without laser light. With three levels it is negative until the pump has excited half of the atoms, at Wτ = 1; with four levels it is positive for any pump, however weak.](../../../figures/optics/lasers/three-and-four-level-inversion.svg)

## Four levels

The problem disappears if the laser transition ends in a level that is normally empty. Call the ground level 0. The pump goes from 0 to 3, a fast decay leads from 3 to 2, the laser works between 2 and 1, and 1 empties into 0 with a short lifetime $\tau_1$. Level 1 must be high enough, $E_1 - E_0 \gg kT$, not to be filled by heat.

Assume again that $N_3 \approx 0$ and $g_1 = g_2$. Let $\tau$ be the total lifetime of level 2 and let the decay $2\to1$ occur at the rate $1/\tau_{21} \le 1/\tau$. Then

$$
\frac{\dd N_2}{\dd t} = WN_0 - \frac{N_2}{\tau}, \qquad \frac{\dd N_1}{\dd t} = \frac{N_2}{\tau_{21}} - \frac{N_1}{\tau_1} .
$$

In the steady state $N_2 = W\tau N_0$ and $N_1 = (\tau_1/\tau_{21})N_2$. So

$$
\Delta N = \left(1 - \frac{\tau_1}{\tau_{21}}\right)W\tau N_0 .
$$

There is inversion for *any* $W$, provided that $\tau_1 < \tau_{21}$: the lower level must empty faster than it is filled. In the ideal case $\tau_1 \ll \tau_{21}$, $N_1 \approx 0$, $N_0 = N/(1+W\tau)$, and

$$
\frac{\Delta N}{N} = \frac{W\tau}{1+W\tau} \approx W\tau \quad \text{for } W\tau \ll 1 .
$$

## When the light becomes strong

The gain cannot persist while a strong beam removes excited atoms. In the ideal four-level scheme with weak pumping, $N_0 \approx N$. If level 1 empties so fast that it stays empty even in the strong beam, $\Delta N = N_2$. Adding stimulated emission,

$$
WN - \frac{N_2}\tau - \frac{\sigma I}{h\nu}N_2 = 0 \quad\Rightarrow\quad \gamma = \sigma N_2 = \frac{\gamma_0}{1 + I/I_\text{sat}}, \qquad I_\text{sat} = \frac{h\nu}{\sigma\tau} ,
$$

where $\gamma_0 = \sigma W\tau N$ is the gain for weak light. The **saturation intensity** $I_\text{sat}$ halves the gain. In a laser this is what stops the growth of the light: the intensity rises until the gain just covers the losses.

## Worked examples

**The price of the ground level.** Ruby, the material of Maiman's laser of 1960, is a three-level system with $\lambda = 694\unit{nm}$. Take round values of the usual size: $N = 1.58\times10^{25}\unit{m^{-3}}$ chromium ions, $\tau = 3.0\unit{ms}$, $\sigma = 2.5\times10^{-24}\unit{m^2}$, pumped with green light of $550\unit{nm}$. We want a gain $\gamma = 1\unit{m^{-1}}$, which is $10\%$ in a rod of $10\unit{cm}$. We need $\Delta N = \gamma/\sigma = 4.0\times10^{23}\unit{m^{-3}}$, $2.5\%$ of $N$, so $51.3\%$ of the ions must be excited. To keep them there, the pump must replace those that decay, absorbing

$$
\frac{N_2}{\tau}\,h\nu_\text{p} = \frac{0.513\times1.58\times10^{25}\times3.61\times10^{-19}}{3.0\times10^{-3}}\unit{W/m^3} \approx 0.98\unit{kW/cm^3} .
$$

Of this, $0.95\unit{kW/cm^3}$ is needed only to reach transparency.

**The same gain with four levels.** Neodymium in the crystal YAG has $N = 1.38\times10^{26}\unit{m^{-3}}$ at $1\%$ doping, $\tau = 230\unit{\mu s}$, and at $1064\unit{nm}$ a cross-section of about $2.8\times10^{-23}\unit{m^2}$. Now $\Delta N = 3.6\times10^{22}\unit{m^{-3}}$: only $0.026\%$ of the ions. With pump light of $808\unit{nm}$ the absorbed power is $38\unit{W/cm^3}$. This is 26 times less than for ruby, although the ions stay excited for a time 13 times shorter. The saturation intensity is $h\nu/(\sigma\tau) = 2.9\unit{kW/cm^2}$.

**Flash pumping.** A flash lamp gives the ruby $W\tau = 3$. Then $t_\text{tr} = (3.0\unit{ms}/4)\ln3 = 0.82\unit{ms}$. The flash must last at least this long to give any gain. The time is shorter than $\tau$, so only about $14\%$ of the ions excited until then have already decayed.

## Ways of pumping

- **Light**, from lamps or other lasers, for crystals, glasses and dyes. The broad spectrum of a lamp is used well only by materials with broad absorption bands. A laser diode emits a narrow line, which can be matched to a narrow absorption.
- **Electric discharge** in gases. In the helium-neon laser, electrons excite helium atoms to metastable levels, and collisions pass the energy to neon levels that lie almost exactly as high.
- **Current** through a semiconductor junction. The levels are bands, and inversion means that states near the bottom of the upper band are more likely to be occupied than states near the top of the lower one.
- **Chemical reactions** whose products are born excited.

## Checks and limiting cases

- **Dimensions.** $\sigma\Delta N$ is $\mathrm{m^2\cdot m^{-3}}$, an inverse length; $h\nu/(\sigma\tau)$ is $\mathrm{J/(m^2\,s)}$.
- **No pump.** For $W = 0$ three levels give $\Delta N = -N$, the full absorption of the ground level, and four levels give 0: the material is transparent at the laser wavelength.
- **Strong pump.** For $W\tau \to \infty$ both schemes tend to $\Delta N = N$, and $t_\text{tr} \to (\tau/W\tau)\ln 2 = \ln2/W$, the time to excite half the atoms if none decays.

## Common mistakes and limits

- **Taking inversion for laser action.** It gives gain. A laser also needs the gain to exceed the losses, mirrors included.
- **Thinking that inversion means "more excited atoms than others".** In a four-level laser almost all atoms are in the ground level. Only the two laser levels are compared.
- **Assuming that a long lifetime is always better.** It allows storage, but for a given line shape it comes with a small $\sigma$. The weak-light gain contains the product $\sigma\tau$.
- **Treating the schemes as exact.** Real ions have more levels, some pumped atoms miss level 2, and in many modern lasers the lower level is slightly populated by heat, a case between three and four levels.

## Connections

The page adds pumping to the rate equation of [Einstein coefficients](einstein-coefficients.md), using the copying of photons of [stimulated emission](stimulated-emission.md). *Optical resonators* turn the gain into an oscillator with a threshold. *Q-switching* exploits the storage of energy in a long-lived upper level.
