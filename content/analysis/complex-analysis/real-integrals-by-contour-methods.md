---
id: analysis/complex-analysis/real-integrals-by-contour-methods
title: Real integrals by contour methods
summary: Evaluating definite real integrals by closing contours in the complex plane and applying residues.
prerequisites: [analysis/complex-analysis/residue-theorem]
tags: [complex-analysis, contour-integrals, residues]
aliases: [integrali reali con il metodo dei residui, calcolo di integrali con i residui]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Many definite integrals over the real line, which are hard or impossible to do with elementary antiderivatives, become routine once the integrand is viewed as a function of a complex variable and the path is completed into a closed contour. The [residue theorem](residue-theorem.md) then does the work.

## Rational functions on the real line

To compute $I = \int_{-\infty}^{\infty} f(x)\,\dd x$ with $f$ rational, close the real axis by a large semicircle $\Gamma_R$ of radius $R$ in the upper half plane. If $f(z)$ decays faster than $1/|z|$ (that is, $|f(z)| \le M/|z|^2$ for large $|z|$), the semicircle contributes at most $\pi R \cdot M/R^2 \to 0$ as $R\to\infty$. Then

$$
I = 2\pi i\sum_{\mathrm{Im}\,z_k>0}\mathrm{Res}\,(f, z_k).
$$

**Example 1.** $\int_{-\infty}^{\infty}\dfrac{\dd x}{x^2 + a^2}$ with $a > 0$. The integrand has simple poles at $z = \pm ia$, and only $z = ia$ lies in the upper half plane, with residue $\dfrac{1}{2ia}$. So $I = 2\pi i\cdot\dfrac{1}{2ia} = \dfrac{\pi}{a}$. For $a = 2$, $I = \pi/2 \approx 1.571$. Dimension check: $[\dd x/(x^2)] = [x]^{-1}$ and $\pi/a$ has the same dimension. Limit $a\to 0$: $I\to\infty$, as the integrand becomes $1/x^2$, which is not integrable at the origin.

## Oscillating integrands and Jordan's lemma

For integrals $\int f(x)\,e^{ikx}\,\dd x$ with $k > 0$ the factor $e^{ikz}$ decays in the upper half plane, since $|e^{ikz}| = e^{-k\,\mathrm{Im}z}$. **Jordan's lemma** states that if $f(z)\to 0$ as $|z|\to\infty$, the large semicircle in the upper half plane contributes zero in the limit, even when $f$ decays only like $1/|z|$. For $k<0$ close in the lower half plane (with a minus sign for the clockwise direction).

**Example 2.** $\int_{-\infty}^{\infty}\dfrac{e^{ikx}}{x^2 + a^2}\,\dd x$ with $k, a > 0$. The pole at $ia$ has residue $\dfrac{e^{-ka}}{2ia}$, so the integral equals $\dfrac{\pi}{a}\,e^{-ka}$. For $k = 0$ it reduces to Example 1. The result is the Fourier transform of a Lorentzian, which gives the exponentially decaying correlation functions encountered in physics.

## Trigonometric integrals

An integral $\int_0^{2\pi}R(\cos\theta,\sin\theta)\,\dd\theta$ becomes a contour integral over the unit circle with $z = e^{i\theta}$, $\dd\theta = \dd z/(iz)$, $\cos\theta = (z + z^{-1})/2$, $\sin\theta = (z - z^{-1})/(2i)$.

**Example 3.** For $J = \int_0^{2\pi}\dfrac{\dd\theta}{2 + \cos\theta}$: substituting gives
$$
J = \oint_{|z|=1}\frac{\dd z}{iz\,\bigl(2 + (z + 1/z)/2\bigr)} = \oint \frac{2\,\dd z}{i\,(z^2 + 4z + 1)} .
$$
The roots of $z^2 + 4z + 1$ are $-2\pm\sqrt3$; only $z_+ = -2 + \sqrt3 \approx -0.268$ is inside the unit circle. The residue is $\dfrac{2}{i\,(z_+ - z_-)} = \dfrac{2}{2\sqrt3\,i}$, so $J = 2\pi i\cdot\dfrac{1}{\sqrt3\,i} = \dfrac{2\pi}{\sqrt3} \approx 3.628$. This matches the general formula $2\pi/\sqrt{a^2 - b^2}$ for $\int_0^{2\pi}\dd\theta/(a + b\cos\theta)$ with $a > |b|$. Since $2 + \cos\theta$ lies between $1$ and $3$, the integral must lie between $2\pi/3$ and $2\pi$, and $3.628$ does.

## Poles on the contour

If the integrand has a simple pole on the real axis, indent the contour with a small semicircle. The integral along the real axis is then the principal value, and the small semicircle contributes $\pm i\pi\,\mathrm{Res}$, half of a full residue. This is used in the [Kramers-Kronig relations](kramers-kronig-relations.md).

**Use in physics.** Propagators, Fourier transforms of response functions, partition functions, and scattering amplitudes lead to integrals of exactly these types. For integrals that cannot be done in closed form, see the [saddle-point and stationary-phase methods](saddle-point-and-stationary-phase-methods.md).
