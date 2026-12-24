---
id: quantum-field-theory/frontiers/loop-quantum-gravity
title: Loop quantum gravity
summary: Non-perturbative approach to quantum gravity in which space is made of discrete quanta described by spin networks.
prerequisites: [quantum-field-theory/non-abelian-gauge-theories/yang-mills-theory]
tags: [quantum-field-theory, quantum-gravity, loop-quantum-gravity, spin-networks, planck-scale]
aliases: [gravità quantistica a loop, gravità quantistica a anelli]
references:
  - title: "Introduction to Loop Quantum Gravity: Rovelli's lectures on LQG"
    author: Pietropaolo Frisoni
    url: https://arxiv.org/abs/2305.12215
    license: CC-BY-4.0
    note: Checked the area and volume spectra, spin networks, transition amplitudes, the partial results on the classical limit, and the open question of refinement.
  - title: Constraints on Lorentz Invariance Violation from GRB 221009A Using the DisCan Method
    author: Yu Xi, Fu-Wen Shu
    url: https://arxiv.org/abs/2508.00656
    license: CC-BY-4.0
    note: Source of the limit on an energy-dependent speed of light and of the authors' warning about systematic effects.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

General relativity says that gravity is the geometry of spacetime. Quantum theory says that physical fields have quantum states, and that some of their properties take only discrete values. **Loop quantum gravity** (LQG) takes both statements literally and asks what the quantum states of geometry are. It uses the tools of gauge theory: the geometry of space is described by a field like that of [Yang–Mills theory](../non-abelian-gauge-theories/yang-mills-theory.md) with group SU(2). In the resulting theory, areas and volumes have discrete spectra. The approach is unfinished. Its description of quantum space is mathematically well defined, but its dynamics is incompletely understood, and no observation supports or excludes it so far.

## The idea in words

The usual method of quantum field theory splits the metric into a fixed flat background plus a small wave, the graviton field. Applied to general relativity, it requires infinitely many counterterms, so it loses predictive power near the Planck energy, about $1.2\times10^{19}\unit{GeV}$. LQG proposes that the fault lies in the split. Geometry should not be a small disturbance on a fixed stage, because it *is* the stage. The requirement that no background metric be used is called **background independence**.

The picture to keep in mind is a network. Its nodes are small chunks of space, and a link between two nodes is the surface through which they touch. Numbers on nodes and links say how large the volumes and areas are. The network does not lie in space. It is space, in the sense that nothing lies between its nodes.

## The variables

Lengths are kept in ordinary units on this page, with the **Planck length** $\ell_\text P=\sqrt{\hbar G/c^3}=1.616\times10^{-35}\unit{m}$. The geometry of three-dimensional space is written with two fields, where $a=1,2,3$ labels space directions and $i=1,2,3$ an internal direction:

- $E^a_i(x)$, the **densitized triad**. It determines areas. A small piece of the surface $x^3=\text{const}$ has area $\sqrt{E^3_iE^3_i}\,\dd x^1\dd x^2$, with $i$ summed.
- $A^i_a(x)$, the **Ashtekar–Barbero connection**. It is the sum of the spin connection, which compares internal axes at neighbouring points of space, and $\gamma$ times the extrinsic curvature, which tells how space bends inside spacetime. The number $\gamma>0$ is the **Immirzi parameter**. It has no effect on the classical field equations without matter.

Rotating the internal axes at each point is an SU(2) gauge transformation. $A$ transforms as a Yang–Mills potential, with the coupling absorbed in it, and $E$ as the electric field. As in Yang–Mills theory they are conjugate variables:

$$
[\hat A^i_a(x),\hat E^b_j(y)]=8\pi i\,\gamma\,\ell_\text P^2\,\delta^i_j\,\delta^b_a\,\delta^3(x-y).
$$

General relativity is then contained in three constraints on physical states: invariance under SU(2) rotations, invariance under smooth deformations of space, and the **Hamiltonian constraint**, which carries the dynamics.

## The states

The basic operators are not values of $A$ at a point but **holonomies** along paths $e$,

$$
h_e=\mathcal P\exp\left(-i\int_eA^i_aT^i\,\dd x^a\right),\qquad T^i=\tfrac12\sigma_i ,
$$

where $\mathcal P$ orders the factors along the path. A holonomy is the SU(2) matrix that compares internal axes at the two ends, as on the page on [gauge connections](../../geometry/differential-geometry/fiber-bundles-and-gauge-connections.md). Closed paths give the *loops* of the name.

Take a graph. Assign to each link a spin $j=\frac12,1,\frac32,\dots$, meaning that its holonomy is taken in the [representation of SU(2)](../../algebra/lie-groups-and-lie-algebras/su2-group.md) with that spin. At each node, combine the representations that meet there into a gauge-invariant quantity. The result is a **spin network** state. Such states, for all graphs, form a basis of the states invariant under SU(2). A theorem states that, under stated technical assumptions, this is the unique representation of holonomies and fluxes that is compatible with invariance under deformations of space.

## Deriving the area spectrum

Let a small surface be crossed once by a link with spin $j$. By the commutator, $\hat E$ acts as $-8\pi i\gamma\ell_\text P^2$ times the derivative with respect to $A$. Integrate $\hat E^a_i$ over the surface to obtain its flux $\hat E_i$. The surface integral and the integral along the link together remove the three-dimensional delta function. The derivative brings down $-iT^i$ at the crossing point, between the parts $h_1$ and $h_2$ of the holonomy:

$$
\hat E_i\,(h_1h_2)=\mp8\pi\gamma\ell_\text P^2\;h_1T^ih_2 ,
$$

with the sign fixed by the direction of crossing. Apply the operator twice and sum over $i$. In the representation $j$ the matrix $T^iT^i$ equals $j(j+1)$ times the identity, exactly as for the squared angular momentum. Therefore

$$
\hat E_i\hat E_i\,h=(8\pi\gamma\ell_\text P^2)^2\,j(j+1)\,h .
$$

The area is the square root. If the surface is crossed by several links, divide it into pieces with one crossing each and add:

$$
A=8\pi\gamma\,\ell_\text P^2\sum_{\text{links}}\sqrt{j(j+1)} .
$$

The smallest nonzero value in this formula, for one link with $j=\frac12$, is $4\sqrt3\,\pi\gamma\ell_\text P^2$. If nodes lie on the surface, or links run inside it, further discrete values occur, which we leave aside here. Discreteness has not been assumed. It follows because SU(2) is compact, for the same reason that angular momentum is quantized. The volume operator also has a discrete spectrum and acts at the nodes. It gives zero at a node with only three links, such as those in the figure, and can differ from zero with four or more.

![Left: a spin network; circles are nodes, the numbers are the spins of the links, and a dashed surface crossed by links of spin 1/2, 1 and 1/2 has area 3.15 in units of 8πγ times the squared Planck length. Right: allowed areas in the same units; with one link (left column) the values are nearly evenly spaced, with any number of links (right column) they crowd together quickly](../../../figures/quantum-field-theory/frontiers/spin-network-and-area-spectrum.svg)

## Worked example: black holes and the value of γ

The area formula contains the unknown $\gamma$. Black holes suggest a value. The *Bekenstein–Hawking entropy* of a horizon of area $A$ is $S=k_\text BA/4\ell_\text P^2$, from general relativity and quantum fields. In LQG one can count the ways in which links produce the area $A$.

In a simple version of the count, a link of spin $j$ crossing the horizon contributes $2j+1$ states, and links are distinguishable. The number of states then grows as $e^{sA}$. To find $s$, give each configuration a weight $e^{-sA}$ and sum over all of them. With $n$ links the sum is $X^n$, where $X=\sum_j(2j+1)e^{-8\pi\gamma\ell_\text P^2s\sqrt{j(j+1)}}$, and the sum over $n$ begins to diverge at $X=1$. That point gives the growth rate. Requiring $s=1/4\ell_\text P^2$,

$$
\sum_{j=\frac12,1,\dots}(2j+1)\,e^{-2\pi\gamma\sqrt{j(j+1)}}=1\quad\Rightarrow\quad\gamma=0.274 .
$$

The first four terms are $0.450$, $0.263$, $0.143$ and $0.074$. With this $\gamma$ the smallest area for a crossing link is

$$
A_\text{min}=5.97\,\ell_\text P^2=1.56\times10^{-69}\unit{m^2},
$$

and a surface of $1\unit{cm^2}$ would need $6.4\times10^{64}$ links of spin $\frac12$.

The proportionality of entropy and area is a result of the count. The factor $\frac14$ is not, because $\gamma$ was adjusted to obtain it. What supports the idea is that one value serves for black holes of different kinds. Other ways of counting give other values, for example $0.237$, so $\gamma$ is not settled.

## What is established and what is open

- **Proved.** The states, the area and volume operators and their discrete spectra are mathematically well defined. These results hold before the Hamiltonian constraint is imposed. Whether they survive unchanged for fully physical observables is debated.
- **Partly understood.** The dynamics exists in two forms: operators for the Hamiltonian constraint, with ambiguities in their definition, and **spin foams**, sums over histories of spin networks. For large spins, theorems relate the spin-foam amplitudes to a discretized general relativity, with several caveats.
- **Open.** It has not been shown that the full theory reproduces general relativity at large distances. Nor has it been shown that the amplitudes converge as the network is refined.
- **Models.** *Loop quantum cosmology* applies similar methods to homogeneous universes and replaces the initial singularity by a bounce. The symmetry is imposed before quantizing, so this is not yet a result of the full theory.
- **Untested.** Some models inspired by LQG suggested that the speed of light depends slightly on energy. One analysis of the gamma-ray burst GRB 221009A finds that a linear slowing would need an energy scale above $5.4\times10^{19}\unit{GeV}$ at $95\,\%$ confidence, about 4.4 times the Planck energy, although its authors warn of possible systematic effects. This restricts those models. LQG itself has no agreed prediction of such an effect.

## Checks

- **Dimensions.** $\gamma$ and $j$ are numbers, so $A$ has the units of $\ell_\text P^2$.
- **Classical limit of the spectrum.** Changing one large spin by $\frac12$ changes the area by about $4\pi\gamma\ell_\text P^2$, a vanishing fraction of $A$. For $\hbar\to0$ the spacing vanishes.
- **Many links.** Sums of different square roots fill the axis densely at large $A$, as the figure shows. Macroscopic areas are practically continuous.

## Common mistakes

- **Picturing space as a regular lattice of Planck-size cubes.** Spins and graphs vary, and quantum states are superpositions of spin networks.
- **Concluding that discreteness violates relativity.** A minimal eigenvalue does not select a preferred frame. For comparison, discrete angular momentum does not violate rotation symmetry. How local Lorentz invariance is realized in LQG is still studied.
- **Confusing loops with strings.** The loops are paths of holonomies in space, not vibrating objects moving in it.
- **Expecting a unified theory.** LQG quantizes gravity. Matter can be added but is not predicted.

## Connections

The kinematics transfers [Yang–Mills](../non-abelian-gauge-theories/yang-mills-theory.md) variables to geometry, and spin networks resemble states of *lattice gauge theory*, without a lattice spacing. *Black hole thermodynamics* supplies the entropy used above. *String theory* is a different approach, which starts from strings moving in a background spacetime and also aims at the other forces.
