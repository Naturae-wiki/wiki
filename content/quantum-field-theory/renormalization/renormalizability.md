---
id: quantum-field-theory/renormalization/renormalizability
title: Renormalizability
summary: Criterion, based on power counting, for when a theory needs only a finite number of counterterms.
prerequisites: [quantum-field-theory/renormalization/counterterms]
tags: [quantum-field-theory, renormalization, power-counting, degree-of-divergence, effective-field-theory]
aliases: [rinormalizzabilità, conteggio delle potenze]
references:
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 14: divergence index of QED diagrams, 4 minus photon lines minus 3/2 electron lines, and the role of dimensionless couplings."
  - title: Renormalization
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Renormalization
    license: CC-BY-SA-4.0
    note: "Definition by a finite set of counterterms; Fermi theory and gravity as non-renormalizable; their use as effective theories below a cutoff."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Counterterms](counterterms.md) absorb divergences into the parameters of the Lagrangian, and each parameter must then be measured. The method is useful if the list of parameters is short. One could fear that every new order of perturbation theory brings a new kind of divergence, with a new counterterm and a new unknown number. **Renormalizability** is the property that this does not happen: a finite number of counterterms is enough to all orders. The criterion is dimensional analysis. A coupling with the dimension of an inverse power of mass must be multiplied by powers of momentum to give a pure number, so its effects grow with momentum. In a loop, where the momentum has no upper limit, each further vertex then makes matters worse. A dimensionless coupling does not have this problem.

Natural units $\hbar = c = 1$ are used, so every quantity has a dimension that is a power of mass. The dimension of $X$ is written $[X]$; for example $[m] = 1$ and $[x] = -1$.

## Dimensions of fields and couplings

The action $S = \int\dd^dx\,\mathcal L$ is dimensionless, so in $d$ spacetime dimensions $[\mathcal L] = d$. The kinetic terms fix the fields:

- scalar, $\frac12(\partial\phi)^2$: $2 + 2[\phi] = d$, so $[\phi] = \frac{d-2}2$;
- photon, $\frac14F^2$: likewise $[A] = \frac{d-2}2$;
- Dirac field, $\bar\psi i\not\partial\psi$: $1 + 2[\psi] = d$, so $[\psi] = \frac{d-1}2$.

In four dimensions these are $1$, $1$ and $\frac32$. An interaction $g\,\mathcal O$, where the operator $\mathcal O$ is a product of fields and derivatives, has $[g] = d - [\mathcal O]$. For $\phi^n$,

$$
[g] = d - \frac{n(d-2)}2 .
$$

## The superficial degree of divergence

Consider a connected diagram of a scalar theory with a single interaction $\frac{g}{n!}\phi^n$. It has $V$ vertices, $I$ internal lines and $E$ external lines, whose propagators are removed. Let all loop momenta grow together, scaled by a factor $\Lambda$. Each of the $L$ loops contributes $\dd^dk \sim \Lambda^d$ and each propagator $\Lambda^{-2}$. The integral scales as $\Lambda^D$, with the **superficial degree of divergence**

$$
D = dL - 2I .
$$

Two counting rules eliminate $L$ and $I$. The number of loops is $L = I - V + 1$, as shown on the [Feynman diagrams](../interactions/feynman-diagrams.md) page. Each vertex has $n$ line ends, and an internal line uses two of them, so $nV = E + 2I$. Then

$$
D = (d - 2)I - dV + d = \frac{d-2}2(nV - E) - dV + d ,
$$

which can be written

$$
D = d - \frac{d-2}2E - [g]\,V .
$$

The same result follows without counting lines. The amplitude with $E$ legs has the dimension $d - \frac{d-2}2E$ of a coupling of $\phi^E$. It is made of $g^V$ times an integral, and the integral has dimension $D$ when masses are neglected.

With several interactions and other fields, the general form in four dimensions is

$$
D = 4 - E_B - \tfrac32E_F - \sum_i[g_i]\,V_i ,
$$

where $E_B$ and $E_F$ are the numbers of external bosons and fermions. It assumes that boson propagators fall as $1/k^2$ and fermion propagators as $1/k$.

If $D \ge 0$ the diagram is expected to diverge: logarithmically for $D = 0$, as $\Lambda^D$ otherwise. If $D < 0$ it converges, unless a *subdiagram* has a non-negative degree. Weinberg's theorem makes this precise: a Euclidean integral converges when $D$ is negative for the diagram and for all its subdiagrams.

## Three classes

The term $-[g]V$ decides.

- **$[g] > 0$, super-renormalizable.** $D$ falls with every vertex. Only a finite number of diagrams diverge superficially.
- **$[g] = 0$, renormalizable.** $D$ depends on the external lines alone. Infinitely many diagrams diverge, but with only a few kinds of external lines, so a finite set of counterterms suffices.
- **$[g] < 0$, non-renormalizable.** $D$ grows with every vertex. Amplitudes with any number of legs diverge at sufficiently high order, and new counterterms never stop appearing.

![Left: mass dimension of the coupling of phi to the n in d dimensions; the value is zero, thick frame, for phi cubed in six dimensions, phi to the fourth in four and phi to the sixth in three, positive for smaller n or d and negative for larger. Right: degree of divergence of two-point diagrams in four dimensions against the number of vertices, falling for phi cubed, constant at 2 for phi to the fourth and rising for phi to the sixth](../../../figures/quantum-field-theory/renormalization/power-counting.svg)

**The counterterms close.** A diagram with $D \ge 0$ needs a counterterm that is a polynomial of degree at most $D$ in the external momenta. The corresponding operator has $E$ fields and up to $D$ derivatives, so for $[g] = 0$ its dimension is at most $\frac{d-2}2E + D = d$. This gives the practical rule: *a theory is renormalizable by power counting if its Lagrangian contains all operators of dimension at most $d$ allowed by its symmetries, and none of higher dimension*. The number of such operators is finite when each field has positive dimension, which holds for $d > 2$.

## Worked example 1: two renormalizable theories

**$\phi^4$ in four dimensions.** $D = 4 - E$. Odd $E$ is excluded by the symmetry $\phi \to -\phi$. The divergent functions are $E = 2$ with $D = 2$, which needs counterterms proportional to $\Lambda^2$, $m^2$ and $p^2$, and $E = 4$ with $D = 0$. These are exactly $\delta_m$, $\delta_Z$ and $\delta_\lambda$. The vacuum energy, $E = 0$, does not affect scattering.

**Quantum electrodynamics.** The coupling is dimensionless, so $D = 4 - E_\gamma - \frac32E_e$ for $E_\gamma$ photon and $E_e$ electron lines:

| $E_\gamma$, $E_e$ | $D$ | actual behaviour |
|---|---|---|
| 2, 0 | 2 | logarithmic: gauge invariance extracts two powers of momentum |
| 1, 0 and 3, 0 | 3 and 1 | zero, by charge-conjugation symmetry |
| 4, 0 | 0 | finite: gauge invariance |
| 0, 2 | 1 | logarithmic: the linear divergence cancels by symmetry |
| 1, 2 | 0 | logarithmic |

Three functions diverge, those of the [one-loop page](../quantum-electrodynamics/one-loop-qed-corrections.md). The degree is called superficial because symmetries can make the true divergence weaker.

## Worked example 2: a theory that does not close

Take $\frac{g}{6!}\phi^6$ in four dimensions, where $[g] = -2$. Join two vertices by two lines. The diagram has $E = 8$, $L = 1$ and $D = 4 - 8 + 4 = 0$. It is the same integral $I$ as in $\phi^4$ theory. There each of the 3 ways of dividing 4 external lines into two pairs contributed $\frac{\lambda^2}{32\pi^2}\frac1{\bar\varepsilon}$ to $\delta_\lambda$. Here 8 lines are divided into two groups of four, in $\frac12\binom84 = 35$ ways. A counterterm for $\phi^8$ is needed, with coefficient

$$
\delta_8 = \frac{35\,g^2}{32\pi^2}\,\frac{1}{\bar\varepsilon} .
$$

No $\phi^8$ was present at the start. Once added, it joins with $\phi^6$ through two lines and produces $\phi^{10}$, and so on.

The same happens in Fermi's theory of the weak interaction, where four fermion fields meet at a point. The operator has dimension 6, and the coupling is $G_F = 1.166\times10^{-5}\unit{GeV^{-2}}$. With $D = 4 - \frac32E_F + 2V$, two vertices with $E_F = 4$ already give $D = 2$.

**Non-renormalizable does not mean useless.** The effective expansion parameter at energy $Q$ is $G_FQ^2$. For muon decay, $Q \approx m_\mu = 0.1057\unit{GeV}$, it is $1.3\times10^{-7}$. At $91.2\unit{GeV}$ it is $0.097$, and it reaches 1 at $293\unit{GeV}$. Counterterms of dimension 8 and higher exist, but at low energy they are suppressed by further powers of $Q/M$, with $M$ the mass scale where the theory is replaced by a better one. To a given accuracy only finitely many matter. For the weak interaction $M$ is the W boson mass, $80.4\unit{GeV}$, and $(m_\mu/M)^2 = 1.7\times10^{-6}$. This is the logic of *effective field theory*. It also explains why observed interactions at low energy look renormalizable: the others are suppressed.

Gravity is a further example. Newton's constant has dimension $-2$, $G = 1/M_\text{Pl}^2$ with $M_\text{Pl} = 1.22\times10^{19}\unit{GeV}$. Even at $13.6\unit{TeV}$, $GQ^2 = 1.2\times10^{-30}$. Quantum corrections are calculable at such energies, and the theory loses its predictive power near $M_\text{Pl}$.

## Checks

- **Known degrees.** For the $\phi^4$ tadpole, $L = I = 1$ gives $D = 2$, and the integral does grow as $\Lambda^2$. For the four-point loop, $L = 1$ and $I = 2$ give $D = 0$, a logarithm.
- **Critical dimension.** Setting $[g] = 0$ for $\phi^4$ gives $d = 4$, the dimension above which mean-field exponents hold in the theory of phase transitions.
- **Low dimension.** For $d = 2$ a scalar field is dimensionless, and every power $\phi^n$ has $[g] = 2$.

## Common mistakes and limits

- **Forgetting required terms.** A Yukawa theory with $g\bar\psi\psi\phi$ alone has a divergent four-scalar function, $D = 0$. A $\phi^4$ term must be included even if one hoped to set it to zero.
- **Confusing the number of divergent diagrams with that of counterterms.** The first is infinite in QED. The second is not.
- **Applying the formula to any massive vector field.** Its propagator contains $k^\mu k^\nu/(m^2k^2)$ at large $k$ and does not fall as $1/k^2$. Power counting fails unless this term drops out, as it does for a massive photon coupled to a conserved current. In the *Higgs mechanism* the mass arises in a way that preserves renormalizability.
- **Taking power counting as a full proof.** One must also show that nested and overlapping divergences cancel, and that the regulator or the quantum corrections do not destroy a needed symmetry.
- **Taking renormalizability as a law of nature.** It is a statement about sensitivity to short distances, not a test of truth.

## Connections

The criterion rests on the locality of divergences explained on the [counterterms](counterterms.md) page. The *renormalization group* gives the same classification another meaning: couplings of positive, zero and negative dimension are called relevant, marginal and irrelevant at low energy. The systematic use of non-renormalizable terms is the subject of *effective field theories*.
