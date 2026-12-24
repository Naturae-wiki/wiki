---
id: quantum-field-theory/renormalization/counterterms
title: Counterterms
summary: Terms added to the Lagrangian to cancel divergences and absorb them into the redefinition of parameters.
prerequisites: [quantum-field-theory/renormalization/regularization]
tags: [quantum-field-theory, renormalization, counterterms, bare-parameters, renormalization-scheme]
aliases: [controtermini, teoria perturbativa rinormalizzata]
references:
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 14, eqs. 187-204: bare and physical QED Lagrangians, counterterm Lagrangian, one-loop poles of Z1, Z2, Z3 and Zm, and Z1 = Z2."
  - title: Renormalization
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Renormalization
    license: CC-BY-SA-4.0
    note: "Split of the bare Lagrangian into renormalized part and counterterms, on-shell and minimal-subtraction schemes, role of the renormalization point."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A spring hangs from the ceiling with a pan attached. To weigh something you first set the scale to zero with the empty pan in place. Nobody asks for the reading that the spring would give without any pan, because nobody can use the instrument in that state. The parameters in a Lagrangian are in the same position. The mass $m_0$ and coupling $\lambda_0$ written there belong to a particle without its cloud of quantum fluctuations, and no experiment sees such a particle. What is measured is the sum of the parameter and the loop corrections. **Counterterms** are the zero setting: they shift the Lagrangian parameters by amounts chosen so that the total equals the measured value. The divergent part of every loop is absorbed in these shifts, and what remains is finite and predictive.

Natural units and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used. Divergent integrals are [regularized](regularization.md), so that every expression below is finite.

## Splitting the Lagrangian

Take the scalar theory written in **bare** quantities, marked by the index 0:

$$
\mathcal L = \tfrac12\partial_\mu\phi_0\,\partial^\mu\phi_0 - \tfrac12m_0^2\phi_0^2 - \frac{\lambda_0}{4!}\phi_0^4 .
$$

Define a rescaled field by $\phi_0 = \sqrt Z\,\phi$ and introduce a **renormalized** mass $m$ and coupling $\lambda$, whose exact meaning is fixed later. Set

$$
\delta_Z = Z - 1, \qquad \delta_m = Zm_0^2 - m^2, \qquad \delta_\lambda = Z^2\lambda_0 - \lambda .
$$

The same Lagrangian, without any change, now reads

$$
\mathcal L = \underbrace{\tfrac12\partial_\mu\phi\,\partial^\mu\phi - \tfrac12m^2\phi^2 - \frac{\lambda}{4!}\phi^4}_{\text{renormalized}} + \underbrace{\tfrac12\delta_Z\,\partial_\mu\phi\,\partial^\mu\phi - \tfrac12\delta_m\phi^2 - \frac{\delta_\lambda}{4!}\phi^4}_{\text{counterterms}} .
$$

The first part supplies the usual propagator $i/(p^2 - m^2 + i\epsilon)$ and vertex $-i\lambda$. The counterterms are treated as further interactions, with their own vertices:

- a two-line vertex $i(p^2\delta_Z - \delta_m)$;
- a four-line vertex $-i\delta_\lambda$.

The $\delta$'s are series in $\lambda$ that begin at order $\lambda$ or $\lambda^2$. This arrangement is called **renormalized perturbation theory**. It expands in the measured coupling rather than in the unknown $\lambda_0$.

## Renormalization conditions

Three unknown counterterms need three conditions. They define what $m$, $\lambda$ and the normalization of $\phi$ mean. In the **on-shell scheme**:

1. the exact propagator has its pole at $p^2 = m^2$, so $m$ is the measured mass;
2. the residue of the pole is $i$, so external lines need no extra factor in the [LSZ formula](../interactions/lsz-reduction-formula.md);
3. the scattering amplitude $\mathcal M$ is $-\lambda$ at threshold, $s = 4m^2$ and $t = u = 0$, where $s = (p_1 + p_2)^2$, $t = (p_1 - p_3)^2$ and $u = (p_1 - p_4)^2$ for incoming four-momenta $p_1$, $p_2$ and outgoing $p_3$, $p_4$.

Another choice is **minimal subtraction**. In dimensional regularization the counterterms contain just the pole $1/\varepsilon$, or in the $\overline{\text{MS}}$ scheme the combination $1/\bar\varepsilon = 1/\varepsilon - \gamma_\text{E} + \ln4\pi$. The parameters then are not directly measured quantities and depend on the mass scale $\mu$. Schemes differ by finite amounts, and each is a consistent way of labelling the same theories.

## One loop: mass and field

Summing repeated insertions as a geometric series gives the propagator $i/(p^2 - m^2 - \Sigma + p^2\delta_Z - \delta_m)$. Here $-i\Sigma$ is the sum of the loop diagrams that cannot be split by cutting one line. The tadpole computed on the [Feynman diagrams](../interactions/feynman-diagrams.md) page does not depend on $p$. Conditions 1 and 2 therefore give

$$
\delta_m = -\Sigma = -\frac{\lambda}{32\pi^2}\left[\Lambda^2 - m^2\ln\left(1 + \frac{\Lambda^2}{m^2}\right)\right], \qquad \delta_Z = 0
$$

with a cutoff, and $\delta_m = \frac{\lambda m^2}{32\pi^2}\left[\frac1{\bar\varepsilon} + 1 + \ln\frac{\mu^2}{m^2}\right]$ in dimensional regularization. The two expressions have opposite signs. Neither is observable. A nonzero $\delta_Z$ first appears at order $\lambda^2$, where the sunset diagram depends on $p$.

## One loop: the coupling

Two vertices can be joined by two lines in three ways, or *channels*, in which the momentum squared flowing through the loop is $s$, $t$ or $u$. The $s$ channel gives

$$
\frac{(-i\lambda)^2}{2}\int\frac{\dd^4k}{(2\pi)^4}\frac{i}{k^2 - m^2 + i\epsilon}\,\frac{i}{(k+p)^2 - m^2 + i\epsilon} = \frac{i\lambda^2}{2}\,I(s) ,
$$

where $p^2 = s$, the factor $\frac12$ is the symmetry factor, and the rotation to Euclidean momentum contributes the $i$. $I$ is the integral of the previous page with $P^2 = -s$:

$$
I(s) = \frac{1}{16\pi^2}\int_0^1\dd x\left[\frac{1}{\bar\varepsilon} + \ln\frac{\mu^2}{\Delta(s)}\right], \qquad \Delta(s) = m^2 - x(1-x)s - i\epsilon .
$$

Adding the lowest-order vertex and the counterterm,

$$
\mathcal M = -\lambda + \frac{\lambda^2}{2}\left[I(s) + I(t) + I(u)\right] - \delta_\lambda .
$$

Condition 3 fixes $\delta_\lambda = \frac{\lambda^2}{2}[I(4m^2) + 2I(0)]$, whose divergent part is $\frac{3\lambda^2}{32\pi^2}\frac{1}{\bar\varepsilon}$. In the amplitude the poles cancel and so does $\mu$:

$$
\mathcal M = -\lambda - \frac{\lambda^2}{32\pi^2}\int_0^1\dd x\left[\ln\frac{\Delta(s)}{\Delta(4m^2)} + \ln\frac{\Delta(t)}{m^2} + \ln\frac{\Delta(u)}{m^2}\right].
$$

One number is taken from experiment. The dependence on energy and angle is a prediction.

**Why this can work.** A counterterm is a polynomial in the momenta, because it comes from a term of the Lagrangian with fields and derivatives at one point. The divergence must have the same form. It does: differentiating $I$ with respect to the external momentum adds a power of $k$ to the denominator and makes the integral converge, so the divergent part is a constant. In general enough derivatives remove any one-loop divergence, and its coefficient is a polynomial. Divergences come from short distances, and look local. At higher order, the lower-order counterterms must first be inserted inside the loops. After that the remaining overall divergence is again a polynomial.

![Left: the divergent loop in the self-energy is combined with a mass counterterm, drawn as a crossed circle, and the loop in scattering with a coupling counterterm; each sum is finite. Right: with the renormalized coupling fixed at 1, the bare coupling, dashed, rises from 1.035 to 1.166 as the cutoff goes from 1 GeV to 1 TeV, while the amplitude with its sign reversed, solid, stays at 1.013](../../../figures/quantum-field-theory/renormalization/counterterm-cancellation.svg)

## Worked example

Let $m = 135\unit{MeV}$, and let $\lambda = 1$ be the coupling defined at threshold. Two particles collide with total energy $\sqrt s = 600\unit{MeV}$ and scatter at $90^\circ$. Then $s = 3.6\times10^5\unit{MeV^2}$ and $t = u = -(s - 4m^2)/2 = -1.4355\times10^5\unit{MeV^2}$. The real parts of the three integrals are $2.566$, $0.799$ and $0.799$, with sum $4.165$, so

$$
\operatorname{Re}\mathcal M = -1 - \frac{4.165}{32\pi^2} = -1.01319 .
$$

Repeat the calculation with a cutoff, adjusting the bare parameters each time:

| $\Lambda$ | $\lambda_0$ | $m_0^2$ in $\unit{MeV^2}$ | $\operatorname{Re}\mathcal M$ |
|---|---|---|---|
| $1\unit{GeV}$ | 1.0351 | $1.529\times10^4$ | $-1.01321$ |
| $10\unit{GeV}$ | 1.0786 | $-2.979\times10^5$ | $-1.01319$ |
| $1000\unit{GeV}$ | 1.1661 | $-3.166\times10^9$ | $-1.01319$ |

The bare parameters move. The prediction does not. The bare squared mass even becomes negative, which is allowed because it is not the mass of anything.

## Quantum electrodynamics

The same split applies to the electron with charge $-e$. Rescale $\psi_0 = \sqrt{Z_2}\,\psi$ and $A_0^\mu = \sqrt{Z_3}\,A^\mu$, define $Z_1$ by $Z_1e = Z_2\sqrt{Z_3}\,e_0$, and write $\delta_i = Z_i - 1$ and $\delta_m = Z_2m_0 - m$. The counterterms are

$$
\mathcal L_\text{ct} = -\tfrac14\delta_3F_{\mu\nu}F^{\mu\nu} + \bar\psi(i\delta_2\not\partial - \delta_m)\psi + e\,\delta_1\,\bar\psi\not A\psi .
$$

The [one-loop results](../quantum-electrodynamics/one-loop-qed-corrections.md) in Feynman gauge require the divergent parts

$$
\delta_3 = -\frac{\alpha}{3\pi}\frac1{\bar\varepsilon}, \qquad \delta_1 = \delta_2 = -\frac{\alpha}{4\pi}\frac1{\bar\varepsilon}, \qquad \delta_m = -\frac{\alpha}{\pi}\frac{m}{\bar\varepsilon} .
$$

For instance, the divergent part of the self-energy is $\frac{\alpha}{4\pi}(4m - \not p)/\bar\varepsilon$, and $\delta_2\not p - \delta_m$ cancels it in $\not p - m - \Sigma$. The Ward identity makes $Z_1 = Z_2$ to all orders in the on-shell and $\overline{\text{MS}}$ schemes, so $e = \sqrt{Z_3}\,e_0$. The factor $Z_3$ belongs to the photon and is common to all charged particles. No term $A_\mu A^\mu$ is needed, provided the regulator respects gauge invariance.

## Checks

- **Dimensions.** $\delta_\lambda$ and $\delta_Z$ are pure numbers in four dimensions, and in the scalar theory $\delta_m$ is a squared mass.
- **Conservation of probability.** For $s > 4m^2$, $\Delta(s)$ is negative on an interval of $x$ of length $v = \sqrt{1 - 4m^2/s}$, which gives $\operatorname{Im}\mathcal M = \lambda^2v/32\pi$. This equals what the unitarity of the S-matrix requires from the lowest-order scattering rate. No counterterm touches it, since the $\delta$'s are real. In the example it is $0.00888$.
- **Change of scheme.** With $\mu = m$, comparing the amplitudes at threshold gives $\lambda_{\overline{\text{MS}}} = \lambda + \lambda^2/16\pi^2$ to this order, because $\int_0^1\ln(1-2x)^2\,\dd x = -2$. Predictions in the two schemes then differ only from order $\lambda^3$ on.

## Common mistakes and limits

- **Thinking that counterterms change the theory.** They are part of the original Lagrangian, separated for convenience.
- **Counting a contribution twice.** If $m$ is already the measured mass, the loop shift must not be added again.
- **Believing that everything can be adjusted.** Only the coefficients of terms present in the Lagrangian are free. $F_2(0)$ of the electron has no counterterm in QED and is a prediction.
- **Calling $\delta_m$ a physical energy.** It depends on the regulator. Its sensitivity to $\Lambda^2$ does pose a question if $\Lambda$ marks real new physics: the measured mass is then a small difference of large numbers.

## Connections

The method uses the integrals of [regularization](regularization.md). Whether a finite number of counterterms suffices at all orders is the question of *renormalizability*. The freedom to choose $\mu$, and the requirement that nothing measurable depends on it, lead to the *renormalization group*.
