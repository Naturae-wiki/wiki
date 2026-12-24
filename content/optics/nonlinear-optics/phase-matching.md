---
id: optics/nonlinear-optics/phase-matching
title: Phase matching
summary: Conditions on wave vectors for efficient nonlinear conversion, achieved for example with birefringence.
prerequisites: [optics/nonlinear-optics/second-harmonic-generation, optics/optics-of-media/crystal-optics]
tags: [optics, nonlinear-optics, phase-matching, birefringence, quasi-phase-matching, walk-off]
aliases: [adattamento di fase, accordo di fase, quasi-adattamento di fase]
references:
  - title: "refractiveindex.info database: beta barium borate, ordinary ray"
    author: M. N. Polyanskiy and contributors (data of G. Tamošauskas et al.)
    url: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/main/database/data/main/BaB2O4/nk/Tamosauskas-o.yml
    license: CC0-1.0
    note: Sellmeier coefficients for the ordinary index, used for the matching angles, the angular tolerance and the figure.
  - title: "refractiveindex.info database: beta barium borate, extraordinary ray"
    author: M. N. Polyanskiy and contributors (data of G. Tamošauskas et al.)
    url: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/main/database/data/main/BaB2O4/nk/Tamosauskas-e.yml
    license: CC0-1.0
    note: Sellmeier coefficients for the extraordinary index, used for the matching angles, the walk-off and the figure.
  - title: "refractiveindex.info database: lithium niobate, extraordinary ray"
    author: M. N. Polyanskiy and contributors (data of D. E. Zelmon et al.)
    url: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/main/database/data/main/LiNbO3/nk/Zelmon-e.yml
    license: CC0-1.0
    note: Sellmeier coefficients at 21 °C, used for the indices at 1064 and 532 nm and the poling period.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A nonlinear crystal is like a long line of small transmitters, each radiating at a new frequency and each set going by the original wave as it passes. For a strong beam to come out, the signal of every transmitter must arrive at the exit in step with all the others. That happens only if the new wave travels at the same speed as the pattern that creates it. In ordinary matter it does not. Light of higher frequency is slower, and after a few micrometres the new wave is out of step with its own source.

Arranging for the two to keep together is called **phase matching**. It is what separates a conversion of a few parts per million from one of tens of per cent. There are two main ways. One uses the fact that a birefringent crystal has two indices, so that the slowing due to frequency can be compensated by a change of polarization. The other accepts that the waves get out of step, and reverses the crystal each time they do.

## The condition

Consider three plane waves in a transparent crystal, with angular frequencies $\omega_1+\omega_2 = \omega_3$. The first two create a polarization that oscillates at $\omega_3$. It varies in space as the product of the two fields, $e^{i(\vec k_1+\vec k_2)\cdot\vec r}$, while a free wave at $\omega_3$ varies as $e^{i\vec k_3\cdot\vec r}$. Here $|\vec k_j| = n_j\omega_j/c$, in $\mathrm{m^{-1}}$, with $n_j$ the index for the frequency, direction and polarization of wave $j$. The **mismatch** is

$$
\Delta\vec k = \vec k_1 + \vec k_2 - \vec k_3 ,
$$

and phase matching is the condition $\Delta\vec k = 0$. For [second-harmonic generation](second-harmonic-generation.md) along a single direction it becomes $\Delta k = 2k_1-k_2 = 0$, that is $n(\omega) = n(2\omega)$. In that case, for weak conversion in a crystal of length $L$, the efficiency contains the factor

$$
\left[\frac{\sin(\Delta kL/2)}{\Delta kL/2}\right]^2 ,
$$

equal to 1 at $\Delta k = 0$ and small when $|\Delta k|L \gg 1$.

In the photon picture, multiplying by $\hbar$ gives $\hbar\omega_1+\hbar\omega_2 = \hbar\omega_3$ and $\hbar\vec k_1+\hbar\vec k_2 = \hbar\vec k_3$. The first equation is the balance of energy, and the second that of momentum (more exactly, of the wave momentum of light in a uniform medium). Energy balance is strict for long pulses. The second condition is blurred by $1/L$ in a crystal of finite length.

## Why ordinary materials fail

Let all waves have the same index function $n(\omega)$ and travel along one line. Then $\Delta k = 0$ reads

$$
n_3 = \frac{n_1\omega_1+n_2\omega_2}{\omega_1+\omega_2} .
$$

The right-hand side is a weighted average of $n_1$ and $n_2$, so it cannot exceed the larger of them. But with normal dispersion $n$ increases with frequency, and $n_3$ is larger than both. The equation has no solution. Tilting the beams makes it worse, because then $|\vec k_1+\vec k_2| < k_1+k_2$, which is already less than $k_3$. An isotropic medium with normal dispersion at all three frequencies cannot be phase matched. An absorption line between the frequencies can change this, but special conditions are needed.

## Matching with birefringence

In a uniaxial crystal a wave whose $\vec k$ makes the angle $\theta$ with the optic axis can be ordinary, with index $n_\text{o}$, or extraordinary, with an index $n(\theta)$ between $n_\text{o}$ and $n_\text{e}$ ([crystal optics](../optics-of-media/crystal-optics.md)):

$$
\frac1{n(\theta)^2} = \frac{\cos^2\theta}{n_\text{o}^2}+\frac{\sin^2\theta}{n_\text{e}^2} .
$$

In a negative crystal, $n_\text{e} < n_\text{o}$. Let the fundamental be ordinary and the harmonic extraordinary. The harmonic is slowed by its frequency and speeded up by its polarization, and $\theta$ decides by how much. We want

$$
n(\theta;2\omega) = n_\text{o}(\omega) .
$$

Write $\cos^2\theta = 1-\sin^2\theta$ in the formula for the harmonic:

$$
\frac1{n_\text{o}(\omega)^2} = \frac1{n_\text{o}(2\omega)^2}+\sin^2\theta\left[\frac1{n_\text{e}(2\omega)^2}-\frac1{n_\text{o}(2\omega)^2}\right] ,
$$

and solve:

$$
\sin^2\theta_\text{m} = \frac{n_\text{o}(\omega)^{-2}-n_\text{o}(2\omega)^{-2}}{n_\text{e}(2\omega)^{-2}-n_\text{o}(2\omega)^{-2}} .
$$

There is a solution if this lies between 0 and 1. With normal dispersion the numerator is positive, and what is needed is $n_\text{e}(2\omega) \le n_\text{o}(\omega)$: the birefringence must be larger than the dispersion.

This is **type I** matching, in which the two photons of the fundamental have the same polarization. In **type II** they have perpendicular polarizations, one ordinary and one extraordinary, and the condition for a negative crystal is $n_\text{o}(\omega)+n(\theta;\omega) = 2n(\theta;2\omega)$. In a positive crystal the roles are exchanged: in type I the fundamental is extraordinary and the harmonic ordinary.

Matching the phases is not enough. The effective coefficient $d$ also depends on $\theta$ and on the direction around the axis, through the tensor $\chi^{(2)}_{ijk}$. In some cuts it vanishes.

![Left: refractive indices of beta barium borate against wavelength. The extraordinary index at 22.8 degrees to the optic axis (long dashes) at 532 nm, on the left dot, equals the ordinary index (solid) at 1064 nm, on the right dot. Right: computed growth of the second harmonic for weak conversion, in units of the intensity that a matched crystal gives after one coherence length. Reversing the crystal at each coherence length (long dashes) gives a steady growth, slower than perfect matching but without limit in this approximation, while the unmatched wave (dots) stays close to zero.](../../../figures/optics/nonlinear-optics/phase-matching-birefringent-and-poled.svg)

## Worked example: green light from BBO

Beta barium borate (BBO) is a negative uniaxial crystal. Its dispersion formulas give, for a fundamental of $1064\unit{nm}$,

$$
n_\text{o}(\omega) = 1.6544, \qquad n_\text{o}(2\omega) = 1.6741, \qquad n_\text{e}(2\omega) = 1.5547 .
$$

**The angle.** The formula gives $\sin^2\theta_\text{m} = 0.151$ and $\theta_\text{m} = 22.8^\circ$. The same formulas give $29.2^\circ$ for $800\unit{nm}$ and $47.4^\circ$ for $532\unit{nm}$. As the wavelength decreases, dispersion grows faster than birefringence. At a fundamental of $410\unit{nm}$ the angle reaches $90^\circ$, and below it type I doubling in BBO is impossible, although the crystal is still transparent.

**Without matching.** If both waves were ordinary, the index difference would be $0.0197$ and the coherence length $\lambda/(4\times0.0197) = 13.5\unit{\mu m}$.

**How precise must the angle be?** Differentiating $n(\theta)^{-2}$ gives

$$
\frac{\dd n}{\dd\theta} = -\frac{n^3}2\left(\frac1{n_\text{e}^2}-\frac1{n_\text{o}^2}\right)\sin2\theta ,
$$

which is $-0.092$ per radian here. The efficiency falls to half where $|\Delta k|L/2 = 1.39$. For $L = 5\unit{mm}$ this is $|\Delta k| = 557\unit{m^{-1}}$. Since $\Delta k = (4\pi/\lambda)[n_\text{o}(\omega)-n(\theta;2\omega)]$, the angle may be wrong by

$$
\delta\theta = \frac{557\unit{m^{-1}}}{(4\pi/1.064\unit{\mu m})\times0.092} = 0.51\unit{mrad} ,
$$

that is $0.03^\circ$ inside the crystal. This is a condition on the mount, but also on the beam: a tightly focused one contains directions that differ by more than this, and part of its light is not matched.

**Walk-off.** The energy of an extraordinary wave does not travel along $\vec k$. With $\tan\theta_\text{r} = (n_\text{o}/n_\text{e})^2\tan\theta$ at $2\omega$, the angle between the two is $\rho = \theta_\text{r}-\theta = 3.2^\circ$. After $5\unit{mm}$ the green light is displaced by $0.28\unit{mm}$ with respect to the infrared beam. If the beam is narrower than that, the last part of the crystal does not reinforce the light made by the first.

Both troubles have the same origin, because $\dd n/\dd\theta = -n\tan\rho$. They disappear at $\theta = 90^\circ$, where $\sin2\theta = 0$. If the indices can be brought to match there, usually by adjusting the temperature, the matching is called **noncritical**. The error is then quadratic in the angle, there is no walk-off, and long crystals with narrow beams can be used.

## Quasi-phase matching

Suppose now that $\Delta k \ne 0$. After one coherence length $L_\text{c} = \pi/|\Delta k|$ the new contributions begin to oppose the wave already formed. If at that point the crystal is turned over, $d$ changes sign (for a coefficient that does so in the reversal), and the contributions are again in favour. Repeating this at each $L_\text{c}$ gives a structure of period $\Lambda = 2L_\text{c}$.

To compute the result, let the coefficient be a periodic function $d(z)$, with $K = 2\pi/\Lambda$, and expand it in a [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md), $d(z) = \sum_md_me^{imKz}$. For weak conversion the amplitude equation of the harmonic becomes

$$
\frac{\dd A_2}{\dd z} = \frac{i\omega}{n_2c}A_1^2\sum_md_m\,e^{i(\Delta k+mK)z} .
$$

If $\Delta k+mK = 0$ for some $m$, that term is constant and grows steadily, while the others only oscillate. So the lattice contributes its own wave vector, and the condition is

$$
\Delta k + mK = 0, \qquad \Lambda = \frac{2\pi|m|}{|\Delta k|} .
$$

For equal layers with coefficients $+d$ and $-d$, the Fourier coefficients of odd order are

$$
|d_m| = \frac d\Lambda\left|\int_0^{\Lambda/2}e^{-imKz}\dd z-\int_{\Lambda/2}^{\Lambda}e^{-imKz}\dd z\right| = \frac{2d}{\pi|m|} ,
$$

since each integral has the modulus $2/(|m|K)$ and they have opposite signs. For even $m \ne 0$ both vanish. The best case, $|m| = 1$, behaves like a matched crystal with $d$ reduced to $2d/\pi$, and an intensity $(2/\pi)^2 = 0.41$ times as large.

**Poled lithium niobate.** Its extraordinary index is about $2.156$ at $1064\unit{nm}$ and $2.234$ at $532\unit{nm}$, so

$$
\Lambda = \frac{\lambda}{2(n_2-n_1)} = \frac{1064\unit{nm}}{2\times0.078} = 6.8\unit{\mu m} .
$$

The domains are reversed permanently with a high voltage applied through a patterned electrode. Both waves can have the same polarization. This gives access to the largest coefficient of the crystal, about $25\unit{pm/V}$, which birefringence cannot use since it needs perpendicular polarizations. After the reduction, $16\unit{pm/V}$ remains, against about $2\unit{pm/V}$ in BBO. In addition, light can travel along a principal axis, with no walk-off, and the period can be chosen for the desired wavelength.

## Checks and limiting cases

- **Dimensions.** $\Delta k$ and $K$ are inverse lengths, and $\lambda/(n_2-n_1)$ is a length.
- **No dispersion.** If $n_\text{o}(\omega) = n_\text{o}(2\omega)$ then $\theta_\text{m} = 0$: matching along the axis, without need of birefringence.
- **Just enough birefringence.** If $n_\text{e}(2\omega) = n_\text{o}(\omega)$, then $\sin^2\theta_\text{m} = 1$.
- **Numerical test.** Integrating the alternating crystal over ten coherence lengths gives $0.637$ of the matched amplitude, that is $2/\pi$.

## Common mistakes and limits

- **Matching group velocities instead of phase velocities.** The condition concerns $n$. Short pulses need *also* similar group velocities, otherwise pulse and harmonic separate; this limits the useful length.
- **Confusing $\theta_\text{m}$ with an angle of incidence.** It is measured inside the crystal, between $\vec k$ and the optic axis. Crystals are cut so that a beam perpendicular to the face has the right angle.
- **Thinking that quasi-phase matching makes $\Delta k$ vanish.** The waves still slip. The lattice corrects the effect twice per period.
- **Ignoring heat.** Indices depend on temperature. An absorbed fraction of a powerful beam can spoil the matching in its centre.
- **Extending the formulas too far.** They assume plane waves, weak conversion and no absorption.

## Connections

The page completes [second-harmonic generation](second-harmonic-generation.md) with the geometry of [crystal optics](../optics-of-media/crystal-optics.md). Read backwards, $\omega_3 \to \omega_1+\omega_2$, the same condition selects which pairs of frequencies an optical parametric oscillator emits, and turning the crystal tunes it. In the processes with four waves described in *third-order susceptibility* the condition has the same form, with one more wave vector.
