---
id: differential-equations/partial-differential-equations/boundary-and-initial-conditions
title: Boundary and initial conditions
summary: Dirichlet, Neumann and Robin boundary conditions and Cauchy initial data, and Hadamard's idea of a well-posed PDE problem.
prerequisites: [differential-equations/partial-differential-equations/classification-of-pdes]
tags: [pde, boundary-conditions, well-posedness]
aliases: [condizioni al contorno e condizioni iniziali, condizioni al contorno]
references:
  - title: "Well-posed problem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Well-posed_problem"
    license: "CC-BY-SA-4.0"
    note: "Hadamard's three conditions (1902), the energy argument for uniqueness and stability of the diffusion equation, and the backward heat problem as ill-posed."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The equation $u'' = 0$ says that a graph has no curvature. Every straight line satisfies it, so the equation alone cannot tell you the temperature in the middle of a metal rod. You must also say what happens at the two ends. This is the general situation: a partial differential equation describes how neighbouring points influence each other, and it leaves open what enters from outside. **Boundary conditions** supply the information at the edge of the region, and **initial conditions** supply the state at the starting time. The picture to keep in mind is a drum skin: the equation is the skin's elasticity, the boundary condition is the hoop that holds it, and the initial condition is how you strike it.

Too little information leaves many solutions, too much usually leaves none, and the wrong kind can give a solution that is useless because it reacts violently to tiny errors. How much is right depends on the [type of the equation](classification-of-pdes.md).

## The three boundary conditions

Let $u$ be the unknown on a region $\Omega$ with boundary $\partial\Omega$. Let $\vers n$ be the unit normal pointing *out* of the region, and $\partial u/\partial n = \nabla u\cdot\vers n$ the rate of change of $u$ in that direction, with the units of $u$ divided by metres.

- **Dirichlet**: the value is prescribed, $u = g$ on $\partial\Omega$. Examples are a surface kept at a fixed temperature, or a conductor held at a fixed potential.
- **Neumann**: the normal derivative is prescribed, $\partial u/\partial n = h_N$. Since heat flux is proportional to the temperature gradient, this fixes the heat crossing the surface; $h_N = 0$ is a perfectly insulated wall.
- **Robin**: a combination is prescribed, $\alpha u + \beta\,\partial u/\partial n = g$, with $\alpha$ and $\beta$ given. It describes a surface that responds to its own state, such as one losing heat to the air.

When $g$ or $h_N$ is zero the condition is called *homogeneous*. Different parts of the boundary may carry different types; the problem is then called *mixed*.

**Where the Robin condition comes from.** Let a body of thermal conductivity $k$, in $\mathrm{W/(m\,K)}$, touch air at temperature $T_\infty$. Fourier's law of [thermal conduction](../../thermodynamics/temperature-and-heat/thermal-conduction.md) says that the heat arriving at the surface from inside, per unit area and time, is $-k\,\partial u/\partial n$. Newton's law of cooling says that the air removes $h\,(u - T_\infty)$, where $h$ is the heat transfer coefficient in $\mathrm{W/(m^2\,K)}$. A surface has no thickness in which to store heat, so the two are equal:

$$
-k\,\frac{\partial u}{\partial n} = h\,(u - T_\infty).
$$

Moving the terms with $u$ to one side gives $h\,u + k\,\partial u/\partial n = h\,T_\infty$, the Robin form with $\alpha = h$ and $\beta = k$.

## Initial conditions and Cauchy data

A time-dependent problem also needs a starting state. The rule comes from ordinary differential equations: an equation of order $m$ in time needs $m$ pieces of initial data at every point.

- The [heat equation](heat-equation.md) is first order in time, so $u(\vec x, 0)$ is enough. The equation itself then gives $\partial u/\partial t$ at $t = 0$, and prescribing it as well would usually be a contradiction.
- The [wave equation](wave-equation.md) is second order in time, so both $u(\vec x, 0)$ and $\partial u/\partial t(\vec x, 0)$ are needed. A string passing through its rest position at speed is in a different state from a string lying still there.

The function together with its normal derivative on an initial surface are called **Cauchy data**.

![Left: steady temperature along a 1 m rod whose left end is at 100 °C, for three conditions at the right end: insulated (Neumann, dotted) gives a constant temperature, losing heat to air at 20 °C (Robin, solid) a gentle slope, held at 20 °C (Dirichlet, dashed) a steep one. Right: where data are given for each type of equation. The double line at the bottom of the wave problem stands for two initial conditions; no data are given at the final time.](../../../figures/differential-equations/partial-differential-equations/boundary-condition-types.svg)

## Well-posed problems

At the start of the twentieth century Hadamard asked what a mathematical problem must satisfy to represent a physical one. He called it **well posed** if a solution exists, if it is unique, and if it depends continuously on the data, so that small errors in the data cause small errors in the answer.

The right side of the figure shows the standard well-posed pairings. An elliptic equation such as [Laplace's](laplace-and-poisson-equations.md) takes one condition at every point of a closed boundary. Parabolic and hyperbolic equations take initial data and one condition on each spatial boundary, and nothing at the final time, which is for the equation to predict.

**Proof of uniqueness and stability for the heat equation.** Take $u_t = D\,u_{xx}$ on $0 < x < L$, with $D > 0$ the diffusivity. Let $w$ be the difference of two solutions with the same boundary data; it satisfies the same equation with homogeneous boundary conditions. Define $E(t) = \tfrac12\int_0^L w^2\,\dd x$. Differentiating, using the equation and integrating by parts,

$$
\frac{\dd E}{\dd t} = \int_0^L w\,w_t\,\dd x = D\int_0^L w\,w_{xx}\,\dd x = D\,\big[w\,w_x\big]_0^L - D\int_0^L w_x^2\,\dd x .
$$

For Dirichlet conditions $w = 0$ at the ends, and for Neumann conditions $w_x = 0$ there, so the bracket vanishes. For a Robin end at $x = L$, $w_x = -(h/k)\,w$ and the bracket contributes $-(h/k)\,w^2 \le 0$. In every case $E$ cannot grow. If the initial data agree, $E(0) = 0$ and therefore $w = 0$ for all later times: the solution is unique. If they differ slightly, the difference never becomes larger in this mean-square sense: the solution is stable.

## When the pairing is wrong

**Unstable data.** Try to solve $u_{xx} + u_{yy} = 0$ for $y > 0$ from Cauchy data on the line $y = 0$: $u(x,0) = \epsilon\cos\kappa x$ and $u_y(x,0) = 0$. The solution is $u = \epsilon\cos\kappa x\,\cosh\kappa y$, since the two second derivatives are $-\kappa^2u$ and $+\kappa^2u$. Take a ripple of size $\epsilon = 10^{-6}$ with $\kappa = 100\unit{m^{-1}}$. At $y = 0.5\unit{m}$ it has been multiplied by $\cosh 50 = 2.6\times10^{21}$, giving $2.6\times10^{15}$. A finer ripple is amplified even more. A solution exists, but no measurement of the data is accurate enough to use it.

**No solution, or infinitely many.** Take $u'' = f$ on $[0, L]$ with $u'(0) = u'(L) = 0$. Integrating once gives $\int_0^L f\,\dd x = u'(L) - u'(0) = 0$. If $f$ does not have zero integral there is no solution: heat is being generated steadily in an insulated rod, so no steady state can exist. If it does, any constant may be added to $u$. In three dimensions the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) gives the same rule for $\nabla^2u = f$ with $\partial u/\partial n = h_N$: a solution requires $\int_\Omega f\,\dd V = \oint_{\partial\Omega}h_N\,\dd A$.

## Worked example: a rod cooled at one end

A rod of length $L = 1\unit{m}$ and conductivity $k = 50\unit{W/(m\,K)}$ has insulated sides. Its left end is held at $100\unit{^\circ C}$; its right end loses heat to air at $T_\infty = 20\unit{^\circ C}$ with $h = 10\unit{W/(m^2\,K)}$. In the steady state $u'' = 0$, so $u = 100\unit{^\circ C} + s\,x$ with an unknown slope $s$. The Robin condition at $x = L$ reads, in SI units,

$$
-50\,s = 10\,(100 + s - 20) \quad\Longrightarrow\quad -60\,s = 800 \quad\Longrightarrow\quad s = -13.33\unit{K/m}.
$$

The right end is at $u(L) = 86.67\unit{^\circ C}$. As a check, the flux through the rod is $-k\,s = 666.7\unit{W/m^2}$ and the flux into the air is $10\times66.67 = 666.7\unit{W/m^2}$.

**Limits.** The general slope is $s = -h\,(100\unit{^\circ C} - T_\infty)/(k + hL)$. For $h \to 0$ it vanishes, the insulated Neumann end. For $h \to \infty$ it tends to $-80\unit{K/m}$ and $u(L) \to T_\infty$, the Dirichlet end. The Robin condition interpolates between the other two, and the pure number $hL/k$, here $0.2$, says which is closer.

## Common mistakes

- **Getting the sign of the normal wrong.** At the left end of a rod the outward normal points towards $-x$, so $\partial u/\partial n = -u'(0)$. Using $+u'(0)$ in a Robin condition makes a cooling surface into a heating one.
- **Prescribing both $u$ and $\partial u/\partial n$ on a closed boundary.** For Laplace's or Poisson's equation either one determines the solution (Neumann data only up to a constant), and the other follows from it.
- **Reading "insulated" as "zero temperature".** Insulation fixes the gradient, not the value.
- **Forgetting infinity.** On an unbounded region the behaviour far away is part of the data.

## Connections

This page builds on the [classification of PDEs](classification-of-pdes.md). With homogeneous conditions, [separation of variables](separation-of-variables.md) turns the boundary data into an eigenvalue problem, and [Green's functions](../greens-functions/greens-functions-for-boundary-value-problems.md) have the boundary conditions built in. The [uniqueness theorems](../../electromagnetism/boundary-value-problems/uniqueness-theorems.md) of electrostatics apply these ideas to conductors, and in [finite element methods](../../numerical-analysis/differential-equations/finite-element-methods.md) each type of condition is imposed in its own way.
