---
id: differential-equations/partial-differential-equations/method-of-characteristics
title: Method of characteristics
summary: Reducing a first-order PDE to ODEs along curves in the domain, and locating wave fronts and shock formation.
prerequisites: [differential-equations/ordinary-differential-equations/first-order-odes, differential-equations/partial-differential-equations/classification-of-pdes]
tags: [pde, characteristics, first-order]
aliases: [metodo delle caratteristiche]
references:
  - title: "Burgers' equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Burgers%27_equation"
    license: "CC-BY-SA-4.0"
    note: "Inviscid case: straight characteristics with constant u, implicit solution valid until they cross, shock formation."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Stand on a bridge and measure the pollution of the river below: the reading changes because the water moves past you. Sit in a drifting boat instead and the water around you stays the same water; the reading changes only if something happens to it, such as decay. For the person in the boat a problem in space and time has become a problem in time alone. The **method of characteristics** is the mathematics of the boat. It finds the curves in the $(x,t)$ plane along which a first-order partial differential equation becomes ordinary, solves it along each, and puts the solution together from them. It also shows what happens when boats collide, which is how shock waves form.

## From one PDE to two ODEs

Consider a **quasi-linear** first-order equation, one that is linear in the derivatives, for an unknown $u(x,t)$ with given initial values:

$$
u_t + a(x,t,u)\,u_x = b(x,t,u), \qquad u(x,0) = u_0(x).
$$

Subscripts are partial derivatives. With $x$ in metres and $t$ in seconds, $a$ is a velocity, because $a\,u_x$ must have the units of $u_t$; the source $b$ has the units of $u$ per second.

Move along some curve $x(t)$ and record $u$ on the way. By the chain rule,

$$
\frac{\dd}{\dd t}\,u(x(t),t) = u_t + \frac{\dd x}{\dd t}\,u_x .
$$

If the curve is chosen so that $\dd x/\dd t = a$, the right side is exactly the left side of the PDE, so it equals $b$. The PDE has become a pair of ordinary equations,

$$
\frac{\dd x}{\dd t} = a(x,t,u), \qquad \frac{\dd u}{\dd t} = b(x,t,u),
$$

with $x = x_0$ and $u = u_0(x_0)$ at $t = 0$. The curves $x(t)$ are the **characteristics**, one for each starting point $x_0$. The recipe is:

1. solve the two ODEs for a general $x_0$, obtaining $x(t;x_0)$ and $u(t;x_0)$;
2. invert the first to find which $x_0$ reaches a given point $(x,t)$;
3. substitute that $x_0$ in the second.

Step 2 can fail, and the interesting physics is there.

## Linear examples

**Advection.** Let $a = c$ be constant and $b = 0$. Then $x = x_0 + ct$ and $u$ is constant along each line. Inverting, $x_0 = x - ct$, so

$$
u(x,t) = u_0(x - ct).
$$

The profile moves rigidly at speed $c$. For $u_0 = e^{-x^2/\ell^2}$ with $\ell = 1\unit{m}$ and $c = 2\unit{m/s}$, the peak is at $x = 6\unit{m}$ after $3\unit{s}$, still of height $1$.

**Advection with decay.** A pollutant of concentration $u$ is carried by a river at $c = 0.5\unit{m/s}$ and breaks down at the rate $k = 1.0\times10^{-5}\unit{s^{-1}}$:

$$
u_t + c\,u_x = -ku .
$$

The characteristics are the same lines, but now $\dd u/\dd t = -ku$ along them, so $u = u_0(x_0)\,e^{-kt}$ and

$$
u(x,t) = u_0(x - ct)\,e^{-kt}.
$$

Water takes $10\,000/0.5 = 2.0\times10^4\unit{s}$ to travel $10\unit{km}$, about $5.6$ hours, and arrives with $e^{-0.20} = 82\%$ of the initial concentration. **Check by substitution:** $u_t = -c\,u_0'e^{-kt} - ku$ and $c\,u_x = c\,u_0'e^{-kt}$, whose sum is $-ku$. For $k = 0$ pure advection returns.

**The wave equation** is second order but factorises: $(\partial_t - c\,\partial_x)(\partial_t + c\,\partial_x)u = 0$. Each factor is an advection operator, so there are two families of characteristics, $x - ct = \text{const}$ and $x + ct = \text{const}$, the paths of the two waves in the solution of the [wave equation](wave-equation.md).

## A nonlinear example: steepening

Now let the speed be $u$ itself:

$$
u_t + u\,u_x = 0 .
$$

This is the **inviscid Burgers equation**, the simplest model of a fluid in which each particle keeps its own velocity. Here $a = u$ and $b = 0$. So $u$ is constant along each characteristic, and therefore the speed is constant too: the characteristics are straight lines, but with different slopes,

$$
x = x_0 + u_0(x_0)\,t, \qquad u = u_0(x_0).
$$

Eliminating $x_0$ gives the implicit solution $u = u_0(x - ut)$. If a fast part of the profile is behind a slow one, it catches up and the profile steepens.

To see when it breaks, follow the slope. Differentiating the first relation with respect to $x_0$ gives $\partial x/\partial x_0 = 1 + u_0'(x_0)\,t$, so

$$
u_x = \frac{\partial u/\partial x_0}{\partial x/\partial x_0} = \frac{u_0'(x_0)}{1 + u_0'(x_0)\,t}.
$$

If $u_0' \ge 0$ everywhere, the denominator never vanishes and the profile only flattens. If $u_0'$ is negative somewhere, the slope becomes infinite, first where $u_0'$ is most negative, at the **breaking time**

$$
t_b = \frac{-1}{\min_{x_0}u_0'(x_0)} .
$$

At that moment neighbouring characteristics cross, and step 2 of the recipe fails: two values of $x_0$ lead to the same point. **Dimensional check:** $u_0'$ is a velocity divided by a length, so $t_b$ is a time.

**Worked example.** Take $u_0(x) = U\,[1 - \tanh(x/\ell)]$ with $U = 1\unit{m/s}$ and $\ell = 2\unit{m}$: fast fluid, at $2\unit{m/s}$, runs into fluid at rest.

- The slope is $u_0' = -(U/\ell)\,\mathrm{sech}^2(x/\ell)$, most negative at $x_0 = 0$, where it is $-0.5\unit{s^{-1}}$. So $t_b = \ell/U = 2\unit{s}$.
- The breaking point is $x = 0 + u_0(0)\,t_b = 2\unit{m}$.
- At $t = 1\unit{s}$ the central slope is $-0.5/(1 - 0.5) = -1\unit{s^{-1}}$, already doubled.

![Left: characteristics in the plane of position and time for the example, with U = 1 m/s and l = 2 m. Lines starting on the left are faster and first cross at 2 s, x = 2 m (dot); from there they end on the shock (thick line). Right: the profile steepens from its initial shape (solid) through 1 s (dashed) to a vertical front at 2 s (dotted).](../../../figures/differential-equations/partial-differential-equations/burgers-characteristics.svg)

## After breaking: shocks

Beyond $t_b$ the formula gives three values of $u$ at some points, which makes no sense for a velocity. What happens in a real fluid is a **shock**: a thin front across which $u$ jumps from a value $u_L$ on the left to $u_R$ on the right. The differential equation does not hold at a jump, but the conservation law behind it does. Write the equation as $u_t + (u^2/2)_x = 0$ and integrate over an interval from $x_1$ to $x_2$ containing the front at $s(t)$:

$$
\frac{\dd}{\dd t}\int_{x_1}^{x_2}u\,\dd x = \frac{u_L^2}{2} - \frac{u_R^2}{2}.
$$

Take the interval very short, so that $u$ is practically constant on each side. The integral is $u_L(s - x_1) + u_R(x_2 - s)$, and its derivative is $(u_L - u_R)\,\dot s$. Dividing,

$$
\dot s = \frac{u_L + u_R}{2}.
$$

The shock moves at the average of the two speeds. In the example the profile is symmetric about $U$, so the shock advances at $1\unit{m/s}$, the thick line in the figure. Characteristics run into it from both sides and end there. Information is lost: afterwards, the initial profile can no longer be recovered.

## Common mistakes and limits

- **"$u$ is constant along characteristics."** Only when $b = 0$. In the river example it decays.
- **"Characteristics are straight."** Only if $a$ is constant along each of them. For $u_t + x\,u_x = 0$, with $x$ and $t$ dimensionless, they are exponentials, $x = x_0e^t$.
- **Trusting the implicit solution after $t_b$.** It must be replaced by one with a shock.
- **Giving data along a characteristic.** There the equation already fixes how $u$ varies, so arbitrary data would contradict it, and compatible data leave the solution undetermined elsewhere. The initial curve must cross the characteristics.
- **Neglecting viscosity near a shock.** A small diffusion term $\nu\,u_{xx}$ keeps the front smooth, with a small finite thickness.
- **Applying the method to every PDE.** Elliptic equations have no real characteristics, and for the [heat equation](heat-equation.md) they do not carry signals.

## Connections

This page builds on [first-order ODEs](../ordinary-differential-equations/first-order-odes.md) and on the [classification of PDEs](classification-of-pdes.md), where characteristics decide the type. The idea extends to fully nonlinear first-order equations. For the [Hamilton–Jacobi equation](../../mechanics/hamiltonian-mechanics/hamilton-jacobi-equation.md) the characteristics are the trajectories given by [Hamilton's equations](../../mechanics/hamiltonian-mechanics/hamiltons-equations.md), and in geometrical optics they are the light rays of [Fermat's principle](../../optics/geometrical-optics/fermats-principle.md). Traffic flow and gas dynamics use the shock construction of this page.
