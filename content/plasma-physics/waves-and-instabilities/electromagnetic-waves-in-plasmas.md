---
id: plasma-physics/waves-and-instabilities/electromagnetic-waves-in-plasmas
title: Electromagnetic waves in plasmas
summary: "Propagation of light in plasmas, with cutoffs, dispersion and magnetized modes."
prerequisites: [plasma-physics/waves-and-instabilities/langmuir-waves]
tags: [plasma-physics, plasma, electromagnetic-waves, dispersion-relation, cutoff, faraday-rotation]
aliases: [onde elettromagnetiche nei plasmi, propagazione elettromagnetica in un plasma]
references:
  - title: "Introduction to Plasma Physics"
    author: "P. Gibbon"
    url: "https://arxiv.org/abs/1705.10529"
    license: "CC-BY-4.0"
    note: "Eqs. 30-35: transverse waves without field, dispersion relation, refractive index, phase and group velocity, evanescence above critical density."
  - title: "A Short Introduction to Plasma Physics"
    author: "K. Wiesemann"
    url: "https://arxiv.org/abs/1404.0509"
    license: "CC-BY-3.0"
    note: "Section 4.3: R, L, O and X waves, X index RL/S, resonances at the cyclotron frequency and S = 0, common R and L cutoffs."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A distant short-wave radio station can be heard beyond the horizon, while a television satellite is received only if it is in view. The difference is made by a plasma, the ionosphere, which turns back waves of a few megahertz and lets gigahertz waves through. The reason is a race. The electric field of the wave shakes the electrons, and the shaking electrons form a current that opposes the changes of the field. If the wave oscillates slowly, the electrons keep up and shield the plasma from it, as in a metal. If it oscillates faster than the electrons can respond, it passes almost as through vacuum. The dividing line is the electron plasma frequency.

A steady magnetic field changes the way electrons respond, and splits the one wave into several, each with its own speed and its own forbidden bands.

## The model

The plasma is uniform, with electron density $n_0$ ($\mathrm{m^{-3}}$) and ions that are too heavy to move. The electrons are **cold**: their thermal speed is much less than the speed of the wave. Collisions are neglected and the wave is weak, so that products of wave quantities can be dropped. All of these vary as $e^{i(\vec k\cdot\vec r-\omega t)}$, with $\omega$ the angular frequency and $\vec k$ the wave vector. Then $\nabla\to i\vec k$, $\partial_t\to-i\omega$, and Faraday's law and the Ampère-Maxwell law become

$$
\vec k\times\vec E = \omega\vec B_1,\qquad i\vec k\times\vec B_1 = \mu_0\vec J - \frac{i\omega}{c^2}\vec E ,
$$

where $\vec B_1$ is the magnetic field of the wave and $\vec J = -en_0\vec v$ the current of the electrons. Cross the first equation with $\vec k$, insert the second, and use $\vec k\times(\vec k\times\vec E) = \vec k(\vec k\cdot\vec E)-k^2\vec E$:

$$
k^2\vec E - \vec k(\vec k\cdot\vec E) = \frac{\omega^2}{c^2}\vec E + i\omega\mu_0\vec J .
$$

Everything about the plasma is in the relation between $\vec J$ and $\vec E$.

## Waves without a magnetic field

The equation of motion $m_e\dot{\vec v} = -e\vec E$ gives $\vec v = -ie\vec E/(m_e\omega)$. (The force $\vec v\times\vec B_1$ is a product of two small quantities.) Therefore

$$
i\omega\mu_0\vec J = -\frac{\mu_0n_0e^2}{m_e}\vec E = -\frac{\omega_{pe}^2}{c^2}\vec E ,\qquad \omega_{pe} = \sqrt{\frac{n_0e^2}{\varepsilon_0m_e}} .
$$

If $\vec E$ is parallel to $\vec k$, the left side of the wave equation vanishes and $\omega=\omega_{pe}$: this is the cold [Langmuir oscillation](langmuir-waves.md). If $\vec E$ is perpendicular to $\vec k$, the term $\vec k\cdot\vec E$ vanishes and

$$
\omega^2 = \omega_{pe}^2 + c^2k^2 .
$$

This is the dispersion relation of light in an unmagnetized plasma. The refractive index is

$$
N = \frac{ck}{\omega} = \sqrt{1-\frac{\omega_{pe}^2}{\omega^2}} .
$$

**Above** $\omega_{pe}$ the wave travels with $N<1$. Its phase velocity $c/N$ exceeds $c$, but the [group velocity](../../mechanics/mechanical-waves/phase-and-group-velocity.md), found from $2\omega\,\dd\omega = 2c^2k\,\dd k$, is $v_g = c^2k/\omega = cN$, always less than $c$. The product of the two is $c^2$.

**Below** $\omega_{pe}$, $k^2<0$. The wave number is imaginary, $k = i/\delta$, and the fields decay as $e^{-z/\delta}$ with

$$
\delta = \frac{c}{\sqrt{\omega_{pe}^2-\omega^2}} .
$$

With no collisions nothing is absorbed: a wave that falls on a thick plasma is reflected. The frequency at which $N=0$ is a **cutoff**. For a given $\omega$ it is reached at the **critical density** $n_c = \varepsilon_0m_e\omega^2/e^2$. In numbers, $f_{pe} = \omega_{pe}/2\pi = 8.98\unit{Hz}\,\sqrt{n_0/\mathrm{m^{-3}}}$.

![Left: frequency against wavenumber without a magnetic field. The curve starts at the plasma frequency and approaches the dotted vacuum line; nothing propagates in the shaded band. Right: propagation along a magnetic field for a cyclotron frequency of half the plasma frequency. The R wave (solid) has an upper branch above its cutoff at 1.28 and a lower one, the whistler, which bends over below the cyclotron frequency; the L wave (dashed) has its cutoff at 0.78](../../../figures/plasma-physics/waves-and-instabilities/electromagnetic-dispersion-in-plasma.svg)

## Along a magnetic field: the R and L waves

Add a steady field $\vec B_0 = B_0\uK$ and let $\omega_c = eB_0/m_e$ be the electron cyclotron frequency, taken positive. For velocities across the field,

$$
-i\omega m_ev_x = -e(E_x+v_yB_0),\qquad -i\omega m_ev_y = -e(E_y-v_xB_0) .
$$

Combine them into $v_\pm = v_x\pm iv_y$ and $E_\pm = E_x\pm iE_y$. Since $v_yB_0\mp iv_xB_0 = \mp iB_0v_\pm$, the equations separate:

$$
v_\pm = -\frac{ie}{m_e(\omega\pm\omega_c)}\,E_\pm .
$$

Compared with the case without field, $\omega$ in the denominator has become $\omega\pm\omega_c$. For $\vec k$ along $\vec B_0$ and transverse fields, the wave equation then gives two independent solutions:

$$
N_R^2 = 1-\frac{\omega_{pe}^2}{\omega(\omega-\omega_c)},\qquad N_L^2 = 1-\frac{\omega_{pe}^2}{\omega(\omega+\omega_c)} .
$$

In the first only $E_-$ is present, so $E_y = iE_x$. The real field is proportional to $(\cos\omega t,\sin\omega t)$: it rotates in the same sense as the electrons gyrate. This **R wave** (right-handed about $\vec B_0$) meets the electrons in step when $\omega=\omega_c$, where $N_R\to\infty$: a **resonance**. The **L wave** rotates against them and has no electron resonance.

Setting $N=0$ gives $\omega^2\mp\omega\omega_c-\omega_{pe}^2=0$, with the cutoffs

$$
\omega_{R,L} = \tfrac12\left(\pm\omega_c+\sqrt{\omega_c^2+4\omega_{pe}^2}\right).
$$

The R wave also propagates *below* $\omega_c$, even far below $\omega_{pe}$, where an unmagnetized plasma is opaque. This is the **whistler** branch. When $\omega$ approaches the much lower frequencies of the ions, fixed ions are no longer a valid assumption.

**Faraday rotation.** A linearly polarized wave is the sum of an R and an L wave of equal amplitude. They travel at different speeds, so after a distance $\ell$ their phases differ by $(\omega/c)(N_L-N_R)\ell$, and the plane of polarization has turned by half that angle. For $\omega\gg\omega_{pe},\omega_c$, expand the roots: $N_L-N_R\approx\frac{\omega_{pe}^2}{2\omega}\left(\frac{1}{\omega-\omega_c}-\frac{1}{\omega+\omega_c}\right)\approx\omega_{pe}^2\omega_c/\omega^3$. Hence

$$
\theta \approx \frac{\omega_{pe}^2\,\omega_c}{2c\,\omega^2}\,\ell .
$$

The rotation is proportional to density times field along the beam. If the density is known, it is a way to measure the field from outside.

## Across a magnetic field: the O and X waves

Let $\vec k = k\uI$, with $\vec B_0$ still along $\uK$.

- **Ordinary (O) wave**, $\vec E\parallel\vec B_0$. The electrons move along $\vec B_0$ and do not feel it, so $N_O^2 = 1-\omega_{pe}^2/\omega^2$ as before.
- **Extraordinary (X) wave**, $\vec E\perp\vec B_0$. Write $R$ and $L$ for $N_R^2$ and $N_L^2$, and $S = \tfrac12(R+L)$. Going back from $E_\pm$ to $E_x$, $E_y$, the right side of the wave equation is $\omega^2/c^2$ times the vector with components $SE_x+\tfrac i2(L-R)E_y$ and $SE_y-\tfrac i2(L-R)E_x$. Along $\vec k$ the left side is zero, which fixes $E_x = -\frac{i(L-R)}{2S}E_y$. The $y$ component then gives

$$
N_X^2 = S-\frac{(L-R)^2}{4S} = \frac{RL}{S} ,
$$

because $S^2-\tfrac14(L-R)^2 = RL$. The cutoffs are again $\omega_R$ and $\omega_L$. The resonance is at $S = 1-\omega_{pe}^2/(\omega^2-\omega_c^2) = 0$, which is $\omega^2 = \omega_{pe}^2+\omega_c^2$, the **upper hybrid** frequency. This wave has a component of $\vec E$ along $\vec k$: it is partly electrostatic.

## Worked examples

**Radio and the ionosphere.** For $n_0 = 1.0\times10^{12}\unit{m^{-3}}$, a representative daytime maximum, $f_{pe} = 8.98\unit{MHz}$. A $5\unit{MHz}$ wave sent straight up is reflected where the density reaches $n_c = (5/8.98)^2\times10^{12} = 3.1\times10^{11}\unit{m^{-3}}$, below the maximum. At $100\unit{MHz}$, $N = 0.996$ and the wave goes through. The magnetic field of the Earth is neglected here: at $5\times10^{-5}\unit{T}$, $\omega_c/2\pi = 1.4\unit{MHz}$, so it is a correction, not a small one at $5\unit{MHz}$.

**Measuring a fusion plasma.** At $n_0=10^{20}\unit{m^{-3}}$, $f_{pe} = 90\unit{GHz}$. Send a far-infrared beam of wavelength $\lambda=119\unit{\mu m}$ ($2.52\unit{THz}$) through $\ell = 1.0\unit{m}$ of plasma. Its critical density is $7.9\times10^{22}\unit{m^{-3}}$, so $N\approx1-n_0/(2n_c)$. Compared with a beam in vacuum the phase is ahead by

$$
\frac{(1-N)\ell}{\lambda} \approx \frac{n_0\ell}{2n_c\lambda} = 5.3\ \text{periods},
$$

which an interferometer counts, giving the density. If there is a field of $1.0\unit{T}$ along the beam, the polarization turns by $\theta = 21^\circ$.

## Checks

- **No plasma.** As $n_0\to0$ all branches give $N=1$, light in vacuum.
- **No field.** As $\omega_c\to0$, $R=L=S$ and every transverse wave returns to $N^2=1-\omega_{pe}^2/\omega^2$.
- **High frequency.** For $\omega\gg\omega_{pe},\omega_c$ all $N\to1$: the electrons are too slow to respond.
- **Dimensions.** $\omega_{pe}^2\omega_c\ell/(c\,\omega^2)$ is $\mathrm{s^{-3}\,m/(m\,s^{-1}\,s^{-2})}$, a pure number, as an angle must be.

## Common mistakes and limits

- **Being alarmed by $v_\phi>c$.** Crests carry no signal. Here the energy moves at $v_g<c$.
- **Saying that a wave below cutoff is absorbed.** In a collisionless plasma it is reflected. Absorption needs collisions or a resonance.
- **Mixing up cutoff and resonance.** At a cutoff $N\to0$ and waves reflect. At a resonance $N\to\infty$, the wave slows down and the cold model fails, since thermal motion can no longer be neglected.
- **Calling R and L clockwise and anticlockwise as seen by the receiver.** The labels refer to the direction of $\vec B_0$, not of propagation.
- **Forgetting relativity.** In very intense laser light the electrons approach $c$, and the effective plasma frequency falls.

## Connections

The page replaces the thermal term of [Langmuir waves](langmuir-waves.md) by $c^2k^2$ and keeps the same threshold $\omega_{pe}$. The rotating response of the electrons is the gyration of [single-particle motion in fields](../basic-concepts/single-particle-motion-in-fields.md), and the R and L waves are the circular states of the [polarization of light](../../optics/wave-optics/polarization-of-light.md). At frequencies low enough for the ions to move, the waves along $\vec B_0$ turn into *Alfven waves*, and the electrostatic branch gains the *ion acoustic waves*.
