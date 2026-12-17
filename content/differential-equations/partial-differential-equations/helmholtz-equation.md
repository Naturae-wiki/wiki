---
id: differential-equations/partial-differential-equations/helmholtz-equation
title: Helmholtz equation
summary: The eigenvalue equation for the Laplacian that results from separating time in the wave equation, with plane and spherical wave solutions.
prerequisites: [differential-equations/partial-differential-equations/laplace-and-poisson-equations]
tags: [pde, waves, eigenvalue-problem]
aliases: [equazione di Helmholtz]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

When a wave oscillates at a single frequency, the time dependence can be removed from the [wave equation](wave-equation.md), leaving a purely spatial equation: the Helmholtz equation.

## Origin

Take the wave equation $u_{tt} = c^2\nabla^2 u$ and look for solutions of the form $u(\vec x, t) = \psi(\vec x)\,e^{-i\omega t}$, where $\omega$ is the angular frequency. Since $\partial_t^2 \to -\omega^2$, we obtain

$$
\nabla^2 \psi + k^2 \psi = 0, \qquad k = \frac{\omega}{c},
$$

where $k$ is the wave number (the spatial angular frequency, measured in $\mathrm{rad/m}$). For $k = 0$ it reduces to the [Laplace equation](laplace-and-poisson-equations.md). With a source on the right-hand side, $\nabla^2\psi + k^2\psi = -f$, it is the inhomogeneous Helmholtz equation.

## As an eigenvalue problem

On a bounded region with Dirichlet or Neumann conditions, the equation $-\nabla^2\psi = k^2\psi$ is an eigenvalue problem for the operator $-\nabla^2$. Only a discrete set of values $k_n^2 \ge 0$ admits non-trivial solutions, and the eigenfunctions $\psi_n$ for different eigenvalues are orthogonal. These are the **normal modes** of a drum, a room or a cavity, and the allowed frequencies are $\omega_n = c\,k_n$.

**Example.** For a one-dimensional medium of length $L = 0.5\unit{m}$ with $\psi(0) = \psi(L) = 0$ and wave speed $c = 340\unit{m/s}$, the equation $\psi'' + k^2\psi = 0$ gives $\psi_n = \sin(n\pi x/L)$ with $k_n = n\pi/L$. For $n = 1$, $k_1 = \pi/0.5 = 6.28\unit{rad/m}$, and the frequency is $f_1 = ck_1/(2\pi) = 340/(2\times 0.5) = 340\unit{Hz}$. Higher modes have $f_n = n f_1$. Dimensional check: $[k^2] = [L]^{-2}$, matching $\nabla^2$.

## Free-space solutions

In unbounded space two families are fundamental:

- **Plane waves** $\psi = e^{i\vec k\cdot\vec x}$ with $|\vec k| = k$, which solve the equation because $\nabla^2 e^{i\vec k\cdot\vec x} = -k^2 e^{i\vec k\cdot\vec x}$.
- **Spherical waves** $\psi = e^{\pm ikr}/r$ for $r > 0$. Check with the radial Laplacian: writing $\psi = \chi(r)/r$ gives $\chi'' + k^2\chi = 0$, so $\chi = e^{\pm ikr}$. With the $e^{-i\omega t}$ convention, $e^{+ikr}/r$ is an outgoing wave.

Changing the sign, $\nabla^2\psi - \kappa^2\psi = 0$ (the modified Helmholtz equation), has exponentially decaying solutions such as $e^{-\kappa r}/r$ (the Yukawa or screened potential).

**Use in physics.** Acoustics, electromagnetic cavities and waveguides, diffraction, and the time-independent [Schrödinger equation](schrodinger-equation-as-a-pde.md), where $k^2 = 2m(E - V)/\hbar^2$ in a region of constant potential $V$. In spherical or cylindrical geometry, [separation of variables](separation-of-variables.md) reduces it to ordinary differential equations.
