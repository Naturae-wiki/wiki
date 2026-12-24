---
id: algebra/lie-groups-and-lie-algebras/roots-and-weights
title: Roots and weights
summary: Eigenvalue labels of the Cartan generators that classify Lie algebra representations.
prerequisites: [algebra/lie-groups-and-lie-algebras/su3-group]
tags: [roots, weights, cartan-subalgebra]
aliases: [radici e pesi, sottoalgebra di Cartan, diagrammi dei pesi]
references:
  - title: "Root system"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Root_system"
    license: "CC-BY-SA-4.0"
    note: "Integrality condition, allowed angles and length ratios, simple roots, Weyl group (order 6 for A2), the list A to G and its history (Killing, Cartan, Dynkin)."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

To classify the representations of a Lie algebra one diagonalises as many generators as possible at once and records their eigenvalues. Those eigenvalues are the *weights* of a state, and the shifts in weight produced by the remaining generators are the *roots*. The procedure generalises the way angular momentum is organised: $J_z$ is diagonalised, its eigenvalue $m$ is the weight, and the ladder operators $J_\pm$ change $m$ by $\pm1$, the roots. For a larger algebra such as [SU(3)](su3-group.md) there are several commuting generators, so weights become vectors and multiplets become patterns of points in a plane or a higher-dimensional space. The picture to keep in mind is a crystal lattice: the roots are the steps one can take, the weights of a representation are the sites it occupies, and a few rules about the steps fix the whole classification of simple Lie algebras.

## Cartan subalgebra and weights

A Cartan subalgebra is a maximal set of mutually commuting Hermitian generators $H_1,\dots,H_r$; the number $r$ is the *rank* ($r=1$ for [SU(2)](su2-group.md), $r=2$ for SU(3), $r=N-1$ for [SU(N)](sun-groups.md)). In any representation the $H_i$ can be diagonalised simultaneously:

$$
H_i\,|\mu\rangle=\mu_i\,|\mu\rangle .
$$

The vector $\mu=(\mu_1,\dots,\mu_r)$ is the weight of the state $|\mu\rangle$. For SU(2) with $H=J_z$ (and $\hbar=1$) the weights are $m=-j,\dots,j$. In particle physics weights are additive quantum numbers such as the third component of isospin and the hypercharge. Weights of a product of representations add, which is the rule $M=m_1+m_2$ behind [Clebsch-Gordan coefficients](clebsch-gordan-coefficients.md). A weight can occur more than once in a representation; the number of times is its *multiplicity*.

## Roots and ladder operators

The remaining generators can be combined into complex operators $E_\alpha$ satisfying

$$
[H_i,E_\alpha]=\alpha_i\,E_\alpha .
$$

The vector $\alpha$ is a *root*. The operator $E_\alpha$ shifts weights by $\alpha$: if $H_i|\mu\rangle=\mu_i|\mu\rangle$, then $H_iE_\alpha|\mu\rangle=E_\alpha H_i|\mu\rangle+\alpha_iE_\alpha|\mu\rangle=(\mu_i+\alpha_i)E_\alpha|\mu\rangle$, so $E_\alpha|\mu\rangle$ has weight $\mu+\alpha$, or is zero. Since the generators are Hermitian, $E_\alpha^\dagger=E_{-\alpha}$, so roots come in pairs $\pm\alpha$. In the adjoint representation, where the algebra acts on itself, the states are the generators: the $E_\alpha$ have weight $\alpha$ and the $H_i$ weight zero. Hence each nonzero root occurs once, and

$$
\dim(\text{algebra})=r+(\text{number of roots}).
$$

For SU(N): $(N-1)+N(N-1)=N^2-1$.

## The key rule: every root carries an SU(2)

For each root $\alpha$, with a suitable normalisation $[E_\alpha,E_{-\alpha}]=\alpha\cdot H$, the three operators

$$
E^\pm=\frac{E_{\pm\alpha}}{|\alpha|},\qquad E^3=\frac{\alpha\cdot H}{|\alpha|^2}
$$

obey $[E^3,E^\pm]=\pm E^\pm$ and $[E^+,E^-]=E^3$, the angular momentum algebra. On a state of weight $\mu$, $E^3$ has eigenvalue $(\alpha,\mu)/(\alpha,\alpha)$, which must therefore be a $J_z$ eigenvalue: an integer or half-integer. So for every weight $\mu$ and root $\alpha$

$$
\frac{2(\alpha,\mu)}{(\alpha,\alpha)}\in\mathbb Z .
$$

More precisely, if the weights $\mu+p\alpha,\dots,\mu-q\alpha$ form the longest unbroken string through $\mu$, then $2(\alpha,\mu)/(\alpha,\alpha)=q-p$. Applying the rule to two roots $\alpha,\beta$ in both orders gives two integers whose product is

$$
\frac{2(\alpha,\beta)}{(\alpha,\alpha)}\cdot\frac{2(\alpha,\beta)}{(\beta,\beta)}=4\cos^2\theta ,
$$

with $\theta$ the angle between them. Unless $\beta=\pm\alpha$, $4\cos^2\theta<4$, so it is $0$, $1$, $2$ or $3$: the angle between two roots can only be $90^\circ$ (any length ratio), $60^\circ$ or $120^\circ$ (equal lengths), $45^\circ$ or $135^\circ$ (length ratio $\sqrt2$), $30^\circ$ or $150^\circ$ (ratio $\sqrt3$). This tiny list is why there are so few simple Lie algebras: Killing and Cartan showed that they fall into four infinite families, $A_n$, $B_n$, $C_n$, $D_n$, and five exceptional cases, $E_6$, $E_7$, $E_8$, $F_4$, $G_2$. SU(N) is $A_{N-1}$.

## Simple roots, highest weights and the Weyl group

Choose an ordering in which a root is *positive* if its first nonzero component is positive. The *simple roots* are the positive roots that are not sums of other positive roots; there are exactly $r$ of them, and every root is an integer combination of them with coefficients all of one sign. The numbers $A_{ij}=2(\alpha_i,\alpha_j)/(\alpha_j,\alpha_j)$ form the *Cartan matrix*, which is drawn as a Dynkin diagram.

Every irreducible representation has a unique *highest weight* $\lambda$, one that no positive root can raise. The integers $\ell_i=2(\alpha_i,\lambda)/(\alpha_i,\alpha_i)\ge0$, the *Dynkin labels*, determine the representation completely. The *fundamental weights* $\mu_i$ are defined by $2(\alpha_j,\mu_i)/(\alpha_j,\alpha_j)=\delta_{ij}$, so $\lambda=\sum\ell_i\mu_i$. Finally, the reflections $s_\alpha(\mu)=\mu-\frac{2(\alpha,\mu)}{(\alpha,\alpha)}\alpha$ through the planes orthogonal to the roots map the set of weights of any representation to itself, with multiplicities; they generate the finite *Weyl group*.

## Worked example: SU(3)

Take $H_1=T_3$ and $H_2=T_8$, with $T_a=\lambda_a/2$ from the Gell-Mann matrices. These are orthonormal, $\operatorname{tr}(H_iH_j)=\tfrac12\delta_{ij}$, so ordinary Euclidean geometry applies to the weights. The diagonal entries give the three quark weights:

$$
u:\ \left(\tfrac12,\tfrac{1}{2\sqrt3}\right),\qquad d:\ \left(-\tfrac12,\tfrac{1}{2\sqrt3}\right),\qquad s:\ \left(0,-\tfrac{1}{\sqrt3}\right).
$$

They form an equilateral triangle. The roots are the differences, since each $E_\alpha$ turns one quark into another:

$$
\pm(1,0)\ (u\leftrightarrow d),\qquad \pm\left(\tfrac12,\tfrac{\sqrt3}2\right)\ (u\leftrightarrow s),\qquad \pm\left(-\tfrac12,\tfrac{\sqrt3}2\right)\ (d\leftrightarrow s).
$$

All six have length $1$, and $6+2=8=\dim\mathrm{SU}(3)$. The simple roots are $\alpha_1=(\tfrac12,\tfrac{\sqrt3}2)$ and $\alpha_2=(\tfrac12,-\tfrac{\sqrt3}2)$; their scalar product is $\tfrac14-\tfrac34=-\tfrac12$, an angle of $120^\circ$, and the third positive root is $\alpha_1+\alpha_2=(1,0)$. The Cartan matrix is

$$
A=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
$$

The fundamental weights are $\mu_1=(\tfrac12,\tfrac1{2\sqrt3})$, the weight of $u$, and $\mu_2=(\tfrac12,-\tfrac1{2\sqrt3})$, minus the weight of $d$, that is the weight of the antiquark $\bar d$; check: $2(\alpha_1,\mu_1)=2(\tfrac14+\tfrac14)=1$ and $(\alpha_2,\mu_1)=\tfrac14-\tfrac14=0$. So the quark triplet is $(1,0)$ with highest weight $u$, the antiquark triplet $(0,1)$ with highest weight $\bar d$, and the octet $(1,1)$ with highest weight $\mu_1+\mu_2=(1,0)$, the root of the $u\bar d$ state $\pi^+$.

![Root diagram of SU(3) in the orthonormal coordinates T₃ and T₈: the six roots form a hexagon, with the simple roots α₁ and α₂ drawn as thick arrows, and the weights of the quark triplet and antiquark triplet form two opposite triangles](../../../figures/algebra/lie-groups-and-lie-algebras/roots-and-weights-su3.svg)

The figure shows the root hexagon and the two triangles. Two checks follow. The rule $2(\alpha,\mu)/(\alpha,\alpha)\in\mathbb Z$: for $\mu=u$ and $\alpha=\alpha_1$ it gives $1$, so the string through $u$ has length two, $u$ and $u-\alpha_1=s$. The Weyl group: the reflection in the plane orthogonal to $(1,0)$ flips the sign of $T_3$ and swaps $u$ and $d$, which is isospin symmetry; the reflections for the three roots generate a group of order $6$, the symmetries of the triangle. The dimension of the representation $(p,q)$ is $\tfrac12(p+1)(q+1)(p+q+2)$, giving $3$, $8$, $6$, $10$, $27$ for $(1,0)$, $(1,1)$, $(2,0)$, $(3,0)$, $(2,2)$; it is the SU(3) case of the Weyl dimension formula, and for the octet the six roots plus the doubly occupied centre give $6+2=8$ weights with multiplicity.

## Common mistakes

- **Using non-orthonormal coordinates for geometry.** Physicists often plot weights against isospin $I_3$ and hypercharge $Y$. Since $T_8=\tfrac{\sqrt3}{2}Y$, these axes are scaled differently, and angles read off such a plot are wrong: in $(I_3,Y)$ the root $u-s$ is $(\tfrac12,1)$, apparently not at $60^\circ$ to $(1,0)$. Rescale $Y$ by $\tfrac{\sqrt3}2$ before measuring angles or applying reflections.
- **Confusing roots with weights.** Roots belong to the algebra (they are the weights of the adjoint representation); weights belong to whichever representation is being studied.
- **Assuming weights are never repeated.** Nonzero roots are never repeated, but weights of a representation can be: the octet has the weight $(0,0)$ twice, once for the isospin triplet and once for the singlet ($\pi^0$ and $\eta$ among the mesons).
- **Treating the highest weight as unique without an ordering.** "Highest" depends on the choice of positive roots; a different choice gives a Weyl-reflected highest weight, describing the same representation.

## Connections

Roots and weights are the general language behind the multiplets of [SU(2)](su2-group.md), [SU(3)](su3-group.md) and [SU(N)](sun-groups.md). The highest weight fixes the eigenvalues of the [Casimir operators](casimir-operators.md), through $c_2=(\lambda,\lambda+2\delta)$ with $\delta$ half the sum of the positive roots. A representation whose weights are half-integers in SU(2) language, such as spin one half, is a [spinor](spinors.md) representation. Weight diagrams also give the selection rules of the [Wigner-Eckart theorem](wigner-eckart-theorem.md) for larger groups: an operator whose components carry weight $\nu$ can connect a state of weight $\mu$ only to one of weight $\mu+\nu$. In gauge theories the roots tell which gauge bosons connect which states: the six off-diagonal gluons carry the six roots of colour SU(3).
