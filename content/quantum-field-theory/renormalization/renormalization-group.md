---
id: quantum-field-theory/renormalization/renormalization-group
title: Renormalization group
summary: Description of how couplings change with the energy scale, as a flow in theory space.
prerequisites: [quantum-field-theory/renormalization/renormalizability]
tags: [quantum-field-theory, renormalization, renormalization-group, running-coupling, fixed-points]
aliases: [gruppo di rinormalizzazione]
references:
  - title: Renormalization group
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Renormalization_group
    license: CC-BY-SA-4.0
    note: "Dates (Stueckelberg and Petermann 1953, Gell-Mann and Low 1954, Callan and Symanzik 1970, Wilson 1971); relevant, irrelevant and marginal."
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 14, eqs. 203-207: running of alpha from the independence of the bare charge of mu, one-loop solution and Landau pole."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The length of a coastline depends on the ruler used to measure it. No single value is the true one, and yet the values belonging to different rulers are related by a definite rule. The strength of an interaction is similar. The [counterterms](counterterms.md) page showed that a coupling must be defined at some scale, and that the choice is free. The **renormalization group** is the rule that connects the choices. It states how the couplings must change with the scale so that the physics stays the same. The picture to keep in mind is a map whose points are theories, each with its values of the couplings. Changing the scale at which we look moves the point, and the paths form a flow.

The idea appeared in quantum electrodynamics in the work of Ernst Stueckelberg and André Petermann (1953) and of Murray Gell-Mann and Francis Low (1954). Curtis Callan and Kurt Symanzik gave it a practical form in 1970, and from 1971 Kenneth Wilson turned it into a picture of successive elimination of short distances.

Natural units $\hbar = c = 1$ are used.

## The flow equation

Take $\phi^4$ theory in $d = 4 - 2\varepsilon$ dimensions with the $\overline{\text{MS}}$ scheme, in which $\lambda$ depends on the arbitrary mass $\mu$. The bare coupling $\lambda_0$ is a fixed parameter of the Lagrangian and knows nothing of $\mu$. With the one-loop counterterm $\delta_\lambda$, and $Z = 1$ at this order,

$$
\lambda_0 = \mu^{2\varepsilon}\left(\lambda + \frac{a\lambda^2}{\varepsilon} + \cdots\right), \qquad a = \frac{3}{32\pi^2} .
$$

(The constants that distinguish $1/\bar\varepsilon$ from $1/\varepsilon$ only rescale $\mu$.) Define the **beta function** $\beta = \mu\,\dd\lambda/\dd\mu$ and differentiate with $\lambda_0$ fixed:

$$
0 = 2\varepsilon\left(\lambda + \frac{a\lambda^2}{\varepsilon}\right) + \beta\left(1 + \frac{2a\lambda}{\varepsilon}\right).
$$

Solve for $\beta$ and expand in $\lambda$:

$$
\beta = -2\varepsilon\lambda\left(1 + \frac{a\lambda}\varepsilon\right)\left(1 - \frac{2a\lambda}\varepsilon + \cdots\right) = -2\varepsilon\lambda + 2a\lambda^2 + O(\lambda^3) .
$$

The poles have cancelled, and the limit $\varepsilon \to 0$ exists:

$$
\mu\frac{\dd\lambda}{\dd\mu} = \beta(\lambda) = \frac{3\lambda^2}{16\pi^2} + O(\lambda^3) .
$$

The scale enters only through the derivative. A shift of $\ln\mu$ followed by another is a single shift, which is the "group" in the name.

## The Callan–Symanzik equation

Correlation functions carry one more piece of information, the normalization of the field. Bare and renormalized fields are related by $\phi_0 = \sqrt Z\,\phi$, so the $n$-point functions satisfy $G_0^{(n)} = Z^{n/2}G^{(n)}$. The left side does not depend on $\mu$. Differentiate, and define the **anomalous dimension** $\gamma = \frac12\,\mu\,\dd\ln Z/\dd\mu$. For a massless theory,

$$
\left[\mu\frac{\partial}{\partial\mu} + \beta(\lambda)\frac{\partial}{\partial\lambda} + n\gamma(\lambda)\right]G^{(n)}(p_i;\mu,\lambda) = 0 .
$$

A change of $\mu$ is compensated by a change of $\lambda$ and of the field normalization. With a mass, there is a further term for the running of $m$.

**Solution for a physical quantity.** Let $R$ be a dimensionless observable that depends on one energy $Q$, with masses negligible. It can be a function of $Q/\mu$ and $\lambda$ only, and has no $\gamma$ term. Because $R$ does not change along the flow, we may evaluate it at $\mu = Q$:

$$
R\left(\frac Q\mu, \lambda(\mu)\right) = R\big(1, \bar\lambda(Q)\big) .
$$

Here $\bar\lambda(Q)$ is the **running coupling**, the solution of the flow equation that starts from $\lambda(\mu)$. All dependence on energy has moved into the coupling.

## Why it is useful: large logarithms

Separate variables in $\dd\lambda/\lambda^2 = \frac{3}{16\pi^2}\,\dd\ln\mu$ and integrate from $\mu_0$ to $Q$:

$$
\bar\lambda(Q) = \frac{\lambda_1}{1 - \frac{3\lambda_1}{16\pi^2}\ln(Q/\mu_0)}, \qquad \lambda_1 = \lambda(\mu_0) .
$$

Expanding gives $\lambda_1 + \lambda_1b\,\ln(Q/\mu_0) + \lambda_1b^2\ln^2(Q/\mu_0) + \cdots$ with $b = 3\lambda_1/16\pi^2$. The term with $\ln^k$ comes from diagrams with $k$ loops. If the logarithm is large, no fixed order is reliable even when $\lambda_1$ is small. The flow equation, computed from one loop, sums the leading power of the logarithm from every order.

![Left: a coupling equal to 5 at the reference scale; the solution of the flow, solid, reaches 14.5 at a thousand times that scale, against 10.4 with two logarithms, dashed, and 8.3 with one, dotted. Right: flow of the couplings of phi to the fourth and phi to the sixth as the cutoff is lowered; trajectories from different starting points, thin, join one common line, thick, which leads slowly to the free massless theory, the dot at the origin](../../../figures/quantum-field-theory/renormalization/running-and-flow.svg)

## Wilson's picture: theory space

Wilson took the cutoff $\Lambda$ seriously, as the largest momentum present. In the Euclidean functional integral, integrate over the field components with momentum between $\Lambda e^{-\dd t}$ and $\Lambda$. What remains is a theory with a slightly lower cutoff and a modified action. Repeating the step gives a flow in $t = \ln(\Lambda_\text{initial}/\Lambda)$, in the space of *all* couplings.

Consider a potential $V(\phi)$ and keep only the one-loop effect of the shell. The Gaussian integral over each mode of momentum $k$ adds $\frac12\ln(k^2 + V'')$ to the action. The shell has momentum-space volume $2\pi^2\Lambda^4\,\dd t/(2\pi)^4$, so

$$
\frac{\dd V}{\dd t} = \frac{\Lambda^4}{16\pi^2}\ln\left(\Lambda^2 + V''\right) .
$$

Insert $V = \frac12m^2\phi^2 + \frac{\lambda}{4!}\phi^4 + \frac{g_6}{6!}\phi^6$, and use the dimensionless couplings $r = m^2/\Lambda^2$, $u = \lambda$ and $g = g_6\Lambda^2$. The change of units adds the dimension of each coupling times the coupling. Expanding the logarithm in powers of $\phi$, and in $r$ to lowest order, one finds in four dimensions

$$
\frac{\dd r}{\dd t} = 2r + \frac{u}{16\pi^2}, \qquad
\frac{\dd u}{\dd t} = \frac{g - 3u^2}{16\pi^2}, \qquad
\frac{\dd g}{\dd t} = -2g + \frac{30u^3 - 15ug}{16\pi^2} .
$$

The coefficient of $u^2$ agrees with $\beta$, since $t$ runs opposite to $\ln\mu$. Near the free theory each coupling behaves according to its dimension:

- **relevant**, dimension positive: $r$ grows as $e^{2t}$ toward low energy;
- **irrelevant**, dimension negative: $g$ dies away as $e^{-2t}$;
- **marginal**, dimension zero: $u$ changes slowly, through loops alone.

After a short transient $g$ is no longer free. It follows $u$ on a common line, near $g = 15u^3/16\pi^2$ for small $u$, whatever its starting value. The right panel of the figure shows this. It is the physical content of *renormalizability*: at energies far below the cutoff, the theory remembers only its relevant and marginal couplings.

A **fixed point** is a theory where the flow stops, $\beta = 0$. There the physics looks the same at every scale. In $d < 4$ the equation for $u$ gains a term $(4-d)u$ and has a second zero at $u^* = 16\pi^2(4-d)/3$, which governs critical phenomena.

## Worked examples

**A scalar coupling.** Let $\lambda = 1$ at $1\unit{GeV}$. The coefficient $3/16\pi^2$ is $0.0190$. At $1\unit{TeV}$, $\ln(Q/\mu_0) = 6.908$ and

$$
\bar\lambda = \frac{1}{1 - 0.0190\times6.908} = 1.151 .
$$

The formula diverges at $\ln(Q/\mu_0) = 16\pi^2/3 = 52.6$, that is $Q = 7\times10^{22}\unit{GeV}$. This is a **Landau pole**. The coupling is large well before it, so the one-loop equation stops being valid there.

**The electric charge.** In QED $e_0 = \mu^\varepsilon Z_3^{-1/2}e$ with $Z_3 = 1 - \frac{\alpha}{3\pi\varepsilon}$. So $\alpha_0 = \mu^{2\varepsilon}\left(\alpha + \frac{\alpha^2}{3\pi\varepsilon}\right)$, and the same steps with $a = \frac1{3\pi}$ give

$$
\mu\frac{\dd\alpha}{\dd\mu} = \frac{2\alpha^2}{3\pi}, \qquad \frac{1}{\alpha(Q_2)} = \frac{1}{\alpha(Q_1)} - \frac{2}{3\pi}\ln\frac{Q_2}{Q_1} .
$$

From $1\unit{GeV}$ to the Z mass, $91.19\unit{GeV}$, the electron loop lowers $1/\alpha$ by $0.2122\times4.513 = 0.958$. The complete one-loop integral of the [QED page](../quantum-electrodynamics/one-loop-qed-corrections.md) gives $135.60$ and $134.65$ at the two energies, a difference of $0.958$.

## Checks

- **Independence of $\mu$.** For energies far above $m$, the one-loop amplitude is $\mathcal M = -\lambda - \frac{\lambda^2}{32\pi^2}\left[\ln\frac{-s}{\mu^2} + \ln\frac{-t}{\mu^2} + \ln\frac{-u}{\mu^2} - 6\right]$, with $s$, $t$, $u$ the usual kinematic variables. The explicit $\mu$-derivative is $+\frac{6\lambda^2}{32\pi^2}$, and $\beta\,\partial\mathcal M/\partial\lambda = -\frac{3\lambda^2}{16\pi^2}$. They cancel at order $\lambda^2$.
- **Dimensions.** $\lambda$, $\beta$ and $\gamma$ are pure numbers.
- **Limit.** For $\lambda \to 0$ the coupling stops running: a free theory is a fixed point.

## Common mistakes and limits

- **Saying that $\mu$ is a physical energy.** It is a label. Setting $\mu \approx Q$ is a choice that keeps logarithms small.
- **Expecting truncated results to be independent of $\mu$.** The dependence cancels only up to the order computed. What remains is often used to estimate the neglected terms.
- **Taking "group" literally in Wilson's version.** Eliminated modes cannot be recovered, so the steps form a semigroup.
- **Ignoring thresholds.** In the $\overline{\text{MS}}$ scheme a heavy particle keeps contributing to $\beta$ below its mass, where it should have no effect. It must be removed from the theory by hand at that scale.
- **Trusting the shell equation in detail.** It neglects changes of the terms with derivatives. The correction to $\frac12\partial_\mu\phi\,\partial^\mu\phi$ itself first appears at two loops, but terms such as $\phi^2\partial_\mu\phi\,\partial^\mu\phi$ arise already at one.

## Connections

The flow follows from the [counterterms](counterterms.md), and gives the classes of [renormalizability](renormalizability.md) a physical meaning. The functions themselves are computed on the page *beta functions*. A negative one leads to *asymptotic freedom*. Theories at a fixed point are studied in *conformal field theory*, and integrating out heavy particles in *effective field theories*. In statistical mechanics the same method explains the universality of critical exponents.
