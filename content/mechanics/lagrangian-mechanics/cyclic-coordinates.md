---
id: mechanics/lagrangian-mechanics/cyclic-coordinates
title: "Cyclic coordinates"
summary: "Coordinates absent from the Lagrangian and their conserved conjugate momenta."
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations]
tags: [analytical-mechanics, conservation-laws]
aliases: [coordinate cicliche, coordinate ignorabili]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A generalized coordinate that does not appear in the Lagrangian (only its velocity does) is called **cyclic** or **ignorable**. Its conjugate momentum is conserved.

## Generalized momentum

The momentum conjugate to $q_j$ is

$$
p_j = \frac{\partial L}{\partial\dot q_j}
$$

For a Cartesian coordinate it is the ordinary momentum $m\dot x$; for an angle it is an angular momentum. For a charged particle in a magnetic field it includes a term from the vector potential ([velocity-dependent potentials](velocity-dependent-potentials.md)).

## Conservation

[Lagrange's equation](lagranges-equations.md) for $q_j$ reads $\dot p_j = \partial L/\partial q_j$. If $L$ does not depend on $q_j$,

$$
\frac{\partial L}{\partial q_j} = 0 \quad\Rightarrow\quad p_j = \text{const}
$$

## Examples

- **Free particle:** $L = \frac12 m(\dot x^2 + \dot y^2 + \dot z^2)$; all three coordinates are cyclic, all three momentum components are conserved.
- **Central force in polar coordinates:** $L = \frac12 m(\dot r^2 + r^2\dot\theta^2) - U(r)$; $\theta$ is cyclic and $p_\theta = mr^2\dot\theta$, the angular momentum, is conserved.
- **Symmetric top:** the Euler angles $\phi$ and $\psi$ are cyclic, giving two conserved angular momenta ([symmetric top](../rigid-body/symmetric-top.md)).

## Eliminating cyclic coordinates

Since $p_j$ is a constant, a cyclic coordinate can be removed from the problem. The correct way is through the **Routhian** $R = L - p_j\dot q_j$, written in terms of the remaining variables: it acts as a Lagrangian for them. For the central-force problem this produces the [effective potential](../gravitation-and-central-forces/effective-potential.md):

$$
R = \tfrac12 m\dot r^2 - \left(U(r) + \frac{p_\theta^2}{2mr^2}\right)
$$

Simply substituting $\dot\theta = p_\theta/(mr^2)$ into $L$ would give the wrong sign for the centrifugal term.

## Choice of coordinates

Whether a coordinate is cyclic depends on the choice of coordinates: the symmetry of a problem is made manifest by choosing coordinates adapted to it. A cyclic coordinate is the simplest case of a continuous symmetry, and its conserved momentum the simplest case of [Noether's theorem](noethers-theorem.md).
