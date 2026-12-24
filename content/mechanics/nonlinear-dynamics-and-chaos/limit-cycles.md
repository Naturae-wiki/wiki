---
id: mechanics/nonlinear-dynamics-and-chaos/limit-cycles
title: Limit cycles
summary: Isolated closed trajectories in phase space that attract or repel nearby motion, describing self-sustained oscillations such as those of the van der Pol oscillator.
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/fixed-points]
tags: [dynamical-systems, oscillations, stability]
aliases: [cicli limite]
references:
  - title: "Van der Pol oscillator"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Van_der_Pol_oscillator"
    license: "CC-BY-SA-4.0"
    note: "Origin in vacuum-tube circuits, use of Liénard's theorem, radius two at small nonlinearity, path of the relaxation cycle."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Pluck a guitar string and its sound dies away, louder or softer according to how hard you plucked. Draw a bow across a violin string and it settles, within moments, into a steady vibration that no longer remembers how it began. The second kind of oscillation makes its own rhythm: it draws energy from a steady source and loses it to friction, and the balance between the two selects one amplitude and one period. In [phase space](phase-space.md) this appears as a **limit cycle, a closed loop that stands alone**, with neighbouring trajectories spiralling onto it or away from it. Heartbeats, ticking clocks and electronic oscillators are modelled this way.

## Definition

For an autonomous system $\dot{\vec x} = \vec f(\vec x)$, a **periodic orbit** is a trajectory with $\vec x(t+T) = \vec x(t)$ for some smallest time $T > 0$, its period. A **limit cycle** is a periodic orbit that is isolated: some neighbourhood of it contains no other periodic orbit. It is stable if every trajectory that starts near it approaches it.

The word *isolated* does the work. The closed orbits of a frictionless oscillator are not limit cycles, because there is one for every energy and they lie side by side. A small push moves the oscillator to the next orbit, where it stays. After the same push, a system on a stable limit cycle returns to the old loop.

A Hamiltonian system cannot have a stable limit cycle. The cycle would draw in a whole region of initial states and squeeze its volume towards zero, while [Liouville's theorem](../hamiltonian-mechanics/liouvilles-theorem.md) says that the volume is constant. A limit cycle needs both a source of energy and a loss.

## The van der Pol oscillator

In the 1920s Balthasar van der Pol studied electrical circuits with vacuum tubes. In dimensionless form his equation is

$$
\ddot x - \epsilon(1 - x^2)\,\dot x + x = 0, \qquad \epsilon > 0 ,
$$

where $x$ is the scaled current or voltage and $\epsilon$ measures the strength of the nonlinearity. Multiply by $\dot x$ and define $E = \tfrac12(\dot x^2 + x^2)$. Then

$$
\dot E = \dot x\,(\ddot x + x) = \epsilon(1 - x^2)\,\dot x^2 .
$$

For $|x| < 1$ energy is fed in, for $|x| > 1$ it is taken out. Small motions grow, large ones shrink, and between them there is exactly one stable cycle for every $\epsilon > 0$. Liénard's theorem proves this; the proof is not given here.

![The van der Pol oscillator with $\epsilon = 1$, started close to the origin (solid) and far from it (dashed). Left: in the phase plane both trajectories join the same loop, the thick grey curve; energy is fed in inside the shaded strip and taken out outside it. Right: both displacements end with the same amplitude, close to 2, and the same period, 6.66, but with different phases.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/van-der-pol-cycle.svg)

## Amplitude and period

**Weak nonlinearity, $\epsilon\ll1$.** The motion is nearly $x = A\cos t$, $\dot x = -A\sin t$, with $A$ changing slowly. The energy gained in one period is

$$
\Delta E = \epsilon\int_0^{2\pi}(1 - A^2\cos^2t)\,A^2\sin^2t\,\dd t = \epsilon\pi A^2\left(1 - \frac{A^2}{4}\right),
$$

using $\int_0^{2\pi}\sin^2t\,\dd t = \pi$ and $\int_0^{2\pi}\sin^2t\cos^2t\,\dd t = \pi/4$. Gain and loss balance at $A = 2$, whatever $\epsilon$ is. Since $E = A^2/2$, dividing $\Delta E$ by the period $2\pi$ gives $A\dot A = \tfrac12\epsilon A^2(1 - A^2/4)$, or

$$
\dot A = \frac{\epsilon A}{2}\left(1 - \frac{A^2}{4}\right).
$$

Near $A = 2$, put $A = 2 + a$. The derivative of the right-hand side at $A = 2$ is $-\epsilon$, so $\dot a = -\epsilon a$: deviations die out as $e^{-\epsilon t}$ and the cycle is stable.

**Strong nonlinearity, $\epsilon\gg1$.** Let $w = \dot x/\epsilon + F(x)$ with $F(x) = x^3/3 - x$. The equation becomes $\dot x = \epsilon(w - F(x))$, $\dot w = -x/\epsilon$. Unless $w\approx F(x)$, $x$ moves very fast, so the point clings to the curve $w = F(x)$ and creeps along it. There $F'(x)\dot x = -x/\epsilon$, that is $\dd t = -\epsilon(x^2 - 1)\,\dd x/x$. The creep runs from $x = 2$ to the turning point of $F$ at $x = 1$, where $F = -2/3$. The point then jumps across to $x = -2$, which has the same value $F(-2) = -2/3$. By symmetry the period is twice the creeping time:

$$
T\approx2\epsilon\int_1^2\left(x - \frac1x\right)\dd x = (3 - 2\ln2)\,\epsilon\approx1.614\,\epsilon .
$$

This alternation of slow build-up and sudden release is a **relaxation oscillation**.

## Measuring stability

Cut the cycle with a short line, or a surface in higher dimensions, and record where a nearby trajectory crosses it on successive turns. This return map is a [Poincaré section](poincare-sections.md), and the cycle is one of its fixed points. The factors by which small deviations are multiplied per turn are the **Floquet multipliers**. The cycle is stable if all of them have modulus below $1$.

In the plane there is one such factor. The linearised flow around the loop multiplies areas by $\exp\oint\nabla\cdot\vec f\,\dd t$, and it multiplies displacements along the orbit by exactly $1$, because such a displacement is only a shift in time. The whole area factor therefore belongs to the transverse direction:

$$
M = \exp\left(\int_0^T\nabla\cdot\vec f\big(\vec x(t)\big)\,\dd t\right).
$$

## Worked examples

**A cycle that can be solved.** In polar coordinates let $\dot r = r(1 - r^2)$, $\dot\phi = 1$. The circle $r = 1$ is a closed orbit of period $2\pi$; $r$ grows inside it and shrinks outside. With $\rho = r - 1$, linearising gives $\dot\rho = (1 - 3r^2)|_{r=1}\,\rho = -2\rho$, so $M = e^{-4\pi} = 3.5\times10^{-6}$: one turn all but erases a deviation. In Cartesian coordinates $\nabla\cdot\vec f = 2 - 4r^2 = -2$ on the circle, and the general formula gives the same $M$.

**Van der Pol in numbers.** These values come from integrating the equation numerically:

| $\epsilon$ | amplitude | period $T$ | approximation for $T$ |
|---|---|---|---|
| $0.1$ | $2.000$ | $6.287$ | $2\pi = 6.283$ |
| $1$ | $2.009$ | $6.663$ | neither limit applies |
| $10$ | $2.014$ | $19.08$ | $1.614\,\epsilon = 16.1$ |
| $50$ | $2.003$ | $82.5$ | $1.614\,\epsilon = 80.7$ |

**Check.** At $\epsilon = 0.1$ the integral of the divergence over one period is $-0.629$, so $M = 0.533$. The averaged theory predicts $e^{-2\pi\epsilon} = e^{-0.628} = 0.533$.

## Does a cycle exist?

In the plane two results settle many cases.

**Poincaré–Bendixson theorem** (quoted without proof). If a trajectory stays for all later times in a closed, bounded region that contains no fixed point, it is a periodic orbit or approaches one. In practice one builds a ring that no trajectory can leave, with any fixed point cut out of the middle. The theorem fails in three dimensions, which is why chaos in a flow needs at least three variables.

**Bendixson's criterion.** If $\nabla\cdot\vec f$ is strictly positive, or strictly negative, throughout a region without holes, the region contains no closed orbit. *Proof:* on a closed orbit $\vec f$ is tangent to the curve, so its outward flux is zero; by the divergence theorem the flux equals the integral of $\nabla\cdot\vec f$ over the interior, which is not zero. Example: a pendulum with constant damping $\gamma$ has $\nabla\cdot\vec f = -\gamma$, so it has no closed orbit that encloses a region of the $(\theta,\omega)$ plane. Dulac's extension allows $\vec f$ to be multiplied first by any smooth function $g(\vec x)$, chosen to give $\nabla\cdot(g\vec f)$ one sign.

## Common mistakes and connections

- **Calling every closed orbit a limit cycle.** Without isolation it is just one of a family.
- **Expecting the phase to be restored.** After a push the amplitude recovers but the timing stays shifted. This freedom is what allows oscillators to lock together in [synchronization](synchronization.md).
- **Confusing it with resonance.** A [driven oscillator](../oscillations/driven-oscillator.md) takes its period from the external force. A limit cycle has a period of its own.

Limit cycles rest on the theory of [fixed points](fixed-points.md). They are often born from one in a Hopf [bifurcation](bifurcations.md), and in higher dimensions they can lose stability in turn, on the way to [strange attractors](strange-attractors.md).
