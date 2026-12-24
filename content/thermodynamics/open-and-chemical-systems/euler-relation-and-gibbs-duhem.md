---
id: thermodynamics/open-and-chemical-systems/euler-relation-and-gibbs-duhem
title: "Euler relation and Gibbs-Duhem equation"
summary: "Extensivity gives U = TS - pV + mu N and the Gibbs-Duhem relation among intensive variables."
prerequisites: [thermodynamics/open-and-chemical-systems/chemical-potential]
tags: [thermodynamics, extensivity, chemical-potential]
aliases: [relazione di Eulero ed equazione di Gibbs-Duhem, equazione di Gibbs-Duhem]
references:
  - title: "Gibbs–Duhem equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gibbs%E2%80%93Duhem_equation"
    license: "CC-BY-SA-4.0"
    note: "Derivation from scaling, use for consistent vapour-pressure data of binary mixtures, and failure for small, inhomogeneous or long-range systems."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Put two identical glasses of water together and you have twice the energy, twice the entropy, twice the volume and twice the amount of water, but the same temperature and pressure. This plain fact, called **extensivity**, has two strong consequences. The first is that the energy can be written down in full, with no integration: it is $TS - pV + \mu N$. This is the **Euler relation**. The second is that temperature, pressure and chemical potential cannot all be chosen freely: fix all but one and the last follows. This is the **Gibbs–Duhem equation**. The picture to keep in mind is that the intensive variables describe what the substance is *like*, not how much there is, and a description that ignores size has one variable fewer.

## The Euler relation

Let a homogeneous system have entropy $S$ (in $\mathrm{J/K}$), volume $V$ (in $\mathrm{m^3}$) and amounts $N_1, \dots, N_c$ (in moles) of $c$ components. Its internal energy $U(S, V, N_1, \dots, N_c)$ obeys the [fundamental relation](../thermodynamic-potentials/fundamental-thermodynamic-relation.md)

$$
\dd U = T\,\dd S - p\,\dd V + \sum_i\mu_i\,\dd N_i ,
$$

with $T$ the temperature in kelvins, $p$ the pressure in pascals and $\mu_i$ the [chemical potentials](chemical-potential.md) in $\mathrm{J/mol}$. Extensivity says that for any scale factor $\lambda > 0$

$$
U(\lambda S, \lambda V, \lambda N_i) = \lambda\,U(S, V, N_i) .
$$

Differentiate both sides with respect to $\lambda$. On the left use the chain rule: each argument, such as $\lambda S$, has derivative $S$. On the right the derivative is $U$. Then set $\lambda = 1$:

$$
\left(\frac{\partial U}{\partial S}\right)S + \left(\frac{\partial U}{\partial V}\right)V + \sum_i\left(\frac{\partial U}{\partial N_i}\right)N_i = U .
$$

The fundamental relation says that the three kinds of derivative are $T$, $-p$ and $\mu_i$. Hence

$$
U = TS - pV + \sum_i\mu_iN_i .
$$

This step is Euler's theorem on homogeneous functions of degree one. There is also a physical reading: build the system from nothing by adding small identical portions, each at the same $T$, $p$ and $\mu_i$. Since these stay constant during the construction, $\dd U$ integrates at once.

**For the other potentials**, rearranging gives

$$
G = U - TS + pV = \sum_i\mu_iN_i, \qquad \Omega = U - TS - \sum_i\mu_iN_i = -pV ,
$$

for the [Gibbs free energy](../thermodynamic-potentials/gibbs-free-energy.md) $G$ and the [grand potential](grand-potential.md) $\Omega$.

**Numerical check.** One mole of argon at $298.15\unit{K}$ and $1\unit{bar}$ has $S = 154.85\unit{J/K}$ and, counting energy from atoms at rest, $\mu = -39.97\unit{kJ/mol}$. So $TS - pV + \mu N = 46.17 - 2.48 - 39.97 = 3.72\unit{kJ}$, which is $\frac32RT$, the energy of a monatomic gas.

## The Gibbs–Duhem equation

The Euler relation holds in every equilibrium state, so its differential does too. By the product rule,

$$
\dd U = T\,\dd S + S\,\dd T - p\,\dd V - V\,\dd p + \sum_i\left(\mu_i\,\dd N_i + N_i\,\dd\mu_i\right) .
$$

Subtract the fundamental relation. Three groups of terms cancel, and what is left is

$$
S\,\dd T - V\,\dd p + \sum_iN_i\,\dd\mu_i = 0 .
$$

Only changes of intensive variables appear. There are $c + 2$ of them, $T$, $p$ and the $c$ chemical potentials, tied by one equation, so only $c + 1$ can be varied independently. Each phase of a system in equilibrium has its own equation of this kind, which is another way to count the freedoms in the [Gibbs phase rule](../thermodynamic-phase-transitions/gibbs-phase-rule.md).

**Dimensional check.** $S\,\dd T$ is $\mathrm{(J/K)\,K}$, $V\,\dd p$ is $\mathrm{m^3\,Pa}$, and $N\,\dd\mu$ is $\mathrm{mol\,(J/mol)}$: all joules.

## One component

For a pure substance, divide by $N$ and write $s = S/N$ and $v = V/N$:

$$
\dd\mu = -s\,\dd T + v\,\dd p .
$$

**Example: water at $25^\circ\mathrm{C}$ and $1\unit{bar}$.** The liquid has $s = 69.95\unit{J/(mol\,K)}$ and $v = 1.807\times10^{-5}\unit{m^3/mol}$. Warming it by $1\unit{K}$ at constant pressure lowers $\mu$ by about $70\unit{J/mol}$. To bring $\mu$ back at the new temperature, the pressure must rise by $s/v = 3.87\times10^6\unit{Pa}$, almost $39\unit{bar}$. For a gas of molar volume $v = 0.0248\unit{m^3/mol}$ the same task is far easier: with the standard entropy of water vapour, $188.8\unit{J/(mol\,K)}$, it takes only $7.6\unit{kPa}$. Applying the equation to two coexisting phases and equating the changes of $\mu$ gives the [Clausius–Clapeyron equation](../thermodynamic-phase-transitions/clausius-clapeyron-equation.md).

## Two components: one potential gives the other

In a binary mixture at fixed $T$ and $p$, divide by $N_A + N_B$ and use mole fractions $x_A$ and $x_B = 1 - x_A$:

$$
x_A\,\dd\mu_A + x_B\,\dd\mu_B = 0 .
$$

If a change of composition raises one chemical potential, it lowers the other, and the scarcer component changes more. In a mixture with $1\,\%$ of B, a given change of $\mu_A$ goes with a change of $\mu_B$ that is $99$ times larger. The same information can be read from a graph. Let $g = x_A\mu_A + x_B\mu_B$ be the Gibbs energy per mole. Differentiating with respect to $x_B$, the terms with $\dd\mu$ cancel by Gibbs–Duhem, and $\dd g/\dd x_B = \mu_B - \mu_A$. The tangent to $g$ at a given composition therefore meets the axis $x_B = 0$ at $\mu_A$ and the axis $x_B = 1$ at $\mu_B$.

![Left: Gibbs energy of mixing per mole of a binary mixture, in units of RT, against the mole fraction of B. The dashed tangent at 0.3 meets the left and right edges at the chemical potentials of A and B relative to the pure liquids. Right: both potentials against composition, A solid and B dashed. At 0.3 the slopes, weighted by the mole fractions 0.7 and 0.3, cancel.](../../../figures/thermodynamics/open-and-chemical-systems/gibbs-duhem-binary-mixture.svg)

**Worked example.** Suppose measurements of the vapour pressure of A give

$$
\frac{\mu_A - \mu_A^*}{RT} = \ln x_A + w\,x_B^2 ,
$$

with $\mu_A^*$ the value for pure A and $w$ a constant without dimensions. What is $\mu_B$? Write $\mu_B - \mu_B^* = RT(\ln x_B + f)$, where $f(x_B)$ is unknown. The logarithms alone satisfy Gibbs–Duhem, because $x_A\,\dd\ln x_A + x_B\,\dd\ln x_B = \dd x_A + \dd x_B = 0$. The rest must satisfy it separately:

$$
x_A\cdot2w\,x_B + x_B\,\frac{\dd f}{\dd x_B} = 0 \quad\Longrightarrow\quad \frac{\dd f}{\dd x_B} = -2w(1 - x_B) .
$$

Pure B has $f = 0$ at $x_B = 1$, so $f = w(1 - x_B)^2 = w\,x_A^2$. No measurement on B was needed. The figure uses $w = 1$. At $x_B = 0.3$ it gives $\mu_A - \mu_A^* = (\ln0.7 + 0.09)RT = -0.267\,RT$ and $\mu_B - \mu_B^* = (\ln0.3 + 0.49)RT = -0.714\,RT$. The slopes are $-0.83$ and $+1.93$, and indeed $0.7\times0.83 = 0.3\times1.93 = 0.58$.

Chemists use this in reverse as a test: when both vapour pressures have been measured and the two sides do not cancel, the data are inconsistent.

## Limits and common mistakes

- **Small systems and surfaces.** Two droplets joined into one do not have twice the surface. A term $\gamma A$ (surface tension times area) must be added to the Euler relation when the surface matters.
- **Long-range forces.** At a given density, the gravitational energy of a star grows in size faster than its mass, because every part attracts every other. Such systems are not extensive, and neither equation holds.
- **Inhomogeneous systems.** The equations apply to each homogeneous phase, not to a whole vessel with several phases or a tall column in a gravitational field.
- **Reading $\dd U = T\,\dd S - p\,\dd V + \mu\,\dd N$ as if $T$, $p$ and $\mu$ were constant.** The relation is always valid for small changes. $U = TS - pV + \mu N$ follows from extensivity, not from treating the coefficients as constants.
- **Looking for a potential $U - TS + pV - \mu N$** with $T$, $p$ and $\mu$ as variables. It is identically zero, which is just the Gibbs–Duhem equation in another form.

## Connections

The page rests on the [chemical potential](chemical-potential.md) and on the scaling property of the potentials. It supplies $\Omega = -pV$ to the [grand potential](grand-potential.md), and it links the laws of Raoult and Henry for the two components of a [solution](solutions.md).
