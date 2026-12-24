---
id: electromagnetism/boundary-value-problems/uniqueness-theorems
title: Uniqueness theorems
summary: A solution of Poisson's equation is fixed by the charge density and the potential or its normal derivative on the boundary.
prerequisites: [differential-equations/partial-differential-equations/laplace-and-poisson-equations]
tags: [electrostatics, boundary-value-problems, poisson-equation, conductors]
aliases: [teoremi di unicità, teorema di unicità per l'equazione di Poisson]
references:
  - title: Uniqueness theorem for Poisson's equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Uniqueness_theorem_for_Poisson%27s_equation
    license: CC-BY-SA-4.0
    note: Checked the proof by subtracting two solutions and using the divergence theorem, the Dirichlet, Neumann and mixed cases, and the condition at infinity.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Electrostatics problems are often solved by inspired guessing: put an imaginary charge behind a metal plate, assume a uniform surface charge on a sphere, try a simple product of functions. The uniqueness theorems are what make such guesses legitimate. They say that once the charges inside a region and the right information on its boundary are fixed, there is only *one* potential, and so only one electric field, that fits. Any method that produces a potential satisfying [Poisson's equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md) and the boundary conditions, however it was found, has produced *the* answer.

## The idea in words

Think of the potential in a region as a stretched elastic sheet. The charges inside push the sheet up or down locally, and the boundary is a frame that holds its edge at fixed heights. Once the pushes and the frame are fixed, the sheet has only one equilibrium shape. Specifying the *slope* of the sheet at the frame instead of its height also fixes the shape, except for the trivial freedom to lift the whole sheet, frame and all, which does not change any slope and so does not change the field.

For conductors there is a second, more physical version. A conductor in equilibrium is an equipotential, but often we know only how much charge it carries, not its potential. Fixing the total charge of every conductor turns out to be just as good: the field is again unique.

## Precise statement

Let $V$ be a region bounded by a closed surface $S$, with outward normal $\vers n$. Let the potential $\phi$, in volts, satisfy

$$
\nabla^2\phi = -\frac{\rho}{\varepsilon_0}\quad\text{in } V
$$

with a given charge density $\rho$ in $\mathrm{C/m^3}$.

**First uniqueness theorem.** If at each point of $S$ either the potential $\phi$ (a *Dirichlet* condition) or its normal derivative $\partial\phi/\partial n = \vers n\cdot\nabla\phi$ (a *Neumann* condition) is prescribed, then the electric field $\vec E = -\nabla\phi$ is unique in $V$. If $\phi$ is prescribed on at least part of $S$, the potential itself is unique; if only $\partial\phi/\partial n$ is given everywhere, $\phi$ is unique up to an additive constant.

**Second uniqueness theorem.** Let $V$ be the space surrounding a set of conductors $C_1, C_2, \dots$, containing a given charge density $\rho$, and let the total charge $Q_i$ on each conductor be given. Then the field $\vec E$ in $V$ is unique.

For a region that extends to infinity the outer surface is taken as a large sphere, with the condition that $\phi \to 0$ at least as fast as $1/r$.

## Proof

**Step 1: the difference is harmonic.** Suppose $\phi_1$ and $\phi_2$ both satisfy the equation and the boundary conditions. Their difference $\psi = \phi_1 - \phi_2$ satisfies $\nabla^2\psi = -\rho/\varepsilon_0 + \rho/\varepsilon_0 = 0$: it obeys Laplace's equation, with no sources.

**Step 2: an integral identity.** For any function, the product rule gives $\nabla\cdot(\psi\nabla\psi) = |\nabla\psi|^2 + \psi\nabla^2\psi$. The last term vanishes here. Integrating over $V$ and using the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md),

$$
\int_V |\nabla\psi|^2\,\dd V = \oint_S \psi\,\frac{\partial\psi}{\partial n}\,\dd A
$$

**Step 3: the boundary term vanishes.** Where $\phi$ is prescribed, $\phi_1 = \phi_2$ on the boundary, so $\psi = 0$. Where $\partial\phi/\partial n$ is prescribed, $\partial\psi/\partial n = 0$. Either way the integrand on the right is zero at every point of $S$.

**Step 4: conclude.** The left side is an integral of a non-negative quantity that equals zero, so $\nabla\psi = 0$ everywhere in $V$: the two fields are identical. Then $\psi$ is a constant, and if $\psi = 0$ anywhere on the boundary that constant is zero.

**The second theorem.** Now the boundary consists of the conductor surfaces and a sphere at infinity. On each conductor both $\phi_1$ and $\phi_2$ are constant, so $\psi$ takes some constant value $\psi_i$ there and comes out of the surface integral. By Gauss's law, $\varepsilon_0\oint_{C_i}\partial\phi/\partial n\,\dd A$ is the charge on $C_i$ (with $\vers n$ pointing into the conductor, out of $V$), the same $Q_i$ for both solutions. Hence

$$
\oint_{C_i}\psi\,\frac{\partial\psi}{\partial n}\,\dd A = \psi_i\oint_{C_i}\frac{\partial\psi}{\partial n}\,\dd A = \psi_i\cdot\frac{Q_i - Q_i}{\varepsilon_0} = 0
$$

On the large sphere of radius $R$, $\psi \sim 1/R$ and $\partial\psi/\partial n \sim 1/R^2$ while the area grows as $R^2$, so that term falls as $1/R$ and vanishes. Step 4 then applies again.

## Worked example: a charge above a grounded plane

A point charge $q = 1.0\unit{nC}$ sits at height $d = 0.10\unit m$ above a large grounded conducting plane. We want the field above the plane. The region $V$ is the half-space $z > 0$; its boundary is the plane, where $\phi = 0$, and the sphere at infinity, where $\phi \to 0$.

**The guess.** Remove the conductor and place an *image charge* $-q$ at depth $d$ below where the plane was. The potential of the pair,

$$
\phi(\vec r) = \frac{q}{4\pi\varepsilon_0}\left(\frac{1}{|\vec r - d\uK|} - \frac{1}{|\vec r + d\uK|}\right)
$$

satisfies Poisson's equation in $V$ (the only charge there is $q$), vanishes on the plane $z = 0$ where the two distances are equal, and falls to zero at infinity. By the first uniqueness theorem it *is* the potential above the plane, even though the image charge is fictitious.

![Field lines of a point charge $+q$ at height $d$ above a grounded conducting plane (solid, above the plane). They meet the plane at right angles. Continued below the plane (dashed), they are the lines of the fictitious image charge $-q$ at depth $d$; the real field inside the conductor is zero](../../../figures/electromagnetism/boundary-value-problems/image-charge-plane.svg)

**Numbers.** At the point $x = 0.10\unit m$, $z = 0.10\unit m$, the distances to the charge and to the image are $0.100\unit m$ and $0.224\unit m$, so

$$
\phi = 8.99\times10^9\times1.0\times10^{-9}\left(\frac{1}{0.100} - \frac{1}{0.224}\right)\unit V = 49.7\unit V
$$

The field just above the plane is normal to it, $E_z = -2qd/[4\pi\varepsilon_0(x^2 + d^2)^{3/2}]$, so the induced surface charge is $\sigma = \varepsilon_0E_z = -qd/[2\pi(x^2 + d^2)^{3/2}]$. Directly under the charge this is $-q/2\pi d^2 = -1.6\times10^{-8}\unit{C/m^2}$. The force on $q$ is the attraction of the image, $q^2/[4\pi\varepsilon_0(2d)^2] = 2.2\times10^{-7}\unit N$, towards the plane.

## Checks

- **Total induced charge.** Integrating $\sigma$ over the plane with rings of area $2\pi x\,\dd x$ gives $-qd\int_0^\infty x\,(x^2 + d^2)^{-3/2}\,\dd x = -qd\cdot\tfrac1d = -q$, as the second theorem's charge bookkeeping and Gauss's law demand.
- **Limit.** As $d \to \infty$ the charge moves away, $\sigma \to 0$ and the force falls as $1/d^2$; as $x \to \infty$ at fixed $d$, $\sigma$ falls as $1/x^3$.
- **Dimensions.** $q/(4\pi\varepsilon_0 r)$ has units $\mathrm{C}/(\mathrm{C^2N^{-1}m^{-2}}\cdot\mathrm m) = \mathrm{N\,m/C} = \mathrm V$.

## Common mistakes

- **Applying the image solution in the wrong region.** The image potential is valid only above the plane. Below it, inside the conductor, the real field is zero.
- **Specifying both $\phi$ and $\partial\phi/\partial n$ on the same part of the boundary.** That over-determines the problem, and generally no solution exists. Uniqueness needs one or the other at each point.
- **Forgetting the condition at infinity.** In an unbounded region, a potential that does not fall off can be added to any solution; requiring $\phi \to 0$ removes it.
- **Thinking uniqueness tells us how to find the solution.** It only guarantees that a solution, once found by any method, is the only one. The work of finding it is done by images, [separation of variables](../../differential-equations/partial-differential-equations/separation-of-variables.md) or Green's functions.
- **Confusing given charge with given potential on a conductor.** Both are valid boundary data, but they are different problems; a conductor with fixed $Q$ adjusts its potential, and one held at fixed potential by a battery adjusts its charge.

## Connections

The theorems rest on the [Laplace and Poisson equations](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md) and the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md). They justify the [method of images](../../differential-equations/greens-functions/method-of-images.md) used above, and the construction of [Green's functions for boundary-value problems](../../differential-equations/greens-functions/greens-functions-for-boundary-value-problems.md), which solve the Dirichlet problem for any charge distribution at once. The second theorem explains electrostatic shielding: the field inside an empty cavity in a conductor is fixed by the cavity wall being an equipotential with no enclosed charge, so it is zero whatever happens outside. The same argument, with a different equation, proves uniqueness for steady heat conduction and for the *magnetostatic* potential.
