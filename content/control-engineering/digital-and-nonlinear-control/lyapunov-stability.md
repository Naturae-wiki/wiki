---
id: control-engineering/digital-and-nonlinear-control/lyapunov-stability
title: "Lyapunov stability in control"
summary: "Proving stability of a nonlinear system with an energy-like function, LaSalle's principle, and designing a controller from it."
prerequisites: [control-engineering/state-space-control/state-space-models, differential-equations/ordinary-differential-equations/stability-of-ode-solutions]
tags: [control, stability, nonlinear-control, lyapunov-function]
aliases: ["stabilità secondo Lyapunov", "metodo diretto di Lyapunov", "principio di LaSalle"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Lyapunov stability"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lyapunov_stability
    license: CC-BY-SA-4.0
    note: "Checked in words: conditions on V and its derivative, radial unboundedness for global results, the linear matrix condition, LaSalle for autonomous systems."
---

A marble rolling in a bowl with friction ends up at the bottom. To be sure of this you need not compute its path. It is enough to know that the energy keeps falling and that the bottom is the place of least energy. **Lyapunov's direct method** turns this remark into a proof technique for any system with a state. Find a function that behaves like an energy: zero at the desired state, positive elsewhere, and never increasing along the motion. In control the idea gains a second use. The input appears in the rate of change of that function, so we can *choose* the input to make the function fall. The proof of stability then comes together with the controller.

## Conditions on the function

Take a closed loop $\dot x = f(x)$, where $x$ is the [state vector](../state-space-control/state-space-models.md) measured from the desired equilibrium, so that $f(0) = 0$. Assume that $f$ is smooth and does not depend explicitly on time. Let $V(x)$ be a scalar function with continuous derivatives. Along a motion the chain rule gives

$$
\dot V(x) = \sum_{i=1}^{n}\frac{\partial V}{\partial x_i}\,\dot x_i = \nabla V(x)\cdot f(x) .
$$

No solution of the equation is needed: $\dot V$ is a known function of the state. If $V$ is in joules, $\dot V$ is in watts, but $V$ need not be a physical energy.

Suppose that $V(0) = 0$ and $V(x) > 0$ for $x \ne 0$. As shown in [stability of ODE solutions](../../differential-equations/ordinary-differential-equations/stability-of-ode-solutions.md):

- if $\dot V \le 0$ near the origin, the origin is **stable**: motions that start close stay close;
- if $\dot V < 0$ for every $x \ne 0$ near the origin, it is **asymptotically stable**: they also converge to it.

These results are local. They become **global**, valid from every initial state, if the inequalities hold everywhere and $V$ is **radially unbounded**, that is $V \to \infty$ whenever $|x| \to \infty$. The extra condition makes every region $V \le c$ bounded, so a motion that never leaves such a region cannot escape to infinity.

If the condition $\dot V<0$ holds only in part of the space, take the largest bounded region $V < c$ that fits in it. Every motion that starts there stays there and converges. This region is a guaranteed part of the **region of attraction**, often smaller than the true one.

## LaSalle's principle

Consider an arm hanging from a pivot, with moment of inertia $I$ (in $\mathrm{kg\,m^2}$), friction $b$ (in $\mathrm{N\,m\,s}$) and gravity torque $G\sin\theta$ (in $\mathrm{N\,m}$), where $\theta$ is measured from the downward position:

$$
I\ddot\theta + b\dot\theta + G\sin\theta = 0 , \qquad V = \tfrac12I\dot\theta^2 + G(1 - \cos\theta) .
$$

The energy changes at the rate $\dot V = \dot\theta\,(I\ddot\theta + G\sin\theta) = -b\dot\theta^2$. This is zero whenever $\dot\theta = 0$, at *any* angle. The direct method proves stability only, although we know that the pendulum comes to rest at the bottom.

**LaSalle's principle** closes the gap. If $\dot V \le 0$ and a motion stays in a bounded region, it approaches the largest **invariant** set contained in $\dot V = 0$. Invariant means that a motion which starts in the set never leaves it.

*Why it is true.* Along the motion $V$ does not increase, and it is bounded below because it is continuous on a closed bounded region. So $V$ tends to a limit $c$. Consider the points that the motion visits again and again, ever more closely, as $t\to\infty$. By continuity $V = c$ at all of them. The motion that starts from such a point passes through points of the same kind, so $V$ stays equal to $c$ along it, and therefore $\dot V = 0$ all along it. The limit points thus form an invariant set inside $\dot V = 0$.

For the pendulum, remaining in $\dot V = 0$ requires $\dot\theta = 0$ at all times, hence $\ddot\theta = 0$, hence $\sin\theta = 0$. Close to the bottom the only such state is the bottom itself, so it is asymptotically stable. The right panel of the figure shows the energy pausing at each turning point and then falling again.

## Designing a controller

Now a motor adds a torque $u$, and the arm must be held at a fixed angle $\theta_d$. Let $e = \theta - \theta_d$. The motor torque is limited, so we want a law that never asks for more than a known amount. The equation is $I\ddot\theta + b\dot\theta + G\sin\theta = u$.

**Step 1: choose the energy we would like.** Keep the kinetic energy and replace the gravity well by one centred on the target:

$$
V = \tfrac12I\dot\theta^2 + k_1\ln\cosh e , \qquad k_1 > 0 .
$$

The second term is zero at $e = 0$ and positive elsewhere. It grows like $k_1|e|$ for large errors, so $V$ is radially unbounded.

**Step 2: differentiate.** The derivative of $\ln\cosh e$ is $\tanh e$, and $\dot e = \dot\theta$ since $\theta_d$ is constant:

$$
\dot V = \dot\theta\left(u - b\dot\theta - G\sin\theta + k_1\tanh e\right).
$$

**Step 3: choose $u$ to make this negative.** Cancel the two terms of unknown sign and add damping, with $k_2 > 0$ and a reference speed $\omega_0 > 0$:

$$
u = G\sin\theta - k_1\tanh e - k_2\tanh\frac{\dot\theta}{\omega_0}
\quad\Longrightarrow\quad
\dot V = -b\dot\theta^2 - k_2\dot\theta\tanh\frac{\dot\theta}{\omega_0} \le 0 .
$$

The last product is not negative because $\tanh$ has the sign of its argument.

**Step 4: apply LaSalle.** $\dot V = 0$ requires $\dot\theta = 0$. To stay there, $\ddot\theta = 0$, and the closed-loop equation leaves $k_1\tanh e = 0$, so $e = 0$. All regions $V \le c$ are bounded. Counting $\theta$ as a real number, so that full turns are distinct, the target is globally asymptotically stable. Since $|\tanh| < 1$ the torque also obeys $|u| < G + k_1 + k_2$.

![Left: three motions of the controlled arm in the plane of error and speed, over closed level curves of $V$ at 1, 2, 3.5 and 5.5 J. Every motion crosses the curves inwards and ends at the centre. Right: energy of the same arm swinging freely from rest at 90 degrees. The curve is flat at each instant of zero speed (dots), but the energy does not stop falling.](../../../figures/control-engineering/digital-and-nonlinear-control/lyapunov-function-pendulum.svg)

**Numbers.** A point mass of $1.0\unit{kg}$ at $0.50\unit{m}$ from the pivot gives $I = 0.25\unit{kg\,m^2}$ and $G = 4.905\unit{N\,m}$. Take $b = 0.05\unit{N\,m\,s}$, $k_1 = 3\unit{N\,m}$, $k_2 = 2\unit{N\,m}$, $\omega_0 = 1\unit{rad/s}$. The arm starts at rest at the bottom and must rise to the horizontal, $\theta_d = 90^\circ$. At the start $e = -\pi/2$ and $V = 3\ln\cosh(1.571) = 2.76\unit{J}$. A numerical integration gives

| $t$ (s) | $\theta$ | $V$ (J) |
|---|---|---|
| 0 | $0^\circ$ | 2.76 |
| 0.5 | $36.4^\circ$ | 1.61 |
| 1.0 | $81.2^\circ$ | 0.115 |
| 2.0 | $89.8^\circ$ | $1.8\times10^{-5}$ |

The torque never exceeds the $4.905\unit{N\,m}$ needed to hold the arm horizontal, well inside the guaranteed limit of $9.905\unit{N\,m}$.

## Linear systems

For $\dot x = Ax$ try the [quadratic form](../../algebra/linear-algebra/quadratic-forms.md) $V = x^\mathsf{T}Px$ with $P$ symmetric. Then

$$
\dot V = \dot x^\mathsf{T}Px + x^\mathsf{T}P\dot x = x^\mathsf{T}(A^\mathsf{T}P + PA)\,x .
$$

Setting the bracket equal to $-Q$, with $Q$ symmetric and positive definite, gives the **Lyapunov equation** $A^\mathsf{T}P + PA = -Q$. It is linear in the entries of $P$, and the system is asymptotically stable exactly when its solution $P$ is positive definite. For the spring and mass of the state-space page,

$$
A = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix}, \quad Q = I \quad\Longrightarrow\quad
P = \begin{pmatrix} 1.25 & 0.25 \\ 0.25 & 0.25 \end{pmatrix}.
$$

Its eigenvalues are $0.19$ and $1.31$, both positive, in agreement with the eigenvalues $-1$ and $-2\unit{s^{-1}}$ of $A$.

## Checks, mistakes and connections

- **Small errors.** For small $e$ and $\dot\theta$ each $\tanh$ equals its argument, and the loop becomes $I\ddot e + (b + k_2/\omega_0)\dot e + k_1e = 0$, with eigenvalues $-1.91$ and $-6.29\unit{s^{-1}}$: stable, as it must be.
- **Failing to find $V$ proves nothing.** The conditions are sufficient. A bad candidate says nothing about the system; try another.
- **Forgetting LaSalle's conditions.** The form above needs a bounded motion and equations without explicit time. A moving target $\theta_d(t)$ requires other tools, such as Barbalat's lemma.
- **Confusing $V > 0$ with radially unbounded.** The function $x^2/(1+x^2)$ is positive but never exceeds $1$, so by itself it does not support a global claim.
- **Trusting exact cancellation.** The law uses the model of gravity. If the true mass is $10\%$ larger, the arm settles where $k_1\tanh e = -0.1\,G\sin\theta$, at $e = -9.3^\circ$. The proof holds for the model, and an integral term or an estimate of the mass is needed to remove the error.

A Lyapunov function shows convergence, but without further bounds on $\dot V$ it does not say how fast. For simple nonlinearities such as relays, [describing functions](describing-functions.md) give a quick approximate picture that includes oscillations. The same energy argument supports the control laws in [motion and force control of robots](../../robotics/robot-mechanics/robot-motion-and-force-control.md). In the [linear quadratic regulator](../state-space-control/linear-quadratic-regulator.md) the minimum cost, a quadratic form in the state, is itself a Lyapunov function of the closed loop under the usual conditions.
