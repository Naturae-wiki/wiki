---
id: plasma-physics/waves-and-instabilities/langmuir-waves
title: "Langmuir waves"
summary: "Electron density oscillations at about the plasma frequency that, because electrons are hot, travel through the plasma, with a frequency that rises with wavenumber (the Bohm–Gross relation)."
prerequisites: []
tags: [plasma-physics, plasma, langmuir-waves, plasma-oscillations, bohm-gross, dispersion-relation, electrostatic-waves]
aliases: [onde di Langmuir, oscillazioni di plasma, relazione di Bohm-Gross]
references:
  - title: "Plasma oscillation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Plasma_oscillation"
    license: "CC-BY-SA-4.0"
    note: "Cold oscillation at the plasma frequency with zero group velocity; thermal motion gives the Bohm–Gross relation; Landau damping at short scales; Tonks and Langmuir (1929)."
  - title: "Landau damping"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Landau_damping"
    license: "CC-BY-SA-4.0"
    note: "Collisionless damping predicted by Landau in 1946 and confirmed experimentally by Malmberg and Wharton in 1964."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Push the electrons of a plasma slightly to one side and let go. The heavy ions stay where they were, so the push leaves a layer of positive charge on one side and a layer of negative charge on the other, and the electric field between them pulls the electrons back. They overshoot, and the plasma rings like a spring at the **electron plasma frequency**. In a cold plasma that is the whole story: every slab of electrons oscillates on its own, and nothing travels. Real electrons are hot, though, and their random motion carries them from a compressed region into its neighbours. The oscillation then spreads, and becomes a travelling wave of electron density and electric field: a **Langmuir wave**, named after Irving Langmuir, who studied these oscillations with Lewi Tonks in the 1920s. Its frequency grows with the wavenumber according to the **Bohm–Gross dispersion relation**, which this page derives. Langmuir waves are the simplest wave a plasma supports, and the starting point for the others.

## The dispersion relation

For a wave in which the electron density, velocity and electric field all vary as $e^{i(kx-\omega t)}$, in a plasma of electron density $n_0$ and electron temperature $T_e$ with ions held fixed,

$$
\omega^2 = \omega_{pe}^2 + 3k^2v_{th}^2 = \omega_{pe}^2\left(1 + 3k^2\lambda_D^2\right),
$$

where

$$
\omega_{pe} = \sqrt{\frac{n_0e^2}{\varepsilon_0m_e}}, \qquad v_{th} = \sqrt{\frac{k_BT_e}{m_e}}, \qquad \lambda_D = \frac{v_{th}}{\omega_{pe}} = \sqrt{\frac{\varepsilon_0k_BT_e}{n_0e^2}} .
$$

Here $\omega$ is the angular frequency in $\mathrm{s^{-1}}$, $k = 2\pi/\lambda$ the wavenumber in $\mathrm{m^{-1}}$, $m_e$ and $-e$ the electron mass and charge, $\varepsilon_0$ the vacuum permittivity and $k_B$ Boltzmann's constant. The plasma frequency and the Debye length $\lambda_D$ are those of [the plasma state](../basic-concepts/plasma-state.md) and the [Debye length](../basic-concepts/debye-length.md) pages. The wave is **electrostatic** and **longitudinal**: the electric field points along $\vec k$, and there is no oscillating magnetic field. The relation holds for $k\lambda_D\ll1$; the figure shows where it stops being reliable.

## Derivation from the electron fluid

Treat the electrons as a fluid with density $n(x,t)$, velocity $u(x,t)$ and pressure $p(x,t)$, and the ions as a fixed uniform background of density $n_0$ (charge number 1). Three equations govern the electrons:

$$
\frac{\partial n}{\partial t} + \frac{\partial(nu)}{\partial x} = 0, \qquad
m_en\left(\frac{\partial u}{\partial t} + u\frac{\partial u}{\partial x}\right) = -enE - \frac{\partial p}{\partial x}, \qquad
\frac{\partial E}{\partial x} = \frac{e(n_0-n)}{\varepsilon_0} .
$$

The first is conservation of electrons, the second Newton's law for a fluid element pushed by the electric field and by the pressure gradient, and the third Gauss's law. To close the set, relate $p$ to $n$. The oscillation is fast, so heat has no time to flow, and the compression is along $x$ only, so it heats a single degree of freedom. The [adiabatic law](../../thermodynamics/first-law/adiabatic-process.md) $p\,n^{-\gamma} = \text{const}$ then applies with $\gamma = (N+2)/N = 3$ for $N=1$.

**Linearize.** Write $n = n_0 + n_1$, $u = u_1$, $E = E_1$, $p = p_0 + p_1$, with $n_0$, $p_0 = n_0k_BT_e$ uniform and the subscript-1 quantities small; drop products of small quantities. The adiabatic law gives $p_1 = \gamma p_0 n_1/n_0 = 3k_BT_e\,n_1$. With every perturbation proportional to $e^{i(kx-\omega t)}$, derivatives become $\partial_t\to-i\omega$ and $\partial_x\to ik$:

$$
-i\omega n_1 + ikn_0u_1 = 0, \qquad
-i\omega m_en_0u_1 = -en_0E_1 - 3ik\,k_BT_e\,n_1, \qquad
ikE_1 = -\frac{en_1}{\varepsilon_0} .
$$

**Eliminate.** The first equation gives $u_1 = \omega n_1/(kn_0)$, the third $E_1 = ien_1/(k\varepsilon_0)$. Substituting both into the second:

$$
-i\frac{m_e\omega^2}{k}\,n_1 = -i\frac{n_0e^2}{k\varepsilon_0}\,n_1 - 3ik\,k_BT_e\,n_1 .
$$

Multiplying by $ik/(m_en_1)$ gives $\omega^2 = n_0e^2/(\varepsilon_0m_e) + 3k^2k_BT_e/m_e$, which is the Bohm–Gross relation. The first term is the electric restoring force of the [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) picture; the second is the extra stiffness that the electron pressure adds.

A full kinetic calculation for $k\lambda_D\ll1$ gives the same factor $3$, which confirms the choice $\gamma=3$. Using the isothermal value $\gamma=1$ would give the wrong coefficient.

## Phase and group velocity

From the dispersion relation, the [phase and group velocities](../../mechanics/mechanical-waves/phase-and-group-velocity.md) are

$$
v_\phi = \frac{\omega}{k}, \qquad v_g = \frac{\dd\omega}{\dd k} = \frac{3k\,v_{th}^2}{\omega}, \qquad v_\phi\,v_g = 3v_{th}^2 .
$$

For long waves, $k\to0$, the phase velocity is enormous and the group velocity tends to zero: a nearly uniform oscillation hardly carries energy anywhere. For short waves the curve approaches the straight line $\omega = \sqrt3\,kv_{th}$, and both velocities approach $\sqrt3\,v_{th}$, comparable to the speed of the electrons themselves.

That is where the fluid picture breaks down. When the phase velocity is only a few times $v_{th}$, many electrons travel at nearly the wave speed and exchange energy with the wave. The result, Landau damping, predicted by Lev Landau in 1946 and observed by Malmberg and Wharton in 1964, is negligible for $k\lambda_D\ll1$ but becomes strong once $k\lambda_D$ reaches a few tenths. The fluid equations, which keep only density, flow and pressure, cannot see it.

![Frequency of Langmuir waves in units of the plasma frequency against wavenumber in units of the inverse Debye length. The solid Bohm–Gross curve starts at the plasma frequency for long waves, where the dashed cold-plasma line is flat, and bends up towards the dotted straight line ω = √3 k v_th at short wavelengths. A shaded band beyond k λ_D = 0.3 marks where Landau damping is strong. A circle and a square mark the two worked examples, at k λ_D = 0.075 and 0.376.](../../../figures/plasma-physics/waves-and-instabilities/bohm-gross-dispersion.svg)

## Worked example: a glow discharge

Take a laboratory plasma with $n_0 = 1.0\times10^{16}\unit{m^{-3}}$ and $T_e = 3.0\times10^4\unit{K}$, the same as on the Debye length page.

- **Plasma scales.** $\omega_{pe} = 5.64\times10^9\unit{s^{-1}}$, so $f_{pe} = \omega_{pe}/2\pi = 0.898\unit{GHz}$. The thermal speed is

  $$
  v_{th} = \sqrt{\frac{1.38\times10^{-23}\times3.0\times10^4}{9.11\times10^{-31}}}\unit{m/s} = 6.74\times10^5\unit{m/s},
  $$

  and $\lambda_D = v_{th}/\omega_{pe} = 1.20\times10^{-4}\unit{m}$.
- **A 1 cm wave.** $k = 2\pi/0.010\unit{m} = 628\unit{m^{-1}}$, so $k\lambda_D = 0.075$ and $3k^2\lambda_D^2 = 0.0169$. The frequency is $f = 0.898\times\sqrt{1.0169}\unit{GHz} = 0.905\unit{GHz}$, less than $1\,\%$ above the plasma frequency. The phase velocity is $f\lambda = 9.05\times10^6\unit{m/s}$, about $13\,v_{th}$, so few electrons can keep pace and damping is negligible. The group velocity is $3v_{th}^2/v_\phi = 1.5\times10^5\unit{m/s}$, about $0.22\,v_{th}$: a wave packet crawls compared with its crests.
- **A 2 mm wave.** Now $k\lambda_D = 0.376$, the frequency is $1.19\,f_{pe} = 1.07\unit{GHz}$ and the phase velocity is $2.1\times10^6\unit{m/s}$, only $3.2\,v_{th}$. This point lies in the shaded band of the figure: the wave is strongly damped, and the Bohm–Gross frequency is only an estimate.
- **Fixed ions.** The ion plasma frequency is smaller by $\sqrt{m_e/m_p}\approx1/43$ for hydrogen, about $21\unit{MHz}$, so ions cannot follow a wave near $0.9\unit{GHz}$.

## Checks

- **Cold limit.** As $T_e\to0$, $v_{th}\to0$ and $\omega\to\omega_{pe}$ for all $k$: the oscillation of the plasma-state page, which does not propagate.
- **Long waves.** As $k\to0$ the thermal term vanishes and the frequency is $\omega_{pe}$ whatever the temperature. Expanding the root, $\omega\approx\omega_{pe}(1 + \tfrac32k^2\lambda_D^2)$ for small $k\lambda_D$.
- **Dimensions.** $k^2v_{th}^2$ is $\mathrm{m^{-2}\,m^2\,s^{-2}} = \mathrm{s^{-2}}$, the same as $\omega_{pe}^2$; $k\lambda_D$ is a pure number.
- **Energy flow.** $v_g < v_{th}\sqrt3$ for all $k$: the energy travels no faster than the electron motion that carries it.

## Common mistakes

- **Taking $\gamma = 1$.** The isothermal closure gives $\omega^2 = \omega_{pe}^2 + k^2v_{th}^2$, with $1$ in place of $3$. For a fast, one-dimensional compression the correct value is $3$.
- **Confusing phase and group velocity.** The crests of a long Langmuir wave move very fast, but energy moves at $v_g$, which can be much less than $v_{th}$.
- **Calling it an electromagnetic wave.** A Langmuir wave has no magnetic field and its electric field is along $\vec k$. Electromagnetic waves in a plasma obey a similar-looking law with the speed of light in place of $\sqrt3\,v_{th}$.
- **Using it at large $k\lambda_D$.** Beyond a few tenths the wave is absorbed by Landau damping, which the fluid model cannot describe.
- **Thinking the electrons travel with the wave.** Each electron oscillates back and forth by a small amount; only the pattern propagates.

## Connections

This page builds on the plasma frequency from [the plasma state](../basic-concepts/plasma-state.md), on the [Debye length](../basic-concepts/debye-length.md), and on the electron continuity and momentum equations of the *fluid description of plasmas*. It uses the general ideas of [harmonic waves](../../mechanics/mechanical-waves/harmonic-waves.md) and dispersion. Three later pages start from it: *electromagnetic waves in plasmas*, which have the same cut-off at $\omega_{pe}$ but propagate with the speed of light; *ion acoustic waves*, the low-frequency cousin in which ions move and electrons supply the pressure; and the *two-stream instability*, in which a beam of electrons Doppler-shifts a Langmuir oscillation until it grows instead of ringing.
