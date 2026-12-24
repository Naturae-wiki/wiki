---
id: quantum-field-theory/canonical-quantization/feynman-propagator
title: Feynman propagator
summary: Vacuum expectation value of the time-ordered product of two fields, the basic building block of perturbation theory.
prerequisites: [quantum-field-theory/canonical-quantization/causality-and-microcausality]
tags: [quantum-field-theory, canonical-quantization, propagator, time-ordering, green-functions]
aliases: [propagatore di Feynman]
references:
  - title: Propagator
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Propagator
    license: CC-BY-SA-4.0
    note: "Definition as a time-ordered vacuum expectation value, contour under the left and over the right pole, Feynman 1948, non-zero value outside the light cone."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A disturbance of a quantum field made at one event is felt at another. When interactions are added to a field theory, every calculation is assembled from one elementary piece: the amplitude that connects two events through the free field, with the earlier event always acting first. This piece is the **Feynman propagator**. If $x$ is later than $y$, it is the amplitude for a quantum created at $y$ to be found at $x$; if $y$ is later than $x$, the roles are exchanged. The picture to keep in mind is a line joining two points of spacetime with no arrow on it, because the time ordering decides which end is the source.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used, as on the pages on the [free scalar field](free-scalar-field.md) and on [microcausality](causality-and-microcausality.md). Events are $x = (x^0, \vec x)$ and $y$, their separation is $z = x - y$, and $\omega_{\vec p} = \sqrt{|\vec p|^2 + m^2}$.

## Definition

The **time-ordered product** of two scalar fields places the later one on the left:

$$
T\,\phi(x)\phi(y) = \theta(x^0 - y^0)\,\phi(x)\phi(y) + \theta(y^0 - x^0)\,\phi(y)\phi(x) ,
$$

where $\theta(t)$ is 1 for $t > 0$ and 0 for $t < 0$. The Feynman propagator of the free real field of mass $m$ is its expectation value in the vacuum $|0\rangle$:

$$
D_F(x - y) = \langle 0|T\,\phi(x)\phi(y)|0\rangle = \theta(z^0)\,D(z) + \theta(-z^0)\,D(-z), \qquad D(z) = \int\frac{\dd^3p}{(2\pi)^3}\frac{1}{2\omega_{\vec p}}\,e^{-ip\cdot z} .
$$

Here $D(x - y) = \langle 0|\phi(x)\phi(y)|0\rangle$ is the correlation function of the prerequisite page, with $p\cdot z = \omega_{\vec p}z^0 - \vec p\cdot\vec z$. The result derived below is that the two terms combine into one integral over all four components of $p$, now independent:

$$
D_F(z) = \int\frac{\dd^4p}{(2\pi)^4}\,\frac{i}{p^2 - m^2 + i\epsilon}\,e^{-ip\cdot z}, \qquad p^2 = (p^0)^2 - |\vec p|^2 ,
$$

with the limit $\epsilon \to 0^+$ taken after the integral. The factor $i/(p^2 - m^2 + i\epsilon)$ is the propagator in momentum space. Some books leave out the $i$ in the numerator, or use the opposite metric; the convention here is the one in which $D_F$ is exactly the expectation value above.

**Is the definition the same in every frame?** The time order of two events is the same for all observers if their separation is timelike or lightlike. If it is spacelike the order can be reversed by a boost, but there the fields commute, $D(z) = D(-z)$, and both orderings give the same number. Microcausality is what makes time ordering a Lorentz-invariant operation.

## Derivation of the momentum integral

For fixed $\vec p$, consider the integral over $p^0$ alone. The denominator is $(p^0)^2 - \omega_{\vec p}^2 + i\epsilon$, which vanishes at $p^0 = \pm(\omega_{\vec p} - i\epsilon')$ with $\epsilon' = \epsilon/2\omega_{\vec p}$, to first order in $\epsilon$. One pole lies just below the positive real axis and the other just above the negative real axis. The [residue theorem](../../analysis/complex-analysis/residue-theorem.md) applies once the contour is closed by a large arc on which $e^{-ip^0z^0}$ is small.

**Case $z^0 > 0$.** The exponential decays for $\operatorname{Im}p^0 < 0$, so the arc goes through the lower half-plane and the contour runs clockwise around the pole at $+\omega_{\vec p}$. Near it the denominator is $(p^0 - \omega_{\vec p})\,2\omega_{\vec p}$, and

$$
\int\frac{\dd p^0}{2\pi}\frac{i\,e^{-ip^0z^0}}{(p^0)^2 - \omega_{\vec p}^2 + i\epsilon} = \frac{1}{2\pi}\,(-2\pi i)\,\frac{i\,e^{-i\omega_{\vec p}z^0}}{2\omega_{\vec p}} = \frac{e^{-i\omega_{\vec p}z^0}}{2\omega_{\vec p}} .
$$

**Case $z^0 < 0$.** The arc goes through the upper half-plane, counterclockwise around $-\omega_{\vec p}$, where the denominator is $-2\omega_{\vec p}(p^0 + \omega_{\vec p})$. The result is $\frac{1}{2\pi}(2\pi i)\,\frac{i\,e^{i\omega_{\vec p}z^0}}{-2\omega_{\vec p}} = \frac{e^{i\omega_{\vec p}z^0}}{2\omega_{\vec p}}$.

Both cases are contained in $e^{-i\omega_{\vec p}|z^0|}/2\omega_{\vec p}$. Now multiply by $e^{i\vec p\cdot\vec z}$ and integrate over $\vec p$. For $z^0 > 0$ this is $D(z)$. For $z^0 < 0$ the substitution $\vec p \to -\vec p$ turns it into $D(-z)$. Together they are the time-ordered definition.

![Left: the complex plane of the energy variable, with the two poles displaced by iε off the real axis; the integral is closed below for positive time separation and above for negative. Right: size of the propagator in units of m² against the separation times m, for spacelike separation (solid, exponential decay) and timelike separation (dashed, slow decay)](../../../figures/quantum-field-theory/canonical-quantization/feynman-propagator-contour.svg)

## A Green's function

The propagator solves the Klein–Gordon equation with a point source. Applying $\partial_\mu\partial^\mu + m^2$ under the integral multiplies the integrand by $-p^2 + m^2$, which cancels the denominator:

$$
(\partial_\mu\partial^\mu + m^2)\,D_F(x - y) = -i\,\delta^4(x - y) .
$$

It is therefore a [Green's function](../../differential-equations/greens-functions/greens-functions-for-differential-operators.md), up to the factor $-i$. The equation alone does not determine it, because solutions of the homogeneous equation can be added. The placement of the poles is the missing boundary condition. If both poles are moved below the real axis, one obtains the [retarded function](../../differential-equations/greens-functions/retarded-and-advanced-greens-functions.md) $D_R(z) = \theta(z^0)\,[D(z) - D(-z)]$, which vanishes before the source acts. The two are related by $D_F(z) = D_R(z) + D(-z)$, as one sees by inserting $\theta(-z^0) = 1 - \theta(z^0)$ in the definition. The Feynman choice carries positive frequencies forward in time and negative frequencies backward.

## Position space and a worked example

At spacelike separation $D_F = D$, so with $r = \sqrt{-z^2}$ the result of the prerequisite page applies. For timelike separation, with $\tau = \sqrt{z^2}$, the $i\epsilon$ tells us to continue $r \to i\tau$, and the [Bessel function](../../differential-equations/special-functions/bessel-functions.md) $K_1$ becomes a Hankel function:

$$
D_F = \frac{m}{4\pi^2r}\,K_1(mr) \quad (z^2 < 0), \qquad D_F = \frac{im}{8\pi\tau}\,H_1^{(2)}(m\tau) \quad (z^2 > 0) .
$$

For $mr \gg 1$ the first falls as $e^{-mr}$. For $m\tau \gg 1$ the second oscillates as $e^{-im\tau}$, the phase of a particle at rest, and its size decreases only as $\tau^{-3/2}$. On the light cone itself $D_F$ is singular.

**Numbers for the neutral pion.** With $m = 135.0\unit{MeV}$, the natural length is $1/m = 1.46\unit{fm}$.

| separation | spacelike, $\lvert D_F\rvert$ | timelike, $\lvert D_F\rvert$ |
|---|---|---|
| $1.00\unit{fm}$ | $1.88\times10^{-2}\unit{fm^{-2}}$ | $3.19\times10^{-2}\unit{fm^{-2}}$ |
| $5.00\unit{fm}$ | $8.46\times10^{-5}\unit{fm^{-2}}$ | $2.38\times10^{-3}\unit{fm^{-2}}$ |

The timelike column refers to proper times of $3.34\times10^{-24}\unit{s}$ and $1.67\times10^{-23}\unit{s}$, that is $1.00$ and $5.00\unit{fm}/c$. At $5.00\unit{fm}$ the amplitude inside the cone is 28 times the one outside, although neither is zero.

In momentum space, take a line that carries no energy and a momentum of $100.0\unit{MeV}$. Then $p^2 = -1.000\times10^4\unit{MeV^2}$ and the propagator is $i/(p^2 - m^2) = -i/(28225\unit{MeV^2}) = -3.54\times10^{-5}\,i\unit{MeV^{-2}}$. No real particle has $p^2 < 0$. A line of this kind is called **off shell** or virtual, and the closer $p^2$ comes to $m^2$, the larger the propagator is.

## Checks

- **Dimensions.** Each field has mass dimension 1, so $D_F$ must have dimension 2. The integral gives $4 - 2 = 2$.
- **Massless limit.** As $m \to 0$, $K_1(mr) \to 1/(mr)$ and $D_F \to 1/(4\pi^2r^2)$, that is $-1/[4\pi^2(z^2 - i\epsilon)]$ for any separation.
- **Static limit.** Integrating over $z^0$ sets $p^0 = 0$ and leaves $-i\int\frac{\dd^3p}{(2\pi)^3}\frac{e^{i\vec p\cdot\vec z}}{|\vec p|^2 + m^2} = -\frac{i}{4\pi|\vec z|}e^{-m|\vec z|}$. This is the Yukawa form: the exchange of a quantum of mass $m$ acts over a range of about $1/m$.
- **Symmetry.** $D_F(z) = D_F(-z)$, as expected for commuting fields under time ordering.

## Common mistakes

- **Confusing $D_F$ with the commutator.** The commutator vanishes at spacelike separation and governs signals. $D_F$ does not vanish there; it is an amplitude inside a calculation and not a response to a source controlled by an experimenter.
- **Treating $i\epsilon$ as decoration.** Without it the integral is ill defined, and each way of passing the two poles gives a different function.
- **Setting $p^0 = \omega_{\vec p}$ inside the four-dimensional integral.** There $p^0$ is an integration variable. Only the residue puts it on shell.
- **Forgetting that this is the free propagator.** With interactions, the time-ordered two-point function has the same definition but a different value, and the pole shifts to the physical mass.
- **Evaluating at $z = 0$.** $D_F(0)$ is infinite. This divergence reappears in loop diagrams and has to be handled by *regularization*.

## Connections

The propagator combines the mode expansion of the [free scalar field](free-scalar-field.md) with [microcausality](causality-and-microcausality.md), and extends to field theory the [propagators](../../differential-equations/greens-functions/propagators.md) of evolution equations. The next pages use it constantly. The *Interaction picture in field theory* shows why time-ordered products of free fields appear, *Wick's theorem* reduces every such product to factors of $D_F$, and in *Feynman diagrams* each line stands for one factor of $D_F$. Fermion and photon fields have propagators built in the same way, with the same denominator and a numerator that depends on the spin; for fermions, time ordering includes a minus sign for the exchange.
