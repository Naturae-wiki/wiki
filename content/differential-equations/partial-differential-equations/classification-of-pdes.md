---
id: differential-equations/partial-differential-equations/classification-of-pdes
title: Classification of PDEs
summary: Sorting second-order linear PDEs into elliptic, parabolic and hyperbolic types by the sign of a discriminant, and what each type means for solutions.
prerequisites: [geometry/vector-and-tensor-calculus/gradient]
tags: [pde, classification, characteristics]
aliases: [classificazione delle equazioni alle derivate parziali, classificazione delle EDP]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Partial differential equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Partial_differential_equation"
    license: "CC-BY-SA-4.0"
    note: "Classification by B² − AC, invariance and canonical forms, the n-variable eigenvalue rule, the Euler–Tricomi equation, well-posedness."
---

Many partial differential equations of mathematical physics are linear and of second order, and they fall into three families whose solutions behave very differently. A disturbance in a wave travels at a finite speed and keeps its sharp edges; heat spreads instantly and smooths every corner; an electrostatic potential at one point depends on the boundary values all around it at once. The family is decided by the highest-order terms alone, through a quantity that plays the same role as the discriminant of a quadratic. Knowing the type before solving tells you what kind of data to give, what the solutions will look like, and which numerical method will work.

## The general second-order equation

For an unknown function $u(x,y)$ of two variables, the general linear second-order PDE is

$$
A\,u_{xx} + 2B\,u_{xy} + C\,u_{yy} + D\,u_x + E\,u_y + F\,u = G ,
$$

where subscripts denote partial derivatives, and $A, B, C, D, E, F, G$ are real functions of $x$ and $y$. The terms with $D$, $E$, $F$ do not affect the type. Only the **principal part**, built from $A$, $B$, $C$, counts, because at short distances second derivatives dominate first derivatives: a ripple of wavelength $\ell$ has second derivatives larger than its first derivatives by a factor of order $1/\ell$.

## Elliptic, parabolic, hyperbolic

At a given point the equation is called

- **elliptic** if $B^2 - AC < 0$,
- **parabolic** if $B^2 - AC = 0$,
- **hyperbolic** if $B^2 - AC > 0$.

The names come from the conic sections $A\xi^2 + 2B\xi\eta + C\eta^2 + D\xi + E\eta = \text{const}$, which are ellipses, parabolas or hyperbolas by the same test. The type may vary from point to point when $A, B, C$ depend on position.

The standard physical examples are: the Laplace equation $u_{xx} + u_{yy} = 0$ (elliptic, $A = C = 1$, $B = 0$); the heat equation $u_t = D_0\,u_{xx}$ (parabolic, only one second derivative so $AC = 0 = B$); and the wave equation $u_{tt} = c^2 u_{xx}$ (hyperbolic). For the wave equation written with $x$ first and $t$ second, $A = -c^2$, $B = 0$, $C = 1$, so $B^2 - AC = c^2 > 0$.

## Why the discriminant: changes of variables

Introduce new coordinates $\xi(x,y)$, $\eta(x,y)$ with non-zero Jacobian $J=\xi_x\eta_y-\xi_y\eta_x$. By the chain rule, $u_{xx}=\xi_x^2u_{\xi\xi}+2\xi_x\eta_xu_{\xi\eta}+\eta_x^2u_{\eta\eta}+\dots$, and similarly for $u_{xy}$ and $u_{yy}$, where the dots are first-derivative terms. Collecting, the principal part keeps its form with new coefficients

$$
A'=A\xi_x^2+2B\xi_x\xi_y+C\xi_y^2,\quad
B'=A\xi_x\eta_x+B(\xi_x\eta_y+\xi_y\eta_x)+C\xi_y\eta_y,\quad
C'=A\eta_x^2+2B\eta_x\eta_y+C\eta_y^2 .
$$

Multiplying out (a computer-algebra check is quick) gives

$$
B'^2-A'C'=J^2\,\big(B^2-AC\big).
$$

Since $J^2>0$, the sign of the discriminant, and so the type, is the same in every coordinate system. By choosing $\xi,\eta$ well, each type can be brought to a **canonical form**: $u_{\xi\eta}+\dots=0$ (hyperbolic), $u_{\eta\eta}+\dots=0$ (parabolic), or $u_{\xi\xi}+u_{\eta\eta}+\dots=0$ (elliptic), where the dots are lower-order terms. Locally, every such equation looks like the wave, heat or Laplace equation.

## Characteristics

The hyperbolic canonical form needs $A'=0$ and $C'=0$, that is $A\xi_x^2+2B\xi_x\xi_y+C\xi_y^2=0$, and the same for $\eta$. Along a curve $\xi=\text{const}$ the slope is $\dd y/\dd x=-\xi_x/\xi_y$, so the condition becomes

$$
A\,(\dd y)^2 - 2B\,\dd x\,\dd y + C\,(\dd x)^2 = 0,\qquad \frac{\dd y}{\dd x}=\frac{B\pm\sqrt{B^2-AC}}{A}.
$$

These **characteristic curves** are real and distinct for hyperbolic equations, real and coincident for parabolic ones, and absent (complex) for elliptic ones. Data cannot be given freely on a characteristic, and discontinuities in the solution or its derivatives can only travel along characteristics. For the wave equation they are $x \mp ct = \text{const}$, which is why signals propagate at the finite speed $c$; the curves are developed further in the [method of characteristics](method-of-characteristics.md). Elliptic equations, with no real characteristics, have no preferred direction: their solutions are smooth inside the domain and depend on the boundary values all around it. Parabolic equations have a single family, the lines $t=\text{const}$ for the heat equation, and they smooth data in one time direction.

## Worked example: a hyperbolic equation solved by characteristics

Take $u_{xx}+4u_{xy}+3u_{yy}=0$. Here $A=1$, $B=2$, $C=3$, so $B^2-AC=1>0$: hyperbolic everywhere. The slopes are $\dd y/\dd x=(2\pm1)/1$, that is $3$ and $1$, so the characteristics are the lines $\xi=y-x=\text{const}$ and $\eta=y-3x=\text{const}$. With $\xi_x=-1$, $\xi_y=1$, $\eta_x=-3$, $\eta_y=1$, the formulas give $A'=1-4+3=0$, $C'=9-12+3=0$, $B'=3-8+3=-2$, and $J=2$; indeed $B'^2=4=J^2\cdot1$. The equation becomes $-4u_{\xi\eta}=0$, so

$$
u=F(y-x)+G(y-3x)
$$

for arbitrary functions $F,G$. Treating $y$ as time, impose $u(x,0)=f(x)$ and $u_y(x,0)=0$. Solving for $F$ and $G$ gives

$$
u(x,y)=-\tfrac12\,f(x-y)+\tfrac32\,f\!\left(x-\tfrac y3\right),
$$

which a direct substitution confirms. The initial profile splits into two copies that travel along the two families of characteristics. For a bump $f(x)=e^{-x^2}$, at $y=3$ there is a peak of height $1.49$ at $x=1$ and a dip of depth about $0.47$ at $x=3$: sharp features move, they are not smoothed.

## Worked example: an equation of mixed type

The equation $x\,u_{xx} + u_{yy} = 0$ has $A = x$, $B = 0$, $C = 1$, so $B^2 - AC = -x$. It is elliptic for $x > 0$, parabolic on the line $x = 0$, and hyperbolic for $x < 0$. There the characteristic condition $x\,\dd y^2+\dd x^2=0$ gives $\dd y/\dd x=\pm1/\sqrt{-x}$, so the two families are $y=c\mp2\sqrt{-x}$. The figure shows them: as $x\to0^-$ both slopes grow without bound, the two families meet the parabolic line vertically, and on the elliptic side they do not exist. The Euler–Tricomi equation $u_{xx}=x\,u_{yy}$ also changes type on the line $x=0$, with its hyperbolic side at $x>0$, and models gas flow that passes from subsonic (elliptic) to supersonic (hyperbolic) speed.

![The plane of the equation x times u_xx plus u_yy equal to zero: two families of characteristic curves on the hyperbolic side x less than 0, meeting the parabolic line x equal to 0 vertically, and no characteristics on the elliptic side](../../../figures/differential-equations/partial-differential-equations/mixed-type-characteristics.svg)

## More variables

With $n$ independent variables the principal part is $\sum_{i,j}a_{ij}\,\partial_i\partial_ju$ with a symmetric matrix $a_{ij}$, and the type is read from the signs of its eigenvalues, as for a [quadratic form](../../algebra/linear-algebra/quadratic-forms.md): all of one sign is elliptic; one zero and the rest of one sign is parabolic; one of opposite sign to the rest is hyperbolic; and more than one of each sign, with none zero, is called ultrahyperbolic. In two variables this reduces to the discriminant, since $B^2-AC=-\det\begin{pmatrix}A&B\\B&C\end{pmatrix}$. For example $3u_{xx}+4u_{xy}+2u_{yy}$ has the matrix $\begin{pmatrix}3&2\\2&2\end{pmatrix}$ with eigenvalues $0.44$ and $4.56$, both positive: elliptic, matching $B^2-AC=4-6=-2$. The three-dimensional wave equation $u_{tt}=c^2\nabla^2u$ has eigenvalues $1,-c^2,-c^2,-c^2$: hyperbolic.

## Checks and common mistakes

**Dimensional check.** For the wave equation with $x$ first and $t$ second, the characteristic slopes are $\dd t/\dd x=(0\pm\sqrt{c^2})/(-c^2)=\mp1/c$, that is $\dd x/\dd t=\mp c$: a speed in $\mathrm{m/s}$, as a propagation speed must be. In general $A$ and $C$ carry the dimensions that make $\dd y/\dd x$ come out in units of $y$ per unit of $x$.

**Limiting case.** In the mixed-type example, the two characteristic directions merge as $x\to0^-$, exactly where the discriminant vanishes: parabolic is the borderline at which the two hyperbolic families coincide.

- **The factor 2.** With the equation written as $Au_{xx}+Bu_{xy}+Cu_{yy}$ (no 2), the test is the sign of $B^2-4AC$. Check which convention a formula uses.
- **Classifying by lower-order terms.** $u_t=D_0u_{xx}-ku$ is still parabolic; the decay term changes the solutions but not the type.
- **Giving the wrong data.** The type tells you which [boundary and initial conditions](boundary-and-initial-conditions.md) make a well-posed problem. Initial data on a line, natural for waves, is disastrous for the Laplace equation. In Hadamard's example, $u(0,y)=0$ and $u_x(0,y)=\sin(ny)/n$ give $u=\sinh(nx)\sin(ny)/n^2$. For $n=10$ the data has size $0.1$, yet at $x=1$ the solution reaches $\sinh(10)/100\approx110$; for $n=20$ the data is $0.05$ and the solution $6\times10^5$. Arbitrarily small data give arbitrarily large solutions.
- **Forcing complex equations into the scheme.** The Schrödinger equation $i\hbar\psi_t=-\tfrac{\hbar^2}{2m}\psi_{xx}$ looks formally like the heat equation, but its factor $i$ puts it outside the real classification: it is reversible and spreads waves rather than smoothing them.

## Connections

The three model equations each have their own page: the [Laplace and Poisson equations](laplace-and-poisson-equations.md), the [heat equation](heat-equation.md) and the [wave equation](wave-equation.md). Characteristics are the subject of the [method of characteristics](method-of-characteristics.md), while elliptic and parabolic problems on simple domains are solved by [separation of variables](separation-of-variables.md), which leads to *[Sturm-Liouville problems](../ordinary-differential-equations/sturm-liouville-problems.md)*. The type also guides numerical schemes in *[Finite difference methods](../../numerical-analysis/differential-equations/finite-difference-methods.md)*.
