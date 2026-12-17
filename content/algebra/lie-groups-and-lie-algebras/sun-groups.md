---
id: algebra/lie-groups-and-lie-algebras/sun-groups
title: SU(N)
summary: The general special unitary groups, their generators and fundamental representations.
prerequisites: [algebra/lie-groups-and-lie-algebras/su3-group]
tags: [sun, generators, fundamental-representation]
aliases: [gruppo SU(N)]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

$\mathrm{SU}(N)$ is the group of $N\times N$ complex matrices $U$ with $U^\dagger U=\mathbb 1$ and $\det U=1$. The cases $N=2$ and $N=3$ treated in [SU(2)](su2-group.md) and [SU(3)](su3-group.md) follow a general pattern, which this page collects. It also underlies grand unified theories and large-$N$ studies of gauge theory.

## Dimension and generators

The Lie algebra $\mathfrak{su}(N)$ is the space of traceless Hermitian $N\times N$ matrices $T_a$ (taking $U=\exp(\mathrm i\theta^aT_a)$). Hermitian $N\times N$ matrices have $N^2$ real parameters; tracelessness removes one:

$$
\dim \mathrm{SU}(N)=N^2-1 .
$$

A standard basis is normalised by $\operatorname{tr}(T_aT_b)=\tfrac12\delta_{ab}$, with commutators $[T_a,T_b]=\mathrm i f_{abc}T_c$. It contains $N(N-1)/2$ symmetric and $N(N-1)/2$ antisymmetric off-diagonal generators and $N-1$ diagonal ones, which gives $N(N-1)+N-1=N^2-1$. The number $N-1$ of commuting generators is the rank.

## Fundamental and conjugate representations

The fundamental representation $\mathbf N$ acts on column vectors with $N$ complex components, $\psi\to U\psi$. The conjugate representation $\bar{\mathbf N}$ has $\psi\to U^*\psi$. For $N\ge3$ these are inequivalent; for $N=2$ they are equivalent, because $\sigma_y U^*\sigma_y=U$, which is why spin up and down form one doublet. All other representations occur in tensor products of $\mathbf N$ and $\bar{\mathbf N}$. In particular

$$
\mathbf N\otimes\bar{\mathbf N}=\mathbf 1\oplus(\mathbf{N^2-1}),
$$

the singlet (trace) plus the adjoint, of dimension $N^2-1$. Counting: $N^2=1+(N^2-1)$. The product $\mathbf N\otimes\mathbf N$ splits into a symmetric part of dimension $N(N+1)/2$ and an antisymmetric part of dimension $N(N-1)/2$, which add up to $N^2$.

## Worked example: counting and the Casimir

For $\mathrm{SU}(5)$, relevant in grand unification, the dimension is $24$ and the rank is $4$. For $N=5$, $\mathbf5\otimes\mathbf5=\mathbf{15}\oplus\mathbf{10}$: $5\cdot6/2=15$, $5\cdot4/2=10$, sum $25$. The quadratic Casimir of the fundamental, defined by $\sum_aT_aT_a=C_F\,\mathbb 1$ (see [Casimir operators](casimir-operators.md)), equals

$$
C_F=\frac{N^2-1}{2N}.
$$

Check: taking the trace, $\operatorname{tr}\sum_aT_aT_a=\tfrac12(N^2-1)$ and $\operatorname{tr}\mathbb 1=N$, so $C_F=(N^2-1)/(2N)$. For $N=2$ it gives $3/4=j(j+1)$ with $j=\tfrac12$; for $N=3$, $4/3$, the familiar colour factor of quark--gluon interactions.

## Use in physics

Gauge theories with group $\mathrm{SU}(N)$ have $N^2-1$ gauge bosons: three $W$ bosons for the weak $\mathrm{SU}(2)$ and eight gluons for colour $\mathrm{SU}(3)$. In the large-$N$ limit the number of gauge bosons grows like $N^2$ while matter fields in the fundamental grow like $N$, which organises the expansion of the theory in powers of $1/N$.
