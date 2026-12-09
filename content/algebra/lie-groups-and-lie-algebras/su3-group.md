---
id: algebra/lie-groups-and-lie-algebras/su3-group
title: SU(3)
summary: The eight-parameter special unitary group of flavor and color symmetry in particle physics.
prerequisites: [algebra/lie-groups-and-lie-algebras/su2-group]
tags: [su3, quarks, flavor, color]
aliases: [gruppo SU(3)]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

$\mathrm{SU}(3)$ is the group of complex $3\times3$ unitary matrices with unit determinant. It has $3^2-1=8$ parameters. It is the gauge group of quantum chromodynamics (colour) and the approximate flavour symmetry that organises the light quarks $u,d,s$ and the hadrons built from them.

## Generators

The Lie algebra is spanned by eight traceless Hermitian matrices, the Gell-Mann matrices $\lambda_a$, $a=1,\dots,8$. The first three embed the Pauli matrices of [SU(2)](su2-group.md) in the upper-left block, for example

$$
\lambda_3=\mathrm{diag}(1,-1,0),\qquad
\lambda_8=\frac{1}{\sqrt3}\,\mathrm{diag}(1,1,-2),
$$

and the other five are off-diagonal. They are normalised by $\operatorname{tr}(\lambda_a\lambda_b)=2\delta_{ab}$. With $T_a=\lambda_a/2$ the algebra reads

$$
[T_a,T_b]=\mathrm i f_{abc}T_c ,
$$

where the real, totally antisymmetric structure constants include $f_{123}=1$, $f_{147}=f_{246}=f_{257}=f_{345}=\tfrac12$, $f_{156}=f_{367}=-\tfrac12$ and $f_{458}=f_{678}=\sqrt3/2$.

**Check.** $\operatorname{tr}\lambda_8=(1+1-2)/\sqrt3=0$ and $\operatorname{tr}\lambda_8^2=(1+1+4)/3=2$, consistent with the normalisation.

## Only two generators commute

$\lambda_3$ and $\lambda_8$ are diagonal and commute; no further generator commutes with both. The number of mutually commuting generators, here $2$, is the rank, see [roots and weights](roots-and-weights.md). They correspond to the third component of isospin $I_3=\lambda_3/2$ and the hypercharge $Y=\lambda_8/\sqrt3$. On the quark triplet $(u,d,s)$:

$$
I_3=\left(\tfrac12,-\tfrac12,0\right),\qquad Y=\left(\tfrac13,\tfrac13,-\tfrac23\right).
$$

The electric charge $Q=I_3+Y/2$ is then $\tfrac23,-\tfrac13,-\tfrac13$ for $u,d,s$, in units of the elementary charge $e$. This is a useful numerical check that the identification of $I_3$ and $Y$ is correct.

## Representations in physics

The fundamental representation $\mathbf 3$ has dimension $3$; its conjugate $\bar{\mathbf 3}$ describes antiquarks. Combining a quark and an antiquark gives

$$
\mathbf 3\otimes\bar{\mathbf 3}=\mathbf 1\oplus\mathbf 8,
$$

with dimensions $3\times3=9=1+8$. The octet is the adjoint representation, which contains the pseudoscalar mesons $\pi,K,\eta$. Three quarks give $\mathbf 3\otimes\mathbf 3\otimes\mathbf 3=\mathbf 1\oplus\mathbf 8\oplus\mathbf 8\oplus\mathbf{10}$ ($27=1+8+8+10$), so baryons occur as octets and decuplets, such as the nucleon octet and the $\Delta$ decuplet.

## Colour

When $\mathrm{SU}(3)$ is promoted to a local (gauge) symmetry acting on colour, the eight generators correspond to the eight gluons, and the structure constants $f_{abc}$ determine how gluons interact with each other. Observable hadrons are colour singlets, the $\mathbf 1$ in the decompositions above. In contrast, the flavour $\mathrm{SU}(3)$ is only approximate, broken by the mass difference between the strange quark and the $u,d$ quarks.
