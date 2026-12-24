---
id: quantum-field-theory/frontiers/ads-cft-correspondence
title: AdS/CFT correspondence
summary: Duality between a gravitational theory in anti-de Sitter space and a conformal field theory on its boundary.
prerequisites: [quantum-field-theory/frontiers/conformal-field-theory, quantum-field-theory/frontiers/string-theory]
tags: [quantum-field-theory, ads-cft, holography, quantum-gravity, strong-coupling]
aliases: [corrispondenza AdS/CFT, dualità olografica, corrispondenza gauge/gravità]
references:
  - title: Introduction to holography
    author: Nele Callebaut
    url: https://arxiv.org/abs/2603.05186
    license: CC-BY-4.0
    note: Checked the statement as a conjecture, the source dictionary, the relation between mass and dimension, and the entropy formula.
  - title: Lectures on the string landscape and the Swampland
    author: Nathan Benjamin Agmon, Alek Bedroya, Monica Jinwoo Kang, Cumrun Vafa
    url: https://arxiv.org/abs/2212.06187
    license: CC-BY-4.0
    note: Checked the origin in a stack of D3-branes, the near-horizon geometry, and the matching of symmetries.
  - title: Precision test of gauge/gravity duality in D0-brane matrix model at low temperature
    author: Stratos Pateloudis et al.
    url: https://arxiv.org/abs/2210.04881
    license: CC-BY-4.0
    note: Source of the simulation of the matrix model and its agreement with the gravity prediction within 10 percent at the lowest temperature.
  - title: Holography from lattice N=4 super Yang-Mills
    author: Simon Catterall, Joel Giedt, Goksu Can Toga
    url: https://arxiv.org/abs/2303.16025
    license: CC-BY-4.0
    note: Source of the lattice result for the static potential, proportional to the square root of the coupling, for three colors.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two theories are called *dual* if they are the same theory written in different variables. The **AdS/CFT correspondence**, proposed by Juan Maldacena in 1997, claims a surprising case of this. On one side is a theory with gravity in a curved space with a boundary, *anti-de Sitter space* (AdS). On the other side is a [conformal field theory](conformal-field-theory.md) (CFT) that contains no gravity and lives in one dimension fewer. If the claim is right, the CFT provides a definition of quantum gravity in that space, and gravity provides a way to calculate in a strongly interacting field theory. The correspondence has passed a large number of tests. It has not been proved, and the space it describes is not the one we live in.

## The idea in words

A theory without gravity can have independent degrees of freedom in every cell of space. Gravity seems to forbid this: the entropy of a black hole is proportional to the *area* of its horizon, not to its volume. This suggests that a theory of gravity could be encoded on a surface, an idea called the *holographic principle*. AdS/CFT is its most precise realization.

What is the extra dimension in the language of the field theory? It is the length scale. A process near the boundary of AdS corresponds to small distances in the CFT, and one deep inside to large distances. Motion in the extra direction is like following the [renormalization group](../renormalization/renormalization-group.md).

## Precise statement

We use $\hbar=c=k_\text B=1$. Write points of AdS$_{d+1}$ as $(z,x)$ with $z>0$, where $x$ has $d$ components. In Euclidean form the metric is

$$
\dd s^2=\frac{L^2}{z^2}\left(\dd z^2+\dd x^2\right).
$$

$L$ is the **AdS radius**. The [curvature](../../geometry/differential-geometry/curvature.md) is constant and negative, of order $1/L^2$. The boundary is at $z=0$. The rescaling $(z,x)\to(\lambda z,\lambda x)$ leaves the metric unchanged, and on the boundary it acts as a dilatation. The complete symmetry group of AdS$_{d+1}$ is the conformal group in $d$ dimensions, with $(d+1)(d+2)/2$ parameters.

The best studied example states:

> Type IIB [string theory](string-theory.md) on AdS$_5\times S^5$ is equivalent to the SU($N$) *Yang–Mills* theory with $\mathcal N=4$ *supersymmetry* in four dimensions.

$S^5$ is a five-dimensional sphere, also of radius $L$. With $g$ the gauge coupling, $\lambda=g^2N$, $g_\text s$ the string coupling, $\ell_\text s$ the string length and $G_5$ Newton's constant in five dimensions,

$$
g^2=4\pi g_\text s,\qquad \frac{L^4}{\ell_\text s^4}=\lambda,\qquad \frac{L^3}{G_5}=\frac{2N^2}\pi .
$$

These relations hold with the normalization $\operatorname{Tr}(T^aT^b)=\frac12\delta^{ab}$. Strings look like points if $L\gg\ell_\text s$, that is $\lambda\gg1$. Quantum corrections to gravity are small if $N\gg1$. So classical gravity describes the gauge theory exactly where perturbation theory in $\lambda$ fails. This makes the duality useful, and also hard to test.

**The dictionary.** Each field $\varphi$ in AdS corresponds to a CFT operator $\mathcal O$. The boundary value $\varphi_0(x)$ acts as a source for $\mathcal O$:

$$
\left\langle\exp\int\dd^dx\,\varphi_0\,\mathcal O\right\rangle_\text{CFT}=Z_\text{gravity}\left[\varphi\to\varphi_0\ \text{at the boundary}\right].
$$

For $N,\lambda\gg1$ the right side is approximately $e^{-S}$, with $S$ the classical action of the solution. The metric itself corresponds to the stress tensor of the CFT.

## Where it comes from

Consider $N$ parallel D3-branes, surfaces with three space dimensions, in type IIB string theory. They can be described in two ways. As places where open strings end, their light excitations form the $\mathcal N=4$ gauge theory. As heavy objects, they curve spacetime, and the region close to them is AdS$_5\times S^5$. At low energy, both descriptions also contain gravitons far away that do not interact with the rest. Maldacena removed this common part and identified what remains. The argument is a motivation, because the two descriptions are controlled in opposite ranges of $\lambda$. That they agree at all $\lambda$ is the conjecture.

## Derivation: from mass to scaling dimension

A free scalar field of mass $m$ in AdS obeys $\nabla^2\varphi=m^2\varphi$. Near the boundary its dependence on $x$ can be neglected, and with the metric above the equation becomes

$$
z^2\varphi''-(d-1)z\varphi'-m^2L^2\varphi=0 .
$$

Insert $\varphi=z^\Delta$. Then $\Delta(\Delta-1)-(d-1)\Delta=m^2L^2$, or

$$
\Delta(\Delta-d)=m^2L^2,\qquad \Delta=\frac d2+\sqrt{\frac{d^2}4+m^2L^2} .
$$

The other root is $d-\Delta$. The solution $z^{d-\Delta}\varphi_0(x)$ carries the source. Under a dilatation $\varphi$ does not change, so $\varphi_0$ scales with dimension $d-\Delta$, and $\mathcal O$ must have scaling dimension $\Delta$. A negative $m^2$ is allowed as long as $\Delta$ is real: $m^2L^2\ge-d^2/4$, the *Breitenlohner–Freedman bound*. Just above it, for $m^2L^2<1-d^2/4$, the two solutions can also exchange roles, and the smaller root is then the dimension of the operator.

**A geometric check.** For a heavy particle the two-point function should be about $e^{-m\ell}$, with $\ell$ the length of the shortest path between the two boundary points. In this metric shortest paths are semicircles. For points at distance $r$, put $x=\frac r2\cos\theta$, $z=\frac r2\sin\theta$. Then $\dd s=L\,\dd\theta/\sin\theta$. The length diverges at the boundary, so we stop at $z=\epsilon\ll r$ and find $\ell=2L\ln(r/\epsilon)$. Hence

$$
e^{-m\ell}=\left(\frac\epsilon r\right)^{2mL}.
$$

This is the form $r^{-2\Delta}$ that conformal symmetry demands, with $\Delta=mL$. The exact formula gives $\Delta\to mL$ for $mL\gg d$, in agreement.

![Left: the half space z > 0 of AdS with its boundary at the bottom; shortest paths between boundary points are semicircles, and more distant points are joined by paths that reach deeper. Right: scaling dimension against squared mass for d = 4; the solid branch is the larger root and the dashed one the smaller; they meet at the bound m²L² = −4, and a massless field has dimension 4](../../../figures/quantum-field-theory/frontiers/ads-geodesics-and-dimensions.svg)

## Worked example: entropy of a hot strongly coupled plasma

A thermal state of the CFT corresponds to a black hole with a flat horizon,

$$
\dd s^2=\frac{L^2}{z^2}\left(f\,\dd\tau^2+\dd\vec x^2+\frac{\dd z^2}f\right),\qquad f=1-\frac{z^4}{z_\text h^4}.
$$

Near $z_\text h$ the $(\tau,z)$ part is a plane in polar coordinates, free of a conical tip only if $\tau$ has period $4\pi/|f'(z_\text h)|=\pi z_\text h$. The period is $1/T$, so $z_\text h=1/(\pi T)$. The entropy is the horizon area divided by $4G_5$. Per unit volume of the gauge theory,

$$
s=\frac{L^3}{4G_5z_\text h^3}=\frac14\cdot\frac{2N^2}\pi\cdot\pi^3T^3=\frac{\pi^2}2N^2T^3\approx4.93\,N^2T^3 .
$$

At zero coupling one counts free quanta, as for black-body radiation. For each of about $N^2$ generators there are 8 bosonic and 8 fermionic states, and fermions contribute $\frac78$ as much:

$$
s_0=\frac{2\pi^2}{45}\left(8+\tfrac78\cdot8\right)N^2T^3=\frac{2\pi^2}3N^2T^3\approx6.58\,N^2T^3 .
$$

The ratio is $\frac34$. The power $T^3$ follows from scale invariance alone. The factor $N^2$, the number of gluon species, enters the gravity side through $L^3/G_5$, although nothing in the metric mentions gluons. The factor $\frac34$ is not a contradiction: the two results refer to $\lambda\to\infty$ and $\lambda=0$, and the entropy is expected to interpolate between them.

**How large must the parameters be?** For $N=3$ and $\lambda=12$, similar to the strong interaction at a few GeV, $L/\ell_\text s=12^{1/4}=1.9$ and $L^3/G_5=5.7$. Strings are then not small and quantum gravity is not weak. For $N=1000$ and $\lambda=10^4$ the values are $10$ and $6.4\times10^5$, and classical gravity is reliable.

## What is proved, tested and unknown

- **Proved.** The equality of the symmetry groups, and the relations derived above between mass, dimension and geometry, for a field in a given AdS space.
- **Tested.** Quantities protected by supersymmetry agree on both sides. For $N\to\infty$ some unprotected quantities can be computed as functions of $\lambda$, assuming a property called integrability, and they connect the two regimes. In simulations with three colors and $\lambda$ up to 40, the coefficient of the potential between static charges grows as $\sqrt\lambda$, as gravity predicts for large $N$ and $\lambda$. For a related duality of a quantum mechanical model of matrices, the simulated energy at the lowest temperature reached differs from the pure gravity prediction by less than $10\,\%$, a difference attributed to string corrections.
- **Conjectured.** The equivalence itself. A proof is difficult in part because string theory on AdS$_5\times S^5$ has no independent definition at finite $N$.
- **Not covered.** Our universe has an accelerating expansion and no AdS boundary, and a corresponding duality for such spaces is not established. Quantum chromodynamics is neither conformal nor supersymmetric. Holographic models of it are approximations whose errors are hard to estimate.

## Checks

- **Dimensions.** $m^2L^2$ and $\Delta$ are numbers. $G_5$ has units of $\text{length}^3$, so $L^3/G_5$ is a number and $s$ an inverse volume.
- **Massless field.** For $m=0$, $\Delta=d$. The massless dilaton corresponds to the Lagrangian density of the gauge theory, which has dimension 4 for $d=4$.
- **Saturating the bound.** For $d=4$ and $m^2L^2=-4$, both roots are equal to $2$.

## Common mistakes

- **Placing the CFT and gravity in the same space, side by side.** They are two descriptions of one system. Adding their energies would count it twice.
- **"The LHC or heavy-ion collisions have confirmed string theory."** Comparisons of the quark–gluon plasma with holographic plasmas are approximate, because the holographic plasma belongs to a different gauge theory.
- **Taking large $N$ alone as enough.** Without $\lambda\gg1$ the dual has strings as large as the curvature radius.
- **Presenting the conjecture as a theorem.** Strong evidence and a proof are different things.

## Connections

The page combines the scaling dimensions of [conformal field theory](conformal-field-theory.md) with the D-branes of [string theory](string-theory.md). *Black hole thermodynamics* explains the area law used in the example. *Loop quantum gravity* is a different approach, which does not assume a boundary.
