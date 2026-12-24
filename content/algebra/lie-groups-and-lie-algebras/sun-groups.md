---
id: algebra/lie-groups-and-lie-algebras/sun-groups
title: SU(N)
summary: The general special unitary groups, their generators and fundamental representations.
prerequisites: [algebra/lie-groups-and-lie-algebras/su3-group]
tags: [sun, generators, fundamental-representation]
aliases: [gruppo SU(N), gruppo speciale unitario, gruppi speciali unitari]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: Special unitary group
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Special_unitary_group
    license: CC-BY-SA-4.0
    note: "Dimension n squared minus 1, rank n minus 1, centre of n-th roots of unity, compact and simply connected, physicists' factor one half in the generators."
  - title: Georgi–Glashow model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Georgi%E2%80%93Glashow_model
    license: CC-BY-SA-4.0
    note: "SU(5) unification (1974): fermions in the conjugate 5 and the 10, X and Y bosons from the adjoint 24, proton decay not observed."
---

$\mathrm{SU}(N)$ is the group of $N\times N$ complex matrices $U$ with $U^\dagger U=\mathbb 1$ and $\det U=1$. It is the group of all changes of orthonormal basis in an $N$-dimensional complex space, with one overall phase removed. The cases $N=2$ and $N=3$, treated in [SU(2)](su2-group.md) and [SU(3)](su3-group.md), follow a general pattern, and this page collects it: how many generators there are and what they look like, which representations come first, and the few formulas in $N$ that are used again and again. The same formulas serve the weak interaction ($N=2$), colour ($N=3$), grand unified theories ($N=5$) and the study of gauge theory at large $N$.

## Definition and dimension

Write $U=\exp(\mathrm i\theta_aT_a)$ with real parameters $\theta_a$. Then $U^\dagger U=\mathbb 1$ for all small $\theta_a$ requires $T_a^\dagger=T_a$, and the identity $\det\exp(A)=\exp(\operatorname{tr}A)$ turns $\det U=1$ into $\operatorname{tr}T_a=0$. The [Lie algebra](lie-groups-and-lie-algebras.md) $\mathfrak{su}(N)$ is therefore the space of traceless Hermitian $N\times N$ matrices (see [Hermitian and unitary matrices](../linear-algebra/hermitian-unitary-orthogonal-matrices.md)). A Hermitian matrix has $N$ real diagonal entries and $N(N-1)/2$ independent complex entries above the diagonal, $N+N(N-1)=N^2$ real parameters in all; tracelessness removes one:

$$
\dim \mathrm{SU}(N)=N^2-1 .
$$

Dropping the determinant condition gives $\mathrm U(N)$, with $N^2$ parameters; the extra one is the overall phase $\mathrm e^{\mathrm i\alpha}\mathbb 1$. The group $\mathrm{SU}(N)$ is compact, since the columns of $U$ are unit vectors and all entries are bounded, and simply connected.

## A basis of generators

The Pauli and Gell-Mann matrices generalise directly. Let $E_{jk}$ be the matrix with $1$ in row $j$, column $k$ and zeros elsewhere. For every pair $j<k$ take

$$
S_{jk}=\tfrac12\left(E_{jk}+E_{kj}\right),\qquad A_{jk}=-\tfrac{\mathrm i}{2}\left(E_{jk}-E_{kj}\right),
$$

and for $l=1,\dots,N-1$ the diagonal matrices

$$
D_l=\frac{1}{\sqrt{2l(l+1)}}\,\mathrm{diag}(\underbrace{1,\dots,1}_{l},-l,0,\dots,0).
$$

These are Hermitian and traceless, and they satisfy the standard normalisation $\operatorname{tr}(T_aT_b)=\tfrac12\delta_{ab}$: for instance $\operatorname{tr}D_l^2=(l+l^2)/(2l(l+1))=\tfrac12$. There are $N(N-1)/2$ matrices $S_{jk}$, as many $A_{jk}$, and $N-1$ matrices $D_l$, in total $N(N-1)+N-1=N^2-1$. For $N=2$ they are $\sigma_x/2,\sigma_y/2,\sigma_z/2$; for $N=3$ they are the eight $\lambda_a/2$, with $D_2=\mathrm{diag}(1,1,-2)/\sqrt{12}=\lambda_8/2$. The commutators define the structure constants, $[T_a,T_b]=\mathrm i f_{abc}T_c$. The $D_l$ commute with each other and no larger commuting set exists, so the rank is $N-1$.

![Left: a traceless Hermitian 5 by 5 matrix, with 10 complex entries above the diagonal giving 20 generators and 5 real diagonal entries of zero trace giving 4, total 24. Right: the same 24 generators split by the blocks 3 + 2 into 8 for SU(3), 3 for SU(2), 1 for U(1) and 12 mixing the blocks](../../../figures/algebra/lie-groups-and-lie-algebras/sun-generator-count.svg)

The left panel of the figure shows this counting on the entries of a $5\times5$ matrix; the right panel is used in the worked example.

## The completeness relation and the Casimir

Together with $\mathbb 1/\sqrt{2N}$, the $T_a$ form a basis of all complex $N\times N$ matrices, orthogonal under $\operatorname{tr}(AB)$ with norm $\tfrac12$. Any matrix $M$ can thus be expanded as $M=\frac1N(\operatorname{tr}M)\,\mathbb 1+2\sum_a\operatorname{tr}(MT_a)\,T_a$. Writing this out in components, $M_{ij}=\frac1N\delta_{ij}M_{kk}+2(T_a)_{ij}(T_a)_{lk}M_{kl}$, and demanding that it hold for every $M$ gives

$$
\sum_a (T_a)_{ij}(T_a)_{kl}=\frac12\left(\delta_{il}\delta_{jk}-\frac1N\,\delta_{ij}\delta_{kl}\right).
$$

Setting $j=k$ and summing over it yields $\sum_aT_aT_a=C_F\,\mathbb 1$, where

$$
C_F=\frac12\left(N-\frac1N\right)=\frac{N^2-1}{2N}
$$

is the quadratic Casimir of the fundamental representation (see [Casimir operators](casimir-operators.md)). A quicker check of the value: taking the trace of $\sum_aT_aT_a=C_F\mathbb 1$ gives $\tfrac12(N^2-1)=C_FN$. For the adjoint representation the corresponding number is $C_A=N$, defined by $f_{acd}f_{bcd}=C_A\delta_{ab}$.

## Fundamental, conjugate and adjoint representations

The fundamental representation $\mathbf N$ acts on column vectors with $N$ complex components, $\psi\to U\psi$. The conjugate representation $\bar{\mathbf N}$ has $\psi\to U^*\psi$. For $N\ge3$ these are inequivalent; for $N=2$ they are equivalent, because $\sigma_yU^*\sigma_y=U$, which is why spin up and down form one doublet. All other representations occur in tensor products of $\mathbf N$ and $\bar{\mathbf N}$. In particular the products $M_{ij}=\psi_i\bar\chi_j$ transform as $M\to UMU^\dagger$, the trace is invariant, and

$$
\mathbf N\otimes\bar{\mathbf N}=\mathbf 1\oplus(\mathbf{N^2-1}),
$$

the singlet plus the adjoint, of dimension $N^2-1$. Counting: $N^2=1+(N^2-1)$. The product $\mathbf N\otimes\mathbf N$ splits into a symmetric part of dimension $N(N+1)/2$ and an antisymmetric part of dimension $N(N-1)/2$, which add up to $N^2$. More generally the antisymmetric tensors with $k$ indices form a representation of dimension $\binom Nk$. Because $\det U=1$, the fully antisymmetric symbol with $N$ indices is invariant, and it converts $N-1$ antisymmetric indices into one conjugate index: the antisymmetric tensors with $N-1$ indices are the $\bar{\mathbf N}$. General symmetry patterns are classified by [Young tableaux](../group-theory/permutation-group-and-young-tableaux.md).

The matrices that commute with the whole group are the multiples $\zeta\mathbb 1$; unitarity needs $|\zeta|=1$ and the determinant needs $\zeta^N=1$. The centre therefore consists of the $N$ complex $N$-th roots of unity. For $N=2$ it is $\{\pm\mathbb 1\}$, the two elements that $\mathrm{SU}(2)$ sends to the identity rotation.

## Worked example: SU(5)

For $N=5$ the dimension is $5^2-1=24$ and the rank is $4$: $10$ matrices $S_{jk}$, $10$ matrices $A_{jk}$ and $4$ diagonal ones. The products are $\mathbf5\otimes\bar{\mathbf5}=\mathbf1\oplus\mathbf{24}$ and $\mathbf5\otimes\mathbf5=\mathbf{15}\oplus\mathbf{10}$, with $5\cdot6/2=15$, $5\cdot4/2=10$ and $15+10=25$. The Casimir is $C_F=24/10=2.4$.

Now split the five components as $3+2$. Generators acting only on the first three components form an $\mathrm{SU}(3)$, with $8$ generators; those acting only on the last two form an $\mathrm{SU}(2)$, with $3$. One diagonal generator commutes with both,

$$
T_Y=\sqrt{\tfrac35}\;\mathrm{diag}\!\left(-\tfrac13,-\tfrac13,-\tfrac13,\tfrac12,\tfrac12\right),
$$

traceless because $3\cdot(-\tfrac13)+2\cdot\tfrac12=0$ and correctly normalised because $\tfrac35\left(3\cdot\tfrac19+2\cdot\tfrac14\right)=\tfrac35\cdot\tfrac56=\tfrac12$. The remaining generators fill the two $3\times2$ off-diagonal blocks: $6$ complex entries, $12$ generators. The total is $8+3+1+12=24$, as it must be. This is the embedding of the gauge group $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm U(1)$ of the Standard Model used in the grand unified model of Georgi and Glashow (1974). One generation of fermions fits in $\bar{\mathbf5}\oplus\mathbf{10}$, and the $12$ mixing generators correspond to new gauge bosons, called $X$ and $Y$, that would let the proton decay. Proton decay has not been observed, and the measured lower limit on the proton lifetime contradicts the prediction of this simplest model.

## Checks and limiting cases

For $N=1$ the formulas give dimension $0$: the only $1\times1$ unitary matrix with determinant $1$ is the number $1$. For $N=2$: dimension $3$, rank $1$, $C_F=\tfrac34=j(j+1)$ at $j=\tfrac12$, and $C_A=2=j(j+1)$ at $j=1$, since the adjoint of $\mathrm{SU}(2)$ is the spin-one representation. For $N=3$: dimension $8$, rank $2$, $C_F=\tfrac43$, the colour factor of quark-gluon interactions, and $C_A=3$. For large $N$, $C_F\to N/2$ and $C_A/C_F\to2$: an adjoint index behaves like a pair of fundamental indices, as $\mathbf N\otimes\bar{\mathbf N}$ suggests.

## Common mistakes

- **Counting $N^2$ generators.** That is $\mathrm U(N)$. The trace condition removes one, and it is why colour has eight gluons and not nine.
- **Mixing normalisations.** The Pauli and Gell-Mann matrices have $\operatorname{tr}(\lambda_a\lambda_b)=2\delta_{ab}$; the generators are $T_a=\lambda_a/2$. Using $\lambda_a$ in place of $T_a$ multiplies every Casimir by $4$.
- **Taking the rank to be $N$.** There are $N$ diagonal entries but only $N-1$ traceless diagonal matrices.
- **Assuming $\bar{\mathbf N}$ is equivalent to $\mathbf N$.** True only for $N=2$.
- **Calling $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm U(1)$ "almost" $\mathrm{SU}(5)$.** The subgroup has $12$ of the $24$ generators; the other half mixes quarks with leptons.

## Use in physics

Gauge theories with group $\mathrm{SU}(N)$ have $N^2-1$ gauge bosons: three $W$ bosons for the weak $\mathrm{SU}(2)$ and eight gluons for colour $\mathrm{SU}(3)$; see [gauge connections](../../geometry/differential-geometry/fiber-bundles-and-gauge-connections.md). In the large-$N$ limit the number of gauge bosons grows like $N^2$ while matter fields in the fundamental grow like $N$, which organises the expansion of the theory in powers of $1/N$. The systematic description of all representations, through the $N-1$ commuting generators and their eigenvalues, is the subject of [roots and weights](roots-and-weights.md).
