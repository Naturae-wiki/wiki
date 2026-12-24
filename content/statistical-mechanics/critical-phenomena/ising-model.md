---
id: statistical-mechanics/critical-phenomena/ising-model
title: Ising model
summary: A lattice of binary spins with nearest-neighbour interactions, the simplest model of a phase transition, solved exactly in one and two dimensions.
prerequisites: [statistical-mechanics/canonical-and-grand-canonical-ensembles/partition-function]
tags: [statistical-mechanics, ising-model, phase-transitions, transfer-matrix, magnetism]
aliases: [modello di Ising]
references:
  - title: Ising model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ising_model
    license: CC-BY-SA-4.0
    note: Checked the history (Lenz, Ising, Peierls, Onsager, Yang), the absence of order in one dimension and the lack of an exact solution in three.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A piece of iron cooled below about $1043\unit K$ can magnetize by itself, although each atom interacts strongly only with atoms close to it. How can short-range forces make $10^{23}$ atoms agree? The Ising model is the simplest system in which this question can be answered by calculation. It keeps two ingredients only: variables that can take two values, and a preference of neighbours for the same value.

## The idea in words

Put an arrow on each site of a lattice and let it point up or down. Neighbouring arrows lower the energy when they agree. Two tendencies then compete. Energy favours the two configurations in which all arrows are parallel. Entropy favours disorder, because there are far more mixed configurations than aligned ones. At low temperature energy wins, and at high temperature entropy wins.

The surprising part is how the change happens. In one dimension order is lost at any temperature above zero. In two or more dimensions there is a sharp **critical temperature** $T_\text{c}$: below it a finite fraction of the spins stays aligned over the whole lattice, and above it there is no net alignment.

Wilhelm Lenz proposed the model in 1920 and gave it to his student Ernst Ising, who solved the one-dimensional case in his 1924 thesis. Rudolf Peierls argued in 1936 that the two-dimensional model does order, and Lars Onsager solved the square lattice without field exactly in 1944.

## Precise statement

Each of the $N$ sites of a [lattice](../../condensed-matter-physics/crystal-structure/crystal-lattices.md) carries a **spin** $s_i = +1$ or $-1$, a pure number. A microstate is a choice of all the spins, so there are $2^N$ of them. Its energy is

$$
E = -J\sum_{\langle ij\rangle}s_is_j - h\sum_i s_i
$$

- $\langle ij\rangle$ means that each pair of nearest neighbours is counted once.
- $J$ is the **coupling**, in joules. With $J>0$ (**ferromagnetic**) a parallel pair has energy $-J$ and an antiparallel pair $+J$. With $J<0$ neighbours prefer to be opposite.
- $h$ is the **field**, also in joules. For a magnetic moment $\mu$ in a flux density $B$ it is $h = \mu B$.

The equilibrium properties follow from the [partition function](../canonical-and-grand-canonical-ensembles/partition-function.md) $Z = \sum e^{-\beta E}$, summed over all microstates, with $\beta = 1/k_\text{B}T$. The **magnetization per spin** is $m = \frac1N\sum_i\langle s_i\rangle$, between $-1$ and $1$. Since $\partial\ln Z/\partial h = \beta\langle\sum_is_i\rangle$, we have $m = -\partial f/\partial h$, where $f = -(k_\text{B}T/N)\ln Z$ is the free energy per spin. The **spontaneous magnetization** is the value of $m$ when $N\to\infty$ first and $h\to0^+$ afterwards.

## Exact solution in one dimension

Take a closed ring of $N$ spins, with $s_{N+1} = s_1$. Share the field term between the two ends of each bond, so that the Boltzmann factor becomes a product of terms $T_{s,s'} = e^{\beta Jss'+\beta h(s+s')/2}$, one per bond. These are the entries of the **transfer matrix**

$$
\mathsf T = \begin{pmatrix} e^{\beta(J+h)} & e^{-\beta J}\\ e^{-\beta J} & e^{\beta(J-h)}\end{pmatrix}
$$

Summing over a spin shared by two consecutive bonds is a matrix multiplication, and closing the ring gives a trace. Hence $Z = \mathrm{tr}\,\mathsf T^N = \lambda_+^N+\lambda_-^N$, with the [eigenvalues](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md)

$$
\lambda_\pm = e^{\beta J}\cosh\beta h \pm\sqrt{e^{2\beta J}\sinh^2\beta h + e^{-2\beta J}}
$$

For $N\to\infty$ the larger one dominates, so $f = -k_\text{B}T\ln\lambda_+$. Differentiating with respect to $h$,

$$
m = \frac{\sinh\beta h}{\sqrt{\sinh^2\beta h + e^{-4\beta J}}}
$$

At any $T>0$ this vanishes smoothly as $h\to0$: there is no spontaneous magnetization.

The **correlation function** shows how far spins influence each other. At $h=0$ the eigenvectors are $(1,\pm1)/\sqrt2$. A factor $s_i$ inserted in the sum acts as the matrix $\mathrm{diag}(1,-1)$, which exchanges the two eigenvectors. Between two spins a distance $r$ apart, $\lambda_-$ therefore replaces $\lambda_+$, and for a long chain

$$
\langle s_is_{i+r}\rangle = \left(\frac{\lambda_-}{\lambda_+}\right)^r = (\tanh\beta J)^r = e^{-r/\xi},\qquad \xi = -\frac{1}{\ln\tanh\beta J}
$$

The **correlation length** $\xi$, here in lattice spacings, is finite at every $T>0$.

An entropy argument explains why. In an open chain, reversing all spins beyond a chosen bond creates one *domain wall*, which costs only $2J$. The wall can sit at any of about $N$ bonds, an entropy $k_\text{B}\ln N$. For large $N$ the free energy change $2J - k_\text{B}T\ln N$ is negative, so walls appear and destroy the order.

## Two dimensions

On a square lattice a reversed island is bounded by a closed loop. A loop of $L$ bonds costs $2JL$, which grows with its size. The number of loops of length $L$ through a given place is at most about $3^L$, since a path that does not turn back has at most three choices per step. The total weight of such loops is at most of order $(3e^{-2\beta J})^L$, which is tiny for all large $L$ when $T$ is low. Large islands are then suppressed and the order survives. This is the core of Peierls' argument.

**Location of the transition.** Write $K = \beta J$, take $h=0$ and ignore the lattice edges. Since $ss'=\pm1$, each bond gives $e^{Kss'} = \cosh K\,(1+ss'\tanh K)$. Expand the product over the $2N$ bonds. Summing over the spins cancels every term in which some spin appears an odd number of times. What remains are the graphs $G$ in which each site touches an even number of chosen bonds:

$$
Z = 2^N(\cosh K)^{2N}\sum_G(\tanh K)^{|G|}
$$

where $|G|$ is the number of bonds. Alternatively, describe a configuration by its domain walls. They form the same kind of even graphs, on the lattice of plaquette centres, which is again square. Each wall segment costs $2J$, so $Z = 2e^{2NK}\sum_Ge^{-2K|G|}$. The two sums are the same function if the couplings $K$ and $K^*$ satisfy $\tanh K = e^{-2K^*}$. This **duality**, found by Kramers and Wannier, exchanges high and low temperature. If there is exactly one transition it must sit where $K = K^*$. Then $\tanh K = e^{-2K}$, which is equivalent to $\sinh2K = 1$, and

$$
k_\text{B}T_\text{c} = \frac{2J}{\ln(1+\sqrt2)} = 2.2692\,J
$$

Onsager's full solution confirms this value and gives a heat capacity that diverges logarithmically at $T_\text{c}$. The spontaneous magnetization, announced by Onsager and proved by C. N. Yang in 1952, is

$$
m = \left[1-\sinh^{-4}(2J/k_\text{B}T)\right]^{1/8}\qquad(T<T_\text{c})
$$

and zero above $T_\text{c}$. The figure plots it beside typical configurations.

![Left: exact spontaneous magnetization of the square-lattice Ising model against temperature, with three temperatures marked, a below, b at and c above the critical temperature 2.269 J/k. Right: simulated 32 by 32 configurations at these temperatures, almost uniform in a, with reversed islands of many sizes in b, and with small patches of both signs in c](../../../figures/statistical-mechanics/critical-phenomena/ising-square-lattice.svg)

At $T_\text{c}$ the simulated $32\times32$ lattice still has a magnetization of $0.72$, although the exact value for an infinite lattice is zero. A finite lattice has no sharp transition.

In three dimensions a transition exists, but no exact solution is known. Simulations of the simple cubic lattice give $k_\text{B}T_\text{c}\approx4.51\,J$.

## Worked example

Let $J/k_\text{B} = 100\unit K$ and compare a chain with a square lattice.

**Chain at $50\unit K$.** Here $\beta J = 2$, so $\tanh2 = 0.9640$ and $\xi = 27.3$ spacings. Spins ten sites apart have correlation $0.9640^{10} = 0.693$, yet $m=0$ without field. A tiny field $h = 0.01\,k_\text{B}T$ already gives $m = 0.0100/\sqrt{0.0100^2+e^{-8}} = 0.479$. For an isolated spin the same field would give $\tanh0.01 = 0.010$.

**Square lattice.** The critical temperature is $226.9\unit K$. At $200\unit K$, $\sinh(2J/k_\text{B}T) = \sinh1 = 1.1752$ and $m = (1-0.5243)^{1/8} = 0.911$. At $220\unit K$ it is $0.785$, and at $226\unit K$ still $0.613$. The order collapses within the last few kelvin.

## Checks

**Dimensions.** $\beta J$ and $\beta h$ are ratios of energies, so all arguments of the functions above are pure numbers, and $k_\text{B}T_\text{c}/J$ is one too.

**No coupling.** For $J = 0$ the chain formula gives $m = \sinh\beta h/\cosh\beta h = \tanh\beta h$, the result for independent two-level spins.

**Low temperature.** In one dimension $\xi\approx\frac12e^{2\beta J}$ for $\beta J\gg1$. It diverges only as $T\to0$, so the chain behaves as if its critical temperature were zero. In two dimensions $m\to1$.

**Small rings.** For eight spins, adding all $256$ Boltzmann factors by computer reproduces $\lambda_+^8+\lambda_-^8$.

## Common mistakes

- **Expecting $m\ne0$ from the finite sum at $h=0$.** Reversing all spins leaves $E$ unchanged, so for finite $N$ the average is exactly zero at every temperature. Order appears only when $N\to\infty$ is taken before $h\to0$.
- **Counting bonds twice.** A square lattice has $2N$ bonds, not $4N$. Doubling them doubles $T_\text{c}$.
- **Generalizing from one dimension.** The result for the chain does not extend to higher dimensions. Dimension decides whether order is possible.
- **Taking the spins as quantum spins.** They are classical two-valued variables without dynamics. A simulation adds a dynamics by hand, usually as a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md).
- **Reading the model as a realistic magnet.** In iron the moments can point in any direction and electrons are mobile. The model describes well only materials whose moments are confined to one axis. Its value for other systems lies near the critical point.

## Connections

The page applies the [canonical ensemble](../canonical-and-grand-canonical-ensembles/partition-function.md) to interacting units. With "up" read as an occupied cell and "down" as an empty one, the same model describes a liquid and its vapour. The *mean-field theory* page replaces the neighbours by their average, and *critical exponents* describes how $m$ and $\xi$ behave near $T_\text{c}$. The *renormalization group* explains why very different systems share that behaviour. Random couplings lead to *spin glasses*, and spins with more components to the *O(n) models*.
