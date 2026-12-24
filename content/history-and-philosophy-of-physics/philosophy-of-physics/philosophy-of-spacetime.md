---
id: history-and-philosophy-of-physics/philosophy-of-physics/philosophy-of-spacetime
title: Philosophy of spacetime
summary: Debates over absolute versus relational space and time, and the nature of spacetime in relativity.
prerequisites: []
tags: [philosophy-of-physics, spacetime, absolute-space, relationalism, relativity]
aliases: [filosofia dello spaziotempo, spazio assoluto e relativo]
references:
  - title: "Absolute space and time"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Absolute_space_and_time"
    license: "CC-BY-SA-4.0"
    note: "Newton's absolute space and time and rotating-globes example, Leibniz's relational view, Berkeley and Mach, inertial frames, the changes brought by special and general relativity."
  - title: "Bucket argument"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bucket_argument"
    license: "CC-BY-SA-4.0"
    note: "Newton's rotating bucket in the Principia (1687), Mach's reply that the rotation is relative to the rest of the universe, general relativity not fully Machian."
  - title: "Hole argument"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hole_argument"
    license: "CC-BY-SA-4.0"
    note: "Einstein's 1913 hole argument against general covariance, its resolution in 1915 through point coincidences, diffeomorphism-related solutions as physically equivalent."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Physics describes where and when things happen, and so it always presupposes some structure of space and time. The philosophy of spacetime asks what that structure is. Is space a container that would exist even if it were empty, with points that have an identity of their own, or is it only a way of talking about the distances and directions between bodies? Is there a fact about whether something is *really* at rest, or *really* simultaneous with something far away? These questions began as metaphysics, but physics has repeatedly turned them into questions with testable consequences. The two broad positions are **substantivalism**, for which spacetime is an entity in its own right, and **relationalism**, for which only spatial and temporal relations between material things exist.

## Absolute and relational space

In the *Principia* (1687) Newton set out **absolute space**, which "remains always similar and immovable", and **absolute time**, which flows uniformly without relation to anything external. Every body then has a definite absolute velocity. Leibniz, in his correspondence with Samuel Clarke (1715 to 1716), answered that space is nothing but the order of coexisting things, and time the order of successive ones. His main argument was that a universe shifted bodily three metres to the east, or set moving uniformly, would differ from ours in no observable way; since God would have no reason to choose one placement over another, and since things that cannot be told apart are the same, there are no such distinct possibilities and no absolute space.

Newton's strongest argument, already in the *Principia*, concerned rotation, not velocity. In his **bucket experiment**, water in a bucket that is set spinning first stays flat while the bucket turns round it, then is dragged along until it turns with the bucket, and only then rises at the wall into a curved surface. The curvature appears when the water is *at rest* relative to the bucket, so it cannot be caused by motion relative to the bucket; Newton took it as evidence of rotation relative to absolute space. Two globes joined by a cord in otherwise empty space would show the same thing through the tension in the cord.

## Velocity, acceleration and the structure of Newtonian physics

The two arguments are about different things, and the laws of motion settle which is right. Newton's laws keep the same form under a [Galilean transformation](../../mechanics/kinematics/galilean-transformations.md) to a frame moving at constant velocity, so no mechanical experiment detects absolute velocity: Leibniz was right about that. But they do not keep their form in a rotating or accelerating frame, where [fictitious forces](../../mechanics/kinematics/non-inertial-frames.md) appear: acceleration and rotation are measurable, and Newton was right about those.

The structure that captures exactly this is called **Galilean** or neo-Newtonian spacetime (panel a of the figure). It has absolute time, so all observers agree on which events are simultaneous, and it has a distinguished family of straight worldlines, the inertial motions, but no distinguished state of rest. Whether two bodies move uniformly is a fact; which of them is "at rest" is not. This is less than Newton claimed and more than Leibniz allowed: something beyond relations between bodies, the inertial structure, is needed to say which motions are accelerated.

Ernst Mach, in *The Science of Mechanics* (1883), proposed a relational way out: the water curves because it rotates relative to all the matter of the universe, the "fixed stars", and a bucket with walls several leagues thick might change the result. Einstein later called the idea that inertia derives from the distribution of matter **Mach's principle**, and it guided his early work on gravitation.

## Relativity

Special relativity removes absolute time. In Minkowski spacetime (panel b), introduced as a single four-dimensional geometry by Hermann Minkowski in 1908, the invariant structure is the light cone at each event and the interval between events, not simultaneity. Two observers in relative motion slice spacetime into "space at one time" differently, and both slicings are equally good. Spacetime here is still a fixed background, the same whatever matter does, so in this respect special relativity is as absolutist as Newton: inertial motion is built into the geometry.

General relativity makes the geometry dynamical. The metric is a field that obeys equations and is shaped by matter, and gravity is its curvature. Einstein's **hole argument** (1913) seemed to show that a generally covariant theory could not be deterministic: given the metric outside an empty region, smoothly dragging the solution around inside the region (a diffeomorphism) gives another solution that agrees outside. If spacetime points have an identity of their own, these are two different physical situations, and the field equations fail to say which occurs. Einstein's 1915 resolution was that only coincidences of physical events, such as two worldlines meeting, have physical meaning; the two solutions describe the same world. Whether that makes general relativity relational, or leaves a sophisticated form of substantivalism standing, is still debated.

![Spacetime diagrams, time up and one space axis across. (a) Galilean spacetime: absolute simultaneity slices and two inertial worldlines, neither of which is singled out as at rest. (b) Minkowski spacetime with c = 1: the light cone, and the axes of an observer moving at 0.6c, for whom the events A and B are not simultaneous](../../../figures/history-and-philosophy-of-physics/philosophy-of-physics/galilean-and-minkowski-spacetime.svg)

## Worked examples

**The bucket.** In water rotating rigidly at angular velocity $\omega$, the free surface is a paraboloid of height $z=\omega^2r^2/(2g)$ above its lowest point, with $g=9.81\unit{m/s^2}$. A bucket of radius $10\unit{cm}$ turning at two revolutions per second has $\omega=2\pi\times2\approx12.6\unit{rad/s}$, so the water at the wall stands $12.6^2\times0.10^2/(2\times9.81)\approx0.080\unit{m}=8.0\unit{cm}$ above the centre: a large, unmistakable effect of rotation, whatever one says it is relative to.

**Simultaneity.** Two events $1\unit{km}$ apart on the $x$ axis are simultaneous for one observer. For an observer moving along $x$ at $v=0.6c$, with $\gamma=1/\sqrt{1-0.36}=1.25$, the Lorentz transformation gives a time difference $\Delta t'=-\gamma v\Delta x/c^2=-1.25\times0.6\times1000/(3.00\times10^8)\approx-2.5\unit{\mu s}$: the farther event happens earlier. Neither answer is privileged.

## Checks

- **Dimensions.** $\omega^2r^2/g$ is $\mathrm{s^{-2}\,m^2/(m\,s^{-2})}=\mathrm{m}$; $v\Delta x/c^2$ is $\mathrm{(m/s)\,m/(m^2/s^2)}=\mathrm{s}$.
- **Limits.** For $v\ll c$ the simultaneity shift goes to zero and Galilean spacetime returns; for $\omega\to0$ the water is flat.
- **Experiment.** A Foucault pendulum or a gyroscope detects the Earth's rotation without looking outside; in general relativity a rotating mass slightly drags nearby inertial frames (the Lense-Thirring effect), a small Machian ingredient, but the theory as a whole is generally held not to be fully Machian.

## Common mistakes

- **"Relativity shows that everything is relative."** It makes velocity and simultaneity relative, but the interval, the light cones and acceleration are absolute.
- **Equating substantivalism with absolute rest.** One can believe spacetime is real while denying any preferred state of rest, as in Galilean or Minkowski spacetime.
- **Thinking Leibniz's shift argument refutes the bucket.** It concerns uniform shifts and velocities; rotation is not a uniform shift.
- **Reading the hole argument as a physics error.** Its lesson is about what the mathematics represents: points of the manifold, by themselves, are not observable.

## Connections

The debate rests on [Newton's laws](../../mechanics/newtonian-dynamics/newtons-laws.md), on [Galilean transformations](../../mechanics/kinematics/galilean-transformations.md) and on the behaviour of [non-inertial frames](../../mechanics/kinematics/non-inertial-frames.md). The equality of [inertial and gravitational mass](../../mechanics/newtonian-dynamics/inertial-and-gravitational-mass.md) is what let Einstein treat gravity as geometry in the [equivalence principle](../../relativity/foundations-of-general-relativity/equivalence-principle.md), and the [postulates of special relativity](../../relativity/special-relativity/postulates-of-special-relativity.md) replace Galilean by Minkowski spacetime. The questions of what is real in the geometry return in quantum gravity, where background independence is a central requirement.
