---
id: control-engineering/state-space-control/pole-placement
title: "State feedback and pole placement"
summary: "Choosing the closed-loop eigenvalues of a controllable system with a gain matrix, and Ackermann's formula."
prerequisites: [control-engineering/state-space-control/controllability-and-observability]
tags: [state-feedback, pole-placement, ackermann-formula, state-space]
aliases: [retroazione dello stato, assegnamento degli autovalori, assegnazione dei poli]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Full state feedback"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Full_state_feedback
    license: CC-BY-SA-4.0
    note: "Compared: closed-loop matrix A - BK, gains by matching coefficients of the characteristic polynomial, K not unique with several inputs. Ackermann's formula reproduces its example, K = (3, 3)."
---

Balance a stick upright on your palm. Left alone it falls, and it falls faster the more it leans. You keep it up by moving your hand according to two things: how far the stick leans, and how fast it is tipping. With the right mixture of the two, the falling system becomes one that returns to the vertical, as quickly or as gently as you like. **State feedback** does this in general: measure every state variable, multiply each by a gain, and use the sum as the input. **Pole placement** means computing the gains from the eigenvalues that the closed loop should have.

## Feedback changes the system matrix

Take the [state-space model](state-space-models.md) $\dot x = Ax + Bu$ with $n$ states and one input. Choose the law

$$
u = -Kx + v, \qquad K = \begin{pmatrix} k_1 & k_2 & \cdots & k_n \end{pmatrix},
$$

where $v$ is a new external command. The unit of $k_i$ is the unit of $u$ divided by the unit of $x_i$. Substitute:

$$
\dot x = (A - BK)x + Bv .
$$

The input matrix is unchanged and the dynamics matrix has become $A - BK$. With $v = 0$, the state is $x(t) = e^{(A-BK)t}x(0)$, so the eigenvalues of $A - BK$ decide stability, decay rates and oscillation. They are often called the closed-loop **poles**.

Let the desired eigenvalues be $\mu_1, \dots, \mu_n$, in $\mathrm{s^{-1}}$, with complex values in conjugate pairs so that $K$ is real. The desired characteristic polynomial is

$$
\varphi(s) = (s - \mu_1)\cdots(s - \mu_n) = s^n + \alpha_{n-1}s^{n-1} + \dots + \alpha_1s + \alpha_0 .
$$

The main result is: a gain $K$ exists for every choice of the $\mu_i$ exactly when the pair $(A, B)$ is [controllable](controllability-and-observability.md). With one input, that gain is unique.

## Derivation of Ackermann's formula

**Controllable is enough.** Let $\mathcal C = (B \;\; AB \;\; \cdots \;\; A^{n-1}B)$ be the controllability matrix, invertible by assumption, and call $q^\top$ the last row of $\mathcal C^{-1}$. Since $\mathcal C^{-1}\mathcal C = I$, this row satisfies

$$
q^\top B = q^\top AB = \dots = q^\top A^{n-2}B = 0, \qquad q^\top A^{n-1}B = 1 .
$$

Define new variables $z_1 = q^\top x$, $z_2 = q^\top Ax$, up to $z_n = q^\top A^{n-1}x$. Differentiate them using $\dot x = Ax + Bu$. The input is multiplied by zero in all but the last:

$$
\dot z_1 = z_2, \quad \dot z_2 = z_3, \quad \dots, \quad \dot z_n = q^\top A^nx + u .
$$

So the system is a chain of integrators, with the input entering at the end. We want $z_1$ to obey the equation whose characteristic polynomial is $\varphi$, that is

$$
\dot z_n = -\alpha_{n-1}z_n - \dots - \alpha_1z_2 - \alpha_0z_1 .
$$

Equate the two expressions for $\dot z_n$, solve for $u$, and replace each $z_{k+1}$ by $q^\top A^kx$:

$$
u = -q^\top\left(A^n + \alpha_{n-1}A^{n-1} + \dots + \alpha_1A + \alpha_0I\right)x = -q^\top\varphi(A)\,x .
$$

Comparing with $u = -Kx$ gives **Ackermann's formula**:

$$
K = \begin{pmatrix} 0 & \cdots & 0 & 1 \end{pmatrix}\mathcal C^{-1}\varphi(A) .
$$

The change from $x$ to $z$ is invertible. Its matrix has rows $q^\top A^k$, and multiplying it by $\mathcal C$ gives a triangular pattern with ones on the antidiagonal, whose determinant is $\pm1$. The eigenvalues in the variables $x$ and $z$ are therefore the same.

**Controllable is needed.** If $\mathcal C$ has rank below $n$, the row vectors $w^\top$ with $w^\top\mathcal C = 0$ form a nonzero space. Multiplying such a vector by $A$ from the right keeps it in the space, by the Cayley-Hamilton theorem, so the space contains a (possibly complex) left eigenvector: $w^\top A = \lambda w^\top$ and $w^\top B = 0$. Then

$$
w^\top(A - BK) = \lambda w^\top - 0 = \lambda w^\top
$$

for every $K$. The eigenvalue $\lambda$ stays where it is. If all such fixed eigenvalues have negative real part, feedback can still stabilise the system, which is then called stabilisable.

## Worked example: balancing a pendulum

A small mass sits on top of a light rod of length $l = 0.50\unit{m}$, hinged at a pivot that we can accelerate horizontally. Let $\theta$ be the tilt from the vertical in radians, and $u$ the pivot acceleration, positive towards the side of positive $\theta$. In the frame of the pivot, gravity tips the mass further and the inertial force pushes it back. For small angles

$$
\ddot\theta = \frac{g}{l}\theta - \frac{1}{l}u .
$$

With $x = (\theta, \dot\theta)$, $g = 9.81\unit{m/s^2}$ and SI units,

$$
A = \begin{pmatrix} 0 & 1 \\ 19.62 & 0 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 \\ -2 \end{pmatrix} .
$$

The eigenvalues are $\pm\sqrt{19.62} = \pm4.43\unit{s^{-1}}$: one is positive, so the pendulum falls.

Ask for the poles $-4 \pm 3\mathrm{j}\unit{s^{-1}}$, where $\mathrm{j}$ is the imaginary unit. They have natural frequency $5\unit{rad/s}$ and damping ratio $0.8$, in the terms used for the [transient response](../classical-control/transient-response.md). The polynomial is $\varphi(s) = s^2 + 8s + 25$. Now apply the formula:

$$
\mathcal C = \begin{pmatrix} 0 & -2 \\ -2 & 0 \end{pmatrix}, \quad
\mathcal C^{-1} = \begin{pmatrix} 0 & -0.5 \\ -0.5 & 0 \end{pmatrix}, \quad
q^\top = \begin{pmatrix} -0.5 & 0 \end{pmatrix} .
$$

Since $A^2 = 19.62\,I$, the first row of $\varphi(A) = A^2 + 8A + 25I$ is $(44.62, 8)$. Hence

$$
K = \begin{pmatrix} -22.31 & -4 \end{pmatrix}, \qquad u = 22.31\,\theta + 4\,\dot\theta .
$$

The pivot accelerates towards the side of the lean, as your hand does under the stick. From rest at $\theta = 0.10\unit{rad}$ (about $5.7^\circ$) the first command is $2.23\unit{m/s^2}$, and the size of the angle stays below $2\%$ of its starting value after about $0.75\unit{s}$.

Now double both poles, to $-8 \pm 6\mathrm{j}$. Then $\varphi(s) = s^2 + 16s + 100$ and $K = (-59.81, -8)$. The settling time halves to about $0.38\unit{s}$, but the first command rises to $5.98\unit{m/s^2}$, which is $2.7$ times larger. Speed is paid for in effort.

![Linear model of the balanced pendulum, released at rest with a tilt of 0.10 rad, for two choices of closed-loop poles in inverse seconds. Left: tilt angle; the faster poles (dashed) bring it back in half the time. Right: pivot acceleration that this requires; the peak rises from 2.2 to 6.0 metres per second squared.](../../../figures/control-engineering/state-space-control/pendulum-pole-placement-angle-and-effort.svg)

## Checks

- **Direct comparison.** For small $n$, expand $\det(sI - A + BK)$ and match coefficients. Here it is $s^2 - 2k_2s - (19.62 + 2k_1)$. Setting $-2k_2 = 8$ and $-(19.62 + 2k_1) = 25$ gives the same gains.
- **Limiting case.** For $n = 1$, $\dot x = ax + bu$, the formula gives $k = (a - \mu)/b$. It fails for $b = 0$, when the input does not act.
- **No change requested.** If $\varphi$ is the characteristic polynomial of $A$ itself, then $\varphi(A) = 0$ by Cayley-Hamilton, and $K = 0$.
- **Dimensions.** $k_1$ is in $\mathrm{m/s^2}$ per radian and $k_2$ in $\mathrm{m/s}$ per radian, so both terms of $u$ are accelerations.

## Limits, mistakes and connections

- **Poles are not the whole response.** With one input, state feedback does not move the zeros of the transfer function from $v$ to $y$. A zero can cause overshoot even when the poles are well damped.
- **States left out are not controlled.** The example model contains neither the position nor the velocity of the pivot. With the first design the pivot is still moving at $0.31\unit{m/s}$ when the pendulum is upright. A real cart needs four states.
- **Regulation is not tracking.** The law $u = -Kx$ brings the state to zero. To follow a constant reference one adds a scaled command $v$, and usually an integral of the error to reject constant disturbances, as in [PID control](../classical-control/pid-control.md).
- **Fast is not free.** Large gains saturate actuators, amplify sensor noise and excite dynamics that the model ignores. Move the poles only as far as the specification requires.
- **Sign convention.** Here $u = -Kx$, so the matrix is $A - BK$. Some software uses $u = +Kx$, which reverses the sign of the gains.
- **Numerical trouble.** Ackermann's formula inverts $\mathcal C$, which is often badly conditioned when $n$ is large. It suits hand work and small systems; numerical libraries use other algorithms.
- **Several inputs.** The existence result still holds, but $K$ is generally not unique, and the extra freedom can be used to reduce sensitivity.

The law needs all the states. When only some are measured, a [state observer](state-observers.md) estimates the rest. When it is not clear which poles to ask for, the [linear-quadratic regulator](linear-quadratic-regulator.md) finds $K$ from a cost on error and effort instead.
