---
id: thermodynamics/thermodynamic-potentials/stability-conditions
title: "Stability conditions"
summary: "Convexity of the potentials and the positivity of C_V and kappa_T."
prerequisites: [thermodynamics/thermodynamic-potentials/response-functions]
tags: [thermodynamics, stability, convexity]
aliases: [condizioni di stabilità]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Set a ball at the bottom of a bowl and it returns after a push. Balance it on top of an upturned bowl and it is also in equilibrium, but the slightest nudge sends it away. Matter faces the same question all the time, because molecules keep producing small random differences of temperature and density from place to place. If such differences die out, the uniform state is **stable**. If they grow, the uniform state cannot last. Asking that they die out gives two simple conditions: adding heat must raise the temperature, and squeezing must raise the pressure. Behind both is one geometric idea, the *curvature* of the thermodynamic potentials.

## The conditions

For a fixed amount of a simple fluid, let $C_V$ be the heat capacity at constant volume, in $\mathrm{J/K}$, and $\kappa_T = -\frac1V(\partial V/\partial p)_T$ the isothermal compressibility, in $\mathrm{Pa^{-1}}$. A uniform equilibrium state is stable against small fluctuations if

$$
C_V > 0, \qquad \kappa_T > 0 .
$$

The other signs follow from the relations among [response functions](response-functions.md). Since $C_p - C_V = TV\beta^2/\kappa_T \ge 0$, with $\beta$ the expansion coefficient, $C_p \ge C_V > 0$. Since $\kappa_S/\kappa_T = C_V/C_p$, the adiabatic compressibility satisfies $0 < \kappa_S \le \kappa_T$. The expansion coefficient itself may have either sign: water below $4^\circ\mathrm{C}$ has $\beta < 0$ and is perfectly stable.

## Exchange of energy: why the heat capacity is positive

Take an isolated system at temperature $T$ and imagine it divided into two equal halves, each of heat capacity $C_V$. Let an energy $\delta U$ pass from one half to the other at fixed volumes. With $S(U)$ the entropy of one half, expand to second order:

$$
\delta S_\text{tot} = S(U + \delta U) + S(U - \delta U) - 2S(U) = \frac{\partial^2S}{\partial U^2}\,(\delta U)^2 .
$$

The first-order terms cancel, which is the statement that the halves had equal temperatures. For the uniform state to be a *maximum* of entropy the second derivative must be negative. It is computed from $\partial S/\partial U = 1/T$:

$$
\frac{\partial^2S}{\partial U^2} = -\frac{1}{T^2}\left(\frac{\partial T}{\partial U}\right)_V = -\frac{1}{T^2C_V}, \qquad \delta S_\text{tot} = -\frac{(\delta U)^2}{T^2C_V} .
$$

So $S$ must be a **concave** function of $U$, and $C_V > 0$. The left panel of the figure shows the same thing without calculus: the average entropy of two unequal halves lies on a chord, and the chord of a concave curve lies below it.

![Left: entropy of one half of a system against its energy. Two halves with unequal energies have an average entropy on the dashed chord, below the curve, so the uniform state is favoured. Right: free energy of a van der Waals fluid below its critical temperature against volume, with a linear term added that does not affect curvature. In the dotted stretch the curve bends downwards and a chord lies below it, so splitting lowers the free energy. The long-dashed line joins the liquid and the vapour that finally coexist.](../../../figures/thermodynamics/thermodynamic-potentials/stability-chords.svg)

**Example.** Two blocks of $100\unit{J/K}$ each are at $300\unit{K}$. Moving $100\unit{J}$ from one to the other makes them $301$ and $299\unit{K}$. The entropy change is $-100^2/(300^2\times100) = -1.1\times10^{-3}\unit{J/K}$, negative, so the process does not happen by itself but its reverse does. By Boltzmann's formula a spontaneous fluctuation has probability proportional to $e^{\delta S_\text{tot}/k_\text{B}}$, with $k_\text{B} = 1.38\times10^{-23}\unit{J/K}$. The typical energy exchanged by chance is therefore $\sqrt{k_\text{B}T^2C_V/2} \approx 8\times10^{-9}\unit{J}$.

## Exchange of volume: why the compressibility is positive

Now keep both halves at temperature $T$, for example through a heat bath, and fix the total volume. The quantity that is minimal in equilibrium is the [Helmholtz free energy](helmholtz-free-energy.md). Move the boundary so that one half gains a volume $\delta V$ and the other loses it. With $F(V)$ the free energy of one half,

$$
\delta F_\text{tot} = \frac{\partial^2F}{\partial V^2}\,(\delta V)^2 = -\left(\frac{\partial p}{\partial V}\right)_T(\delta V)^2 = \frac{(\delta V)^2}{V\kappa_T} ,
$$

using $p = -(\partial F/\partial V)_T$. This is positive only if $\kappa_T > 0$: $F$ must be **convex** in the volume.

**Both at once.** If energy and volume fluctuate together, could they conspire to defeat the two conditions? Expanding $S(U, V)$ to second order gives, for each half, $-(\delta T\,\delta S - \delta p\,\delta V)/(2T)$. Write $\delta S$ and $\delta p$ in terms of $\delta T$ and $\delta V$. The [Maxwell relation](maxwell-relations.md) $(\partial S/\partial V)_T = (\partial p/\partial T)_V$ cancels the mixed terms, and the two halves together give

$$
\delta S_\text{tot} = -\frac{C_V(\delta T)^2}{T^2} - \frac{(\delta V)^2}{TV\kappa_T} .
$$

There is no cross term. The two conditions are enough.

## What the signs mean

If $C_V$ were negative, a region that happened to be a little hotter would pass heat to its neighbours and become hotter still. If $\kappa_T$ were negative, a region squeezed a little would push back *less*, and its neighbours would squeeze it further. With positive signs the response opposes the disturbance. This is the thermodynamic core of *Le Chatelier's principle*.

In terms of the potentials, a stable phase has $U(S, V)$ convex, $F(T, V)$ concave in $T$ and convex in $V$, and $G(T, p)$ concave in both variables, as $\partial^2G/\partial T^2 = -C_p/T$ and $\partial^2G/\partial p^2 = -V\kappa_T$ confirm. A [Legendre transform](../../mechanics/hamiltonian-mechanics/legendre-transform.md) from an extensive variable to its conjugate, with the sign used in thermodynamics, turns convexity into concavity in that variable.

## Worked example: when a uniform fluid breaks up

Van der Waals carbon dioxide, with $a = 0.364\unit{Pa\,m^6/mol^2}$ and $b = 4.27\times10^{-5}\unit{m^3/mol}$, has a critical temperature of about $304\unit{K}$. At $280\unit{K}$ and molar volume $v$, stability requires

$$
\left(\frac{\partial p}{\partial v}\right)_T = -\frac{RT}{(v - b)^2} + \frac{2a}{v^3} < 0 .
$$

- **Dilute gas**, $v = 1.00\unit{L/mol}$: the terms are $-2.54\times10^9$ and $0.73\times10^9\unit{Pa\,mol/m^3}$. The sum is negative: stable.
- **Intermediate density**, $v = 0.128\unit{L/mol}$: the terms are $-3.20\times10^{11}$ and $3.47\times10^{11}$. The sum is $+2.7\times10^{10}$: unstable. If half the fluid shrinks by $20\,\%$ and half swells by $20\,\%$, the free energy *falls* by about $9\unit{J}$ per mole.

The derivative is positive between about $0.095$ and $0.185\unit{L/mol}$. Inside this range no uniform fluid can persist, and it separates into liquid and vapour. The states that finally coexist are found with the [Maxwell construction](../thermodynamic-phase-transitions/maxwell-construction.md), the long-dashed line in the figure.

## Limits and common mistakes

- **Taking local stability for the last word.** The conditions test small fluctuations. A supercooled liquid passes them, and still freezes when a large enough crystal appears. Such states are *metastable*: they lie on the blue arcs of the figure between the coexisting states and the dotted stretch.
- **Forgetting the borderline.** While two phases coexist, volume changes at constant pressure and temperature, so $\kappa_T$ and $C_p$ of the whole sample are infinite. At the critical point $\kappa_T$ diverges, and fluctuations of density become very large.
- **Applying the proof to gravitating bodies.** It assumes that the energy of two halves is the sum of their energies. Gravity acts between all parts and breaks this. For a sphere of ideal monatomic gas held together by its own gravity, the virial theorem gives a total energy $E = -K$, with $K = \frac32Nk_\text{B}T$ the kinetic energy of $N$ particles and $T$ their mean temperature. Hence its heat capacity is $-\frac32Nk_\text{B}$: losing energy, it contracts and heats up, as a newly forming star does.
- **Concluding that a negative heat capacity is always unstable.** For two bodies of heat capacities $C_1$ and $C_2$ the same expansion gives $\delta S_\text{tot} = -\frac{(\delta U)^2}{2T^2}\left(\frac1{C_1} + \frac1{C_2}\right)$. A body with $C_1 < 0$ can be in stable equilibrium with a small enough ordinary one, but not with a large heat bath.
