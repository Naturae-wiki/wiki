---
id: geometry/differential-geometry/topology-for-physicists
title: Topology for physicists
summary: Homotopy, homology and characteristic classes as tools for classifying topological defects and gauge sectors.
prerequisites: [geometry/differential-geometry/manifolds]
tags: [topology, homotopy, homology, defects]
aliases: [topologia]
references:
  - title: "Topological defect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Topological_defect"
    license: "CC-BY-SA-4.0"
    note: "Line defects classified by the first homotopy group of the order parameter space, point defects by the second."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Wrap a rubber band around a pole and join its ends. You can stretch it, slide it or twist it, but the number of times it goes around cannot change unless you cut the band or lift it over the top. **Topology** studies properties of this kind, those that survive every continuous deformation. Physics meets them whenever a field is wound around something. A whole number that cannot change by small steps cannot change at all under small disturbances. That is the reason why the vortices of a superfluid last, why magnetic flux is trapped in definite amounts, and why some measured quantities are integers to extraordinary precision.

## The winding number

Consider a complex field $\phi=|\phi|\,e^{\mathrm i\alpha}$ in the plane, and follow its phase $\alpha$ around a closed loop on which $\phi\ne0$. Back at the start the field has its old value, so the phase can have changed only by a multiple of $2\pi$:

$$
n=\frac1{2\pi}\oint\dd\alpha\in\mathbb Z .
$$

The integer $n$ is the **winding number**. In the figure each arrow points along the phase. For $n=0$ the arrows sway and come back. For $n=1$ they make one full turn, and for $n=2$ two turns.

![Fields on a loop with winding numbers 0, 1 and 2. Top: arrows show the direction of the phase $\alpha$ at twelve points. Bottom: the phase along the loop, which ends $2\pi n$ above its starting value. A smooth change of the field moves the curve but cannot change the end point by a fraction of $2\pi$.](../../../figures/geometry/differential-geometry/winding-numbers.svg)

Deform the field smoothly without letting it vanish on the loop. Then $n$ varies continuously, and a continuous quantity that takes only integer values is constant. The same argument shows that something must happen inside. Shrink the loop to a point. A tiny loop sees an almost constant phase, so its winding number is $0$. If $n\ne0$ on the large loop, the argument must fail on the way, and it can fail only where $\phi=0$. Every wound configuration therefore contains a **core** where the field vanishes: a *vortex*.

## Homotopy groups

The general idea is to replace the loop by a sphere and the phase by any set of values. Two continuous maps are **homotopic** if one can be deformed continuously into the other. The classes of maps from the sphere $S^k$ into a space $X$, with one point held fixed, form the **homotopy group** $\pi_k(X)$. For $k=1$ these are classes of loops, and the group product is following one loop after another. Some results used in physics:

- $\pi_1(S^1)=\mathbb Z$: the winding number.
- $\pi_1(S^2)=0$: every loop on a sphere can be shrunk to a point.
- $\pi_k(S^k)=\mathbb Z$: the number of times a sphere wraps another of the same dimension.
- $\pi_1(\mathrm{SO}(3))=\mathbb Z_2$: a rotation carried from $0$ to $2\pi$ is a loop that cannot be shrunk, whereas one carried to $4\pi$ can. This is what makes [spinors](../../algebra/lie-groups-and-lie-algebras/spinors.md) possible. The group [SU(2)](../../algebra/lie-groups-and-lie-algebras/su2-group.md), which is a three-sphere, covers $\mathrm{SO}(3)$ twice and has $\pi_1=0$.

## Defects in ordered media

Suppose the lowest energy of a medium is reached for a whole set $\mathcal V$ of field values. Far from any disturbance the field lies in $\mathcal V$. In three dimensions a line is surrounded by a loop and a point by a sphere, so the homotopy groups of $\mathcal V$ say which defects can exist:

| Condition | Defect | Example |
|---|---|---|
| $\mathcal V$ in separate pieces | wall | the *kink* of a [soliton](../../quantum-field-theory/non-perturbative-solutions/solitons.md) model |
| $\pi_1(\mathcal V)\ne0$ | line | vortices in superfluids and superconductors |
| $\pi_2(\mathcal V)\ne0$ | point | hedgehogs, magnetic monopoles of some field theories |

**Worked example: superfluid helium.** Its state is described by a complex field with $|\phi|$ fixed and $\alpha$ free, so $\mathcal V=S^1$. The velocity is $\vec v=(\hbar/m)\nabla\alpha$, with $m$ the mass of a helium-4 atom and $\hbar=h/2\pi$. The circulation around a loop is

$$
\oint\vec v\cdot\dd\vec\ell=\frac{\hbar}{m}\oint\dd\alpha=n\,\frac hm .
$$

With $h=6.626\times10^{-34}\unit{J\,s}$ and $m=6.646\times10^{-27}\unit{kg}$, the unit is $h/m=9.97\times10^{-8}\unit{m^2/s}$. Around a straight vortex with $n=1$ the speed at distance $r$ is $h/(2\pi mr)$. At $r=1\unit{\mu m}$ this is $1.6\unit{cm/s}$. The units check: $\mathrm{J\,s/kg}=\mathrm{m^2/s}$. The flow cannot slow down gradually, because the circulation has no values between $h/m$ and $0$.

## Counting holes

**Homology** describes the space itself. The **Betti number** $b_k$ counts the independent $k$-dimensional closed surfaces that are not the boundary of anything: $b_0$ is the number of connected pieces, $b_1$ the number of independent loops around holes, $b_2$ the number of enclosed cavities. Their alternating sum is the **Euler characteristic**

$$
\chi=\sum_k(-1)^kb_k .
$$

| Space | $b_0,\,b_1,\,b_2$ | $\chi$ |
|---|---|---|
| circle | $1,\,1,\,0$ | $0$ |
| sphere | $1,\,0,\,1$ | $2$ |
| torus | $1,\,2,\,1$ | $0$ |

For a closed orientable surface with $g$ handles, $\chi=2-2g$. It can also be found by cutting the surface into polygons and counting vertices, edges and faces. A cube gives $V-E+F=8-12+6=2$, the value of the sphere, into which the cube can be deformed.

[Differential forms](differential-forms.md) see the same numbers: $b_k$ is the number of independent closed $k$-forms when two forms that differ by an exact one count as the same. The angle form $\dd\varphi$ on the circle is the one behind $b_1=1$.

## Integers from curvature

An integral of a local quantity can also be a topological number. The **Gauss–Bonnet theorem** says that for a closed surface $M$ with Gaussian [curvature](curvature.md) $K$,

$$
\int_MK\,\dd A=2\pi\chi(M).
$$

For a sphere of radius $a$, $K=1/a^2$ and the area is $4\pi a^2$. The integral is $4\pi=2\pi\cdot2$, whatever the radius. Dent the sphere, and the curvature changes from place to place but its total does not. On a torus the total is zero: the positive curvature of the outer side balances the negative curvature of the inner side.

For a $\mathrm U(1)$ [gauge field](fiber-bundles-and-gauge-connections.md) with field strength $F$ on a closed surface, in units where the charge and $\hbar$ are absorbed in $F$, the **Chern number** is

$$
c_1=\frac1{2\pi}\int F\in\mathbb Z .
$$

A magnetic monopole has $F=\frac n2\sin\theta\,\dd\theta\wedge\dd\varphi$ on a sphere around it, and the integral is $\frac1{2\pi}\cdot\frac n2\cdot4\pi=n$. The same kind of integer, computed from the electron states of a two-dimensional crystal, fixes the plateaux of the Hall conductance at multiples of $e^2/h$ in the *integer quantum Hall effect*.

## Common mistakes and limits

- **"Topologically protected means indestructible."** A vortex can leave through the edge of the sample or annihilate with one of opposite winding. A Hall integer can change if the energy gap closes. The protection holds while the assumptions do.
- **Confusing topological and dynamical conservation.** A winding number is constant for any continuous evolution in which the field does not vanish on the loop, whatever the equations of motion. It does not come from a symmetry, unlike the charges of [Noether's theorem](../../mechanics/lagrangian-mechanics/noethers-theorem.md).
- **Thinking that a non-zero homotopy group produces defects.** It says that they can exist and cannot decay smoothly. Whether they form depends on energy and history.
- **Mixing the two kinds of angle.** The position angle $\varphi$ always grows by $2\pi$ once around the core. The phase $\alpha$ grows by $2\pi n$.

## Connections

Topology is what remains of a [manifold](manifolds.md) when distances are ignored. In physics it enters through boundary conditions and through the set of allowed field values, not through local equations of motion. Line defects can be seen directly as threads in [liquid crystals](../../condensed-matter-physics/soft-matter/liquid-crystals.md), and flux trapped in units of $h/2e$ in rings of [superconductor](../../condensed-matter-physics/superconductivity/superconductivity-phenomenology.md). In gauge theory integers of the same family classify *instantons* and, through index theorems, fix the difference between the numbers of right-handed and left-handed zero modes of the Dirac operator.
