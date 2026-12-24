---
id: analysis/complex-analysis/kramers-kronig-relations
title: Kramers-Kronig relations
summary: Dispersion relations linking real and imaginary parts of a causal response function, from analyticity in the upper half plane.
prerequisites: [analysis/complex-analysis/residue-theorem]
tags: [complex-analysis, causality, dispersion]
aliases: [relazioni di Kramers-Kronig]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The response of a physical system to a stimulus cannot precede the stimulus. This causality requirement, expressed in the frequency domain, forces the real and imaginary parts of the response function to be tied to each other by an integral relation.

## Causality and analyticity

Let a linear system respond to a force $F(t)$ with $x(t) = \int_0^\infty \chi(\tau)\,F(t - \tau)\,\dd\tau$, where $\chi(\tau) = 0$ for $\tau < 0$ (no response before the force acts). Its frequency-domain version, with the convention $e^{-i\omega t}$, is $\chi(\omega) = \int_0^\infty\chi(\tau)\,e^{i\omega\tau}\,\dd\tau$. For complex $\omega = \omega_r + i\omega_i$ the factor $e^{i\omega\tau}$ contains $e^{-\omega_i\tau}$, which decays when $\omega_i > 0$, so $\chi(\omega)$ is holomorphic in the **upper half plane**, and we assume $\chi\to0$ as $|\omega|\to\infty$ there.

## The relations

Apply [Cauchy's integral formula](cauchy-integral-theorem-and-formula.md) on a contour made of the real axis (indented around $\omega$) and a large upper semicircle that gives no contribution. The small indentation contributes half a residue (see [contour methods](real-integrals-by-contour-methods.md)), which gives

$$
\chi(\omega) = \frac{1}{i\pi}\,\mathrm{P}\!\!\int_{-\infty}^{\infty}\frac{\chi(\omega')}{\omega' - \omega}\,\dd\omega' ,
$$

where $\mathrm P$ denotes the Cauchy principal value. Splitting into real and imaginary parts, $\chi = \chi' + i\chi''$,

$$
\chi'(\omega) = \frac1\pi\,\mathrm P\!\!\int_{-\infty}^{\infty}\frac{\chi''(\omega')}{\omega' - \omega}\,\dd\omega', \qquad
\chi''(\omega) = -\frac1\pi\,\mathrm P\!\!\int_{-\infty}^{\infty}\frac{\chi'(\omega')}{\omega' - \omega}\,\dd\omega' .
$$

For a real response in time, $\chi(-\omega) = \chi(\omega)^*$, so $\chi'$ is even and $\chi''$ is odd, and the integrals can be folded to $\omega'>0$ with kernel $2\omega'/(\omega'^2 - \omega^2)$ in the first relation.

**Example.** The model $\chi(\omega) = 1/(\omega_0 - \omega - i\gamma)$ with $\gamma > 0$ has its pole at $\omega = \omega_0 - i\gamma$, in the lower half plane, so it is causal. Its parts are
$$
\chi' = \frac{\omega_0 - \omega}{(\omega_0-\omega)^2 + \gamma^2},\qquad \chi'' = \frac{\gamma}{(\omega_0-\omega)^2 + \gamma^2}.
$$
Test at $\omega = \omega_0$: $\chi'(\omega_0) = 0$. The first relation gives $\frac1\pi\mathrm P\!\int\frac{\gamma}{x^2+\gamma^2}\frac{1}{x}\,\dd x$ with $x = \omega' - \omega_0$, which vanishes by oddness of the integrand, as required. The second relation gives $\chi''(\omega_0) = \frac1\pi\int\frac{\dd x}{x^2+\gamma^2} = \frac1\pi\cdot\frac\pi\gamma = \frac1\gamma$, equal to $\chi''(\omega_0)$ computed directly.

## Consequences and uses

A resonance peak in absorption ($\chi''$) is always accompanied by a dispersive, sign-changing feature in the real part, as the example shows. A static susceptibility follows from the absorption spectrum: $\chi'(0) = \frac{2}{\pi}\int_0^\infty\frac{\chi''(\omega')}{\omega'}\,\dd\omega'$. In optics the refractive index $n(\omega)$ and absorption coefficient are linked, so absorption data determine refraction. The same logic yields sum rules, and dispersion relations for scattering amplitudes, where analyticity follows from causality and unitarity supplies the imaginary part. Dimension check: $\chi''\,\dd\omega'/\omega'$ has the dimension of $\chi$.
