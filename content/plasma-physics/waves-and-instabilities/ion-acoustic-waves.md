---
id: plasma-physics/waves-and-instabilities/ion-acoustic-waves
title: Ion acoustic waves
summary: "Low-frequency electrostatic waves where ion inertia and electron pressure provide the restoring force."
prerequisites: [plasma-physics/waves-and-instabilities/langmuir-waves]
tags: [plasma-physics, plasma, ion-acoustic-waves, sound-speed, electrostatic-waves, landau-damping]
aliases: [onde iono-acustiche, onde ionosonore]
references:
  - title: Ion acoustic wave
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ion_acoustic_wave
    license: CC-BY-SA-4.0
    note: Checked the exponents (1 for electrons, 3 for ions), the neglect of electron inertia, the dispersionless long-wave limit and Landau damping on both species.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Sound in air is carried by collisions: a compressed layer pushes its neighbour because the molecules knock into each other. In a hot, thin plasma an ion may cross the whole apparatus without a collision, and yet something very like sound exists. The push is passed on by the electric field instead.

Suppose that the ions bunch together in one place. The electrons, light and fast, rush in to neutralize the extra charge. But they are hot, and their pressure drives them out of the bunch again, so the neutralization is never quite complete. A small positive potential remains, and its field pushes the ions apart. The ions overshoot and bunch up elsewhere. The restoring force comes from the *electrons'* pressure, the inertia from the *ions'* mass, and the electric field ties the two together. This is the **ion acoustic wave**.

## The dispersion relation

Consider a plasma without magnetic field, with equal unperturbed densities $n_0$ of electrons and of singly charged ions of mass $m_i$, at temperatures $T_e$ and $T_i$. For a small one-dimensional wave $e^{i(kx-\omega t)}$, the result derived below is

$$
\omega^2 = k^2\left(\frac{k_BT_e}{m_i}\,\frac{1}{1+k^2\lambda_D^2} + \frac{3k_BT_i}{m_i}\right),\qquad \lambda_D = \sqrt{\frac{\varepsilon_0k_BT_e}{n_0e^2}} ,
$$

with $\omega$ the angular frequency ($\mathrm{s^{-1}}$), $k$ the wavenumber ($\mathrm{m^{-1}}$) and $\lambda_D$ the electron [Debye length](../basic-concepts/debye-length.md). For wavelengths much longer than $\lambda_D$ this becomes $\omega = kc_s$, with the **ion sound speed**

$$
c_s = \sqrt{\frac{k_BT_e+3k_BT_i}{m_i}} .
$$

All long waves travel at the same speed, like ordinary sound. The formula rests on four assumptions:

1. collisions are negligible and the amplitude is small;
2. electron inertia is negligible, $\omega/k\ll v_{th,e} = \sqrt{k_BT_e/m_e}$;
3. the ions are slow, $\omega/k\gg v_{th,i} = \sqrt{k_BT_i/m_i}$;
4. each species is a fluid with a scalar pressure.

Since $\omega/k\approx c_s$, the third condition requires $T_e\gg T_i$.

## Derivation

**Electrons.** Neglect their inertia in the momentum equation. With $E = -\partial\phi/\partial x$, where $\phi$ is the electric potential, the electric force and the pressure force must balance:

$$
0 = en\,\frac{\partial\phi}{\partial x} - \frac{\partial p_e}{\partial x} .
$$

During one period of this slow wave an electron crosses many wavelengths. Heat therefore flows quickly enough to keep $T_e$ uniform, and $p_e = n_ek_BT_e$. For small perturbations $n_e = n_0+n_{e1}$,

$$
\frac{n_{e1}}{n_0} = \frac{e\phi}{k_BT_e} ,
$$

the Boltzmann relation at first order: electrons gather where the potential is high.

**Ions.** They respond too slowly for heat to flow between crests, and they are compressed along one direction only. So $p_in_i^{-3}$ is constant, as for the electrons in a [Langmuir wave](langmuir-waves.md), and $p_{i1} = 3k_BT_i\,n_{i1}$. With $\partial_t\to-i\omega$ and $\partial_x\to ik$, continuity and momentum balance are

$$
-i\omega n_{i1}+ikn_0u_i = 0,\qquad -i\omega m_in_0u_i = -ikn_0e\phi - 3ikk_BT_i\,n_{i1} .
$$

Take $u_i = \omega n_{i1}/(kn_0)$ from the first and substitute it into the second. Multiplying by $ik/m_i$,

$$
\left(\omega^2-\frac{3k^2k_BT_i}{m_i}\right)n_{i1} = \frac{k^2n_0e}{m_i}\,\phi .
$$

**Gauss's law** links the two. It reads $-\partial^2\phi/\partial x^2 = e(n_i-n_e)/\varepsilon_0$, so

$$
k^2\phi = \frac{e}{\varepsilon_0}(n_{i1}-n_{e1}) .
$$

Insert $n_{e1} = n_0e\phi/(k_BT_e)$ and use $n_0e^2/(\varepsilon_0k_BT_e) = 1/\lambda_D^2$:

$$
n_{i1} = \frac{n_0e\phi}{k_BT_e}\left(1+k^2\lambda_D^2\right) .
$$

Put this into the ion equation and divide by $n_{i1}$. The potential cancels, and what remains is the dispersion relation stated above.

## Reading the result

**Long waves.** For $k\lambda_D\ll1$, $n_{i1}\approx n_{e1}$: the electrons follow the ions almost exactly, and the plasma stays quasi-neutral. The field needed for this is weak, but it transmits the full electron pressure to the ions. For $T_i\ll T_e$ this gives $c_s\approx\sqrt{k_BT_e/m_i}$, the *electron* temperature over the *ion* mass.

**Short waves.** For $k\lambda_D\gg1$ the electrons, too hot to be held in such narrow wells, stay nearly uniform. With $T_i\to0$ the first term gives

$$
\omega^2\to\frac{k_BT_e}{m_i\lambda_D^2} = \frac{n_0e^2}{\varepsilon_0m_i} = \omega_{pi}^2 ,
$$

the **ion plasma frequency**. The ions now oscillate against a uniform negative background, exactly as electrons do in a cold Langmuir oscillation. The behaviour is opposite to that of Langmuir waves, which have a constant frequency at *long* wavelengths and a constant speed at short ones.

![Left: frequency in units of the ion plasma frequency against wavenumber times Debye length, for cold ions. The solid curve starts along the dashed line of constant speed and bends over towards the ion plasma frequency, dotted. The circle and the square mark the 1 cm and 1 mm argon waves of the example. Right: damping rate divided by frequency for long waves in hydrogen, computed from kinetic theory, against the ratio of electron to ion temperature on a logarithmic scale. It falls from 0.43 at equal temperatures to about 0.01 at a ratio of 20](../../../figures/plasma-physics/waves-and-instabilities/ion-acoustic-dispersion-and-damping.svg)

## Why the electrons must be hotter

The fluid equations give an undamped wave for any temperatures. Kinetic theory adds *Landau damping*: particles that move at nearly the speed of the wave exchange energy with it, and with a Maxwellian distribution they absorb more than they give.

If $T_e = T_i$ then $c_s = 2v_{th,i}$, and many ions travel at the wave speed. The kinetic calculation in the figure gives a damping rate of $0.43\,\omega$, where $\omega$ is the real frequency: after one period the amplitude has dropped to $e^{-2\pi\times0.43} = 7\%$. That is hardly a wave. When $T_e\gg T_i$ the wave outruns nearly all the ions. A small damping due to the electrons remains, of order $\sqrt{m_e/m_i}$ relative to the frequency. It is weak because the wave speed lies near the centre of the wide electron distribution, where the distribution is almost flat.

Ion acoustic waves are therefore seen clearly in plasmas with $T_e\gg T_i$. These are common in the laboratory, because a discharge heats the electrons while collisions with the gas keep the ions cool.

## Worked example: an argon discharge

Take $n_0 = 1.0\times10^{16}\unit{m^{-3}}$, $k_BT_e = 2.0\unit{eV}$, $k_BT_i = 0.03\unit{eV}$, and $m_i = 6.63\times10^{-26}\unit{kg}$.

- **Sound speed.** $c_s = \sqrt{(2.0+0.09)\times1.602\times10^{-19}/6.63\times10^{-26}}\unit{m/s} = 2.25\times10^3\unit{m/s}$. It lies between $v_{th,i} = 2.7\times10^2\unit{m/s}$ and $v_{th,e} = 5.9\times10^5\unit{m/s}$, as assumptions 2 and 3 demand.
- **Debye length and ion plasma frequency.** $\lambda_D = 1.05\times10^{-4}\unit{m}$ and $\omega_{pi}/2\pi = 3.3\unit{MHz}$.
- **A 1 cm wave.** $k\lambda_D = 0.066$, and the frequency is $f = 224\unit{kHz}$. The relative charge imbalance is $(n_{i1}-n_{e1})/n_{i1} = k^2\lambda_D^2/(1+k^2\lambda_D^2) = 0.4\%$.
- **A 1 mm wave.** $k\lambda_D = 0.66$, and $f = 1.89\unit{MHz}$. The phase velocity has fallen to $1.89\times10^3\unit{m/s}$, and the imbalance has grown to $30\%$.
- **Size of the potential.** An electron density wave of $1\%$ needs $\phi = 0.01\,k_BT_e/e = 20\unit{mV}$.

A Langmuir wave in the same plasma would have a frequency near $0.9\unit{GHz}$, four thousand times that of the 1 cm ion wave.

## Checks

- **Dimensions.** $k_BT/m_i$ is $\mathrm{J/kg = m^2/s^2}$, a squared speed; $k\lambda_D$ is a pure number.
- **Cold electrons.** For $T_e\to0$ at fixed $k$, the first term becomes $\omega_{pi}^2k^2\lambda_D^2/(1+k^2\lambda_D^2)\to0$. No electron pressure, no electric restoring force.
- **Comparison with a gas.** [Sound in a gas](../../mechanics/mechanical-waves/longitudinal-waves-in-solids-and-fluids.md) has $c^2 = \gamma k_BT/m$. Here each species contributes its own $\gamma k_BT/m_i$: $\gamma=1$ for the isothermal electrons, $3$ for the ions.

## Common mistakes and limits

- **Using the electron mass.** The electrons supply pressure, the ions inertia; $c_s$ is smaller than $v_{th,e}$ by about $\sqrt{m_e/m_i}$.
- **Taking quasi-neutrality to mean $E=0$.** The densities are nearly equal, yet the small difference produces the field that drives the wave.
- **Using $\gamma=3$ for the electrons,** as in Langmuir waves. Here they are fast compared with the wave and stay isothermal.
- **Trusting the $3k_BT_i$ term when $T_i\sim T_e$.** Assumption 3 then fails, and the kinetic theory is needed for the damping.
- **Applying it across a strong magnetic field.** The derivation holds without a field, or for propagation along it.

## Connections

The method is that of [Langmuir waves](langmuir-waves.md), with the roles of the two species exchanged. The Boltzmann response of the electrons is the one that produces the [Debye length](../basic-concepts/debye-length.md). The damping mechanism is the subject of *Landau damping*. If the electrons drift through the ions fast enough, the resonance feeds the wave instead of damping it, a relative of the *two-stream instability*. In a magnetized fluid the long waves along the field become the sound waves of the *MHD equations*.
