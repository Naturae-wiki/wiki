---
id: quantum-field-theory/frontiers/supersymmetry
title: Supersymmetry
summary: Symmetry relating bosons and fermions, which constrains and improves the behavior of quantum field theories.
prerequisites: [quantum-field-theory/non-abelian-gauge-theories/yang-mills-theory]
tags: [quantum-field-theory, supersymmetry, superpotential, spacetime-symmetry, vacuum-energy]
aliases: [supersimmetria]
references:
  - title: "Low energy supersymmetry confronted with current experiments: an overview"
    author: Fei Wang, Wenyu Wang, Jin Min Yang, Yang Zhang, Bin Zhu
    url: https://arxiv.org/abs/2201.00156
    license: CC0-1.0
    note: Checked the algebra, the theorems of Coleman and Mandula and of Haag and coauthors, and the roles of Golfand, Likhtman, Wess and Zumino.
  - title: Observation of Supersymmetry and its Spontaneous Breaking in a Trapped Ion Quantum Simulator
    author: M.-L. Cai et al.
    url: https://arxiv.org/abs/2205.14860
    license: CC-BY-4.0
    note: Checked the spectrum of supersymmetric quantum mechanics, the criterion for spontaneous breaking, and the experiment with one ion.
  - title: The quest to discover supersymmetry at the ATLAS experiment
    author: ATLAS Collaboration
    url: https://arxiv.org/abs/2403.02455
    license: CC-BY-4.0
    note: Checked that the searches reviewed there found no superpartner.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A gauge symmetry turns one component of a field into another component of the same spin. **Supersymmetry** turns a boson into a fermion. It is a mathematically consistent extension of the symmetries of spacetime, and it makes quantum field theories more predictable: masses come in equal pairs, vacuum energies cancel, and some quantities receive no perturbative corrections at all. These statements are results about a class of theories. Whether nature uses the symmetry is a separate question, and at present there is no experimental evidence that it does.

## The idea in words

An ordinary symmetry operator, such as electric charge, is bosonic. Applied to a particle, it gives a particle of the same spin. A supersymmetry operator carries spin $\frac12$ itself, so it changes the spin of a state by $\frac12$. Applying two of them in succession gives back a boson or fermion of the original kind, but not in general the original state: the combination can move it in space and time. In this sense a supersymmetry transformation is a square root of a translation.

This explains why the symmetry is so restrictive. Energy generates translations in time. If energy is built from products of supersymmetry operators, then properties of those operators become properties of the energy spectrum.

## Precise statement

We use $\hbar=c=1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$, as on the page on [Yang–Mills theory](../non-abelian-gauge-theories/yang-mills-theory.md). The generators are two operators $\mathcal Q_\alpha$ ($\alpha=1,2$), which form a [spinor](../../algebra/lie-groups-and-lie-algebras/spinors.md), and their adjoints. They commute with the four-momentum $P_\mu$ and satisfy

$$
\{\mathcal Q_\alpha,\mathcal Q_\beta^\dagger\}=2\sigma^\mu_{\alpha\beta}P_\mu,\qquad \{\mathcal Q_\alpha,\mathcal Q_\beta\}=0,
$$

where $\{A,B\}=AB+BA$, $\sigma^0=\mathbb 1$ and $\sigma^{1,2,3}$ are the Pauli matrices. A theory is supersymmetric if its action is unchanged under the transformations that $\mathcal Q_\alpha$ and $\mathcal Q_\alpha^\dagger$ generate.

Why this form? In 1967 Coleman and Mandula proved, under assumptions about the scattering matrix and the spectrum, that a Lie algebra of symmetries can combine the [Poincaré group](../../algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups.md) with internal symmetries only as a direct product. Their theorem covers generators with commutators. Golfand and Likhtman found an extension that uses anticommutators. Haag, Łopuszański and Sohnius then showed in 1975 which extensions of this kind are possible. With $\mathcal N$ sets of generators one speaks of $\mathcal N$-extended supersymmetry. This page mostly uses $\mathcal N=1$.

## Consequences of the algebra

**The energy is not negative.** Set $\alpha=\beta$ and sum. The Pauli matrices are traceless, so only $P_0=H$ survives:

$$
H=\frac14\sum_{\alpha=1}^2\left(\mathcal Q_\alpha\mathcal Q_\alpha^\dagger+\mathcal Q_\alpha^\dagger\mathcal Q_\alpha\right).
$$

In any state $|\psi\rangle$ the expectation value is a sum of squared norms, so $\langle\psi|H|\psi\rangle\ge0$. It is zero exactly when all $\mathcal Q_\alpha$ and $\mathcal Q^\dagger_\alpha$ annihilate the state. The vacuum therefore has zero energy if it is supersymmetric. If its energy is positive, supersymmetry is **spontaneously broken**. Gravity changes this statement, since the algebra then becomes local.

**Massive particles.** In the rest frame $P_\mu=(m,0,0,0)$ and $\{\mathcal Q_\alpha,\mathcal Q_\beta^\dagger\}=2m\,\delta_{\alpha\beta}$. After division by $\sqrt{2m}$ these are the operators of two independent fermionic modes, each empty or filled. Starting from a spin-0 state one finds $1+2+1$ states: two of spin 0 and the two states of one particle of spin $\frac12$. All have mass $m$.

**Massless particles.** For motion along $z$ with energy $E$, $\sigma^\mu P_\mu=E(\mathbb 1-\sigma_3)=\operatorname{diag}(0,2E)$. One mode disappears, and each multiplet has two states whose helicities differ by $\frac12$. Adding the antiparticles gives, for example, helicities $\pm1$ with $\pm\frac12$: a gauge field and its partner, the **gaugino**.

## A supersymmetric Lagrangian

The simplest interacting model in four dimensions is that of Wess and Zumino. It contains one complex scalar $\phi$ and one two-component spinor $\psi$. Its interactions follow from a single holomorphic function, the **superpotential**; we take $W(\phi)=\frac12m\phi^2+\frac16y\phi^3$. The non-derivative terms are

$$
\mathcal L\supset-\left|W'(\phi)\right|^2-\tfrac12\left(W''(\phi)\,\psi\psi+\text{h.c.}\right),
$$

with $W'=m\phi+\frac12y\phi^2$ and $W''=m+y\phi$. Both particles have mass $|m|$. The same constant $y$ fixes the Yukawa coupling and, as $\frac14|y|^2$, the coefficient of $|\phi|^4$.

**Why the large corrections cancel.** Give $\phi$ a constant value. A particle of mass $M$ contributes $\pm\frac12\sqrt{k^2+M^2}$ per momentum $\vec k$ and spin state to the vacuum energy, with $+$ for bosons and $-$ for fermions. At large $|\vec k|$ this is $\pm\frac12(|\vec k|+M^2/2|\vec k|+\dots)$. Integrated up to $|\vec k|=\Lambda$, the first term gives $\Lambda^4$ and the second $\Lambda^2$ times $\sum\pm M^2$. In this model:

- the two real scalars have squared masses whose sum is $2\,\partial^2|W'|^2/\partial\phi\,\partial\phi^*=2|W''|^2$;
- the fermion has squared mass $|W''|^2$ in each of its two spin states.

The numbers of states are equal and $2|W''|^2-2|W''|^2=0$. Both power divergences vanish for every value of $\phi$, including where supersymmetric partners are split. A logarithmic divergence proportional to $|y|^2|W'|^2$ remains, and it can be absorbed in the normalization of the fields.

This is an example of the **nonrenormalization theorem**: to all orders of perturbation theory the superpotential is not corrected. Masses and couplings still run, but only through field normalizations. Non-perturbative effects can change $W$ in some theories.

## Supersymmetric gauge theory

Add to the [Yang–Mills](../non-abelian-gauge-theories/yang-mills-theory.md) field a two-component fermion $\lambda^a$, one for each generator, massless and in the same representation:

$$
\mathcal L=-\tfrac14F^a_{\mu\nu}F^{a\,\mu\nu}+i\lambda^{a\dagger}\bar\sigma^\mu(D_\mu\lambda)^a,\qquad (D_\mu\lambda)^a=\partial_\mu\lambda^a-gf^{abc}A_\mu^b\lambda^c ,
$$

with $\bar\sigma^\mu=(\mathbb 1,-\vec\sigma)$. In four dimensions this is already supersymmetric, with no free parameter besides $g$. For the group SU($N$), one loop gives $\mu\,\dd g/\dd\mu=-b\,g^3/16\pi^2$ with

$$
b=N\left(\tfrac{11}3-\tfrac23n_\text f-\tfrac16n_\text s\right),
$$

where $n_\text f$ two-component fermions and $n_\text s$ real scalars transform like the gauge field. Pure Yang–Mills theory has $b=\frac{11}3N$, and the theory above $3N$. With $\mathcal N=4$ supersymmetry $n_\text f=4$, $n_\text s=6$ and $b=0$. In that theory the coupling does not run at any order of perturbation theory, and it is a *conformal field theory*.

## Worked example: supersymmetry in quantum mechanics

One particle on a line and one fermionic mode are enough to see the structure. With unit mass, momentum operator $p$, and $c$, $c^\dagger$ the operators of the mode, let $\mathcal Q=(p-iW'(x))\,c^\dagger$, where $W(x)$ is now a real function. Then $\{\mathcal Q,\mathcal Q^\dagger\}=2H$ with

$$
H=\tfrac12p^2+\tfrac12W'(x)^2\mp\tfrac12W''(x),
$$

where the upper sign holds for the empty mode ("boson") and the lower for the filled one ("fermion"). A state of zero energy obeys $(p-iW')\psi=0$ or $(p+iW')\psi=0$, that is $\psi\propto e^{-W}$ or $e^{+W}$. It exists if one of these can be normalized.

| $W'$ | boson levels | fermion levels |
|---|---|---|
| $x^3$ | 0, 0.968, 3.149, 5.840 | 0.968, 3.149, 5.840 |
| $x^2$ | 0.281, 1.855, 3.686 | 0.281, 1.855, 3.686 |

For $W'=x^3$, $e^{-x^4/4}$ can be normalized: one unpaired state has zero energy, and all others form pairs. For $W'=x^2$, neither $e^{-x^3/3}$ nor its inverse can. Every level is paired and the lowest energy is $0.281$, so supersymmetry is spontaneously broken. The classical potential $\frac12x^4$ vanishes at $x=0$ and gives no hint of this.

![Energy levels of supersymmetric quantum mechanics for the empty mode (boson, solid) and the filled mode (fermion, dashed). Left, W′ = x³: a single boson state at zero energy, and pairs at 0.97, 3.15 and 5.84. Right, W′ = x²: pairs at 0.28, 1.85, 3.69 and 5.79 and no state at zero, so supersymmetry is broken](../../../figures/quantum-field-theory/frontiers/supersymmetric-levels.svg)

## What is known and what is not

- **Proved.** The consequences of the algebra above are exact, given the algebra. The theorems on possible symmetries hold under their stated assumptions.
- **Established in perturbation theory.** Nonrenormalization, and the vanishing beta function for $\mathcal N=4$.
- **Observed in a laboratory model.** The spectrum of supersymmetric quantum mechanics has been realized with a single trapped ion, for both unbroken and broken symmetry. The experiment tests an engineered Hamiltonian, not the symmetry of elementary particles.
- **Not observed.** No superpartner of a known particle has been found. If the symmetry exists it is broken, at an unknown scale. The page on *supersymmetry phenomenology* gives the limits.

## Checks

- **Dimensions.** $P_\mu$ has mass dimension 1, so $\mathcal Q$ has $\frac12$. $W$ has dimension 3 and $|W'|^2$ has 4, as a Lagrangian density must.
- **Free limit.** For $W'=x$ the two Hamiltonians are harmonic oscillators shifted by $\mp\frac12$, with levels $0,1,2,\dots$ and $1,2,\dots$
- **Counting.** The gauge field and the gaugino have two helicity states each for every generator.

## Common mistakes

- **Pairing known particles with each other.** The photon and the neutrino are not partners. Partners have equal charges under the gauge group.
- **Saying that supersymmetry removes all infinities.** In the Wess–Zumino model logarithmic divergences remain. The $\mathcal N=4$ theory is a special case.
- **Concluding that the real vacuum energy is explained.** Broken supersymmetry leaves a contribution of the order of the fourth power of the breaking scale, unless something else cancels it.
- **Taking elegance as evidence.** The usefulness of supersymmetric theories as solvable models does not depend on, or prove, their realization in nature.

## Connections

The gauge part extends [Yang–Mills theory](../non-abelian-gauge-theories/yang-mills-theory.md). The page on *supersymmetry phenomenology* applies the algebra to the Standard Model and the Higgs mass. In *string theory* supersymmetry removes the unstable ground state of the simplest string, and the $\mathcal N=4$ gauge theory is one side of the *AdS/CFT correspondence*.
