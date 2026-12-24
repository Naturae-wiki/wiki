---
id: quantum-field-theory/renormalization/beta-functions
title: Beta functions
summary: Functions giving the rate of change of couplings with scale, determining their running.
prerequisites: [quantum-field-theory/renormalization/renormalization-group]
tags: [quantum-field-theory, renormalization, running-coupling, fixed-points, beta-function]
aliases: [funzioni beta, funzione beta]
references:
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Eqs. 203-207: bare charge independent of the scale, one-loop QED beta function 2 alpha^2/(3 pi), its solution and the Landau pole."
  - title: "The strong coupling constant: State of the art and the decade ahead"
    author: D. d'Enterria et al.
    url: https://arxiv.org/abs/2203.08271
    license: CC-BY-4.0
    note: "Checked the first two QCD coefficients, 11 - 2nf/3 and 102 - 38nf/3."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A coupling measured in a slow collision differs from the same coupling measured in a violent one. The renormalization group describes this change as a flow. The **beta function** is the velocity of that flow: it tells how fast a coupling changes when the energy scale is multiplied by a given factor. The picture to keep in mind is a small boat on a river that runs along a line. The position of the boat is the value of the coupling, time is the logarithm of the scale, and the beta function is the current at each position. The sign of the current says where the boat goes. Where the current vanishes, the boat stays.

Natural units $\hbar = c = 1$ are used, and dimensional regularization in $d = 4 - 2\varepsilon$ dimensions, as on the page on [one-loop QED](../quantum-electrodynamics/one-loop-qed-corrections.md). The beta function has nothing to do with Euler's [beta function](../../differential-equations/special-functions/gamma-and-beta-functions.md) of two variables.

## Precise statement

Let $g(\mu)$ be a dimensionless coupling defined at the renormalization scale $\mu$, an energy. Its beta function is

$$
\beta(g) = \mu\frac{\dd g}{\dd\mu} = \frac{\dd g}{\dd\ln\mu} .
$$

It is a pure number. If the couplings are defined in a way that does not refer to the masses, as in minimal subtraction, $\beta$ depends on $\mu$ only through $g$ itself: no other quantity is available to make a dimensionless ratio with $\mu$. With several couplings there is one beta function for each, $\beta_i(g_1, g_2, \dots)$, in general depending on all of them.

Given $\beta$ and one measured value $g(\mu_0)$, the coupling at any other scale follows by separating variables:

$$
\ln\frac{\mu}{\mu_0} = \int_{g(\mu_0)}^{g(\mu)}\frac{\dd g'}{\beta(g')} .
$$

The convention for the variable matters. For $\alpha = g^2/4\pi$ the chain rule gives $\beta_\alpha = \mu\,\dd\alpha/\dd\mu = g\,\beta(g)/2\pi$. Some authors differentiate with respect to $\ln\mu^2$, which halves the function.

## How a beta function is computed

The parameter in the original Lagrangian, the bare coupling, knows nothing about $\mu$. Requiring it to stay fixed gives $\beta$. The page on the [renormalization group](renormalization-group.md) did this at one loop for the interaction $-\lambda\phi^4/4!$. Here is the general rule, valid at any order.

Let $x$ stand for a coupling that carries two powers of the elementary charge or its analogue, such as $\lambda$ or $\alpha$. In $d = 4 - 2\varepsilon$ its bare value has the dimension of a mass to the power $2\varepsilon$, and minimal subtraction adds only poles:

$$
x_0 = \mu^{2\varepsilon}\left[x + \frac{A(x)}{\varepsilon} + \frac{B(x)}{\varepsilon^2} + \cdots\right].
$$

Apply $\mu\,\dd/\dd\mu$. The left side gives zero. Dividing by $\mu^{2\varepsilon}$, and with a prime for $\dd/\dd x$,

$$
0 = 2\varepsilon\left[x + \frac{A}{\varepsilon} + \cdots\right] + \beta\left[1 + \frac{A'}{\varepsilon} + \cdots\right].
$$

Since $\beta$ must be finite for $\varepsilon \to 0$, try $\beta = -2\varepsilon x + \beta_0(x)$. The terms of order $\varepsilon$ cancel. Those of order $\varepsilon^0$ give $2A + \beta_0 - 2xA' = 0$, so

$$
\beta(x) = -2\varepsilon x + 2\left(x\frac{\dd A}{\dd x} - A\right).
$$

Only the simple pole matters. The higher poles must satisfy conditions that make the remaining orders cancel. At one loop $A = ax^2$ and the result is $-2\varepsilon x + 2ax^2$.

**A scalar field.** For $\lambda\phi^4/4!$ the pole is $a = 3/32\pi^2$, and in four dimensions $\beta(\lambda) = 3\lambda^2/16\pi^2$.

**QED.** By the Ward identity the charge is changed by vacuum polarization alone. Its divergent part is $\Pi = -\alpha/(3\pi\varepsilon)$, so $\alpha_0 = \mu^{2\varepsilon}\alpha\,(1 + \alpha/3\pi\varepsilon)$ and $a = 1/3\pi$. For one fermion of unit charge

$$
\beta_\alpha = \frac{2\alpha^2}{3\pi}, \qquad \beta(e) = \frac{e^3}{12\pi^2} .
$$

A fermion of charge $Qe$ contributes $Q^2$ times this, once for each colour if it is a quark. In minimal subtraction, a particle much heavier than $\mu$ must be left out by hand.

## Solving the one-loop equation

For $\beta_\alpha = b\,\alpha^2$ we have $\dd(1/\alpha)/\dd\ln\mu = -b$, a straight line:

$$
\frac{1}{\alpha(\mu)} = \frac{1}{\alpha(\mu_0)} - b\ln\frac{\mu}{\mu_0} .
$$

If $b > 0$ the coupling grows and formally becomes infinite at a finite scale, the **Landau pole**. If $b < 0$ it falls to zero as $1/\ln\mu$. This is *asymptotic freedom*, found in non-abelian gauge theories.

The formula contains much more than one loop. Expanded in $\alpha(\mu_0)$, it is a geometric series that includes a term $\left[b\,\alpha(\mu_0)\ln(\mu/\mu_0)\right]^n$ for every $n$. These **leading logarithms** are summed by the differential equation.

## Fixed points

A value $g_*$ with $\beta(g_*) = 0$ is a **fixed point**: a coupling that starts there does not run. Near it, $\beta \approx \beta'(g_*)(g - g_*)$, and therefore

$$
g(\mu) - g_* \propto \mu^{\,\beta'(g_*)} .
$$

- If $\beta'(g_*) > 0$, the distance from $g_*$ shrinks as $\mu$ decreases. The point attracts at low energy and is called **infrared stable**.
- If $\beta'(g_*) < 0$, it shrinks as $\mu$ increases, and the point is **ultraviolet stable**.

The value $g = 0$ is always a fixed point of a theory that is free without its coupling. When $\beta'(0) = 0$ the next term decides, and the approach is logarithmic rather than a power.

![Left: three beta functions against a rescaled coupling; one is positive, one is negative, and the third is negative up to a zero at 1 and positive beyond, with arrows showing the motion towards larger scale. Right: the corresponding couplings against the logarithm of the scale; the first grows until it diverges, the second decreases slowly, and two solutions of the third join at the value 1 at low scale](../../../figures/quantum-field-theory/renormalization/beta-function-flows.svg)

The scalar theory below four dimensions gives an example. For small $\varepsilon > 0$ the two terms of $\beta(\lambda)$ cancel at

$$
\lambda_* = \frac{32\pi^2}{3}\,\varepsilon, \qquad \beta'(\lambda_*) = +2\varepsilon .
$$

This is the **Wilson–Fisher fixed point**, infrared stable once the mass has been tuned to zero. It is the basis of the calculation of critical exponents of magnets and fluids. For $d = 3.9$, that is $\varepsilon = 0.05$, $\lambda_* = 5.26$ and the expansion parameter $\lambda_*/16\pi^2$ is $0.033$. For $d = 3$ it is $0.33$, and more orders are needed for accurate results.

## Worked example: the electric charge at the Z mass

Start from $1/\alpha = 137.04$ at $\mu = m_e = 0.5110\unit{MeV}$ and go to $M_Z = 91.19\unit{GeV}$ with the electron alone. The logarithm is $\ln(M_Z/m_e) = 12.09$, and $b = 2/3\pi = 0.2122$:

$$
\frac{1}{\alpha(M_Z)} = 137.04 - 0.2122\times12.09 = 134.47 .
$$

The muon ($105.7\unit{MeV}$) adds $\ln(M_Z/m_\mu) = 6.76$ and the tau ($1.777\unit{GeV}$) adds $3.94$, once $\mu$ exceeds each mass. With the three leptons the result is $132.20$.

The full one-loop function on the one-loop page gave $134.6$ and $132.7$. The difference is $5/9\pi = 0.18$ per lepton. It is the constant $-\frac53$ that accompanies the logarithm there. The one-loop beta function predicts the coefficient of the logarithm, not the constant, which depends on how $\alpha(\mu)$ is defined.

**Speed.** While the electron alone contributes, $1/\alpha$ falls by $0.2122\times\ln10 = 0.49$ for each factor of ten in energy, about $0.36\,\%$ of its value.

**Landau pole.** With the electron alone $1/\alpha$ reaches zero at $\ln(\mu/m_e) = 137.04/0.2122 = 645.8$, that is $\mu \approx 10^{280}\unit{MeV}$. The formula fails before, when $\alpha$ is no longer small.

## What is universal

Suppose that two schemes define couplings related by $\tilde g = g + cg^3 + \cdots$, and let $\beta(g) = \beta_1g^3 + \beta_2g^5 + \cdots$. The beta function of the second coupling is $\tilde\beta = \mu\,\dd\tilde g/\dd\mu = (\dd\tilde g/\dd g)\,\beta(g)$, so

$$
\tilde\beta(\tilde g) = (1 + 3cg^2)(\beta_1g^3 + \beta_2g^5) + \cdots = \beta_1g^3 + (\beta_2 + 3c\beta_1)g^5 + \cdots .
$$

Substitute $g = \tilde g - c\tilde g^3 + \cdots$. The first term becomes $\beta_1\tilde g^3 - 3c\beta_1\tilde g^5$, and the terms with $c$ cancel:

$$
\tilde\beta(\tilde g) = \beta_1\tilde g^3 + \beta_2\tilde g^5 + O(\tilde g^7) .
$$

For a single coupling, and schemes that do not depend on masses, the first two coefficients are the same in all of them. Later ones are not. The existence of a fixed point and the slope $\beta'(g_*)$ do not change under a smooth redefinition of the coupling, but the position $g_*$ does.

## Checks

- **Dimensions.** $\lambda_0$ carries (mass)$^{2\varepsilon}$. The term $-2\varepsilon\lambda$ is this classical scaling and is present without any loop.
- **No interaction.** For $g \to 0$, $\beta \to 0$ in four dimensions: free particles have no coupling to run.
- **Two loops.** The next term in QED is $\alpha^3/2\pi^2$. At $\alpha = 1/137$ it is $0.17\,\%$ of the first, so one loop is a good approximation there.

## Common mistakes and limits

- **Reading $\beta = 0$ as "no interaction".** At a nontrivial fixed point the coupling is constant and different from zero.
- **Comparing coefficients without checking the variable.** $\beta(g)$, $\beta(g^2)$ and derivatives in $\ln\mu^2$ differ by factors of 2.
- **Trusting a zero at large coupling.** If the terms of the series that cancel are large, those left out are large too.
- **Treating $\mu$ as a measured energy.** It is a parameter of the definition. Choosing it close to the energies in the process keeps the logarithms small.

## Connections

The function is the local form of the [renormalization group](renormalization-group.md), and its coefficients come from the [counterterms](counterterms.md). A negative sign leads to *asymptotic freedom*. A theory in which all beta functions vanish has no preferred scale, which is the starting point of *conformal field theory*. The different slopes of the three couplings of the Standard Model motivate *grand unification*.
