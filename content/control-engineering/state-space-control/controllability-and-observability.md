---
id: control-engineering/state-space-control/controllability-and-observability
title: "Controllability and observability"
summary: "Whether the input can reach every state and the output reveal it, with the rank tests and what a hidden mode means."
prerequisites: [control-engineering/state-space-control/state-space-models]
tags: [controllability, observability, state-space, hidden-modes]
aliases: [controllabilità e osservabilità, raggiungibilità, matrice di controllabilità]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Controllability"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Controllability
    license: CC-BY-SA-4.0
    note: "Checked the definition (any initial to any final state in finite time), the full-rank test, the role of the Gramian and the meaning of stabilisable."
---

Two identical capacitors charge through identical resistors from the same voltage source. If both start empty, their voltages stay equal whatever the source does. No input, however clever, can make one full and the other empty. The system has two states, but from this start the input can move them only along a line. This is a loss of **controllability**. Its mirror image is a loss of **observability**: a part of the state that changes without leaving any trace in the measured output. Before designing a controller or an estimator, we need to know whether either happens.

## Definitions and rank tests

Consider the linear, time-invariant [state-space model](state-space-models.md) with $n$ states

$$
\dot x = Ax + Bu, \qquad y = Cx + Du .
$$

The system is **controllable** if, for any initial state $x_0$, any final state $x_f$ and any time $T > 0$, some input $u(t)$ takes the state from $x_0$ to $x_f$ in the time $T$. It is **observable** if the input and output recorded over an interval $[0, T]$ determine the initial state $x(0)$ uniquely.

Both properties can be tested without solving the equations. Build

$$
\mathcal C = \begin{pmatrix} B & AB & A^2B & \cdots & A^{n-1}B \end{pmatrix}, \qquad
\mathcal O = \begin{pmatrix} C \\ CA \\ \vdots \\ CA^{n-1} \end{pmatrix} .
$$

The system is controllable exactly when $\mathcal C$ has rank $n$, and observable exactly when $\mathcal O$ has rank $n$. With one input, or one output, the matrix is square and the test is that its determinant is not zero. Controllability involves only $A$ and $B$, observability only $A$ and $C$.

## Why the rank decides

**Controllability, necessary.** The solution of the state equation at time $T$ is

$$
x_f - e^{AT}x_0 = \int_0^T e^{A(T-t)}Bu(t)\,\dd t .
$$

By the Cayley-Hamilton theorem, $A^n$ is a combination of $I, A, \dots, A^{n-1}$, and so is every higher power. The exponential series therefore reduces to $e^{As} = \sum_{k=0}^{n-1}\alpha_k(s)A^k$ with scalar functions $\alpha_k$. Insert it:

$$
x_f - e^{AT}x_0 = \sum_{k=0}^{n-1} A^kB\int_0^T \alpha_k(T-t)\,u(t)\,\dd t .
$$

The right side is a combination of the columns of $\mathcal C$. If they do not span the whole space, some final states are out of reach for any input.

**Controllability, sufficient.** Define the **controllability Gramian**, a symmetric $n \times n$ matrix:

$$
W = \int_0^T e^{As}BB^\top e^{A^\top s}\,\dd s .
$$

Suppose $w^\top Ww = 0$ for some vector $w$. This is the integral of $|w^\top e^{As}B|^2$, so $w^\top e^{As}B = 0$ for all $s$ in $[0, T]$. Differentiate $k$ times and set $s = 0$: $w^\top A^kB = 0$ for each $k$, that is, $w^\top\mathcal C = 0$. If the rank is $n$, this forces $w = 0$. Hence $W$ is invertible, and we can choose

$$
u(t) = B^\top e^{A^\top(T-t)}\,W^{-1}\left(x_f - e^{AT}x_0\right) .
$$

Put it in the integral above. With $s = T - t$ the integral becomes $WW^{-1}(x_f - e^{AT}x_0)$, so the target is reached.

**Observability.** The input is known, so its contribution to $y$ can be subtracted. What remains is $y = Ce^{At}x(0)$. Its derivatives at $t = 0$ are $y = Cx(0)$, $\dot y = CAx(0)$, and so on up to $CA^{n-1}x(0)$: stacked together they equal $\mathcal Ox(0)$. If $\mathcal O$ has rank $n$, this can be solved for one $x(0)$. If not, there is a vector $w \ne 0$ with $\mathcal Ow = 0$. By Cayley-Hamilton $Ce^{At}w = 0$ at all times, so $x(0)$ and $x(0) + w$ give the same output.

Transposing $\mathcal O$ gives the controllability matrix of the pair $(A^\top, C^\top)$. This **duality** means that every result about one property gives a result about the other.

## Hidden modes

Suppose the eigenvalues of $A$ are distinct, and use the eigenvectors as coordinates. The equations separate into $\dot z_i = \lambda_iz_i + b_iu$, with $y = \sum_i c_iz_i + Du$. If $b_i = 0$, the input never touches mode $i$. If $c_i = 0$, the output never shows it directly, and no other mode carries news of it. So with distinct eigenvalues and one input, controllable means that all $b_i$ are nonzero; with one output, observable means that all $c_i$ are nonzero.

The transfer function in these coordinates is

$$
G(s) = \sum_{i=1}^n \frac{c_ib_i}{s - \lambda_i} + D .
$$

A mode with $b_i = 0$ or $c_i = 0$ drops out. It is a **hidden mode**: present in the system, absent from $G$. This is what a cancellation of a pole with a zero means.

It can be harmless or dangerous. Take $\dot x_1 = x_1 + u$, $\dot x_2 = -2x_2 + u$ and $y = x_2$, with time in seconds. Then $G = 1/(s + 2)$ looks perfectly stable, while $x_1$ contains a free term growing as $e^t$. An initial value of $1\unit{mV}$ would exceed $20\unit{V}$ after $10\unit{s}$ with $u = 0$, and the output would show nothing. If every uncontrollable mode is stable the system is called **stabilisable**; if every unobservable mode is stable it is **detectable**.

## Worked example: two RC circuits on one source

A source $u$ feeds two separate RC circuits with time constants $\tau_1$ and $\tau_2$. The capacitor voltages obey $\tau_i\dot v_i = u - v_i$, so

$$
A = \begin{pmatrix} -1/\tau_1 & 0 \\ 0 & -1/\tau_2 \end{pmatrix}, \qquad
B = \begin{pmatrix} 1/\tau_1 \\ 1/\tau_2 \end{pmatrix}, \qquad
\det\mathcal C = \begin{vmatrix} 1/\tau_1 & -1/\tau_1^2 \\ 1/\tau_2 & -1/\tau_2^2 \end{vmatrix}
= \frac{1}{\tau_1\tau_2}\left(\frac{1}{\tau_1} - \frac{1}{\tau_2}\right) .
$$

For $\tau_1 = 1\unit{s}$ and $\tau_2 = 2\unit{s}$ the determinant is $0.5 \times 0.5 = 0.25\unit{s^{-3}}$: controllable. For $\tau_1 = \tau_2$ it is zero, as the opening argument said. The difference $v_1 - v_2$ then obeys $\frac{\dd}{\dd t}(v_1 - v_2) = -(v_1 - v_2)/\tau_1$, with no $u$ in it.

What about nearly equal time constants? The figure uses the Gramian input to go from $(0, 0)$ to $(1, 0)\unit{V}$ in $2\unit{s}$. With $\tau_2 = 2\unit{s}$ the input ends at $10.0\unit{V}$. With $\tau_2 = 1.25\unit{s}$ it ends at $26.1\unit{V}$, and $v_1$ swings to $-7.8\unit{V}$ on the way. The rank is $2$ in both cases, but the second is much harder to steer.

![Two RC circuits on one source, with first time constant 1 s, steered from 0 V to the target of 1 V on the first capacitor and 0 V on the second in 2 s. Left: paths in the plane of the two voltages for a second time constant of 2 s (solid) and 1.25 s (dashed). With equal time constants the state starting at the origin cannot leave the dotted line, so the target is unreachable. Right: the required input grows as the time constants approach each other.](../../../figures/control-engineering/state-space-control/input-needed-near-loss-of-controllability.svg)

Now the output, again with $1\unit{s}$ and $2\unit{s}$. If a voltmeter reads only $v_1$, then $C = (1, 0)$ and $CA = (-1, 0)$: rank $1$, so $v_2$ is hidden. If it reads the difference $y = v_1 - v_2$, then

$$
\mathcal O = \begin{pmatrix} 1 & -1 \\ -1 & 0.5 \end{pmatrix}, \qquad \det\mathcal O = 0.5 - 1 = -0.5 ,
$$

and both voltages can be found. Suppose $u = 0$ and at $t = 0$ we record $y = 1\unit{V}$ and $\dot y = -2\unit{V/s}$. Adding the two rows gives $-0.5v_2 = -1$ in volts, so $v_2 = 2\unit{V}$ and $v_1 = 3\unit{V}$. One meter reveals two voltages because they decay at different rates.

## Checks, mistakes and connections

- **Limiting case.** With $n = 1$, $\mathcal C = B$ and $\mathcal O = C$: the input must act on the state, and the output must depend on it.
- **Reaching is not holding.** Controllability means that the state can pass through $x_f$ at time $T$. Staying there needs $Ax_f + Bu = 0$ for some constant $u$, which often has no solution. Here only states with $v_1 = v_2$ can be held.
- **Rank is yes or no.** It ignores limits on the actuator and noise in the sensor. The Gramian says how large an input is needed, and it depends on units and on $T$. In floating-point arithmetic, judge the rank from singular values, not from whether a determinant is exactly zero.
- **More sensors or actuators are not always needed.** One input can control many states if the dynamics couple them or give them different modes.
- **Differentiating real data.** The derivatives of $y$ serve the proof. With noisy signals a [state observer](state-observers.md) recovers the state without them.
- **A change of coordinates changes nothing.** With $x = Pz$, $\mathcal C$ becomes $P^{-1}\mathcal C$, which has the same rank.

The rank tests given here hold for linear, time-invariant models. For a nonlinear system, applying them to its linearisation gives local information, and failure there does not prove that the nonlinear system is uncontrollable.

Controllability is the condition for [pole placement](pole-placement.md) to move every eigenvalue at will, and observability is the same condition for an observer. The [linear-quadratic regulator](linear-quadratic-regulator.md) balances the size of the input against the error, and the [Kalman filter](kalman-filter.md) faces the question of which states the measurements reveal when noise is present.
