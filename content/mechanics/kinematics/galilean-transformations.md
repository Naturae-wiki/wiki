---
id: mechanics/kinematics/galilean-transformations
title: "Galilean transformations"
summary: "The transformation of positions, velocities and accelerations between frames in uniform relative motion."
prerequisites: [mechanics/kinematics/relative-motion]
tags: [kinematics, reference-frames, relativity]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 1, section \"Galilean Relativity\": inertial frames and the principle of Galilean relativity."
aliases: [trasformazioni di Galileo, trasformazioni galileiane]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **Galilean transformations** relate the coordinates of an event in two frames of reference that move relative to each other at constant velocity, assuming, as Newtonian mechanics does, that time is the same for all observers.

## The transformation

Let frame $S'$ move relative to frame $S$ with constant velocity $\vec V$, with origins coinciding at $t = 0$ and parallel axes. An event at position $\vec r$ and time $t$ in $S$ has, in $S'$,

$$
\vec r\,' = \vec r - \vec V t, \qquad t' = t
$$

For $\vec V = V\uI$ this is $x' = x - Vt$, $y' = y$, $z' = z$, $t' = t$.

## Velocities and accelerations

Differentiating with respect to $t = t'$:

$$
\vec v\,' = \vec v - \vec V, \qquad \vec a\,' = \vec a
$$

Velocities add as vectors (the **Galilean law of addition of velocities**, discussed in [relative motion](relative-motion.md)), and the acceleration is the same in both frames.

## Invariance of Newton's laws

Because accelerations are equal, and forces and masses are assumed to be the same for all observers, $\vec F = m\vec a$ holds in $S'$ whenever it holds in $S$. If $S$ is inertial, so is every frame moving at constant velocity relative to it. This is the **principle of Galilean relativity**: no mechanical experiment performed inside a frame can reveal its uniform motion. A passenger in a smooth train cannot tell, by dropping a ball, whether the train is moving.

Distances between simultaneous events, $|\vec r_2 - \vec r_1|$, and time intervals are also invariant. Velocities and kinetic energies are not: they depend on the frame.

## The Galilean group

Galilean transformations, together with translations of space and time and rotations of the axes, form a group: composing two of them gives another, and each has an inverse ($\vec V \to -\vec V$). The symmetry of the laws of mechanics under this group is linked, through [Noether's theorem](../lagrangian-mechanics/noethers-theorem.md), to conservation laws, in particular the uniform motion of the [center of mass](../newtonian-dynamics/center-of-mass.md).

## Limits of validity

The assumption $t' = t$ fails at speeds comparable with the speed of light $c$. Maxwell's equations are not invariant under Galilean transformations: they predict the same $c$ in every frame. Einstein resolved the conflict by replacing the Galilean transformations with the Lorentz transformations of special relativity, which reduce to the Galilean ones when $V \ll c$.
