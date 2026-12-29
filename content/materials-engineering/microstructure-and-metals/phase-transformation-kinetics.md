---
id: materials-engineering/microstructure-and-metals/phase-transformation-kinetics
title: "Kinetics of phase transformations"
summary: "Nucleation and growth, the Avrami equation, and why transformation is fastest at an intermediate temperature."
prerequisites: [materials-engineering/microstructure-and-metals/solid-state-diffusion, thermodynamics/thermodynamic-phase-transitions/phase-diagrams]
tags: [phase-transformations, nucleation, growth, avrami-equation, ttt-diagram]
aliases: ["cinetica delle trasformazioni di fase", "equazione di Avrami", "nucleazione e accrescimento"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Avrami equation"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Avrami_equation
    license: CC-BY-SA-4.0
    note: "Checked: random nucleation and isotropic growth assumptions, extended volume, exponent 4 for steady nucleation in 3D and 3 for preformed nuclei, straight-line plot giving n and k, S-shaped curve."
---

A phase diagram says which phases should be present. It does not say when they will appear. Cool a piece of hot steel a little below the temperature at which its structure becomes unstable, and hours may pass before anything changes. Cool it further and the change takes seconds. Cool it very fast to room temperature and the expected change does not happen at all. **Transformation kinetics** explains this. A new phase must first appear as tiny particles, which is **nucleation**, and these must then become larger, which is **growth**. The two steps need different things: a strong thermodynamic drive, which cold supplies, and mobile atoms, which heat supplies.

## Nucleation: the cost of a new surface

Let the old phase be stable above the equilibrium temperature $T_e$, read from the [phase diagram](../../thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md). At a temperature $T$ below it, transforming unit volume lowers the [Gibbs free energy](../../thermodynamics/thermodynamic-potentials/gibbs-free-energy.md) by $g_v$, in $\mathrm{J/m^3}$. At $T_e$ the enthalpy and entropy terms cancel, so $\Delta S_v = \Delta H_v/T_e$, where $\Delta H_v > 0$ is the heat released per unit volume. If both change little with temperature,

$$
g_v = \Delta H_v - T\,\Delta S_v = \Delta H_v\,\frac{T_e - T}{T_e} .
$$

The drive is proportional to the **undercooling** $\Delta T = T_e - T$.

A small sphere of radius $r$ gains this energy in its volume but must pay for its interface, whose energy per unit area is $\gamma$, in $\mathrm{J/m^2}$:

$$
\Delta G(r) = -\frac43\pi r^3g_v + 4\pi r^2\gamma .
$$

For small $r$ the surface term wins and $\Delta G$ rises. Setting the derivative $-4\pi r^2g_v + 8\pi r\gamma$ to zero gives the top of the barrier:

$$
r^* = \frac{2\gamma}{g_v}, \qquad
W^* = \Delta G(r^*) = \frac{16\pi\gamma^3}{3g_v^2} .
$$

A particle smaller than $r^*$ tends to dissolve, and a larger one tends to grow. The barrier is passed by chance, through thermal fluctuations. In solids most nuclei form on grain boundaries and other defects, where part of the interface already exists. This lowers the barrier to $SW^*$, with a factor $S$ between 0 and 1. The number of nuclei formed per unit volume and time is then

$$
\dot N = N_0\,\exp\left(-\frac{SW^*}{k_BT}\right)\exp\left(-\frac{Q}{RT}\right) .
$$

The last factor, with activation energy $Q$ in $\mathrm{J/mol}$, is the rate at which atoms jump across the interface, as in [solid-state diffusion](solid-state-diffusion.md).

## The Avrami equation

Suppose that the temperature is constant, nuclei form at random places at a constant rate $\dot N$, and each grows as a sphere at a constant speed $v$. A particle born at time $\tau$ has the volume $\frac43\pi v^3(t - \tau)^3$ at time $t$. First ignore collisions, and also count nuclei that would have formed in regions already transformed. The total volume per unit volume of material is the **extended fraction**

$$
Y_e = \int_0^t \frac43\pi v^3(t - \tau)^3\,\dot N\,\dd\tau = \frac{\pi}{3}\,\dot N v^3t^4 .
$$

This can exceed 1, because overlaps are counted more than once. The real fraction $Y$ follows from a simple observation. The places are random, so of any small addition $\dd Y_e$ only the part that falls on untransformed material is real, and that part is $1 - Y$:

$$
\dd Y = (1 - Y)\,\dd Y_e
\quad\Rightarrow\quad
-\ln(1 - Y) = Y_e .
$$

Therefore

$$
Y = 1 - e^{-kt^n}, \qquad n = 4, \quad k = \frac{\pi}{3}\dot Nv^3 .
$$

This is the **Avrami equation**. Its graph against time is S-shaped: slow while there are few small particles, fast in the middle, and slow again when the particles meet. Other conditions keep the form and change $n$. If all the nuclei are present at the start, the integral over $\tau$ disappears and $n = 3$. In practice $n$ and $k$ are fitted to measurements. The unit of $k$ is $\mathrm{s^{-n}}$, so values of $k$ with different $n$ cannot be compared directly.

![Left: transformed fraction against time at three temperatures for the model alloy of this page. The change is faster at 850 K than at both 900 K and 700 K. Right: the times for 1, 50 and 99 percent transformation, plotted against temperature. The curves have the shape of a C, with the nose near 836 K, and move to very long times just below the equilibrium temperature.](../../../figures/materials-engineering/microstructure-and-metals/avrami-curves-and-c-curve.svg)

## Why an intermediate temperature is fastest

Growth also depends on both drive and mobility. Atoms jump into the new phase, and some jump back. The net speed is

$$
v = v_0\,e^{-Q/(RT)}\left(1 - e^{-g_vV_m/(RT)}\right) ,
$$

with $V_m$ the molar volume. Just below $T_e$, $g_v \approx 0$: the bracket vanishes, and the barrier $W^* \propto 1/\Delta T^2$ becomes infinite. At low temperature the drive is large, but $e^{-Q/(RT)}$ stops the atoms. Both $\dot N$ and $v$ are therefore small at the two ends, and $k$ has a maximum between them.

To see the sizes, take invented but reasonable values: $T_e = 1000\unit{K}$, $\Delta H_v = 6.0\times10^8\unit{J/m^3}$, $\gamma = 0.10\unit{J/m^2}$, $S = 0.05$, $Q = 150\unit{kJ/mol}$, $V_m = 7.1\times10^{-6}\unit{m^3/mol}$, $N_0 = 10^{35}\unit{m^{-3}s^{-1}}$ and $v_0 = 30\unit{m/s}$. At $900\unit{K}$, $g_v = 6.0\times10^7\unit{J/m^3}$ and $r^* = 0.20/(6.0\times10^7) = 3.3\unit{nm}$. From $Y = 0.5$, the half time is $t_{50} = (\ln2/k)^{1/4}$.

| $T$ (K) | $r^*$ (nm) | $SW^*/(k_BT)$ | $e^{-Q/(RT)}$ | $t_{50}$ (s) |
|---|---|---|---|---|
| $950$ | $6.7$ | $71$ | $5.7\times10^{-9}$ | $1.7\times10^7$ |
| $900$ | $3.3$ | $19$ | $2.0\times10^{-9}$ | $60$ |
| $850$ | $2.2$ | $8.8$ | $6.1\times10^{-10}$ | $12$ |
| $700$ | $1.1$ | $2.7$ | $6.4\times10^{-12}$ | $129$ |
| $600$ | $0.83$ | $1.8$ | $8.7\times10^{-14}$ | $5.6\times10^3$ |

At $950\unit{K}$ the barrier delays the change for more than six months. At $600\unit{K}$ the barrier hardly matters, but atoms jump over twenty thousand times less often than at $900\unit{K}$. Plotting the times against temperature gives the **C-curve** of the figure. A set of such curves for the start and the end of the change is a **time-temperature-transformation (TTT) diagram**.

## Worked example: reading an experiment

At a fixed temperature a sample is $10\%$ transformed after $40\unit{s}$ and $80\%$ after $100\unit{s}$. When will it be $99\%$ transformed? Take logarithms of $-\ln(1 - Y) = kt^n$ twice:

$$
\ln\left[-\ln(1 - Y)\right] = \ln k + n\ln t .
$$

This is a straight line in $\ln t$ with slope $n$. The left side is $\ln(0.1054) = -2.250$ for the first point and $\ln(1.609) = 0.476$ for the second, so

$$
n = \frac{0.476 + 2.250}{\ln(100/40)} = \frac{2.726}{0.916} = 2.98, \qquad
k = \frac{0.1054}{40^{2.98}} = 1.80\times10^{-6}\unit{s^{-2.98}} .
$$

Then $t_{50} = (0.693/k)^{1/n} = 75\unit{s}$ and $t_{99} = (4.605/k)^{1/n} = 142\unit{s}$. The last $19\%$ takes $42\unit{s}$. The exponent near 3 is what preformed nuclei in three dimensions would give, but it does not prove that mechanism, because other combinations lead to the same value. With two points there is also no test of the law itself. More points are needed to see whether they lie on a line.

## Checks, mistakes and limits

- **Dimensions.** $\gamma/g_v$ is $\mathrm{(J/m^2)/(J/m^3)} = \mathrm{m}$. For $n = 4$, $\dot Nv^3$ is $\mathrm{m^{-3}s^{-1}\cdot m^3s^{-3}} = \mathrm{s^{-4}}$.
- **Short times.** For $kt^n \ll 1$, $Y \approx kt^n$: collisions do not matter yet, and the real and extended fractions agree.
- **"More undercooling is always faster."** This holds only above the nose.
- **Using a TTT diagram for continuous cooling.** It is measured by holding at constant temperature. During steady cooling the start is delayed, so a separate continuous-cooling diagram is needed.
- **Long-range diffusion.** If the new phase has a different composition from the old one, atoms must travel to it and growth slows with time. Constant $v$ is then wrong. It is reasonable when the two sides have the same overall composition, as for pearlite growing into eutectoid austenite.
- **Nuclei on boundaries are not random.** When they crowd on grain boundaries, the Avrami plot can bend.
- **Very small nuclei.** A radius below $1\unit{nm}$ is only a few atoms, where a sharp surface with a fixed $\gamma$ is a rough idea.

The same ideas are applied to steel in [heat treatment](heat-treatment-of-steel.md), where the aim is often to cool past the nose, and to aluminium in [precipitation hardening](precipitation-hardening.md), where the number and size of the particles set the strength.
