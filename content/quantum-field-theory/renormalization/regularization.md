---
id: quantum-field-theory/renormalization/regularization
title: Regularization
summary: Techniques such as cutoff, Pauli-Villars and dimensional regularization that make divergent loop integrals finite.
prerequisites: [quantum-field-theory/quantum-electrodynamics/one-loop-qed-corrections]
tags: [quantum-field-theory, renormalization, regularization, dimensional-regularization, loop-integrals]
aliases: [regolarizzazione, regolarizzazione dimensionale]
references:
  - title: Pauli–Villars regularization
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pauli%E2%80%93Villars_regularization
    license: CC-BY-SA-4.0
    note: "The 1949 date, heavy auxiliary fields subtracted from the loop, gauge invariance in abelian but not in non-abelian theories, use for chiral problems."
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 14: dimensional regularization with the factor of mu, transversality of the photon self-energy, pole of the vacuum polarization."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A loop integral adds up contributions from every momentum, however large, and many such integrals diverge. An infinite expression cannot be handled safely: subtracting infinity from infinity can give any number. **Regularization** is the first step of the cure. The theory is changed at very short distance by a parameter, the *regulator*, so that each integral becomes finite. The calculation is done with the regulator in place, and at the end the regulator is removed. The picture to keep in mind is a photograph with a chosen resolution. Coarse pixels are not a claim about the world. They are a way of saying clearly what has been included, and a trustworthy result is one that no longer depends on the pixels once they are fine enough.

Regularization does not remove infinities. It makes them visible as terms that grow when the regulator is removed. What to do with these terms is the subject of *counterterms*.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used.

## The integral to be tamed

Take a real scalar field of mass $m$ with interaction $-\frac{\lambda}{4!}\phi^4$. In the one-loop correction to scattering, two vertices are joined by two [propagators](../canonical-quantization/feynman-propagator.md). After rotation to Euclidean momentum $k$, with $P$ the Euclidean momentum flowing through the loop, the integral is

$$
I(P^2) = \int\frac{\dd^4k}{(2\pi)^4}\,\frac{1}{(k^2 + m^2)\,[(k + P)^2 + m^2]} .
$$

Combine the denominators with a Feynman parameter $x$, as on the page on [one-loop corrections](../quantum-electrodynamics/one-loop-qed-corrections.md), and shift the momentum to $\ell = k + xP$:

$$
I(P^2) = \int_0^1\dd x\int\frac{\dd^4\ell}{(2\pi)^4}\frac{1}{(\ell^2 + \Delta)^2}, \qquad \Delta = m^2 + x(1-x)P^2 .
$$

At large $\ell$ the integrand is $\ell^{-4}$ and the volume element is $2\pi^2\ell^3\,\dd\ell$, so the integral behaves as $\int\dd\ell/\ell$. It diverges logarithmically. The same integral appears in vacuum polarization, with $m$ the electron mass.

## Three regulators

**Momentum cutoff.** Integrate only over $\ell < \Lambda$. With $u = \ell^2$, $\dd^4\ell = \pi^2u\,\dd u$ and

$$
\int_{\ell<\Lambda}\frac{\dd^4\ell}{(2\pi)^4}\frac{1}{(\ell^2 + \Delta)^2} = \frac{1}{16\pi^2}\int_0^{\Lambda^2}\frac{u\,\dd u}{(u + \Delta)^2} = \frac{1}{16\pi^2}\left[\ln\left(1 + \frac{\Lambda^2}{\Delta}\right) - \frac{\Lambda^2}{\Lambda^2 + \Delta}\right].
$$

For $\Lambda^2 \gg \Delta$ the bracket is $\ln(\Lambda^2/\Delta) - 1$.

**Pauli–Villars.** Wolfgang Pauli and Felix Villars proposed in 1949 to subtract the contribution of a fictitious heavy particle. Here, subtract the loop with $m$ replaced by a large mass $M$. For $\ell \gg M$ the two integrands cancel, and the difference converges. Applying the cutoff formula to each term and letting $\Lambda \to \infty$ gives

$$
\frac{1}{16\pi^2}\ln\frac{\Delta_M}{\Delta}, \qquad \Delta_M = M^2 + x(1-x)P^2 ,
$$

which tends to $\frac{1}{16\pi^2}\ln(M^2/\Delta)$ for large $M$. The heavy particle enters with the wrong sign, so the regulated theory has no consistent probability interpretation at energies near $M$. This does no harm when $M \to \infty$ at the end.

**Dimensional regularization.** Compute in $d$ dimensions, where $d$ is small enough for convergence, and treat the result as a function of continuous $d$. The method was introduced in 1972 by Carlos Bollini and Juan José Giambiagi, and by Gerard 't Hooft and Martinus Veltman. Three steps give the formula.

1. Write $\dfrac{1}{A^2} = \displaystyle\int_0^\infty s\,e^{-sA}\,\dd s$ with $A = \ell^2 + \Delta$.
2. The momentum integral is now a product of $d$ Gaussians, each equal to $\int\frac{\dd\ell_1}{2\pi}e^{-s\ell_1^2} = (4\pi s)^{-1/2}$. Together they give $(4\pi s)^{-d/2}$, a formula that makes sense for any $d$.
3. The remaining integral defines the gamma function, $\int_0^\infty s^{1-d/2}e^{-s\Delta}\,\dd s = \Gamma(2 - \tfrac d2)\,\Delta^{d/2-2}$.

Therefore

$$
\int\frac{\dd^d\ell}{(2\pi)^d}\frac{1}{(\ell^2 + \Delta)^2} = \frac{\Gamma(2 - \frac d2)}{(4\pi)^{d/2}}\,\Delta^{d/2-2} .
$$

Set $d = 4 - 2\varepsilon$. In $d$ dimensions the coupling $\lambda$ has mass dimension $4 - d = 2\varepsilon$. Writing it as $\lambda\mu^{2\varepsilon}$, with $\mu$ an arbitrary mass, keeps $\lambda$ a pure number and supplies a factor $\mu^{2\varepsilon}$. With $\Gamma(\varepsilon) = \frac1\varepsilon - \gamma_\text{E} + O(\varepsilon)$ and $y^\varepsilon = 1 + \varepsilon\ln y + \cdots$,

$$
\frac{\Gamma(\varepsilon)}{16\pi^2}\left(\frac{4\pi\mu^2}{\Delta}\right)^\varepsilon = \frac{1}{16\pi^2}\left[\frac{1}{\bar\varepsilon} + \ln\frac{\mu^2}{\Delta}\right] + O(\varepsilon), \qquad \frac{1}{\bar\varepsilon} = \frac1\varepsilon - \gamma_\text{E} + \ln4\pi ,
$$

where $\gamma_\text{E} = 0.5772$ is Euler's constant. This is the integral quoted on the previous page. The divergence has become a pole at $\varepsilon = 0$.

## What does not depend on the regulator

The three results differ in the first term of the bracket:

| regulator | bracket, regulator nearly removed |
|---|---|
| cutoff | $(\ln\Lambda^2 - 1) - \ln\Delta$ |
| Pauli–Villars | $\ln M^2 - \ln\Delta$ |
| dimensional | $(1/\bar\varepsilon + \ln\mu^2) - \ln\Delta$ |

The divergent term is a constant, independent of the external momentum. The dependence on $P$ is the same in all three. Any difference is therefore finite and common to them:

$$
I(0) - I(P^2) = \frac{1}{16\pi^2}\int_0^1\dd x\,\ln\left[1 + x(1-x)\frac{P^2}{m^2}\right].
$$

![The loop integral times 16 pi squared for momentum zero and 1000 MeV. Left: cutoff, solid, and Pauli-Villars, dashed, both grow as the logarithm of the regulator, and the distance between the two momenta settles at 2.185 for both. Right: dimensional regularization grows without limit as epsilon goes to zero, while the distance between the curves falls from 3.48 at epsilon 0.4 to 2.39 at 0.1](../../../figures/quantum-field-theory/renormalization/three-regulators.svg)

## Worked example

Take $m = 135\unit{MeV}$ and $P = 1000\unit{MeV}$. The formula above gives $16\pi^2[I(0) - I(P^2)] = 2.1851$. Compare the regulated integrals, with $\mu = m$:

| regulator | $16\pi^2I(0)$ | $16\pi^2I(P^2)$ | difference |
|---|---|---|---|
| $\Lambda = 1\unit{GeV}$ | 3.041 | 1.140 | 1.901 |
| $\Lambda = 10\unit{GeV}$ | 7.610 | 5.429 | 2.182 |
| $M = 10\unit{GeV}$ | 8.610 | 6.427 | 2.183 |
| $\varepsilon = 0.1$ | 12.254 | 9.866 | 2.387 |
| $\varepsilon = 0.001$ | 1001.957 | 999.770 | 2.187 |

The separate integrals are arbitrary numbers. The differences approach one value. At $\Lambda = 1\unit{GeV}$, equal to the momentum itself, the cutoff still leaves a visible error of $13\%$: a regulator must be far from the scales of the problem.

## Power divergences and symmetries

**Quadratic divergence.** The tadpole integral $\int\dd^4\ell/(\ell^2 + \Delta)$ grows as $\Lambda^2$ with a cutoff. In $d$ dimensions the same three steps give

$$
\int\frac{\dd^d\ell}{(2\pi)^d}\frac{1}{\ell^2 + \Delta} = \frac{\Gamma(1 - \frac d2)}{(4\pi)^{d/2}}\,\Delta^{d/2-1} \;\longrightarrow\; -\frac{\Delta}{16\pi^2}\left[\frac{1}{\bar\varepsilon} + 1 + \ln\frac{\mu^2}{\Delta}\right],
$$

where a factor $\mu^{2\varepsilon}$ has been included on the right. The integral converges only for $d < 2$, and the value near $d = 4$ is an *analytic continuation*. No term like $\Lambda^2$ appears, and the result is negative although the integrand is positive. Only logarithmic divergences show up as poles at $d = 4$.

**Gauge invariance.** Vacuum polarization at zero momentum must vanish, or the photon acquires a mass. Up to factors, it is $\int\dd^d\ell\,\big[(1 - \frac2d)\ell^2 + m^2\big]/(\ell^2 + m^2)^2$ in Euclidean form. In dimensional regularization this is exactly zero. With $d = 4$ and a cutoff, the integral over $u = \ell^2$ is instead

$$
\int_0^{\Lambda^2}\frac{u\,(\frac u2 + m^2)}{(u + m^2)^2}\,\dd u = \frac{\Lambda^4}{2(\Lambda^2 + m^2)} \approx \frac{\Lambda^2}{2} .
$$

Restoring the factors, $\Pi^{\mu\nu}(0) \approx -g^{\mu\nu}\alpha\Lambda^2/2\pi$. For $\Lambda = 1\unit{GeV}$ this is a spurious term of size $(34\unit{MeV})^2$ in the photon's squared mass. The cutoff has broken the symmetry. Pauli–Villars keeps the gauge invariance of quantum electrodynamics but in general not that of non-abelian theories. Dimensional regularization keeps both, which is the main reason for its use. Its weak point is $\gamma^5$ and the tensor $\epsilon^{\mu\nu\rho\sigma}$, which are tied to four dimensions, so that theories with chiral couplings need extra care.

## Checks

- **Dimensions.** $I$ is a pure number in four dimensions, and logarithms contain only ratios of squared masses. This is why $\mu$ cannot be avoided.
- **Direct integration.** Numerical integration over $k$ at $P = 0$ with $\Lambda = 1\unit{GeV}$ gives $3.041$, as in the table.
- **A finite integral.** $\int\frac{\dd^4\ell}{(2\pi)^4}(\ell^2 + \Delta)^{-3}$ converges, and all three regulators give $1/(32\pi^2\Delta)$ when removed.

## Common mistakes and limits

- **Comparing regulated quantities from different schemes.** $\ln\Lambda^2$ corresponds to $1/\bar\varepsilon + \ln\mu^2 + 1$ in this integral, but the constant changes from one integral to another.
- **Setting $\varepsilon = 0$ too early.** A term $\varepsilon$ in the numerator multiplied by a pole $1/\varepsilon$ leaves a finite contribution.
- **Reading $\mu$ as a cutoff.** Momenta above $\mu$ are not removed. It is a unit of mass, and physical results do not depend on it.
- **Shifting the variable under a cutoff.** The region $|k| < \Lambda$ is not the region $|k + xP| < \Lambda$. For a logarithmic divergence the error vanishes as $\Lambda \to \infty$. For stronger divergences it need not.
- **Infrared divergences.** Those at small momentum have another origin, massless particles. Dimensional regularization can handle them too, but a momentum cutoff at the top does not.

## Connections

The page completes the calculation of [one-loop QED corrections](../quantum-electrodynamics/one-loop-qed-corrections.md) and explains the dependence on $\Lambda$ found for the tadpole on the [Feynman diagrams](../interactions/feynman-diagrams.md) page. The constant, momentum-independent form of the divergences is what allows *counterterms* to cancel them. A regulator that keeps gauge symmetry and works without perturbation theory, a lattice of spacetime points, is the basis of *lattice QCD*.
