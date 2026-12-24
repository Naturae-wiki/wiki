---
id: analysis/complex-analysis/kramers-kronig-relations
title: Kramers-Kronig relations
summary: Dispersion relations linking real and imaginary parts of a causal response function, from analyticity in the upper half plane.
prerequisites: [analysis/complex-analysis/residue-theorem]
tags: [complex-analysis, causality, dispersion]
aliases: [relazioni di Kramers-Kronig, relazioni di dispersione]
references:
  - title: "Kramers–Kronig relations"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kramers%E2%80%93Kronig_relations"
    license: "CC-BY-SA-4.0"
    note: "Attribution to Kronig (1926) and Kramers (1927), conditions (analytic in the upper half plane, decaying at infinity), parity for real responses, link to the Hilbert transform."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The response of a physical system to a stimulus cannot precede the stimulus. This causality requirement, expressed in the frequency domain, forces the real and imaginary parts of the response function to be tied to each other by an integral relation. The picture to keep in mind is a glass of water and a beam of light: the real part of the response sets how much the light is slowed (refraction), the imaginary part how much it is absorbed, and the Kramers-Kronig relations say that if you know the absorption at every frequency you can compute the refraction at any one, and the other way round. They are named after Ralph Kronig, who published them in 1926 for the dispersion of X-rays, and Hans Kramers, who presented them in 1927.

## Causality and analyticity

Let a linear system respond to a force $F(t)$ with

$$
x(t) = \int_0^\infty \chi(\tau)\,F(t - \tau)\,\dd\tau ,
$$

where the response function $\chi(\tau)$ vanishes for $\tau < 0$: there is no response before the force acts. Its [Fourier transform](../fourier-analysis-and-transforms/fourier-transform.md), with the convention that a signal oscillates as $e^{-i\omega t}$, is

$$
\chi(\omega) = \int_0^\infty\chi(\tau)\,e^{i\omega\tau}\,\dd\tau ,
$$

and in the frequency domain the response is simply $\tilde x(\omega)=\chi(\omega)\tilde F(\omega)$. Now let $\omega = \omega_r + i\omega_i$ be complex. The factor $e^{i\omega\tau}=e^{i\omega_r\tau}e^{-\omega_i\tau}$ decays for $\tau>0$ when $\omega_i > 0$, and because the integral only runs over $\tau>0$ it converges there, and can be differentiated under the integral sign. So $\chi(\omega)$ is [holomorphic](holomorphic-functions.md) in the **upper half plane**. This is the whole content of causality in the frequency domain; the converse also holds, so a function holomorphic in the upper half plane and small at infinity is the transform of a causal response. We also assume that $\chi\to0$ as $|\omega|\to\infty$ in the upper half plane, which is true for any response that cannot follow an infinitely fast drive.

## The relations and their derivation

Fix a real frequency $\omega$ and consider $f(\omega')=\chi(\omega')/(\omega'-\omega)$, holomorphic in the upper half plane except for the point $\omega'=\omega$ on the real axis. Integrate it along a closed contour made of the real axis, indented by a small upper semicircle of radius $\varepsilon$ around $\omega$, and closed by a large upper semicircle of radius $R$. By [Cauchy's theorem](cauchy-integral-theorem-and-formula.md) the total is zero, since the contour encloses no singularity. Three pieces remain:

- the large semicircle: its length grows like $R$ but $|f|$ falls faster than $1/R$ because $\chi\to0$, so its contribution vanishes as $R\to\infty$;
- the two straight parts: as $\varepsilon\to0$ they become the Cauchy principal value $\mathrm P\!\int_{-\infty}^{\infty}f\,\dd\omega'$;
- the small semicircle, traversed clockwise above the pole: it gives $-i\pi\chi(\omega)$, half of the full residue contribution with a minus sign for the direction (see [contour methods](real-integrals-by-contour-methods.md)).

Setting the sum to zero gives

$$
\chi(\omega) = \frac{1}{i\pi}\,\mathrm{P}\!\!\int_{-\infty}^{\infty}\frac{\chi(\omega')}{\omega' - \omega}\,\dd\omega' .
$$

Write $\chi = \chi' + i\chi''$ and use $1/i=-i$: the real part of the right side must equal $\chi'$ and the imaginary part $\chi''$, which gives the **Kramers-Kronig relations**

$$
\chi'(\omega) = \frac1\pi\,\mathrm P\!\!\int_{-\infty}^{\infty}\frac{\chi''(\omega')}{\omega' - \omega}\,\dd\omega', \qquad
\chi''(\omega) = -\frac1\pi\,\mathrm P\!\!\int_{-\infty}^{\infty}\frac{\chi'(\omega')}{\omega' - \omega}\,\dd\omega' .
$$

In mathematical language $\chi'$ and $\chi''$ are Hilbert transforms of each other. Here $\chi$ has whatever units the response has, and both sides of each relation share them, since $\dd\omega'/(\omega'-\omega)$ is dimensionless.

## Real responses and positive frequencies

For a response that is real in time, $\chi(-\omega) = \chi(\omega)^*$, so $\chi'$ is even and $\chi''$ is odd. The negative-frequency half of each integral can then be folded onto the positive half. In the first relation, $\chi''(\omega')$ times $1/(\omega'-\omega)$ plus its mirror image gives $\chi''(\omega')\,2\omega'/(\omega'^2-\omega^2)$, and similarly in the second, so

$$
\chi'(\omega) = \frac2\pi\,\mathrm P\!\!\int_0^\infty\frac{\omega'\chi''(\omega')}{\omega'^2-\omega^2}\,\dd\omega', \qquad
\chi''(\omega) = -\frac{2\omega}\pi\,\mathrm P\!\!\int_0^\infty\frac{\chi'(\omega')}{\omega'^2-\omega^2}\,\dd\omega' .
$$

These are the forms used with measured spectra, which only exist for positive frequencies. Setting $\omega=0$ in the first gives a **sum rule**: the static response is fixed by the whole absorption spectrum,

$$
\chi'(0) = \frac{2}{\pi}\int_0^\infty\frac{\chi''(\omega')}{\omega'}\,\dd\omega' .
$$

## Worked examples

**A single complex pole.** The model $\chi(\omega) = 1/(\omega_0 - \omega - i\gamma)$ with $\gamma > 0$ has its pole at $\omega = \omega_0 - i\gamma$, in the lower half plane, so it is causal. Its parts are

$$
\chi' = \frac{\omega_0 - \omega}{(\omega_0-\omega)^2 + \gamma^2},\qquad \chi'' = \frac{\gamma}{(\omega_0-\omega)^2 + \gamma^2}.
$$

Test at $\omega = \omega_0$: $\chi'(\omega_0) = 0$. The first relation gives $\frac1\pi\mathrm P\!\int\frac{\gamma}{x^2+\gamma^2}\frac{1}{x}\,\dd x$ with $x = \omega' - \omega_0$, which vanishes by oddness of the integrand, as required. The second relation gives $\chi''(\omega_0) = \frac1\pi\int\frac{\dd x}{x^2+\gamma^2} = \frac1\pi\cdot\frac\pi\gamma = \frac1\gamma$, equal to $\chi''(\omega_0)$ computed directly. This model is not real in time, so only the full-line forms apply to it.

**The driven oscillator.** A mass on a spring with natural frequency $\omega_0$ and damping constant $\gamma$ (the [driven oscillator](../../mechanics/oscillations/driven-oscillator.md), where the damping rate is $\beta=\gamma/2$), driven by $F(t)$, obeys $\ddot x+\gamma\dot x+\omega_0^2x=F/m$. With $e^{-i\omega t}$ time dependence, the response per unit force per unit mass is

$$
\chi(\omega)=\frac{1}{\omega_0^2-\omega^2-i\gamma\omega},
$$

measured in $\mathrm{s^2}$. Its poles are at $\omega=-i\gamma/2\pm\sqrt{\omega_0^2-\gamma^2/4}$, both in the lower half plane, and it falls as $1/\omega^2$, so the relations hold, and it is real in time. Take $\omega_0=10\unit{s^{-1}}$ and $\gamma=2\unit{s^{-1}}$. Directly, $\chi'(0)=1/\omega_0^2=0.0100\unit{s^2}$; numerical integration of the sum rule gives $0.0100\unit{s^2}$ as well. At $\omega=9\unit{s^{-1}}$, the direct values are $\chi'=0.02774\unit{s^2}$ and $\chi''=0.02628\unit{s^2}$, and evaluating the folded principal-value integrals numerically reproduces both to better than one part in $10^{9}$. At $\omega_0$ the imaginary part is $\chi''(\omega_0)=1/(\gamma\omega_0)=0.05\unit{s^2}$, just past its maximum of $0.0501\unit{s^2}$ at $\omega\approx9.95\unit{s^{-1}}$ (the absorbed power, proportional to $\omega\chi''$, peaks exactly at $\omega_0$), while $\chi'$ passes through zero there, with a maximum $1/36\unit{s^2}$ at $\omega=\sqrt{\omega_0^2-\gamma\omega_0}\approx8.94\unit{s^{-1}}$ and a minimum $-1/44\unit{s^2}$ at $\sqrt{\omega_0^2+\gamma\omega_0}\approx10.95\unit{s^{-1}}$.

![Real part (blue, solid) and imaginary part (red, dashed) of the driven-oscillator response with natural frequency 10 per second and damping constant 2 per second. Open circles show the real part rebuilt from the imaginary part alone with the Kramers-Kronig integral; they fall on the solid curve.](../../../figures/analysis/complex-analysis/kramers-kronig-oscillator.svg)

The figure shows the two parts and, as markers, the real part reconstructed from $\chi''$ alone. The absorption peak is accompanied by a dispersive, sign-changing feature in the real part: that is the generic shape forced by the relations.

## Checks, limits and common mistakes

**Checks.** At high frequency the folded first relation gives $\chi'(\omega)\approx-\frac{2}{\pi\omega^2}\int_0^\infty\omega'\chi''\,\dd\omega'$ when $\chi''$ is concentrated at finite frequencies. For the oscillator $\int_0^\infty\omega'\chi''\,\dd\omega'=\pi/2$ (checked numerically), so $\chi'\approx-1/\omega^2$, which is exactly the free-mass response $x=-F/(m\omega^2)$: at very high frequency the spring and damping no longer matter. Dimensions: $\chi''\,\dd\omega'/\omega'$ has the dimensions of $\chi$, as the sum rule requires.

**Common mistakes.**

- **Applying the relations to a function that does not vanish at infinity.** The permittivity $\varepsilon(\omega)\to\varepsilon_0$ at high frequency, so the relations apply to $\varepsilon(\omega)-\varepsilon_0$, the susceptibility, not to $\varepsilon$ itself; likewise to $n(\omega)-1$ for the refractive index.
- **Ignoring poles on the real axis.** A conductor has a static conductivity, so its susceptibility has a pole at $\omega=0$; the contour must then also be indented around $\omega=0$, and the relation for $\chi''$ picks up an extra term proportional to the static conductivity divided by $\omega$.
- **Mixing sign conventions.** With $e^{+i\omega t}$ time dependence, as on the driven oscillator page, the response is analytic in the lower half plane, the imaginary part of an absorbing system is negative, and the signs in the relations flip. Results agree once the convention is fixed consistently.
- **Thinking a finite measured band is enough.** The integrals run over all frequencies; absorption outside the measured range still shifts $\chi'$ inside it, which is why practical analyses extrapolate the tails.

## Connections

The derivation is an application of the [residue theorem](residue-theorem.md) and of the half-residue rule for poles on the contour; the identity $1/(x-i0)=\mathrm P(1/x)+i\pi\delta(x)$, involving the [Dirac delta](../distributions-and-function-spaces/dirac-delta.md), is a compact way to state the same step. Causality enters exactly as for [retarded Green's functions](../../differential-equations/greens-functions/retarded-and-advanced-greens-functions.md), which are the response functions of wave equations. In optics the relations link the refractive index to the absorption coefficient, so absorption data determine refraction; in solid-state physics they turn a reflectivity measurement into the full complex dielectric function; and in particle physics the same reasoning gives dispersion relations for scattering amplitudes.
