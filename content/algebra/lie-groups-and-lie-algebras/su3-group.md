---
id: algebra/lie-groups-and-lie-algebras/su3-group
title: SU(3)
summary: The eight-parameter special unitary group of flavor and color symmetry in particle physics.
prerequisites: [algebra/lie-groups-and-lie-algebras/su2-group]
tags: [su3, quarks, flavor, color]
aliases: [gruppo SU(3), gruppo speciale unitario SU(3)]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: Gell-Mann matrices
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Gell-Mann_matrices
    license: CC-BY-SA-4.0
    note: "Normalisation of the trace to 2, the three SU(2) subalgebras, and the rule that structure constants need an odd number of indices from 2, 5, 7."
  - title: Special unitary group
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Special_unitary_group
    license: CC-BY-SA-4.0
    note: "Dimension 8 and rank 2 of SU(3); centre of SU(n) made of the n-th roots of unity times the identity."
---

$\mathrm{SU}(3)$ is the group of complex $3\times3$ unitary matrices with unit determinant. Where [SU(2)](su2-group.md) mixes two complex components (spin up and down), $\mathrm{SU}(3)$ mixes three: the three colours of a quark, or approximately the three light flavours $u,d,s$. The picture to keep in mind is a plane rather than a line. An $\mathrm{SU}(2)$ multiplet is a row of states labelled by one number $m$; an $\mathrm{SU}(3)$ multiplet is a triangular or hexagonal pattern of states labelled by two numbers, because two generators can be diagonalised at once. The group has $3^2-1=8$ parameters. It is the gauge group of quantum chromodynamics and the approximate flavour symmetry that organises the hadrons.

## Definition and generators

A complex $3\times3$ matrix has $18$ real parameters. Unitarity, $U^\dagger U=\mathbb 1$, is a Hermitian matrix equation, hence $9$ real conditions, and $\det U=1$ fixes one remaining phase: $18-9-1=8$. Equivalently, writing $U=\exp(\mathrm i\theta_aT_a)$, the generators $T_a$ must be Hermitian (for unitarity) and traceless (for $\det U=\exp(\mathrm i\theta_a\operatorname{tr}T_a)=1$), and traceless Hermitian $3\times3$ matrices form a real space of dimension $9-1=8$. The standard basis is $T_a=\lambda_a/2$ with the Gell-Mann matrices

$$
\lambda_1=\begin{pmatrix}0&1&0\\1&0&0\\0&0&0\end{pmatrix},\quad
\lambda_2=\begin{pmatrix}0&-\mathrm i&0\\ \mathrm i&0&0\\0&0&0\end{pmatrix},\quad
\lambda_3=\begin{pmatrix}1&0&0\\0&-1&0\\0&0&0\end{pmatrix},\quad
\lambda_4=\begin{pmatrix}0&0&1\\0&0&0\\1&0&0\end{pmatrix},
$$

$$
\lambda_5=\begin{pmatrix}0&0&-\mathrm i\\0&0&0\\ \mathrm i&0&0\end{pmatrix},\quad
\lambda_6=\begin{pmatrix}0&0&0\\0&0&1\\0&1&0\end{pmatrix},\quad
\lambda_7=\begin{pmatrix}0&0&0\\0&0&-\mathrm i\\0&\mathrm i&0\end{pmatrix},\quad
\lambda_8=\frac{1}{\sqrt3}\begin{pmatrix}1&0&0\\0&1&0\\0&0&-2\end{pmatrix}.
$$

The first three are the Pauli matrices in the upper-left block; $\lambda_4,\lambda_5$ and $\lambda_6,\lambda_7$ repeat $\sigma_x,\sigma_y$ in the other two pairs of rows. All are normalised by $\operatorname{tr}(\lambda_a\lambda_b)=2\delta_{ab}$. For example $\operatorname{tr}\lambda_8=(1+1-2)/\sqrt3=0$ and $\operatorname{tr}\lambda_8^2=(1+1+4)/3=2$, which is where the factor $1/\sqrt3$ comes from. The algebra reads

$$
[T_a,T_b]=\mathrm i f_{abc}T_c ,\qquad f_{abc}=-2\mathrm i\operatorname{tr}\!\left([T_a,T_b]\,T_c\right),
$$

with real, totally antisymmetric structure constants. The independent non-zero ones are $f_{123}=1$, $f_{147}=f_{246}=f_{257}=f_{345}=\tfrac12$, $f_{156}=f_{367}=-\tfrac12$ and $f_{458}=f_{678}=\sqrt3/2$. Every one of them contains an odd number of the indices $2,5,7$, the labels of the imaginary antisymmetric matrices: the commutator of two real symmetric matrices is real and antisymmetric, so it can only be $\mathrm i$ times a combination of $\lambda_2,\lambda_5,\lambda_7$, and the other cases follow in the same way.

## Worked example: one commutator

Multiply out $T_4T_5$ and $T_5T_4$. Only the corner entries are non-zero:

$$
T_4T_5=\frac14\begin{pmatrix}\mathrm i&0&0\\0&0&0\\0&0&-\mathrm i\end{pmatrix},\qquad
T_5T_4=-T_4T_5,\qquad
[T_4,T_5]=\frac{\mathrm i}{2}\,\mathrm{diag}(1,0,-1).
$$

The structure constants predict $[T_4,T_5]=\mathrm i\,(f_{453}T_3+f_{458}T_8)=\mathrm i\left(\tfrac12T_3+\tfrac{\sqrt3}{2}T_8\right)$. With $T_3=\mathrm{diag}(\tfrac12,-\tfrac12,0)$ and $T_8=\mathrm{diag}(1,1,-2)/(2\sqrt3)$,

$$
\tfrac12T_3+\tfrac{\sqrt3}{2}T_8=\mathrm{diag}\!\left(\tfrac14,-\tfrac14,0\right)+\mathrm{diag}\!\left(\tfrac14,\tfrac14,-\tfrac12\right)=\tfrac12\,\mathrm{diag}(1,0,-1),
$$

in agreement. The matrices $T_4$, $T_5$ and $\tfrac12\mathrm{diag}(1,0,-1)$ thus close among themselves like the three spin matrices: they generate an $\mathrm{SU}(2)$ acting on the first and third components.

## Rank two: isospin and hypercharge

$\lambda_3$ and $\lambda_8$ are diagonal and commute, and no further generator commutes with both. The number of mutually commuting generators, here $2$, is the rank. In flavour language they are the third component of isospin $I_3=\lambda_3/2$ and the hypercharge $Y=\lambda_8/\sqrt3$. On the quark triplet $(u,d,s)$:

$$
I_3=\left(\tfrac12,-\tfrac12,0\right),\qquad Y=\left(\tfrac13,\tfrac13,-\tfrac23\right).
$$

The electric charge $Q=I_3+Y/2$ is then $\tfrac23,-\tfrac13,-\tfrac13$ for $u,d,s$, in units of the elementary charge $e$, a numerical check that the identification is right. Each state of a representation is a point $(I_3,Y)$, called a weight.

The six off-diagonal generators combine into raising and lowering operators, as $S_\pm=S_x\pm\mathrm iS_y$ does for spin: $I_\pm=T_1\pm\mathrm iT_2$, $V_\pm=T_4\pm\mathrm iT_5$ and $U_\pm=T_6\pm\mathrm iT_7$. Each is a matrix with a single entry $1$, and it moves a state by a fixed step in the plane: $I_+$ by $(\Delta I_3,\Delta Y)=(1,0)$, $V_+$ by $(\tfrac12,1)$, $U_+$ by $(-\tfrac12,1)$, and the lowering operators by the opposite steps. These six steps are the roots of the algebra, the subject of [roots and weights](roots-and-weights.md). Together with suitable diagonal combinations, each pair generates an $\mathrm{SU}(2)$ subalgebra, called $I$-spin (mixing $u,d$), $V$-spin ($u,s$) and $U$-spin ($d,s$).

![Left: weights of the quark triplet u, d, s as circles on a solid triangle and of the antiquarks as squares on a dashed inverted triangle, in the plane of isospin I₃ and hypercharge Y. Right: the nine quark plus antiquark weights, a hexagon carrying the pions and kaons, and three states at the centre](../../../figures/algebra/lie-groups-and-lie-algebras/su3-quark-weights.svg)

The figure shows the weights of the triplet, of its conjugate, and of their product. The six corners of the hexagon sit exactly at the six root steps listed above.

## Representations in physics

The fundamental representation $\mathbf 3$ acts as $q\to Uq$. The conjugate $\bar{\mathbf 3}$, with $\bar q\to U^*\bar q$, describes antiquarks and has the opposite weights. The two are not equivalent: the weights of $\mathbf 3$ are not symmetric under a change of sign, as the two triangles show. This differs from $\mathrm{SU}(2)$, where $m=\pm\tfrac12$ is symmetric and the conjugate doublet is equivalent to the doublet.

A quark and an antiquark form the nine products $M_{ij}=q_i\bar q_j$, which transform as $M\to UMU^\dagger$. The trace $\operatorname{tr}M$ is invariant, a singlet, and the traceless part has $8$ independent components that transform among themselves:

$$
\mathbf 3\otimes\bar{\mathbf 3}=\mathbf 1\oplus\mathbf 8,\qquad 3\times3=9=1+8 .
$$

The octet is the adjoint representation, the one carried by the generators themselves. The pseudoscalar mesons $\pi,K,\eta$ fill it. Two quarks give $\mathbf 3\otimes\mathbf 3=\mathbf 6\oplus\bar{\mathbf 3}$, symmetric plus antisymmetric ($9=6+3$); the antisymmetric combination $\epsilon_{ijk}q_jq'_k$ transforms as an antitriplet because $\det U=1$. Three quarks give $\mathbf 3\otimes\mathbf 3\otimes\mathbf 3=\mathbf 1\oplus\mathbf 8\oplus\mathbf 8\oplus\mathbf{10}$ ($27=1+8+8+10$), so baryons occur as octets and decuplets, such as the nucleon octet and the $\Delta$ decuplet. The bookkeeping of symmetries is done with [Young tableaux](../group-theory/permutation-group-and-young-tableaux.md).

Irreducible representations are labelled by two non-negative integers $(p,q)$, matching the rank, with dimension

$$
d(p,q)=\tfrac12(p+1)(q+1)(p+q+2).
$$

Check: $d(1,0)=d(0,1)=3$, $d(2,0)=6$, $d(1,1)=8$, $d(3,0)=10$. A second check uses the quadratic [Casimir operator](casimir-operators.md): summing the squares of the generators above gives $\sum_aT_aT_a=\tfrac43\mathbb 1$ on the triplet, the value $(N^2-1)/(2N)$ at $N=3$ derived on the page [SU(N)](sun-groups.md).

## Colour and flavour

When $\mathrm{SU}(3)$ is promoted to a local (gauge) symmetry acting on colour, the eight generators correspond to the eight gluons, and the structure constants $f_{abc}$ determine how gluons interact with each other; the geometric language is that of [gauge connections](../../geometry/differential-geometry/fiber-bundles-and-gauge-connections.md). Observable hadrons are colour singlets, the $\mathbf 1$ in the decompositions above: a quark with an antiquark, or three quarks. Colour symmetry is exact. The flavour $\mathrm{SU}(3)$ is only approximate, broken by the mass difference between the strange quark and the $u,d$ quarks, which is why the members of a flavour multiplet have similar but unequal masses.

## Common mistakes

- **Nine gluons.** $\mathbf 3\otimes\bar{\mathbf 3}$ has nine states, but the singlet is not part of the adjoint: the group has eight generators and there are eight gluons. Nine would correspond to $\mathrm U(3)$.
- **Treating $\mathbf 3$ and $\bar{\mathbf 3}$ as the same.** They have the same dimension but opposite weights, and no change of basis turns one into the other.
- **Reading SU(3) as three independent SU(2) groups.** $I$-, $U$- and $V$-spin share the two diagonal generators and do not commute with each other; three independent copies would need nine generators and rank three.
- **Dropping the factor in $\lambda_8$.** Without $1/\sqrt3$ the normalisation $\operatorname{tr}(\lambda_a\lambda_b)=2\delta_{ab}$ fails and the listed $f_{abc}$ change.
- **Confusing colour with flavour.** They are two different uses of the same group: one exact and gauged, the other approximate and global.

## Where it leads

Everything here repeats for $N\times N$ matrices; [SU(N)](sun-groups.md) collects the general counting. The weight diagrams are developed systematically in [roots and weights](roots-and-weights.md), and the labels of representations by invariants in [Casimir operators](casimir-operators.md).
