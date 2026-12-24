---
id: relativity/special-relativity/length-contraction
title: Length contraction
summary: "Lengths measured along the direction of motion are shorter than proper length."
prerequisites: [relativity/special-relativity/lorentz-transformations]
tags: [relativity, special-relativity, proper-length, simultaneity, ladder-paradox]
aliases: [contrazione delle lunghezze, lunghezza propria]
references:
  - title: Length contraction
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Length_contraction
    license: CC-BY-SA-4.0
    note: Checked proper length, the simultaneity condition, the history (FitzGerald 1889, Lorentz 1892, Einstein 1905), the indirect evidence, and the visual appearance (Terrell and Penrose 1959).
  - title: Ladder paradox
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ladder_paradox
    license: CC-BY-SA-4.0
    note: Checked the resolution by the relativity of simultaneity, the order of the door events in the two frames, and what happens if the ladder is stopped inside.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

How long is a train that is passing you at full speed? You cannot walk along it with a tape measure. You can, however, mark where its two ends are *at one instant*, and then measure the distance between the marks at leisure. The words "at one instant" carry the whole subject. Observers in relative motion disagree about which distant events happen at the same time, so they mark the ends differently and find different lengths. The largest value is found by those riding on the train.

## The idea in words

The **proper length** of a body is its length in the frame in which it is at rest. There it does not matter when the two ends are marked, since they are not going anywhere. In a frame in which the body moves, it matters very much: mark the rear first and the front a moment later, and the front will have run on, making the body seem too long. The only sensible definition of the length of a moving body is therefore the distance between the positions of its ends at the same time *in the frame that measures*.

With this definition, a moving body is shorter along its direction of motion than the same body at rest. Its dimensions at right angles to the motion do not change.

## Statement

Let a rod have proper length $L_0$ and move with constant speed $v$ in the direction of its own length. In the frame in which it moves its length is

$$
L = \frac{L_0}{\gamma} = L_0\sqrt{1 - \frac{v^2}{c^2}},\qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}},
$$

with $L$ and $L_0$ in metres, $v$ and the speed of light $c$ in metres per second. Since $\gamma \ge 1$, $L \le L_0$: among all inertial frames, the rest frame gives the greatest length.

## Derivation from the Lorentz transformations

Let the rod be at rest in the frame $S'$, which moves at $v$ along the $x$ axis of $S$. Its ends have fixed positions in $S'$, a distance $\Delta x' = L_0$ apart *at any times whatever*. In $S$, mark the positions of the two ends at the same time. These are two events with $\Delta t = 0$, and $\Delta x = L$ by definition. The [Lorentz transformation](lorentz-transformations.md) for differences gives

$$
\Delta x' = \gamma\,(\Delta x - v\,\Delta t)\quad\Rightarrow\quad L_0 = \gamma\,(L - 0),
$$

so $L = L_0/\gamma$.

It helps to see what $S'$ thinks of this procedure. For the same two events,

$$
\Delta t' = \gamma\left(\Delta t - \frac{v\,\Delta x}{c^2}\right) = -\frac{\gamma v L}{c^2} = -\frac{v L_0}{c^2}.
$$

The time difference is not zero. According to $S'$ the front end was marked *earlier* than the rear end, by $vL_0/c^2$. In that interval the ruler of $S$, with the front mark on it, moved backwards along the rod by $v\times vL_0/c^2$. By the time the rear is marked, the two marks are only $L_0(1 - v^2/c^2) = L_0/\gamma^2$ apart. The ruler of $S$ is itself contracted by $\gamma$ in $S'$, so this distance reads $\gamma\times L_0/\gamma^2 = L_0/\gamma$ on it. So $S'$ agrees on the number that $S$ obtained, and explains it by marks not made together. No observer finds an inconsistency; they disagree only about what "at the same time" means.

## A second derivation: timing the passage

The length of a moving rod can also be found with one clock. Fix a clock at a point of $S$ and record the time $\Delta\tau$ between the passage of the front end and that of the rear end. The rod moves at $v$, so $L = v\,\Delta\tau$.

Seen from the rod, the clock travels at speed $v$ from one end to the other, a distance $L_0$, in the time $\Delta t' = L_0/v$. The two passages happen at the same place in $S$, so $\Delta x = 0$, and the time transformation gives $\Delta t' = \gamma\,\Delta\tau$. Then

$$
L = v\,\Delta\tau = \frac{v\,\Delta t'}{\gamma} = \frac{L_0}{\gamma}.
$$

The contraction of the rod in one frame and the slowness of the clock in the other are the same fact described twice.

## Tilted rods, areas and volumes

Only the component along the motion contracts. A rod with proper length $L_0$, at an angle $\theta_0$ to the direction of motion in its rest frame, has components $L_0\cos\theta_0/\gamma$ and $L_0\sin\theta_0$ in $S$. Its length and angle there are

$$
L = L_0\sqrt{1 - \frac{v^2}{c^2}\cos^2\theta_0},\qquad \tan\theta = \gamma\tan\theta_0 ,
$$

where the first follows from $\cos^2\theta_0/\gamma^2 + \sin^2\theta_0 = 1 - (v^2/c^2)\cos^2\theta_0$. A rod at $45^\circ$ moving at $0.8\,c$ has $L = 0.825\,L_0$ and is inclined at $59^\circ$: moving rods lean towards the perpendicular.

A body of proper volume $V_0$ has volume $V = V_0/\gamma$, since one of three dimensions shrinks. The number of particles in it does not depend on the frame, so their number density is *greater* by the factor $\gamma$ in the frame in which the body moves. This is how a neutral wire carrying a current can acquire a net charge density in another frame.

## Worked example: the ladder and the garage

A ladder of proper length $5\unit{m}$ is carried at $v = 0.8\,c$ through a garage of proper length $4\unit{m}$, with a door at each end. Here $\gamma = 1/\sqrt{1 - 0.64} = 5/3$.

*In the garage frame* the ladder is $5/\gamma = 3\unit{m}$ long. It fits, with a metre to spare. Let the front enter at $t = 0$. The rear enters when the ladder has moved $3\unit{m}$, at $ct = 3/0.8 = 3.75\unit{m}$, and the front reaches the exit at $ct = 4/0.8 = 5\unit{m}$. Between these two times both doors can be shut, and the ladder is inside.

*In the ladder frame* it is the garage that is short, $4/\gamma = 2.4\unit{m}$, and the ladder is $5\unit{m}$. It cannot possibly fit. Who is right?

Transform the two events. The rear enters at $(ct, x) = (3.75, 0)\unit{m}$, and the front reaches the exit at $(5, 4)\unit{m}$. With $ct' = \gamma(ct - 0.8\,x)$:

$$
ct'_\text{rear} = \tfrac53\times3.75\unit{m} = 6.25\unit{m},\qquad
ct'_\text{front} = \tfrac53\,(5 - 3.2)\unit{m} = 3.00\unit{m}.
$$

The order is reversed. In the ladder frame the front leaves *before* the rear comes in, and the two doors are never shut together: the exit door shuts and opens again first, and the entrance door shuts later.

![The ladder and the garage to scale, at three moments in each frame. In the garage frame the rear enters before the front reaches the exit, so for a while the ladder is entirely inside. In the ladder frame the front reaches the exit first, and at no time is the whole ladder inside](../../../figures/relativity/special-relativity/ladder-and-garage.svg)

"The ladder is wholly inside" means "both ends are inside *at the same time*", and so it depends on the frame. What does not depend on the frame is every local fact: which door touches which end, and whether anything is hit. In both frames nothing is.

Suppose instead that the exit door stays shut and stops the ladder. The rear cannot know at once, because no signal is faster than light, and it keeps moving until the news arrives. The ladder is really compressed; what follows (bending, breaking, springing back) depends on the material. A perfectly rigid body does not exist in relativity.

## Everyday size, and evidence

For small speeds $L_0 - L \approx L_0v^2/2c^2$. An aircraft $70\unit{m}$ long at $250\unit{m/s}$ is shorter by $2.4\times10^{-11}\unit{m}$, less than the size of an atom. No one has measured the contraction of a macroscopic object directly. The evidence comes from its consequences. Muons made high in the atmosphere reach the ground although they are short-lived: in their own frame the $15\unit{km}$ of air are, at $0.995\,c$, only $1.5\unit{km}$. Collisions of heavy nuclei at high energy show the increased density of the contracted nuclei.

## Checks and limiting cases

- **Dimensions.** $\gamma$ is a pure number, so $L$ is a length.
- **Slow motion.** For $v \to 0$ or $c \to \infty$, $L \to L_0$.
- **Tilted rod.** $\theta_0 = 0$ gives $L_0/\gamma$, and $\theta_0 = 90^\circ$ gives $L_0$, as it must for a transverse length.
- **Near light speed.** $L \to 0$ as $v \to c$, but a body with mass never gets there.

## Common mistakes

- **Marking the ends at different times.** If $\Delta t \ne 0$ in the measuring frame, $\Delta x$ is not a length. Using $\Delta x = \Delta x'/\gamma$ for two arbitrary events is the commonest error.
- **Asking which rod is "really" shorter.** Two identical rods in relative motion are each short in the other's frame. The two statements use different notions of "at the same time", so they do not conflict.
- **Imagining a force that squeezes the body.** FitzGerald in 1889 and Lorentz in 1892 thought of a physical effect of motion through the aether. In Einstein's theory of 1905 nothing is squeezed: a body in uniform motion is not under stress.
- **Confusing measuring with seeing.** An eye or a camera receives light that left different parts of the body at different times. Terrell and Penrose showed in 1959 that a small, fast object looks *rotated* rather than flattened, and a sphere keeps a circular outline.
- **Contracting the transverse dimensions.** The transformation leaves $y$ and $z$ alone.

## Connections

Length contraction is the $\Delta t = 0$ case of the [Lorentz transformations](lorentz-transformations.md), as *time dilation* is the $\Delta x' = 0$ case, and behind both stands the *relativity of simultaneity*. The ladder is easiest to follow on *Minkowski diagrams*. The change of density by the factor $\gamma$ is the first step towards the *four-current*, which joins charge density and current density into one object.
