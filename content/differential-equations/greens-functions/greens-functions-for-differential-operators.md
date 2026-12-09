---
id: differential-equations/greens-functions/greens-functions-for-differential-operators
title: "Green's functions for differential operators"
summary: "The response of a linear operator to a point source, used to build solutions for arbitrary sources."
prerequisites: [analysis/distributions-and-function-spaces/dirac-delta, differential-equations/ordinary-differential-equations/sturm-liouville-problems]
tags: [green-functions, differential-operators, linear-equations]
aliases: [funzioni di Green per operatori differenziali, funzioni di Green]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Many physical problems have the form $L u = f$, where $L$ is a linear differential operator, $f$ is a known source and $u$ is the unknown field. A Green's function is the response of the system to the most concentrated source imaginable, a unit impulse at a single point. Once it is known, the response to any source follows by superposition.

## Definition

Let $L$ act on the variable $x$. The Green's function $G(x,x')$ of $L$ is the solution of

$$
L_x\, G(x,x') = \delta(x-x'),
$$

where $\delta$ is the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md) and $x'$ is the position of the point source. The subscript on $L_x$ means that $L$ differentiates with respect to $x$, not $x'$. Because $\delta$ has dimensions $1/[x]$, the Green's function has dimensions $[u]/([f][x])$ when $u$ and $f$ are related by $Lu=f$.

## Building the solution

Any source can be written as a continuous sum of impulses, $f(x)=\int f(x')\,\delta(x-x')\,\dd x'$. Since $L$ is linear, the corresponding sum of responses solves the problem:

$$
u(x) = \int G(x,x')\, f(x')\, \dd x' .
$$

To verify it, apply $L_x$ under the integral: $L_x u = \int \delta(x-x') f(x')\,\dd x' = f(x)$. The integral is a particular solution; a solution of the homogeneous equation $L u_0 = 0$ can be added to meet boundary conditions, which is the subject of [Green's functions for boundary value problems](greens-functions-for-boundary-value-problems.md). For an operator with constant coefficients the Green's function depends only on $x-x'$, and the integral is a convolution.

## Examples

For $L=\dd^2/\dd x^2$ on the whole line, integrate $G''=\delta(x-x')$ twice. $G'$ jumps by $1$ at $x=x'$, and one choice is

$$
G(x,x') = \tfrac12\,|x-x'| .
$$

A first-order operator $L=\dd/\dd t + a$ with constant $a>0$ gives $G(t,t') = \Theta(t-t')\,e^{-a(t-t')}$, with $\Theta$ the step function; this is the response of a decaying quantity to a kick at time $t'$.

**Numerical example.** Solve $u''=f$ with $f(x)=3\,\delta(x-1)$ (a point source of strength $3$ at $x'=1$, in arbitrary units). Then $u(x)=3\,G(x,1)=\tfrac32|x-1|$, so $u(3)=\tfrac32\cdot 2=3$. Check: $u'$ jumps from $-\tfrac32$ to $+\tfrac32$ across $x=1$, a jump of $3$, equal to the strength of the source.

## Where it is used

In electrostatics the Green's function of $-\nabla^2$ is $1/(4\pi|\vec r-\vec r'|)$, and the potential of any charge density is a superposition of point-charge potentials. In quantum mechanics $(E-H)^{-1}$ is the resolvent whose kernel is a Green's function, and in circuit and mechanical problems $G$ is the impulse response. The Sturm-Liouville eigenfunction expansion gives a general formula, $G(x,x')=\sum_n \phi_n(x)\phi_n^*(x')/\lambda_n$, valid when $L\phi_n=\lambda_n\phi_n$ with normalised eigenfunctions and no zero eigenvalue.
