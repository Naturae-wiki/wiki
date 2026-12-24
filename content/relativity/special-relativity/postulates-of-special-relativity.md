---
id: relativity/special-relativity/postulates-of-special-relativity
title: Postulates of special relativity
summary: The principle of relativity and the constancy of the speed of light, which replace Galilean assumptions.
prerequisites: []
tags: [relativity, special-relativity, inertial-frames, speed-of-light]
aliases: [postulati della relatività ristretta, postulati di Einstein]
references:
  - title: Postulates of special relativity
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Postulates_of_special_relativity
    license: CC-BY-SA-4.0
    note: Checked the statement of the two postulates, Einstein's 1905 paper, and the derivations from the relativity principle alone (Ignatowski, Frank and Rothe).
  - title: Time dilation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Time_dilation
    license: CC-BY-SA-4.0
    note: Checked the light-clock argument and the muon tests (Rossi and Hall; CERN storage ring with gamma 29.327 and lifetime 64.378 microseconds).
  - title: Emission theory (relativity)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Emission_theory_(relativity)
    license: CC-BY-SA-4.0
    note: Checked de Sitter's double-star argument (1913) and the 1964 CERN measurement of photons from fast neutral pions.
  - title: Muon
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Muon
    license: CC-BY-SA-4.0
    note: Muon mean lifetime, 2.197 microseconds.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Special relativity rests on two short statements. The first says that no experiment done inside a laboratory moving uniformly can tell whether the laboratory is moving. The second says that light in vacuum always travels at the same speed, whoever measures it. Each statement sounds harmless. Together they are incompatible with the idea of a single universal time, and everything unusual about relativity, from time dilation to $E = mc^2$, follows from taking both seriously.

## The idea in words

Newtonian mechanics already obeys a principle of relativity. The [Galilean transformations](../../mechanics/kinematics/galilean-transformations.md) leave [Newton's laws](../../mechanics/newtonian-dynamics/newtons-laws.md) unchanged, so a passenger in a smoothly moving train cannot detect the motion by any mechanical experiment. The same transformations, however, add velocities: if a train moves at $V$ and a ball is thrown forward inside it at $u$, the ground sees $u + V$.

In the nineteenth century, Maxwell's theory of electromagnetism predicted waves travelling at a definite speed $c$, fixed by the electric and magnetic constants. Under Galilean velocity addition that speed could hold in only one frame, presumably the rest frame of a medium, the "aether". Experiments designed to detect the Earth's motion through that medium, most famously that of Michelson and Morley in 1887, found nothing.

In his 1905 paper "On the electrodynamics of moving bodies", Einstein proposed keeping the principle of relativity for *all* of physics, electromagnetism included, and accepting the constancy of $c$ as a fact. The price is to give up the Galilean rule $t' = t$: observers in relative motion disagree about time intervals and about which distant events are simultaneous.

## The two postulates

Recall from [reference frames](../../mechanics/kinematics/reference-frames.md) that an inertial frame is one in which a free body moves in a straight line at constant speed.

**Postulate 1 (principle of relativity).** The laws of physics take the same form in every inertial frame. No experiment performed entirely within one inertial frame can single it out as being "at rest".

**Postulate 2 (constancy of the speed of light).** In every inertial frame, light in vacuum travels in all directions at the same speed
$$
c = 299\,792\,458\unit{m/s}
$$
independent of the motion of the source and of the observer.

Since 1983 this value is exact by definition: the SI metre is defined through it. The second postulate therefore no longer appears as a measured number in the SI, but its physical content, that $c$ is the same for all inertial observers and for all sources, remains a testable claim.

Two background assumptions are used along with the postulates: space is homogeneous and isotropic, and time is homogeneous, in every inertial frame. They are what make the later *Lorentz transformations* linear.

## What the postulates imply

**Galilean addition fails.** Suppose a light pulse moves along $x$ at $c$ in frame $S$, and frame $S'$ moves along $x$ at speed $V$. The Galilean rule gives the pulse a speed $c - V$ in $S'$, which contradicts postulate 2 for any $V \neq 0$. So at least one Galilean assumption must go: the one that goes is $t' = t$.

**Transverse lengths are unchanged.** Let two identical rods, each of length $L$, be held perpendicular to the $x$ direction, one at rest in $S$ and one at rest in $S'$, and let them pass each other with paint brushes on their tips. If the moving rod looked shorter to $S$, its brush would mark the inside of the rod of $S$. By postulate 1, $S'$ would then see the rod of $S$ as shorter, and its brush would mark the inside of the rod of $S'$. Both cannot happen, since the marks are facts everyone agrees on. So lengths perpendicular to the motion are the same in both frames.

**Time dilation from a light clock.** A light clock is two parallel mirrors a distance $L$ apart with a pulse bouncing between them, as in the figure. In the clock's rest frame one round trip takes
$$
\Delta\tau = \frac{2L}{c}
$$
Now watch the same clock from a frame in which it moves sideways at speed $v$. The mirror separation is still $L$, by the previous argument. During one round trip, of duration $\Delta t$ in this frame, the clock moves $v\,\Delta t$, so the pulse travels along two sides of a triangle, each of length $\sqrt{L^2 + (v\,\Delta t/2)^2}$. By postulate 2 the pulse still moves at $c$, so
$$
c\,\frac{\Delta t}{2} = \sqrt{L^2 + \Big(\frac{v\,\Delta t}{2}\Big)^2}
$$
Square both sides and solve for $\Delta t$: $\Delta t^2\,(c^2 - v^2) = 4L^2$, hence
$$
\Delta t = \frac{2L/c}{\sqrt{1 - v^2/c^2}} = \gamma\,\Delta\tau, \qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}}
$$
Here $\Delta\tau$ is the **proper time**, measured by a clock at rest relative to the events, and $\gamma \ge 1$ is the Lorentz factor. Any other clock riding with the light clock must keep step with it, otherwise comparing the two would reveal the motion and violate postulate 1. So the result applies to every physical process, not just to light bouncing between mirrors.

![Left: a light clock at rest, where the pulse travels 2L per tick, and the same clock moving at speed v, where it travels the longer zigzag at the same speed c. Right: the Lorentz factor γ against v/c, with 0.98 c (γ ≈ 5.0) and 0.995 c (γ ≈ 10.0) marked](../../../figures/relativity/special-relativity/light-clock.svg)

**Simultaneity is relative.** Put a lamp at the middle of a moving carriage and flash it. In the carriage frame the light reaches both ends at the same instant, since the distances are equal and the speed is $c$ both ways. In the ground frame the light still moves at $c$ both ways, but the rear wall moves towards the flash and the front wall away from it, so the rear is reached first. Two events that are simultaneous in one frame are not simultaneous in another.

## Worked example: muons from the upper atmosphere

Cosmic rays striking the upper atmosphere produce muons, unstable particles with mean lifetime $\tau = 2.197\unit{\mu s}$ in their rest frame. Take a muon made at a height of $15\unit{km}$ moving straight down at $v = 0.995\,c$.

*Without relativity.* The trip takes $t = 15\,000\unit{m}/(0.995 \times 2.998\times10^8\unit{m/s}) = 50.3\unit{\mu s}$, about $22.9$ lifetimes. The fraction surviving would be $e^{-22.9} \approx 1.1\times10^{-10}$: essentially none would reach the ground.

*With relativity.* The Lorentz factor is $\gamma = 1/\sqrt{1 - 0.995^2} = 10.0$. The muon's own clock advances only $50.3/10.0 = 5.02\unit{\mu s}$, or $2.29$ lifetimes, so the surviving fraction is $e^{-2.29} \approx 0.10$. About one muon in ten arrives. Large fluxes of muons are in fact observed at sea level, and comparisons of mountain-top and sea-level counts, first by Rossi and Hall in 1941, agree with the relativistic figure.

## Checks

**Low speeds.** For $v \ll c$, $\gamma \approx 1 + \tfrac12 v^2/c^2$. For a car at $30\unit{m/s}$ the correction is $5\times10^{-15}$, far below anything noticeable, which is why Newtonian mechanics works so well in everyday life. Letting $c \to \infty$ gives $\gamma = 1$ and $\Delta t = \Delta\tau$: Galilean absolute time is recovered.

**Dimensions.** $v/c$ is a ratio of speeds, so $\gamma$ is dimensionless and $\Delta t$ has the units of $\Delta\tau$, as it must.

**The muon's point of view.** By postulate 1 the muon may consider itself at rest, with the Earth rushing up at $0.995\,c$. Its lifetime is then the ordinary $2.197\unit{\mu s}$, so for consistency the atmosphere must be shorter in the direction of motion, by the same factor: $15\unit{km}/10.0 = 1.5\unit{km}$, covered in $1.5\unit{km}/(0.995\,c) = 5.0\unit{\mu s}$, the same $2.29$ lifetimes. This length contraction is derived properly with the *Lorentz transformations*.

**A precision test.** Muons circulating in a storage ring at CERN with $\gamma = 29.327$ were measured to live $64.378\unit{\mu s}$. The prediction $\gamma\tau = 29.327 \times 2.197\unit{\mu s} = 64.43\unit{\mu s}$ agrees to better than one part in a thousand.

**Source independence.** The second postulate also says that the source's speed does not add to the light's. De Sitter argued in 1913 that if it did, the light of binary stars would arrive scrambled, which is not seen; and in 1964 photons emitted by neutral pions moving at about 99.9 per cent of $c$ were timed at CERN and found to travel at $c$, not near $2c$.

## Common mistakes

- **"Moving clocks only look slow."** Time dilation is not an optical illusion caused by light delays. It remains after the travel time of the signals has been subtracted, and it has measurable consequences, such as how many muons reach the ground.
- **"Nothing is absolute any more."** The postulates make the *laws* and the speed $c$ the same for everyone. What becomes frame-dependent is a list of specific quantities: time intervals, lengths along the motion, simultaneity. Proper time and the speed of light are absolute.
- **Applying the result to accelerated observers carelessly.** The postulates are about inertial frames. Accelerated motion can be handled in special relativity by adding up proper time along the path, but an accelerated frame is not equivalent to an inertial one.
- **Confusing the one-way and two-way speed of light.** Experiments measure the round-trip speed of light with a single clock. The one-way speed requires two synchronized clocks, and Einstein's synchronization procedure assumes it equals $c$ in both directions. This is a convention compatible with all experiments, not an extra discovery.
- **Treating the second postulate as essential to the mathematics.** Ignatowski in 1910, and Frank and Rothe in 1911, showed that the relativity principle plus homogeneity and isotropy already restricts the transformations to a family with one invariant speed, possibly infinite. Experiment fixes it to $c$; an infinite value would give back the Galilean case.

## Connections

The postulates generalize the Galilean relativity of [Galilean transformations](../../mechanics/kinematics/galilean-transformations.md) and the velocity rules of [relative motion](../../mechanics/kinematics/relative-motion.md). The next page, *Lorentz transformations*, turns them into explicit formulas relating the coordinates of an event in two frames; from those follow length contraction, the relativistic velocity addition rule, and the invariance of the spacetime interval. Mathematically, the transformations that preserve the speed of light form the [Lorentz and Poincaré groups](../../algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups.md). The role of $c$ in defining the metre is discussed on the page on [SI units](../../experimental-methods/measurement-and-uncertainty/si-units.md).
