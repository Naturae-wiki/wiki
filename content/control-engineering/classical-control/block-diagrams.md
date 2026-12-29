---
id: control-engineering/classical-control/block-diagrams
title: Block diagrams
summary: "The graphical algebra of interconnected systems: series, parallel and feedback blocks, and reduction to one transfer function."
prerequisites: [signals-and-systems/linear-systems/transfer-functions]
tags: [control, block-diagrams, transfer-functions, feedback]
aliases: [schemi a blocchi, algebra degli schemi a blocchi, diagrammi a blocchi]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Transfer function"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Transfer_function
    license: CC-BY-SA-4.0
    note: "Supports only the basis: Y(s) = H(s)X(s) with Laplace transforms, linear time-invariant systems, matrices for several inputs, limits for nonlinear systems. The reduction rules are derived on the page."
---

A positioning motor contains an amplifier, a motor, a speed sensor and a position sensor. Each part is simple to describe on its own. The difficulty lies in how they are connected, because the output of one is the input of another, and some signals travel back to the start. A **block diagram** draws exactly this: each box is a part, each arrow is a signal. It is also a way of calculating. A few rules replace groups of boxes by one equivalent box, until a single transfer function from input to output remains.

## The elements

A block diagram of a linear, time-invariant system has four elements.

- A **line with an arrow** carries a signal, written as its Laplace transform, such as $X(s)$. Here $s = \sigma + \mathrm{j}\omega$ is the Laplace variable in $\mathrm{s^{-1}}$ and $\mathrm{j}$ is the imaginary unit.
- A **block** with [transfer function](../../signals-and-systems/linear-systems/transfer-functions.md) $G(s)$ multiplies: its output is $Y(s) = G(s)X(s)$. Initial conditions are zero.
- A **summing junction**, drawn as a circle, adds the incoming signals, each with the sign written beside it. All of them must have the same unit.
- A **take-off point**, drawn as a dot, sends the same signal along several lines. The signal is copied, not divided.

The last point separates a block diagram from a circuit diagram. In a circuit, a current splits at a node. In a block diagram, a signal is information, and every branch receives the full value.

Each block also hides an assumption: its transfer function must be the same after the connection as before. The next block must not disturb, or **load**, the one that feeds it.

## The three basic connections

**Series.** The output of $G_1$ is the input of $G_2$. With the intermediate signal $W$, $W = G_1X$ and $Y = G_2W$, so

$$
Y = G_2G_1\,X .
$$

**Parallel.** The same input enters two blocks and the outputs are added, or subtracted:

$$
Y = G_1X \pm G_2X = (G_1 \pm G_2)\,X .
$$

**Feedback.** The output $Y$ passes through $H$ and returns to a summing junction in front of $G$. For negative feedback, the signal after the junction is $E = R - HY$, and $Y = GE$. Eliminate $E$:

$$
Y = G\,(R - HY) \quad\Rightarrow\quad Y + GH\,Y = G\,R \quad\Rightarrow\quad \frac YR = \frac{G}{1 + GH} .
$$

If the returning signal is added instead, replace $H$ by $-H$ and the denominator becomes $1 - GH$. In words: the *forward path* divided by one plus the *loop gain* for negative feedback, or one minus it for positive feedback. The division requires that $1 + GH$ is not identically zero.

With unity feedback, $H = 1$, the result is $G/(1+G)$.

## Moving junctions and take-off points

In many diagrams the loops overlap, and none of the three patterns can be isolated. The remedy is to move a junction or a take-off point across a block and correct the affected branch, so that every output keeps its value.

- **Junction moved from the input to the output of $G$.** Before the move, $Y = G(X_1 + X_2) = GX_1 + GX_2$. After it, $X_1$ alone passes through the original block, so the branch of $X_2$ needs its own block $G$.
- **Junction moved from the output to the input of $G$.** Before, $Y = GX_1 + X_2 = G\,(X_1 + X_2/G)$. The branch of $X_2$ needs a block $1/G$.
- **Take-off moved from the input to the output of $G$.** The branch carried $X$ and now receives $GX$, so it needs $1/G$.
- **Take-off moved from the output to the input of $G$.** The branch carried $GX$ and now receives $X$, so it needs $G$.

Two adjacent summing junctions can be exchanged or merged, because addition is commutative and associative. Two adjacent take-off points can also be exchanged. A take-off point may *not* simply be exchanged with a summing junction: the signal before the junction differs from the signal after it.

The block $1/G$ is a tool for calculation. If $G$ has more poles than zeros, its inverse has more zeros than poles and cannot be built exactly, but it normally cancels before the end.

## Worked example: a position servo

A motor must turn a shaft to an angle $Y$ equal to a reference $R$, both in $\mathrm{rad}$. The position error is multiplied by $K_p$. An inner loop measures the shaft speed $\Omega$ with a tachometer of gain $K_t$ and subtracts it before the amplifier $K_a$. The values are

$$
K_p = 1.5\unit{V/rad}, \quad K_a = 5, \quad G_m(s) = \frac{4}{0.5s + 1}\unit{(rad/s)/V}, \quad K_t = 0.2\unit{V/(rad/s)},
$$

with $s$ in $\mathrm{s^{-1}}$. The angle is the integral of the speed, which is the block $1/s$.

![Reduction of a position servo. (a) The full diagram with the inner speed loop. (b) The inner loop is replaced by one block M. (c) The outer loop is replaced by one transfer function T.](../../../figures/control-engineering/classical-control/block-diagram-reduction.svg)

**Step 1, the inner loop.** The forward path is the series $K_aG_m = 20/(0.5s+1)$, and the feedback block is $K_t$. The loop gain is $4/(0.5s+1)$. Therefore

$$
M = \frac{\dfrac{20}{0.5s+1}}{1 + \dfrac{4}{0.5s+1}} = \frac{20}{0.5s + 5} = \frac{4}{0.1s + 1} .
$$

The inner loop has divided both the gain and the time constant by $5$.

**Step 2, the series.** The forward path of the outer loop is

$$
K_p\,M\,\frac1s = \frac{6}{s\,(0.1s+1)} .
$$

**Step 3, the outer loop.** It has unity feedback, so

$$
T = \frac YR = \frac{6}{s\,(0.1s+1) + 6} = \frac{60}{s^2 + 10s + 60} .
$$

Compare with the standard form $\omega_\text{n}^2/(s^2 + 2\zeta\omega_\text{n}s + \omega_\text{n}^2)$, where $\omega_\text{n}$ is the natural frequency and $\zeta$ the damping ratio. This gives $\omega_\text{n} = \sqrt{60} = 7.75\unit{rad/s}$ and $\zeta = 10/(2\cdot7.75) = 0.65$.

**What the tachometer does.** Set $K_t = 0$. Then $M = 20/(0.5s+1)$ and the same steps give $T = 60/(s^2 + 2s + 60)$. The natural frequency is unchanged, but $\zeta$ falls to $0.13$. For a step reference, the [overshoot](transient-response.md) $e^{-\pi\zeta/\sqrt{1-\zeta^2}}$ would be about 66% instead of 7%. The diagram shows why: speed feedback acts on the motor like additional friction.

**A second input.** Suppose a disturbance $D$, expressed as an equivalent voltage, is added just before $G_m$. By superposition, set $R = 0$ and reduce the diagram again from $D$ to $Y$. The forward path is now $G_m/s$, and the two returning paths join in parallel as $K_a(K_t s + K_p)$, because $\Omega = sY$:

$$
\frac YD = \frac{G_m/s}{1 + \dfrac{G_m}{s}\,K_a\,(K_t s + K_p)} = \frac{4}{0.5s^2 + s + 4s + 30} = \frac{8}{s^2 + 10s + 60} .
$$

The numerator has changed and the denominator has not. The characteristic polynomial belongs to the loops, not to the choice of input.

## Checks, mistakes and connections

- **Zero frequency.** At $s = 0$, $T = 60/60 = 1$: the shaft settles at the requested angle. This must be so, because at rest the speed is zero, and with the integrator $1/s$ a constant angle requires $\Omega = 0$. Without a disturbance, zero error follows.
- **Dimensions.** The outer loop gain $K_pM/s$ has units $\mathrm{(V/rad)\cdot((rad/s)/V)\cdot s}$, a pure number. The inner one, $K_aG_mK_t$, is also a pure number. A loop gain with units reveals a missing block.
- **Limiting case.** For $H \to 0$ the feedback formula returns $G$. For $|GH| \gg 1$ it tends to $1/H$.
- **Sign errors.** A minus sign at the junction gives a *plus* in the denominator. Including the minus sign in $H$ as well counts it twice.
- **Using the loop gain as numerator.** The numerator is the forward path $G$ alone, not $GH$. The two agree when $H = 1$.
- **Reducing an outer loop first.** If a take-off point for another path lies inside a loop, that signal disappears when the loop is reduced. Work from the inside outwards, or move the point first.
- **Ignoring loading.** Take two identical RC low-pass filters with $RC = 0.1\unit{s}$. Multiplying their separate transfer functions gives $1/(0.01s^2 + 0.2s + 1)$. Connected directly, the second draws current from the first, and circuit analysis gives $1/(0.01s^2 + 0.3s + 1)$. The product is right if a buffer amplifier separates them.

The rules hold for linear, time-invariant blocks. A saturating amplifier may be drawn as a box, but it cannot be exchanged with its neighbours or multiplied as a transfer function. With several inputs and outputs the blocks become matrices, and their order matters. A reduced diagram can also hide an internal mode whose pole has been cancelled, so an unstable cancellation must be looked for before reducing.

Block diagrams start from the equations of each part, found in [modelling dynamic systems](modelling-dynamic-systems.md). They are the language of [feedback control systems](feedback-control-systems.md), where the factor $1 + GH$ explains both accuracy and instability. The position of the poles of the reduced function as a gain varies is followed by the [root locus](root-locus.md).
