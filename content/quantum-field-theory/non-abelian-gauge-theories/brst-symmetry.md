---
id: quantum-field-theory/non-abelian-gauge-theories/brst-symmetry
title: BRST symmetry
summary: Global fermionic symmetry of the gauge-fixed action that encodes gauge invariance and defines physical states.
prerequisites: [quantum-field-theory/non-abelian-gauge-theories/faddeev-popov-ghosts]
tags: [quantum-field-theory, gauge-theory, brst, ghosts, unitarity]
aliases: [simmetria BRST, invarianza BRST]
references:
  - title: BRST quantization
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/BRST_quantization
    license: CC-BY-SA-4.0
    note: Checked the papers and dates of Becchi, Rouet, Stora and Tyutin, the quartet mechanism of Kugo and Ojima, and physical states as kernel modulo image of a nilpotent charge.
  - title: An introduction to gauge theories and group theory in particle physics
    author: Hao-Lin Li, Hao Sun, Ming-Lei Xiao, Jiang-Hao Yu
    url: https://arxiv.org/abs/2602.01258
    license: CC-BY-4.0
    note: "Section 3.3: transformation with the auxiliary field, gauge-fixing plus ghost terms as a BRST variation, cohomology, Slavnov-Taylor identity."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To compute with a gauge theory one must fix the gauge, and this destroys the symmetry on which the theory was built. One then has to worry that the results depend on the gauge, or that unphysical particles are produced. **BRST symmetry** answers both worries. The gauge-fixed Lagrangian, together with its ghosts, still has a symmetry. It looks like a gauge transformation in which the arbitrary function is replaced by the ghost field. The symmetry is global, because no arbitrary function is left, and it exchanges commuting with anticommuting fields. Performing it twice gives zero, and from this single property follow the independence of the gauge and a definition of the physical states.

The name is formed from the initials of Carlo Becchi, Alain Rouet and Raymond Stora, who published it in papers from 1974 to 1976, and of Igor Tyutin, who found it independently in a preprint of 1975.

Units, metric and signs are those of the page on [Faddeev–Popov ghosts](faddeev-popov-ghosts.md): $\hbar = c = 1$, $D_\mu = \partial_\mu + igA^a_\mu T^a$, and $(D_\mu c)^a = \partial_\mu c^a + gf^{abc}c^bA^c_\mu$.

## The Lagrangian with an auxiliary field

It is convenient to write the gauge-fixing term with one more commuting field $B^a(x)$ for each generator:

$$
\mathcal L = -\tfrac14F^a_{\mu\nu}F^{a\,\mu\nu} + \bar\psi(i\gamma^\mu D_\mu - m)\psi + B^a\partial^\mu A^a_\mu + \tfrac\xi2B^aB^a - \bar c^a\,\partial^\mu(D_\mu c)^a .
$$

$B$ has no derivatives, so its field equation is algebraic: $B^a = -\frac1\xi\partial^\mu A^a_\mu$. Inserting it gives $-\frac1\xi(\partial A)^2 + \frac1{2\xi}(\partial A)^2 = -\frac1{2\xi}(\partial A)^2$, the usual term with gauge parameter $\xi$. The last term is the ghost Lagrangian.

## The transformation

Define an operation $s$ on the fields:

$$
sA^a_\mu = (D_\mu c)^a, \quad s\psi = -ig\,c^aT^a\psi, \quad sc^a = \tfrac12gf^{abc}c^bc^c, \quad s\bar c^a = B^a, \quad sB^a = 0 .
$$

It is linear, and it obeys the product rule with a sign, $s(XY) = (sX)Y \pm X(sY)$, where the minus sign holds if $X$ is anticommuting. An actual transformation is $\delta\Phi = \theta\,s\Phi$, with $\theta$ a constant Grassmann number that anticommutes with $c$, $\bar c$ and $\psi$. It is included so that $\delta\Phi$ is of the same kind as $\Phi$.

Assign **ghost number** $+1$ to $c$, $-1$ to $\bar c$ and 0 to the others. Then $s$ raises the ghost number by one.

## Doing it twice gives zero

The rule for $sc$ is not a new assumption. It is what is needed to have $s^2\psi = 0$. With $c = c^aT^a$,

$$
s^2\psi = -ig\left[(sc)\psi - c\,(s\psi)\right] = -ig\left[sc + ig\,cc\right]\psi ,
$$

so $sc = -ig\,cc$. For ordinary numbers $cc$ would be a square. For anticommuting components it is a commutator: $cc = c^bc^cT^bT^c = \frac12c^bc^c[T^b, T^c] = \frac i2f^{bca}c^bc^cT^a$, which gives $sc^a = \frac12gf^{abc}c^bc^c$ as stated.

Next, the gauge field:

$$
s^2A^a_\mu = \partial_\mu(sc^a) + gf^{abc}\left[(sc^b)A^c_\mu - c^b(D_\mu c)^c\right] .
$$

At order $g$, the first term gives $\frac12gf^{abc}[(\partial_\mu c^b)c^c + c^b\partial_\mu c^c] = gf^{abc}c^b\partial_\mu c^c$. The two parts are equal, because exchanging the names of $b$ and $c$ changes the sign of $f$ and reordering the ghosts changes it again. The last term contributes $-gf^{abc}c^b\partial_\mu c^c$, and they cancel. At order $g^2$ the products $ccA$ carry the combination $f^{abe}f^{ecd}$ summed over cyclic permutations of three indices, which vanishes by the Jacobi identity of the generators. The same identity gives $s^2c^a = 0$. Finally $s^2\bar c^a = sB^a = 0$. So

$$
s^2 = 0 \quad\text{on every field.}
$$

An operation with this property is called **nilpotent**.

## The invariance

The first two terms of $\mathcal L$ are invariant, because on $A$ and $\psi$ the transformation is a gauge transformation with $\Lambda^a = \theta c^a$. The rest is itself a variation:

$$
s\left[\bar c^a\left(\partial^\mu A^a_\mu + \tfrac\xi2B^a\right)\right] = B^a\left(\partial^\mu A^a_\mu + \tfrac\xi2B^a\right) - \bar c^a\,\partial^\mu(D_\mu c)^a .
$$

This is exactly the sum of the gauge-fixing and ghost terms. Since $s^2 = 0$, applying $s$ again gives zero, and the whole Lagrangian is invariant. In this form the structure is clear: $\mathcal L = \mathcal L_\text{inv} + s(\ldots)$, and all the dependence on the gauge is inside the bracket.

**Gauge independence.** Suppose the integration measure is also invariant, that is, there is no anomaly. Changing variables from $\Phi$ to $\Phi + \theta s\Phi$ in the path integral does not change its value, so $\langle sX\rangle = 0$ for every $X$. Now vary $\xi$. If $\mathcal O$ is an observable with $s\mathcal O = 0$,

$$
\frac{\partial}{\partial\xi}\langle\mathcal O\rangle = i\int\dd^4x\,\big\langle \mathcal O\,s(\tfrac12\bar c^aB^a)\big\rangle = i\int\dd^4x\,\big\langle s(\mathcal O\,\tfrac12\bar c^aB^a)\big\rangle = 0 ,
$$

for commuting $\mathcal O$. A gauge-invariant quantity built from $A$ and $\psi$, such as $F^a_{\mu\nu}F^{a\,\mu\nu}$, satisfies $s\mathcal O = 0$.

## Physical states

By [Noether's theorem](../../mechanics/classical-field-theory/noethers-theorem-for-fields.md) the symmetry has a conserved charge $Q$, the **BRST charge**, whose commutators and anticommutators generate $s$. Nilpotency becomes $Q^2 = 0$. The space of all states contains negative norms, and $Q$ selects the good part of it:

- a state is **physical** if $Q|\Psi\rangle = 0$;
- a state of the form $Q|\chi\rangle$ is physical but trivial. For $Q$ Hermitian its overlap with any physical state is $\langle\Psi|Q|\chi\rangle = 0$, and its own norm is $\langle\chi|Q^2|\chi\rangle = 0$. Two physical states that differ by $Q|\chi\rangle$ describe the same situation.

The space of physical states is the kernel of $Q$ modulo its image, a structure called the **cohomology** of $Q$. Because $Q$ commutes with the Hamiltonian, a physical state remains physical during a collision.

![Left: the operation s at lowest order takes A to the derivative of c and the antighost to B, always raising the ghost number by one. Right: the charge Q takes the polarization with nonzero k·ε to the ghost and the antighost to the polarization parallel to k; the two transverse polarizations are not connected by any arrow and are the physical states](../../../figures/quantum-field-theory/non-abelian-gauge-theories/brst-cohomology.svg)

## Worked example: one gluon

Set $g = 0$, as is appropriate for particles far apart, and take $\xi = 1$. For each momentum $k$ with $k^2 = 0$ and each colour there are six one-particle states: four polarizations $|\epsilon\rangle$, the ghost $|c\rangle$ and the antighost $|\bar c\rangle$. The rules $sA_\mu = \partial_\mu c$ and $s\bar c = -\partial^\mu A_\mu$ become, with a suitable normalization,

$$
Q|\epsilon\rangle = (k\cdot\epsilon)\,|c\rangle, \qquad Q|c\rangle = 0, \qquad Q|\bar c\rangle = |\epsilon = k\rangle .
$$

Consistently $Q^2|\bar c\rangle = k^2|c\rangle = 0$. Take $k^\mu = (5, 0, 3, 4)\unit{GeV}$.

- The polarization $\epsilon = (0, 1, 0, 0)$ has $k\cdot\epsilon = 0$. It is physical, and its norm $-\epsilon\cdot\epsilon$ is 1.
- $\epsilon' = (1.5, 1, 0.9, 1.2)$ has $k\cdot\epsilon' = 7.5 - 2.7 - 4.8 = 0$ and norm $-2.25 + 1 + 0.81 + 1.44 = 1$. It equals $\epsilon + 0.3\unit{GeV^{-1}}\,k$, so it differs from the first by $Q$ acting on an antighost. The two are the same physical state.
- $\epsilon = (0, 0, 0, 1)$ has $k\cdot\epsilon = -4\unit{GeV}$. It is sent to a ghost and is not physical.

**Counting.** The condition $k\cdot\epsilon = 0$ leaves three polarizations, and with the ghost the kernel has dimension 4. The image is spanned by $|c\rangle$ and $|\epsilon = k\rangle$, dimension 2. The difference is 2: the transverse polarizations. The other four states form a **quartet**. Taichiro Kugo and Izumi Ojima showed in the late 1970s that quartets drop out of the physical space also for states with many particles.

## An exact consequence

Apply $\langle sX\rangle = 0$ to $X = \bar c^a(x)\,\partial^\nu A^b_\nu(y)$. This gives $\langle B^a(x)\,\partial^\nu A^b_\nu(y)\rangle = \langle\bar c^a(x)\,\partial^\nu(D_\nu c)^b(y)\rangle$. The field equation of the antighost makes the right side vanish except at $x = y$, where integrating by parts in $\bar c$ gives $i\delta^{ab}\delta^4(x - y)$. With $B = -\partial A/\xi$ and after a Fourier transform, the full gluon propagator $D^{ab}_{\mu\nu}(k)$ satisfies

$$
k^\mu k^\nu D^{ab}_{\mu\nu}(k) = -i\xi\,\delta^{ab} .
$$

The free propagator obeys this: $\frac{-i}{k^2}[k^2 - (1 - \xi)k^2] = -i\xi$. The identity says that no interaction, at any order, changes this value. The self-energy must therefore be transverse, which is the cancellation between gluon and ghost loops found on the previous page. Relations of this type are the **Slavnov–Taylor identities**. They restrict the possible divergences and are the basis of the proof that Yang–Mills theories are renormalizable.

## Checks

- **Abelian case.** With $f^{abc} = 0$, $sc = 0$ and $s^2A_\mu = \partial_\mu(sc) = 0$ trivially. The conditions on photon states reproduce the Gupta–Bleuler rule $k\cdot\epsilon = 0$ of the [covariant quantization of light](../canonical-quantization/electromagnetic-field-quantization.md).
- **Dimensions.** With $c$ and $\bar c$ of mass dimension 1 and $B$ of dimension 2, $s$ raises the dimension by 1 in every rule: $A$ (1) goes to $\partial c$ (2), and $\bar c$ (1) to $B$ (2).

## Common mistakes and limits

- **Calling it a gauge symmetry.** The parameter $\theta$ is constant. The symmetry removes no degrees of freedom from the Lagrangian; the condition $Q|\Psi\rangle = 0$ is imposed on the states.
- **Dropping the sign in the product rule.** Without it $s^2$ does not vanish.
- **Confusing it with supersymmetry.** Both exchange commuting and anticommuting fields. A supersymmetry relates physical particles of different spin, and its charges combine to give the momentum. Here the square of the charge is zero and the partners are unphysical.
- **Assuming that it always survives quantization.** If the measure is not invariant, as with some sets of chiral fermions, there is a gauge anomaly. Unphysical states then no longer decouple, and the theory is inconsistent.
- **Applying the argument beyond perturbation theory without care.** It starts from the Faddeev–Popov construction, which ignores repeated solutions of the gauge condition.

## Connections

The page gives the [ghosts](faddeev-popov-ghosts.md) their place in a symmetry, and it extends to [Yang–Mills theory](yang-mills-theory.md) the statement that replacing $\epsilon_\mu$ by $k_\mu$ changes no physical amplitude. The same method is used in gauges that contain a Higgs field, and in *string theory*, where the cohomology of a BRST charge gives the spectrum. The possible failure of the symmetry is studied under *chiral anomalies*.
