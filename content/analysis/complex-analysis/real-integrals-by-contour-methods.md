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
references:
  - title: "Jordan's lemma"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Jordan%27s_lemma"
    license: "CC-BY-SA-4.0"
    note: "Statement of the lemma, the comparison with the estimation lemma, and Jordan's inequality sin θ ≥ 2θ/π used in its proof."
---

Many definite integrals over the real line are hard or impossible to do with elementary antiderivatives, yet they become routine once the integrand is read as a function of a complex variable. The idea is to treat the real axis as one piece of a closed loop in the complex plane. Add a second piece, usually a large semicircle, on which the integral is known to vanish; the [residue theorem](residue-theorem.md) then gives the integral around the whole loop as $2\pi i$ times the residues inside, and that is the real integral we wanted. The art lies in choosing a closing curve whose contribution we can control, and in choosing a complex function whose real part, or imaginary part, is the real integrand.

## The tool for discarding arcs

Everything rests on bounding the integral over the added piece. The basic estimate (the *ML inequality*) says that for a curve $\gamma$ of length $L$ on which $|g(z)| \le M$,

$$
\Bigl|\int_\gamma g(z)\,\dd z\Bigr| \le M L .
$$

On a semicircle $\Gamma_R$ of radius $R$, $L = \pi R$. So if $|g(z)| \le K/R^2$ there, the arc contributes at most $\pi K/R \to 0$. Decay like $1/R$ alone is not enough: the bound then stays at $\pi K$. This one inequality decides which integrals the simplest method can do.

## Rational functions on the real line

Let $f = P/Q$ with polynomials $P, Q$, $\deg Q \ge \deg P + 2$, and no zeros of $Q$ on the real axis. Close the real segment $[-R, R]$ with the upper semicircle $\Gamma_R$. For large $R$ all upper-half-plane poles are inside, $|f| \le K/R^2$ on the arc, and letting $R\to\infty$:

$$
\int_{-\infty}^{\infty} f(x)\,\dd x = 2\pi i\sum_{\mathrm{Im}\,z_k>0}\mathrm{Res}\,(f, z_k).
$$

Closing in the lower half plane instead gives the same answer with $-2\pi i$ and the lower poles, a useful check.

**Example 1.** $\int_{-\infty}^{\infty}\dfrac{\dd x}{x^2 + a^2}$ with $a > 0$. Only the pole $z = ia$ is in the upper half plane, with residue $\dfrac{1}{2ia}$, so the integral is $\dfrac{\pi}{a}$; for $a = 2$, $\pi/2 \approx 1.571$. If $x$ has units of length, so does $a$, and both sides have units of inverse length. As $a\to0$ the result diverges, as it must: the integrand tends to $1/x^2$, which is not integrable at the origin.

**Example 2.** $\int_{-\infty}^{\infty}\dfrac{\dd x}{1 + x^4}$. The poles are the four fourth roots of $-1$, $e^{i\pi/4}, e^{3i\pi/4}, e^{5i\pi/4}, e^{7i\pi/4}$; the first two lie in the upper half plane. At a simple root of $1 + z^4$ the residue is $\dfrac{1}{4z^3} = \dfrac{z}{4z^4} = -\dfrac{z}{4}$, since $z^4 = -1$. The two residues sum to $-\tfrac14\bigl(e^{i\pi/4} + e^{3i\pi/4}\bigr) = -\tfrac14\,i\sqrt2$, so

$$
\int_{-\infty}^{\infty}\frac{\dd x}{1 + x^4} = 2\pi i\cdot\Bigl(-\frac{i\sqrt2}{4}\Bigr) = \frac{\pi}{\sqrt2} \approx 2.2214 .
$$

Direct numerical integration agrees to all digits. On the arc of radius $R = 10$ the bound gives $\pi R/(R^4 - 1) \approx 0.0031$, and the actual arc integral is $0.00067$, so the arc indeed fades away.

![Left, the closed contour made of the real segment and an upper semicircle, enclosing two of the four poles of 1/(1+z⁴); right, the indented contour for e to the iz over z, with a small semicircle stepping over the pole at the origin](../../../figures/analysis/complex-analysis/real-integrals-contours.svg)

The left panel of the figure shows the contour for Example 2, with the two enclosed poles and the two excluded ones; the right panel shows the indented contour used further down for $\sin x / x$.

## Oscillating integrands and Jordan's lemma

For Fourier-type integrals $\int f(x)\,e^{ikx}\,\dd x$ with $k > 0$, write $z = x + iy$: then $|e^{ikz}| = e^{-ky}$, which decays in the upper half plane. **Jordan's lemma** (after Camille Jordan) makes this precise: if $g$ is continuous on the upper semicircle $\Gamma_R$, then

$$
\Bigl|\int_{\Gamma_R} g(z)\,e^{ikz}\,\dd z\Bigr| \le \frac{\pi}{k}\,\max_{\Gamma_R}|g| .
$$

*Proof.* With $z = Re^{i\theta}$, $|e^{ikz}| = e^{-kR\sin\theta}$ and $|\dd z| = R\,\dd\theta$, so the integral is bounded by $\max|g|\cdot R\int_0^\pi e^{-kR\sin\theta}\dd\theta = 2\max|g|\cdot R\int_0^{\pi/2} e^{-kR\sin\theta}\dd\theta$. On $[0,\pi/2]$ the concave function $\sin\theta$ lies above its chord, $\sin\theta \ge 2\theta/\pi$ (Jordan's inequality), so the last integral is at most $\int_0^{\pi/2}e^{-2kR\theta/\pi}\dd\theta < \pi/(2kR)$. Multiplying out gives the bound. The length $\pi R$ has disappeared: the arc integral vanishes whenever $\max|g| \to 0$, even if $g$ decays only like $1/R$. For $k<0$ the same argument works in the lower half plane, which is traversed clockwise and brings a minus sign.

**Example 3.** $\int_{-\infty}^{\infty}\dfrac{\cos kx}{x^2 + a^2}\,\dd x$ with $k, a > 0$. Replacing $\cos kz$ by $e^{ikz}$ is essential: $\cos kz = (e^{ikz} + e^{-ikz})/2$ grows exponentially in *both* half planes, so no arc could be discarded. The integral of $e^{ikx}/(x^2+a^2)$ picks up the pole at $ia$, with residue $e^{-ka}/(2ia)$, and equals $\dfrac{\pi}{a}e^{-ka}$. It is real, so it equals the cosine integral, and the sine part vanishes by oddness. For $k = 2$, $a = 1$ this gives $\pi e^{-2} \approx 0.4252$, which an oscillatory numerical quadrature confirms. Setting $k = 0$ recovers Example 1, and the factor $e^{-ka}$ says the Fourier transform of a Lorentzian is a decaying exponential; this is why a spectral line of half-width $a$ corresponds to a signal decaying at rate $a$.

## Trigonometric integrals over a period

An integral $\int_0^{2\pi}R(\cos\theta,\sin\theta)\,\dd\theta$, with $R$ a rational function, becomes a contour integral over the unit circle with $z = e^{i\theta}$, $\dd\theta = \dd z/(iz)$, $\cos\theta = (z + z^{-1})/2$, $\sin\theta = (z - z^{-1})/(2i)$. No arc has to be discarded here: the circle is already closed.

**Example 4.** For $J = \int_0^{2\pi}\dfrac{\dd\theta}{2 + \cos\theta}$, substituting gives $J = \oint_{|z|=1}\dfrac{2\,\dd z}{i\,(z^2 + 4z + 1)}$. The roots $-2\pm\sqrt3$ are $-0.268$ (inside) and $-3.732$ (outside). The residue at the inner root is $\dfrac{2}{i\,(z_+ - z_-)} = \dfrac{1}{\sqrt3\,i}$, so $J = \dfrac{2\pi}{\sqrt3} \approx 3.628$. This matches the general result $2\pi/\sqrt{a^2 - b^2}$ for $\int_0^{2\pi}\dd\theta/(a + b\cos\theta)$, $a > |b|$, and passes a sanity check: $2 + \cos\theta$ lies between $1$ and $3$, so $J$ must lie between $2\pi/3 \approx 2.09$ and $2\pi \approx 6.28$.

## Poles on the real axis

If the integrand has a simple pole on the path, the integral exists at best as a **principal value**, $\mathrm P\!\int = \lim_{\varepsilon\to0}\bigl(\int_{-\infty}^{-\varepsilon} + \int_{\varepsilon}^{\infty}\bigr)$. The contour steps over the pole on a small semicircle of radius $\varepsilon$. For a simple pole at $x_0$ with residue $b$, an arc of angle $\alpha$ around it traversed counterclockwise contributes $i\alpha\,b$ as $\varepsilon\to0$ (only the $b/(z - x_0)$ term survives, as in the proof of the residue theorem). A half-circle thus gives half a residue, $\pm i\pi b$.

**Example 5.** $\int_0^\infty \dfrac{\sin x}{x}\,\dd x$. Take $e^{iz}/z$, with a simple pole at $0$ of residue $1$, on the contour of the right panel: the real axis, a small semicircle *above* the origin traversed clockwise, and a large upper semicircle. No pole is enclosed, so the total is zero. The large arc vanishes by Jordan's lemma, the small one gives $-i\pi\cdot1$, hence $\mathrm P\!\int_{-\infty}^\infty e^{ix}/x\,\dd x = i\pi$. Taking imaginary parts, $\int_{-\infty}^\infty \sin x/x\,\dd x = \pi$ (no principal value needed, since $\sin x/x$ is smooth), and by evenness $\int_0^\infty \sin x/x\,\dd x = \pi/2 \approx 1.5708$. The same indentation underlies the [Kramers-Kronig relations](kramers-kronig-relations.md).

## Common mistakes

- **Closing on the wrong side.** For $e^{ikx}$ with $k<0$ the upper arc blows up; close below and include the minus sign of the clockwise direction.
- **Complexifying $\cos x$ as $\cos z$.** Use $e^{iz}$ and take the real part at the end.
- **Discarding an arc that does not vanish.** For $\int x/(x^2+1)\,\dd x$ the integrand decays only like $1/x$ and there is no oscillating factor: the integral diverges (its symmetric principal value is $0$), and the residue formula would wrongly give $i\pi$.
- **Forgetting the poles on the axis**, or counting them as full residues instead of half.
- **Multivalued integrands.** For $\int_0^\infty x^{a-1}/(1+x)\,\dd x$ or integrands with $\ln x$, the contour must avoid a branch cut; the keyhole contour for these is explained in [branch cuts and Riemann surfaces](branch-cuts-and-riemann-surfaces.md).

## Connections and uses

This page applies the [residue theorem](residue-theorem.md), which in turn rests on the [Laurent series](laurent-series.md) and the [Cauchy integral theorem](cauchy-integral-theorem-and-formula.md). Its methods are used to compute Fourier transforms of response functions and propagators, where the choice of closing half plane, fixed by the sign of the time, encodes causality; to evaluate partition functions and spectral sums; and to derive dispersion relations. When an integral has no closed form but contains a large parameter, the contour is deformed instead through a saddle point, as in the [saddle-point and stationary-phase methods](saddle-point-and-stationary-phase-methods.md).
