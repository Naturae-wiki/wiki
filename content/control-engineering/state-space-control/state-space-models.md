---
id: control-engineering/state-space-control/state-space-models
title: "State-space models"
summary: "Writing a system as first-order equations in a state vector, the matrix exponential, and the link with transfer functions."
prerequisites: [control-engineering/classical-control/modelling-dynamic-systems, algebra/linear-algebra/eigenvalues-and-eigenvectors]
tags: [state-space, matrix-exponential, transfer-function, linear-systems]
aliases: [rappresentazione in spazio di stato, modelli in variabili di stato]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "State-space representation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/State-space_representation
    license: CC-BY-SA-4.0
    note: "Checked the state and output equations, their Laplace form with the initial state, and the statement on the minimum number of state variables."
---

Suppose you know the force that will act on a mass held by a spring. Can you predict where the mass will be in one second? Not yet: you also need its position and its velocity now. Those two numbers sum up everything in the past that matters for the future. They are the **state** of the system. A **state-space model** describes how the state changes from instant to instant and how the measured output is read from it. The picture to keep in mind is a point moving in a plane, or in a space with more dimensions, pushed along by its own dynamics and by the input.

## State and output equations

The state is a column vector $x(t)$ of $n$ variables, chosen so that $x(t_0)$ and the input for $t \ge t_0$ determine the state and output for all later times. For a linear system with constant coefficients the model is

$$
\dot x = Ax + Bu, \qquad y = Cx + Du .
$$

Here $u$ is the input and $y$ the output. With $m$ inputs and $p$ outputs, $A$ is $n \times n$, $B$ is $n \times m$, $C$ is $p \times n$ and $D$ is $p \times m$. The matrix $A$ holds the internal dynamics, $B$ says how the input pushes the state, $C$ says what the sensors see, and $D$ is a direct path from input to output, often zero in mechanical systems. Entries of the same matrix can have different units, because the components of $x$ do.

Any linear equation of order $n$ that comes from [modelling a dynamic system](../classical-control/modelling-dynamic-systems.md) can be put in this form. Take the mass $m$, damper $b$ and spring $k$ with an applied force $u$:

$$
m\ddot p + b\dot p + kp = u .
$$

Choose $x_1 = p$ (position) and $x_2 = \dot p$ (velocity). The first equation is just the definition, $\dot x_1 = x_2$. The second is Newton's law solved for the acceleration, $\dot x_2 = (-kx_1 - bx_2 + u)/m$. If we measure the position,

$$
A = \begin{pmatrix} 0 & 1 \\ -k/m & -b/m \end{pmatrix}, \quad
B = \begin{pmatrix} 0 \\ 1/m \end{pmatrix}, \quad
C = \begin{pmatrix} 1 & 0 \end{pmatrix}, \quad D = 0 .
$$

A second-order equation has become two first-order ones. The state variables often belong to the energy stores: here the spring energy depends on $x_1$ and the kinetic energy on $x_2$. In a circuit, capacitor voltages and inductor currents play the same part.

## Solution with the matrix exponential

For a single variable, $\dot x = ax$ gives $x = e^{at}x(0)$. For a vector, define the **matrix exponential** by the same power series:

$$
e^{At} = I + At + \frac{A^2t^2}{2!} + \frac{A^3t^3}{3!} + \dots
$$

The series converges for every square matrix. Differentiating it term by term gives $\frac{\dd}{\dd t}e^{At} = Ae^{At}$, and at $t = 0$ it equals $I$. So $x(t) = e^{At}x(0)$ solves the equation without input.

To include the input, multiply $\dot x - Ax = Bu$ from the left by $e^{-At}$. Since $A$ commutes with $e^{-At}$, the left side is a total derivative:

$$
\frac{\dd}{\dd t}\left(e^{-At}x\right) = e^{-At}\dot x - e^{-At}Ax = e^{-At}Bu .
$$

Integrate from $0$ to $t$ and multiply by $e^{At}$, whose product with $e^{-A\tau}$ is $e^{A(t-\tau)}$:

$$
x(t) = e^{At}x(0) + \int_0^t e^{A(t-\tau)}Bu(\tau)\,\dd\tau .
$$

The first term is the free motion from the initial state. The second adds up the effect of all past inputs, each carried forward by the dynamics for the time $t - \tau$.

If $A$ has $n$ independent [eigenvectors](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md), put them in the columns of a matrix $P$. Then $A = P\Lambda P^{-1}$ with $\Lambda$ diagonal, the inner factors in each power cancel, and $e^{At} = Pe^{\Lambda t}P^{-1}$, where $e^{\Lambda t}$ has entries $e^{\lambda_i t}$ on its diagonal. Each eigenvalue $\lambda_i$, in $\mathrm{s^{-1}}$, gives one **mode** of the motion. The free motion decays to zero from every initial state exactly when all eigenvalues have negative real part.

## From state space to transfer function

Take the [Laplace transform](../../analysis/fourier-analysis-and-transforms/laplace-transform.md) with zero initial state: $sX = AX + BU$, so $(sI - A)X = BU$. Solve for $X$ and insert it in the output equation:

$$
G(s) = \frac{Y(s)}{U(s)} = C(sI - A)^{-1}B + D .
$$

This is for one input and one output; otherwise $G$ is a matrix of transfer functions. The inverse contains the factor $1/\det(sI - A)$, so every pole of $G$ is an eigenvalue of $A$. The converse can fail, because a factor may cancel.

The state is not unique. Let $x = Pz$ with any invertible constant $P$. Then $\dot z = P^{-1}APz + P^{-1}Bu$ and $y = CPz + Du$. The matrices are new, but

$$
CP\,(sI - P^{-1}AP)^{-1}P^{-1}B + D = C(sI - A)^{-1}B + D ,
$$

because $sI - P^{-1}AP = P^{-1}(sI - A)P$. The same transfer function therefore has infinitely many state-space models. If $P$ holds the eigenvectors, the new $A$ is diagonal and the modes are separated.

## Worked example

Take $m = 0.50\unit{kg}$, $b = 1.5\unit{N\,s/m}$ and $k = 1.0\unit{N/m}$. In SI units

$$
A = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 \\ 2 \end{pmatrix}, \qquad C = \begin{pmatrix} 1 & 0 \end{pmatrix} .
$$

The characteristic polynomial is $\lambda(\lambda + 3) + 2 = (\lambda + 1)(\lambda + 2)$, so $\lambda_1 = -1\unit{s^{-1}}$ and $\lambda_2 = -2\unit{s^{-1}}$. The eigenvectors are $(1, -1)$ and $(1, -2)$. Then

$$
e^{At} = \begin{pmatrix} 1 & 1 \\ -1 & -2 \end{pmatrix}
\begin{pmatrix} e^{-t} & 0 \\ 0 & e^{-2t} \end{pmatrix}
\begin{pmatrix} 2 & 1 \\ -1 & -1 \end{pmatrix}
= \begin{pmatrix} 2e^{-t} - e^{-2t} & e^{-t} - e^{-2t} \\ -2e^{-t} + 2e^{-2t} & -e^{-t} + 2e^{-2t} \end{pmatrix} ,
$$

with $t$ in seconds. Released at rest from $1\unit{m}$, the mass is after $1\unit{s}$ at $2(0.3679) - 0.1353 = 0.600\unit{m}$, with velocity $-0.465\unit{m/s}$.

Now start from rest at the origin and apply a constant force of $1\unit{N}$. The integral of $e^{As}B$ from $0$ to $t$ gives

$$
p(t) = 1 - 2e^{-t} + e^{-2t}, \qquad \dot p(t) = 2e^{-t} - 2e^{-2t} .
$$

After $1\unit{s}$ the position is $0.400\unit{m}$. The velocity peaks at $0.50\unit{m/s}$ when $t = \ln 2 = 0.69\unit{s}$.

![Left: free motion of the example from six starting states, marked by dots. All paths end at the origin and approach it along the dashed eigenvector direction of the slow mode, $\lambda = -1$ per second; the dotted line is the direction of the fast mode. Right: position (solid) and velocity (dashed) after a force of 1 N is switched on at rest. The position settles at 1 m.](../../../figures/control-engineering/state-space-control/spring-mass-state-plane.svg)

The transfer function follows from the inverse of a $2 \times 2$ matrix:

$$
(sI - A)^{-1} = \frac{1}{s^2 + 3s + 2}\begin{pmatrix} s + 3 & 1 \\ -2 & s \end{pmatrix}, \qquad
G(s) = \frac{2}{(s + 1)(s + 2)} .
$$

## Checks, mistakes and connections

- **Direct check.** Transforming $m\ddot p + b\dot p + kp = u$ gives $1/(ms^2 + bs + k) = 2/(s^2 + 3s + 2)$, the same $G$.
- **Long times.** In equilibrium $\dot x = 0$, so $x = -A^{-1}Bu$, provided $A$ is invertible. Here $p = G(0)\,u = 1\unit{m}$, equal to $u/k$.
- **Dimensions.** The product $At$ in the exponent must be consistent: the entry of $A$ in row $i$, column $j$ has the unit of $x_i/x_j$ per second.
- **Exponential entry by entry.** $e^{At}$ is not the matrix of the exponentials of the entries. At $t = 1\unit{s}$ that would put $e^0 = 1$ in the first position instead of $0.600$.
- **Adding exponents.** $e^{A}e^{F} = e^{A+F}$ is guaranteed when $A$ and $F$ commute, but in general it is false.
- **Too few eigenvectors.** With repeated eigenvalues $A$ may not be diagonalisable. The series still holds, and terms such as $te^{\lambda t}$ appear.
- **Counting states.** A transfer function describes the response from zero initial state. A mode that cancels in $G$ is still in $A$ and can still move.

The model is linear with constant coefficients. A nonlinear system $\dot x = f(x, u)$ also has a state, but the matrices then come from linearising near an equilibrium and hold for small deviations. A model with a pure time delay needs more than a finite list of numbers as its state.

State space treats several inputs and outputs with the same notation, and it suits computation. For an input held constant over each sampling period $h$, the solution formula gives the exact step $x_{k+1} = e^{Ah}x_k + \left(\int_0^h e^{As}\,\dd s\right)Bu_k$, used in [digital control](../digital-and-nonlinear-control/digital-control.md). Whether the input reaches every mode, and whether the output shows it, is the question of [controllability and observability](controllability-and-observability.md). With that settled, [pole placement](pole-placement.md) moves the eigenvalues by feedback, and the [Kalman filter](kalman-filter.md) estimates the state from noisy data.
