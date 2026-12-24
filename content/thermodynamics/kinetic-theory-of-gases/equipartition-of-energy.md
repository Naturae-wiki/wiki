---
id: thermodynamics/kinetic-theory-of-gases/equipartition-of-energy
title: "Equipartition of energy"
summary: "(1/2) k T per quadratic degree of freedom, and the specific heats of monatomic and diatomic gases."
prerequisites: [thermodynamics/kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy, thermodynamics/first-law/specific-heats-of-gases]
tags: [kinetic-theory, heat-capacity, statistical-mechanics]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, sections \"Equipartition\" and \"An unexpected glimpse of the microcosm\"."
  - title: "Equipartition theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Equipartition_theorem"
    license: "CC-BY-SA-4.0"
    note: "General statement, freezing out of quantized modes, and the history of the heat-capacity anomalies."
aliases: ["equipartizione dell'energia", "teorema di equipartizione dell'energia"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Give energy to a gas and it does not all go into flight. Molecules also tumble and vibrate, and collisions keep passing energy among these motions. How is it shared? Classical physics gives a strikingly fair answer: every independent way of storing energy that is *quadratic* in a position or a velocity gets the same average share, $\frac12k_\text{B}T$, however heavy the molecule or stiff the spring. Counting the ways then predicts heat capacities with no further information. The rule works beautifully for some gases and fails for others, and its failures were among the first signs of quantum mechanics.

## The theorem

**Equipartition theorem.** In a classical system in equilibrium at absolute temperature $T$, every independent term of the energy of the form $a\xi^2$, where $\xi$ is a coordinate or a momentum and $a$ a positive constant, has the mean value

$$
\langle a\xi^2\rangle = \tfrac12k_\text{B}T ,
$$

with $k_\text{B} = 1.381\times10^{-23}\unit{J/K}$. Examples are the kinetic energy of flight along one axis, $\frac12mv_x^2$, the [rotational energy](../../mechanics/rigid-body/rotational-kinetic-energy.md) $\frac12I\omega^2$ about one axis, and the elastic energy $\frac12\kappa x^2$ of a bond of stiffness $\kappa$.

Let $f$ be the number of such terms per molecule. In this context it is often called the number of degrees of freedom, although a vibration counts *twice*, once for its kinetic and once for its potential energy. The mean energy per molecule is $\frac f2k_\text{B}T$, one mole has $U = \frac f2RT$ with $R = N_\text{A}k_\text{B} = 8.314\unit{J/(mol\,K)}$, and the molar heat capacity at constant volume is

$$
C_V = \frac{\dd U}{\dd T} = \frac f2R .
$$

## Where it comes from

Classical statistical mechanics assigns to each state of energy $E$ a probability proportional to $e^{-E/(k_\text{B}T)}$ (see [phase-space statistics](../../statistical-mechanics/foundations/phase-space-statistics.md) for the setting). Write $\beta = 1/(k_\text{B}T)$ and $E = a\xi^2 + E'$, where $E'$ does not contain $\xi$. The exponential factorizes, the factor $e^{-\beta E'}$ cancels between numerator and denominator, and

$$
\langle a\xi^2\rangle = \frac{\int_{-\infty}^{\infty}a\xi^2\,e^{-\beta a\xi^2}\,\dd\xi}{\int_{-\infty}^{\infty}e^{-\beta a\xi^2}\,\dd\xi} .
$$

The numerator is minus the derivative of the denominator with respect to $\beta$. So, calling the denominator $Z(\beta)$,

$$
\langle a\xi^2\rangle = -\frac{1}{Z}\frac{\dd Z}{\dd\beta} = -\frac{\dd\ln Z}{\dd\beta} .
$$

Substituting $u = \sqrt{\beta a}\,\xi$ gives $Z = (\beta a)^{-1/2}\int_{-\infty}^{\infty}e^{-u^2}\,\dd u = \sqrt{\pi/(\beta a)}$. Therefore $\ln Z = -\frac12\ln\beta + \text{const}$, and

$$
\langle a\xi^2\rangle = \frac{1}{2\beta} = \tfrac12k_\text{B}T .
$$

The constant $a$ has dropped out: that is why mass and stiffness do not matter. Two hypotheses did the work. The energy is quadratic in $\xi$, and $\xi$ takes a *continuous* range of values, so that the average is an integral. The second is the one that quantum mechanics removes.

## Counting for gases and solids

- **Monatomic gas** (He, Ar): three directions of flight, $f = 3$, $C_V = \frac32R = 12.5\unit{J/(mol\,K)}$.
- **Diatomic gas** (N₂, O₂) at room temperature: three of flight and two of rotation about axes perpendicular to the bond, $f = 5$, $C_V = \frac52R = 20.8\unit{J/(mol\,K)}$.
- **Diatomic gas with vibration:** two more terms, $f = 7$, $C_V = \frac72R = 29.1\unit{J/(mol\,K)}$.
- **Rigid non-linear molecule** (H₂O): three rotations, $f = 6$, $C_V = 3R$.
- **Crystalline solid:** each atom vibrates in three directions with two terms each, $f = 6$, $C_V = 3R = 24.9\unit{J/(mol\,K)}$, the *Dulong–Petit law* ([heat capacity](../temperature-and-heat/heat-capacity.md)).

For an ideal gas $C_p = C_V + R$, so the ratio of [specific heats](../first-law/specific-heats-of-gases.md) is $\gamma = (f+2)/f$: $5/3$ for monatomic and $7/5$ for diatomic gases at room temperature. Measuring the speed of sound gives $\gamma$, and so counts the active motions of a molecule.

## Worked example: warming nitrogen

Heat one mole of nitrogen from $300$ to $400\unit{K}$ at constant volume. With $f = 5$,

$$
Q = \tfrac52R\,\Delta T = 2.5\times8.314\times100 = 2.08\unit{kJ} .
$$

Of this $1.25\unit{kJ}$ goes into flight and $0.83\unit{kJ}$ into rotation. The same rise costs a mole of helium only $1.25\unit{kJ}$: nitrogen needs more heat for the same temperature because only the flight counts in [pressure and temperature](temperature-and-molecular-kinetic-energy.md).

How fast does a molecule spin? The moment of inertia of N₂ is $I = 1.40\times10^{-46}\unit{kg\,m^2}$. From $\frac12I\langle\omega^2\rangle = \frac12k_\text{B}T$ about one axis at $300\unit{K}$,

$$
\omega_\text{rms} = \sqrt{\frac{k_\text{B}T}{I}} = \sqrt{\frac{4.14\times10^{-21}}{1.40\times10^{-46}}} = 5.4\times10^{12}\unit{rad/s},
$$

nearly a million million turns every second.

## Where equipartition fails

By the classical count a diatomic gas should have $C_V = \frac72R$ at *every* temperature, since the vibration is always there. Hydrogen does nothing of the kind.

![Molar heat capacity at constant volume of hydrogen gas, in units of R, computed from its quantized rotations and vibration; the vertical axis starts at 1. It is 3/2 below about 50 K, where only translation is active, rises to 5/2 near room temperature as rotation sets in, and climbs towards 7/2 above about 1000 K as vibration does. The classical prediction is the top dashed line at all temperatures.](../../../figures/thermodynamics/kinetic-theory-of-gases/hydrogen-heat-capacity-quantum.svg)

The curve rises in steps because the energies are quantized. Rotation and vibration can only take discrete values, whose size is conveniently expressed as a temperature: $\theta_\text{rot} \approx 85\unit{K}$ and $\theta_\text{vib} \approx 6000\unit{K}$ for H₂. When $k_\text{B}T$ is much smaller than the gap to the first excited level, collisions almost never supply enough energy to cross it, and the motion is **frozen out**.

A vibration shows both regimes in one formula. Its mean energy above the ground state is $k_\text{B}\theta/(e^{\theta/T} - 1)$, where $\theta = \theta_\text{vib}$.

- For $T \gg \theta$, $e^{\theta/T} - 1 \approx \theta/T$ and the energy tends to $k_\text{B}T$: two quadratic terms, as equipartition says.
- For $T \ll \theta$ it is about $k_\text{B}\theta\,e^{-\theta/T}$, which is practically zero.

The transition is slow. For hydrogen the vibration contributes only $0.09R$ at $1000\unit{K}$ and $0.73R$ at $3000\unit{K}$, so $\frac72R$ is approached only at several thousand kelvins, where the molecules also begin to break apart. In nitrogen, with $\theta_\text{vib} \approx 3350\unit{K}$, the vibration contributes $0.002R$ at $300\unit{K}$, which is why $f = 5$ is so accurate for air. A practical test before counting is therefore to compare $T$ with $\theta$ for each motion: count it fully if $T$ is several times larger, leave it out if $T$ is several times smaller, and use the quantum formula in between. Solids behave in the same way: their heat capacity falls below $3R$ when they are cold, as Einstein explained in 1907.

## Checks

- **Dimensions.** $k_\text{B}T$ is an energy, and $R$ has the units of a molar heat capacity.
- **Flight only.** With $f = 3$ the energy per molecule is $\frac32k_\text{B}T$, the value obtained independently from the pressure of a gas.

## Common mistakes

- **Counting a vibration once.** It has a kinetic and a potential term.
- **Counting rotation about the bond.** The mass lies so close to this axis that the first excited level is far beyond thermal energies: it is frozen, not absent by decree.
- **Applying the rule to any energy.** The share $\frac12k_\text{B}T$ holds only for quadratic terms. The height of a molecule in uniform gravity, a linear term $mgz$ with $z \ge 0$, averages $k_\text{B}T$.
- **"Each molecule has $\frac f2k_\text{B}T$."** That is an average; individual energies vary widely.

## Connections

The case of flight alone is [temperature and molecular kinetic energy](temperature-and-molecular-kinetic-energy.md). The factor $e^{-\beta a\xi^2}$ in the derivation says that each such variable follows a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md); for a velocity component its variance is $k_\text{B}T/m$. Values of $C_V$ found by counting feed into the [adiabatic process](../first-law/adiabatic-process.md) through $\gamma$.
