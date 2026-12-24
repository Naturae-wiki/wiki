---
id: mechanics/hamiltonian-mechanics/poisson-brackets
title: Poisson brackets
summary: An antisymmetric bilinear operation on phase-space functions that gives the time evolution of any observable.
prerequisites: [mechanics/hamiltonian-mechanics/hamiltons-equations]
tags: [poisson-bracket, observables, hamiltonian]
aliases: [parentesi di Poisson]
references:
  - title: "Poisson bracket"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Poisson_bracket"
    license: "CC-BY-SA-4.0"
    note: "Fundamental brackets, condition for a constant of the motion, Poisson's theorem and its limits, classical limit of commutators."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Hamilton's equations tell us how each coordinate and each momentum changes. Often we care about something else: an energy, an angular momentum, the product $qp$. The Poisson bracket answers all such questions with one rule. It takes two functions on phase space and returns a third, which measures how fast the first changes when the state is carried along by the flow that the second one generates. The picture to keep in mind is a map with two sets of contour lines: walking along the contours of $H$, how quickly do you cross those of $f$? If the two sets coincide, $f$ never changes and is conserved. The bracket is also the classical counterpart of the quantum commutator.

## Definition and sign convention

Let $q_i$ and $p_i$ ($i=1,\dots,n$) be canonical coordinates and momenta, and let $f(q,p,t)$ and $g(q,p,t)$ be smooth functions. Their **Poisson bracket** is

$$
\{f,g\}=\sum_{i=1}^n\left(\frac{\partial f}{\partial q_i}\frac{\partial g}{\partial p_i}-\frac{\partial f}{\partial p_i}\frac{\partial g}{\partial q_i}\right).
$$

**Sign convention.** The coordinate derivative of the first function comes with the plus sign, so that $\{q,p\}=+1$. All pages of this wiki on Hamiltonian mechanics use this choice. Some books, among them Landau and Lifshitz, define the bracket with the opposite sign; every formula with one bracket then changes sign, so check $\{q,p\}$ before comparing.

Inserting the variables themselves gives the **fundamental brackets**

$$
\{q_i,p_j\}=\delta_{ij},\qquad \{q_i,q_j\}=0,\qquad \{p_i,p_j\}=0 ,
$$

where $\delta_{ij}$ is $1$ if $i=j$ and $0$ otherwise. The units of $\{f,g\}$ are those of $fg$ divided by an action, $\mathrm{J\,s}$.

## Algebraic rules

Four rules let one compute brackets without going back to derivatives:

- **antisymmetry:** $\{f,g\}=-\{g,f\}$, hence $\{f,f\}=0$;
- **linearity:** $\{af+bg,h\}=a\{f,h\}+b\{g,h\}$ for constants $a$, $b$;
- **product rule:** $\{f,gh\}=\{f,g\}h+g\{f,h\}$;
- **Jacobi identity:** $\{f,\{g,h\}\}+\{g,\{h,f\}\}+\{h,\{f,g\}\}=0$.

The first three follow at once from the definition and the rules of differentiation. The Jacobi identity needs an argument. Write $D_f$ for the operation $h\mapsto\{f,h\}$. It is a first-order differential operator. Every term of the left-hand side contains the second derivative of exactly one of the three functions, so consider the terms with second derivatives of $h$. They can only come from the first two brackets:

$$
\{f,\{g,h\}\}+\{g,\{h,f\}\}=D_f\big(D_gh\big)-D_g\big(D_fh\big).
$$

When two first-order operators are applied in both orders and subtracted, the second derivatives of $h$ cancel, because mixed partial derivatives are equal. So no second derivative of $h$ survives. The left-hand side treats $f$, $g$ and $h$ alike, so none survives for $f$ or $g$ either. As every term contains one, the sum is zero.

## Time evolution of any quantity

Let $H(q,p,t)$ be the Hamiltonian, in joules. The chain rule along a motion, with [Hamilton's equations](hamiltons-equations.md) $\dot q_i=\partial H/\partial p_i$ and $\dot p_i=-\partial H/\partial q_i$, gives

$$
\frac{\dd f}{\dd t}=\sum_i\left(\frac{\partial f}{\partial q_i}\dot q_i+\frac{\partial f}{\partial p_i}\dot p_i\right)+\frac{\partial f}{\partial t}=\{f,H\}+\frac{\partial f}{\partial t} .
$$

Hamilton's equations are the special cases $\dot q_i=\{q_i,H\}$ and $\dot p_i=\{p_i,H\}$. A function without explicit time dependence is a constant of the motion exactly when $\{f,H\}=0$. Taking $f=H$ gives back the conservation of a time-independent Hamiltonian.

**Poisson's theorem.** If $f$ and $g$ are constants of the motion, so is $\{f,g\}$. For $f$ and $g$ without explicit time dependence, the Jacobi identity with $h=H$ reads

$$
\{H,\{f,g\}\}=-\{f,\{g,H\}\}-\{g,\{H,f\}\}=0 ,
$$

since both inner brackets vanish. New conserved quantities can therefore be built from old ones, although the result is often a constant or a combination of those already known.

## Worked example: a bracket along an orbit

Take the oscillator $H=\tfrac12(p^2+q^2)$, in units where mass and spring constant are $1$, and $f=qp$. By the definition,

$$
\{qp,H\}=\frac{\partial(qp)}{\partial q}\frac{\partial H}{\partial p}-\frac{\partial(qp)}{\partial p}\frac{\partial H}{\partial q}=p\cdot p-q\cdot q=p^2-q^2 .
$$

Follow the orbit $q=\sin t$, $p=\cos t$, on which $H=\tfrac12$ (see the figure). At $t=0$ (point A) the bracket is $1$ and $f$ is growing. At $t=\pi/4$ (point B) it is $\tfrac12-\tfrac12=0$: the orbit just touches a contour of $f$, which is at its maximum $\tfrac12$. At $t=\pi/2$ (point C) it is $-1$. Differentiating directly confirms it: $f=\sin t\cos t=\tfrac12\sin2t$, so $\dot f=\cos2t=\cos^2t-\sin^2t$.

![The Poisson bracket as a rate of change. Left: the orbit H = 1/2 of an oscillator (solid circle, clockwise) crosses the contours of f = qp (dashed). Right: f against time along the orbit; at A, B and C the slope of the short tangent segments is the bracket of f with H, equal to 1, 0 and −1.](../../../figures/mechanics/hamiltonian-mechanics/poisson-bracket-rate-of-change.svg)

The same bracket for a particle in a potential $V(q)$ is $\{qp,H\}=p^2/m-q\,V'(q)$. In a bounded motion the time average of a rate of change of a bounded quantity tends to zero, so the averages of $p^2/m$ and $qV'(q)$ are equal. This is the *virial theorem*, obtained in one line.

## Worked example: angular momentum

A particle at $(x,y,z)$ with momentum $(p_x,p_y,p_z)$ has $L_x=yp_z-zp_y$, $L_y=zp_x-xp_z$ and $L_z=xp_y-yp_x$. In $\{L_x,L_y\}$ the $x$ pair contributes nothing, because $L_x$ contains neither $x$ nor $p_x$; the $y$ pair contributes nothing, because $L_y$ contains neither $y$ nor $p_y$. Only the $z$ pair remains:

$$
\{L_x,L_y\}=\frac{\partial L_x}{\partial z}\frac{\partial L_y}{\partial p_z}-\frac{\partial L_x}{\partial p_z}\frac{\partial L_y}{\partial z}=(-p_y)(-x)-(y)(p_x)=xp_y-yp_x=L_z .
$$

Cyclically, $\{L_y,L_z\}=L_x$ and $\{L_z,L_x\}=L_y$. For position $(1,2,3)\unit m$ and momentum $(4,5,6)\unit{kg\,m/s}$, the middle expression is $(-5)(-1)-2\times4=-3\unit{kg\,m^2/s}$, and $L_z=1\times5-2\times4=-3\unit{kg\,m^2/s}$ too.

Brackets with $L_z$ also show what a function *generates*. From the definition, $\{x,L_z\}=\partial L_z/\partial p_x=-y$ and $\{y,L_z\}=\partial L_z/\partial p_y=x$: these are the rates of change of $x$ and $y$ in a rotation about the $z$ axis, per radian. Just as $\{\cdot,H\}$ moves the state forward in time, $\{\cdot,L_z\}$ rotates it, and $\{\cdot,p_x\}$ shifts it along $x$.

By Poisson's theorem, if $L_x$ and $L_y$ are both conserved then $L_z$ is as well: a system cannot conserve just two components of [angular momentum](../angular-momentum/angular-momentum.md). The three relations are those of the Lie algebra of rotations, the [SO(3) group](../../algebra/lie-groups-and-lie-algebras/so3-group.md).

**Dimensional check.** $\{L_x,L_y\}$ has units $(\mathrm{J\,s})^2/(\mathrm{J\,s})=\mathrm{J\,s}$, those of $L_z$. In $\{f,H\}$, dividing the energy by an action leaves $\mathrm{s^{-1}}$, so the result is $f$ per unit time.

## Common mistakes and limits

- **Forgetting $\partial f/\partial t$.** For a free particle, $f=q-pt/m$ is conserved although $\{f,H\}=p/m\ne0$; the explicit term $-p/m$ cancels it.
- **Reversing the order.** With our convention $\dot f=\{f,H\}$, not $\{H,f\}$.
- **Using non-canonical variables.** With $(q,\dot q)$ in place of $(q,p)$ the formula fails. For a particle, $\{q,\dot q\}=1/m$.
- **Reading a zero bracket as independence.** $\{f,g\}=0$ means that each is constant along the flow of the other. In one degree of freedom $H$ and $H^2$ have zero bracket.
- **Expecting unlimited new constants.** Poisson's theorem may return a number, such as $\{q-pt/m,\,p\}=1$ for a free particle, which is conserved but says nothing new.

## Connections

The bracket packages [Hamilton's equations](hamiltons-equations.md), and the fundamental brackets are the test for [canonical transformations](canonical-transformations.md). With $f=\rho$, a density, it gives the equation behind [Liouville's theorem](liouvilles-theorem.md); its geometric origin is the [symplectic structure](symplectic-structure.md). In quantum mechanics the commutator $[\hat f,\hat g]/(i\hbar)$ takes its place: $\{q,p\}=1$ becomes $[\hat q,\hat p]=i\hbar$, the step taken in the [quantization of the free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md), and the classical bracket returns as $\hbar\to0$.
