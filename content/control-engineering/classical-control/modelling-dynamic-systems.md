---
id: control-engineering/classical-control/modelling-dynamic-systems
title: Modelling dynamic systems
summary: "Turning mechanical, electrical, thermal and fluid systems into differential equations and transfer functions, and linearising around an operating point."
prerequisites: [signals-and-systems/linear-systems/transfer-functions, differential-equations/ordinary-differential-equations/linear-systems-of-odes]
tags: [control, modelling, linearisation, transfer-function]
aliases: [modellistica dei sistemi dinamici, linearizzazione attorno a un punto di equilibrio]
references:
  - title: Linearization
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Linearization
    license: CC-BY-SA-4.0
    note: "Checked: eigenvalues of the Jacobian at a hyperbolic equilibrium decide stability of an autonomous system; time-varying systems need extra justification."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Before a controller can be designed, someone has to write down how the thing to be controlled reacts. Open a valve a little more: how far does the level in the tank rise, and how long does it take? A **dynamic model** answers with a differential equation. It comes from a simple piece of bookkeeping: find what the system *stores* (momentum, charge, heat, liquid) and write that the rate of change of each store equals what flows in minus what flows out. Very different machines then turn out to obey the same few equations. Where the equation is not linear, we replace it by its tangent near the point where the system normally works, and obtain a [transfer function](../../signals-and-systems/linear-systems/transfer-functions.md).

## From balances to equations

The **input** $u(t)$ is the quantity we can set, the **output** $y(t)$ the one we care about, and a **disturbance** an input we do not choose. The **state** is the set of stored quantities, one for each independent store: their present values, with the future inputs, fix the future. A model is built in four steps.

1. Choose the input, the output and the stores.
2. Write one balance for each store.
3. Express each flow through the stored quantities with a constitutive law (Hooke, Ohm, and so on).
4. Eliminate the variables that are not needed, or keep them all as a [system of first-order equations](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md).

**Mechanical.** A mass $m$ (in $\mathrm{kg}$) is pushed by a force $F$ (in $\mathrm{N}$) and held by a spring $k$ (in $\mathrm{N/m}$) and a damper $b$ (in $\mathrm{N\,s/m}$). There are two stores. One is momentum, and [Newton's second law](../../mechanics/newtonian-dynamics/newtons-laws.md) is its balance: $m\ddot x = F - b\dot x - kx$, with $x$ measured from the position where the spring is relaxed. The other is the stretch $x$ of the spring, which changes at the rate $\dot x$.

**Electrical.** A voltage $v$ feeds a resistor $R$, an inductor $L$ and a capacitor $C$ in series. [Kirchhoff's voltage law](../../electromagnetism/circuits/kirchhoffs-laws.md) gives $v = L\,\dd i/\dd t + Ri + v_C$, and the charge balance of the capacitor gives $i = C\,\dd v_C/\dd t$. Substituting the second into the first, $LC\,\ddot v_C + RC\,\dot v_C + v_C = v$.

**Thermal.** A body of heat capacity $C_\text{th}$ (in $\mathrm{J/K}$), at a uniform temperature $T$, receives a power $P$ and loses heat to surroundings at constant $T_a$ through a thermal resistance $R_\text{th}$ (in $\mathrm{K/W}$). With $\theta = T - T_a$, the energy balance is $C_\text{th}\,\dot\theta = P - \theta/R_\text{th}$.

**Fluid.** A tank of constant cross-section $A$ (in $\mathrm{m^2}$) receives a volume flow $q$ and drains through a hole at the bottom. The volume balance is $A\,\dot h = q - q_\text{out}(h)$, where $h$ is the level.

## Transfer functions of the linear models

The first three equations are linear with constant coefficients. Take the one-sided Laplace transform with zero initial conditions: each derivative becomes a factor $s$, and the ratio of output to input is

$$
\frac{X(s)}{F(s)} = \frac{1}{ms^2 + bs + k}, \qquad
\frac{V_C(s)}{V(s)} = \frac{1}{LCs^2 + RCs + 1}, \qquad
\frac{\Theta(s)}{P(s)} = \frac{R_\text{th}}{R_\text{th}C_\text{th}\,s + 1} .
$$

The first two have the same form: $m$, $b$, $k$ play the roles of $L$, $R$, $1/C$, up to a constant factor. Two independent stores give a second-order denominator, one store gives a first-order one. The thermal model has a **static gain** $R_\text{th}$, the final rise in temperature per watt, and a **time constant** $\tau = R_\text{th}C_\text{th}$. Units confirm it: $(\mathrm{K/W})(\mathrm{J/K}) = \mathrm{J/W} = \mathrm{s}$.

## Linearising around an operating point

The tank does not fit this scheme. By [Bernoulli's principle](../../fluid-dynamics/ideal-fluids/bernoullis-principle.md) the outflow speed is close to $\sqrt{2gh}$, so $q_\text{out} = c\sqrt h$, with $c$ a constant of the hole. The balance is nonlinear, and has no transfer function.

Take the general case of one state, $\dot x = f(x, u)$. An **operating point** $(x_0, u_0)$ is an equilibrium: $f(x_0, u_0) = 0$. Call the deviations $\delta x = x - x_0$ and $\delta u = u - u_0$, and expand $f$ to first order:

$$
f(x_0 + \delta x,\, u_0 + \delta u) = f(x_0, u_0)
+ \left.\frac{\partial f}{\partial x}\right|_0 \delta x
+ \left.\frac{\partial f}{\partial u}\right|_0 \delta u + \text{higher-order terms}.
$$

The first term is zero. Since $x_0$ is constant, $\dot x = \dd(\delta x)/\dd t$. Dropping the higher-order terms leaves a linear equation in the deviations:

$$
\frac{\dd\,\delta x}{\dd t} = a\,\delta x + b_u\,\delta u, \qquad
a = \left.\frac{\partial f}{\partial x}\right|_0, \quad b_u = \left.\frac{\partial f}{\partial u}\right|_0 .
$$

With several states, $a$ and $b_u$ become matrices of partial derivatives (Jacobians), and the result is a [state-space model](../state-space-control/state-space-models.md).

For the tank, $f(h, q) = (q - c\sqrt h)/A$. Equilibrium requires $q_0 = c\sqrt{h_0}$. The derivatives are

$$
\frac{\partial f}{\partial h} = -\frac{c}{2A\sqrt{h_0}} = -\frac{q_0}{2Ah_0}, \qquad \frac{\partial f}{\partial q} = \frac1A .
$$

Transforming $\delta\dot h = -\delta h/\tau + \delta q/A$ gives

$$
\frac{\delta H(s)}{\delta Q(s)} = \frac{K}{\tau s + 1}, \qquad \tau = \frac{2Ah_0}{q_0}, \quad K = \frac{\tau}{A} = \frac{2h_0}{q_0} .
$$

This is the thermal model again. The time constant is twice the time $Ah_0/q_0$ that the inflow would need to fill the empty, closed tank to $h_0$.

## Worked example: how good is the tangent?

Take $A = 2.0\unit{m^2}$, $h_0 = 1.0\unit{m}$ and $q_0 = 0.010\unit{m^3/s}$ (10 litres per second). Then

$$
\tau = \frac{2\cdot2.0\cdot1.0}{0.010} = 400\unit{s}, \qquad K = \frac{2\cdot1.0}{0.010} = 200\unit{s/m^2} .
$$

Raise the inflow by 10%, so $\delta q = 0.0010\unit{m^3/s}$. The linear model predicts a final rise $K\,\delta q = 0.20\unit{m}$, with 63% of it reached after $400\unit{s}$. The exact final level follows from $q = c\sqrt h$, that is $h = h_0(q/q_0)^2 = 1.21\unit{m}$: a rise of $0.21\unit{m}$. The linear prediction is about 5% too small.

Now raise the inflow by 50%. The linear model gives a rise of $1.0\unit{m}$, the exact one is $1.5^2 - 1 = 1.25\unit{m}$, so the error is 20%. With the inflow halved the linear model ends at an empty tank, while the real level stops at $0.25\unit{m}$.

![Left: outflow of the tank against its level, with the tangent at the operating point of 1 m and 10 L/s. Right: level after the inflow is changed suddenly by +50%, +10% and -50%. The linearised model follows the exact one closely for the small step and ends visibly away from it for the two large ones.](../../../figures/control-engineering/classical-control/tank-linearisation.svg)

The model also changes with the operating point. At $h_0 = 0.25\unit{m}$ the equilibrium inflow is $0.0050\unit{m^3/s}$ and $\tau = 2\cdot2.0\cdot0.25/0.0050 = 200\unit{s}$, half of the previous value. A controller tuned at one level may be badly tuned at another.

**Checks.** The units of $\tau$ are $\mathrm{m^2\cdot m/(m^3/s)} = \mathrm{s}$. For a very short time $t \ll \tau$, the step response $K\,\delta q\,(1 - e^{-t/\tau}) \approx K\,\delta q\,t/\tau = \delta q\,t/A$: the level first rises as if the extra water had no way out, as it must, because the outflow has not yet changed.

## Common mistakes and limits

- **Mixing deviations and absolute values.** The transfer function of a linearised model relates $\delta q$ to $\delta h$. Multiplying the full $q$ by $K$ gives a level of $2\unit{m}$ in the example, not $1\unit{m}$.
- **Linearising at a point that is not an equilibrium.** The constant $f(x_0, u_0)$ then does not vanish, and the deviations are not described by a transfer function alone.
- **Trusting the linear model in borderline cases.** The linear model decides local stability when no eigenvalue of the Jacobian has zero real part. Otherwise the neglected terms decide; see [Lyapunov stability](../digital-and-nonlinear-control/lyapunov-stability.md).
- **Smoothing what is not smooth.** Dry friction, saturation of an actuator and relays have no useful tangent at the switching point.
- **Assuming uniform stores.** One temperature for a whole body, or one pressure for a whole pipe, is reasonable when differences inside even out quickly compared with the time scale of interest. Otherwise more stores, or a partial differential equation, are needed.

More detail is not always better. A model for control should be right about the time scales on which the controller acts; much faster effects can often be left out, provided the design keeps some margin for them.

## Where it leads

Models of single parts are joined by [block diagrams](block-diagrams.md), and their [transient response](transient-response.md) follows from the time constants found here. When the parameters cannot be computed from physics, [system identification](../digital-and-nonlinear-control/system-identification.md) estimates them from measured inputs and outputs.
