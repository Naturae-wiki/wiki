---
id: geometry/differential-geometry/topology-for-physicists
title: Topology for physicists
summary: Homotopy, homology and characteristic classes as tools for classifying topological defects and gauge sectors.
prerequisites: [geometry/differential-geometry/manifolds]
tags: [topology, homotopy, homology, defects]
aliases: [topologia]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Topology studies the properties of a space that survive continuous deformations, such as whether it has holes or can be shrunk to a point. In physics, these properties label configurations that cannot be turned into one another by smooth changes of the fields: vortices, monopoles, instantons, quantised fluxes. They are conserved for topological reasons rather than because of a dynamical symmetry.

## Homotopy groups

Two maps from a sphere $S^n$ into a space $X$ are homotopic if one can be deformed continuously into the other. The classes of such maps form the homotopy group $\pi_n(X)$. The first, $\pi_1(X)$, is the fundamental group of loops. Some key results:

- $\pi_1(S^1)=\mathbb Z$: a loop is characterised by how many times it winds around the circle.
- $\pi_1(\mathrm{SO}(3))=\mathbb Z_2$: a rotation by $2\pi$ about an axis is a loop that cannot be shrunk, while a rotation by $4\pi$ can. This is the reason for the sign of spinors, and it is why [SU(2)](../../algebra/lie-groups-and-lie-algebras/su2-group.md), which is the three-sphere and has $\pi_1=0$, is the double cover.
- $\pi_2(S^2)=\mathbb Z$ and $\pi_3(S^3)=\mathbb Z=\pi_3(\mathrm{SU}(2))$.

In a field theory with a vacuum manifold $\mathcal V$ (the set of lowest-energy values of the field), $\pi_1(\mathcal V)\ne0$ allows vortex lines, $\pi_2(\mathcal V)\neq0$ allows monopoles and $\pi_3(\mathcal V)\ne0$ allows textures and (through the gauge group) instantons. Example: for a complex scalar field with potential minimum $|\phi|=v$, the vacuum manifold is a circle, $\pi_1=\mathbb Z$, and a vortex with winding number $n$ has $\phi\propto e^{\mathrm in\varphi}$ at large distance, so $\oint\dd\varphi=2\pi n$.

## Homology and Betti numbers

Homology counts holes of each dimension. The $k$-th Betti number $b_k$ is the number of independent $k$-dimensional cycles that are not boundaries. For example $b_0=1$ for a connected space. The circle has $(b_0,b_1)=(1,1)$, the two-sphere $(1,0,1)$, and the torus $(1,2,1)$. The Euler characteristic is the alternating sum

$$
\chi=\sum_k(-1)^kb_k ,
$$

giving $\chi(S^2)=2$ and $\chi(T^2)=1-2+1=0$. For a closed orientable surface of genus $g$, $\chi=2-2g$. It can also be computed from a polyhedral decomposition: for a cube, $V-E+F=8-12+6=2$, correct for a sphere. The [differential forms](differential-forms.md) version, de Rham cohomology, counts closed forms that are not exact, and gives the same Betti numbers. For example, $\dd\varphi$ on the circle is closed but not exact.

## Characteristic classes and index theorems

Characteristic classes are topological invariants of bundles, computed by integrating polynomials of the curvature. The Gauss-Bonnet theorem relates curvature to topology:

$$
\int_MK\,\dd A=2\pi\chi(M).
$$

Check on the sphere of radius $a$: $K=1/a^2$, area $4\pi a^2$, integral $4\pi=2\pi\cdot2$, whatever the radius. On a torus the integral vanishes. For a $\mathrm U(1)$ gauge field on a closed surface the first Chern number

$$
c_1=\frac1{2\pi}\int F
$$

is an integer for a given bundle; for the monopole (see [fiber bundles and gauge connections](fiber-bundles-and-gauge-connections.md)) it is the number of Dirac flux quanta. The quantised Hall conductance in the quantum Hall effect is a Chern number of a band structure, and the number of zero modes of the Dirac operator in an instanton background is another integer fixed by topology (an index theorem).

## Use in physics

Topological invariants are robust: small perturbations of the Hamiltonian or the fields cannot change them, which explains the exact quantisation of the Hall plateaux and the stability of vortices in superfluids and superconductors. They enter via boundary conditions and the choice of a [manifold](manifolds.md), not through local equations of motion.
