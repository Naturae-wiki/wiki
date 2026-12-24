---
id: plasma-physics/basic-concepts/plasma-frequency
title: "Plasma frequency"
summary: "The natural frequency of collective electron oscillations in a plasma."
prerequisites: [plasma-physics/basic-concepts/debye-length]
tags: [plasma-physics, plasma, plasma-frequency, plasma-oscillations, dispersion-relation, cutoff]
aliases: [frequenza di plasma, oscillazioni di plasma, pulsazione di plasma]
references:
  - title: "Plasma oscillation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Plasma_oscillation"
    license: "CC-BY-SA-4.0"
    note: "Cold-plasma assumptions, Langmuir and Tonks (1929), Bohm-Gross thermal correction and Landau damping, metals reflecting light below a plasma frequency in the ultraviolet."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The [Debye length](debye-length.md) says how far a plasma lets an electric field reach. The plasma frequency answers the companion question: how fast can a plasma react? Push a group of electrons sideways and their charge is no longer balanced by the ions behind them. The resulting electric field pulls them back, they overshoot, and the whole group swings back and forth like a mass on a spring. The ions provide the fixed frame and the electrons do the swinging. The angular frequency of that swing is the **electron plasma frequency**. It depends only on how many electrons there are per cubic metre, and it marks the boundary between fields that change slowly enough for the electrons to cancel them and fields that change too fast to be cancelled. That boundary is why the ionosphere reflects short-wave radio and why metals are shiny.

## Statement

For electrons of density $n_e$ (in $\mathrm{m^{-3}}$), mass $m_e$ and charge $-e$,

$$
\omega_{pe} = \sqrt{\frac{n_e e^2}{\varepsilon_0 m_e}},
\qquad
f_{pe} = \frac{\omega_{pe}}{2\pi} = 8.98\unit{Hz}\times\sqrt{\frac{n_e}{1\unit{m^{-3}}}} .
$$

$\omega_{pe}$ is in $\mathrm{rad\,s^{-1}}$ and $f_{pe}$ in hertz. Every charged species $s$, with density $n_s$, charge $q_s$ and mass $m_s$, has its own plasma frequency $\omega_{ps}^2 = n_sq_s^2/(\varepsilon_0m_s)$. The plasma as a whole responds with $\omega_p^2 = \sum_s\omega_{ps}^2$. For ions of charge $Ze$ and mass $m_i$ with $n_i = n_e/Z$, the ion plasma frequency is $\omega_{pi} = \omega_{pe}\sqrt{Zm_e/m_i}$: for protons, $0.023\,\omega_{pe}$. The electron term therefore dominates, and "the plasma frequency" usually means $\omega_{pe}$.

## Derivation from the fluid equations

Treat the electrons as a cold fluid (no pressure) of density $n_e = n_0 + n_1$ and velocity $\vec v$. Treat the ions as a fixed uniform background of charge density $+en_0$. Three equations describe it.

- **Continuity:** $\partial n_e/\partial t + \nabla\cdot(n_e\vec v) = 0$.
- **Newton's law:** $m_e\,\dd\vec v/\dd t = -e\vec E$.
- **Gauss's law:** $\nabla\cdot\vec E = e(n_0 - n_e)/\varepsilon_0 = -en_1/\varepsilon_0$.

For small disturbances, keep only terms of first order in $n_1$, $\vec v$ and $\vec E$. Continuity becomes $\partial n_1/\partial t = -n_0\nabla\cdot\vec v$, and $\dd\vec v/\dd t$ becomes $\partial\vec v/\partial t$. Differentiate the continuity equation in time, then use Newton's law and Gauss's law in turn:

$$
\frac{\partial^2 n_1}{\partial t^2} = -n_0\nabla\cdot\frac{\partial\vec v}{\partial t}
= \frac{n_0e}{m_e}\nabla\cdot\vec E = -\frac{n_0e^2}{\varepsilon_0m_e}\,n_1 .
$$

This is the equation of a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md), $\ddot n_1 = -\omega_{pe}^2 n_1$, at every point separately. No spatial derivative of $n_1$ appears. In a cold plasma, a density disturbance of any shape oscillates in place at $\omega_{pe}$ without spreading: the frequency does not depend on the wavenumber $k$, so the group velocity $\dd\omega/\dd k$ is zero. These are the plasma oscillations studied by Langmuir and Tonks in the 1920s.

## The plasma as a dielectric

Now let an external field $\vec E e^{-i\omega t}$ drive the electrons at a frequency $\omega$ of our choosing. Newton's law gives $\vec v = e\vec E/(i m_e\omega)$, so the current density is

$$
\vec J = -en_0\vec v = \frac{i\,n_0e^2}{m_e\omega}\,\vec E .
$$

The current is a quarter-cycle out of phase with the field, so on average no energy is absorbed. It is a reactive response, like that of an inductor. Written as a relative permittivity,

$$
\varepsilon(\omega) = 1 - \frac{\omega_{pe}^2}{\omega^2}.
$$

The free oscillation of the previous section is the frequency at which $\varepsilon = 0$: an electric field can then exist with no external charge to support it.

**Light in a plasma.** Inserting $\varepsilon(\omega)$ into the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md) for a transverse wave, $c^2k^2 = \varepsilon(\omega)\,\omega^2$, gives the dispersion relation

$$
\omega^2 = \omega_{pe}^2 + c^2k^2 .
$$

Above $\omega_{pe}$ the wave travels with refractive index $n = \sqrt{1-\omega_{pe}^2/\omega^2} < 1$. Its [phase velocity](../../mechanics/mechanical-waves/phase-and-group-velocity.md) $c/n$ exceeds $c$, and its group velocity $cn$ is below $c$, with product $c^2$. Below $\omega_{pe}$, $k$ is imaginary. The field decays into the plasma over a length $c/\sqrt{\omega_{pe}^2-\omega^2}$, which approaches the skin depth $c/\omega_{pe}$ at low frequency, and the wave is reflected. $\omega_{pe}$ is therefore the **cutoff frequency**. Seen the other way round, a wave of frequency $\omega$ is stopped where the density reaches the **critical density** $n_c = \varepsilon_0m_e\omega^2/e^2$.

**Thermal correction.** If the electrons are warm, pressure adds a restoring force that depends on the wavelength. The result is the Bohm–Gross relation

$$
\omega^2 = \omega_{pe}^2 + 3k^2v_\text{th}^2 = \omega_{pe}^2\left(1 + 3k^2\lambda_D^2\right),
$$

with $v_\text{th} = \sqrt{k_BT_e/m_e}$ and $\lambda_D = v_\text{th}/\omega_{pe}$ the Debye length. The oscillation now propagates, but slowly, and only for $k\lambda_D\ll1$. At shorter wavelengths the wave's phase velocity approaches the thermal speed, and it is damped by electrons moving along with it; this is the subject of *Langmuir waves*.

![Left: frequency against wavenumber, both in units of the plasma frequency. Light in vacuum follows the dashed line ω = ck. Light in a plasma follows the solid curve, which starts at ω = ωₚ. Electron plasma waves, drawn for a thermal speed of 0.1 c, stay close to ωₚ. Right: the refractive index of the plasma for light, zero at ωₚ, approaching 1 at high frequency, and undefined in the shaded band below ωₚ where light cannot propagate.](../../../figures/plasma-physics/basic-concepts/plasma-frequency-dispersion.svg)

## Worked examples

**The ionosphere.** Take a peak electron density $n_e = 1.0\times10^{12}\unit{m^{-3}}$, typical of the daytime upper ionosphere. Then $f_{pe} = 8.98\times10^{6}\unit{Hz} = 8.98\unit{MHz}$.

- A $5\unit{MHz}$ signal sent straight up is reflected; inside the dense layer its field decays over $c/\sqrt{\omega_{pe}^2-\omega^2} = 6.4\unit{m}$.
- A $10\unit{MHz}$ signal passes, with $n = \sqrt{1-(8.98/10)^2} = 0.44$ at the peak, and travels there at $0.44\,c$.
- A wave arriving obliquely, at angle $\theta$ from the vertical, turns back where $n$ falls to $\sin\theta$ (Snell's law in a layered medium). The highest frequency reflected is therefore $f_{pe}/\cos\theta$. At $\theta = 75^\circ$ this is $8.98/0.259 = 34.7\unit{MHz}$, which is why short-wave signals hop over the horizon while FM radio at about $100\unit{MHz}$ escapes into space.

**A laboratory discharge.** In the glow discharge of the Debye-length page, $n_e = 1.0\times10^{16}\unit{m^{-3}}$, so $f_{pe} = 0.90\unit{GHz}$ and one oscillation takes $1.1\unit{ns}$. For hydrogen ions, $f_{pi} = 0.0233\times0.90\unit{GHz} = 21\unit{MHz}$.

**Metals.** The conduction electrons of a metal have a density of order $10^{29}\unit{m^{-3}}$. For $n_e = 1.0\times10^{29}\unit{m^{-3}}$, $\hbar\omega_{pe} = 11.7\unit{eV}$, a vacuum wavelength of $106\unit{nm}$. Visible light lies far below this, so it cannot enter and is reflected. In the ultraviolet, above $\omega_{pe}$, the free electrons can no longer keep the light out, although bound electrons may still absorb it.

**Lasers.** Light from a $1.053\unit{\mu m}$ laser has $n_c = 1.0\times10^{27}\unit{m^{-3}}$. Tripling the frequency (wavelength $351\unit{nm}$) raises the critical density ninefold, to $9.0\times10^{27}\unit{m^{-3}}$, so the light reaches denser plasma before it is reflected.

## Checks

- **Dimensions.** $n_ee^2/(\varepsilon_0m_e)$ has units $\mathrm{m^{-3}\,C^2/(C^2J^{-1}m^{-1}\,kg)} = \mathrm{J/(kg\,m^2)} = \mathrm{s^{-2}}$, so $\omega_{pe}$ is a rate.
- **Heavy particles.** As $m\to\infty$, $\omega_p\to0$: immobile charges cannot oscillate. This is why ions contribute little.
- **No plasma.** As $n_e\to0$, the cutoff disappears and $\omega = ck$ returns.
- **Cold limit.** As $T_e\to0$, the Bohm–Gross relation reduces to $\omega = \omega_{pe}$ for all $k$, the result of the fluid derivation.
- **High frequency.** For $\omega\gg\omega_{pe}$, $\varepsilon\to1$: the electrons cannot follow and the plasma looks like vacuum.
- **Collisions.** The oscillation survives only if an electron makes many swings between collisions, $\omega_{pe}\tau\gg1$, one of the conditions in [the plasma state](plasma-state.md).

## Common mistakes

- **Mixing $\omega$ and $f$.** The coefficient $8.98\unit{Hz}$ goes with $f_{pe}$; with $\omega_{pe}$ it is $56.4\unit{rad\,s^{-1}}$.
- **"Plasma oscillations are waves."** In a cold plasma they do not travel; only the thermal term gives them a small group velocity.
- **"Waves below the cutoff are absorbed."** Without collisions they are reflected, and no energy is lost.
- **"The plasma frequency depends on temperature."** It depends on density alone; temperature enters only through the $k$-dependent correction.
- **"A phase velocity above $c$ breaks relativity."** Signals and energy move at the group velocity, which stays below $c$.
- **Counting ions instead of electrons.** With $Z>1$, $n_e = Zn_i$. Use the electron density in $\omega_{pe}$.

## Connections

The page builds on [the plasma state](plasma-state.md), which introduced $\omega_{pe}$ from a displaced slab of electrons, and on [the Debye length](debye-length.md). The two scales are linked by $\lambda_D\omega_{pe} = v_\text{th}$: screening takes a time of order $1/\omega_{pe}$ to set up, and in that time a thermal electron crosses about one Debye length. The same restoring force, combined with a driving field, appears in the [driven oscillator](../../mechanics/oscillations/driven-oscillator.md) picture of the dielectric response. *Langmuir waves* develop the thermal correction and its damping. In a magnetized plasma, $\omega_{pe}$ combines with the electron gyrofrequency to give the cutoffs and resonances of radio and microwave propagation, used to measure and heat fusion plasmas.
