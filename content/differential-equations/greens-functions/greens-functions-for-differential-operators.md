---
id: differential-equations/greens-functions/greens-functions-for-differential-operators
title: "Green's functions for differential operators"
summary: "The response of a linear operator to a point source, used to build solutions for arbitrary sources."
prerequisites: [analysis/distributions-and-function-spaces/dirac-delta, differential-equations/ordinary-differential-equations/sturm-liouville-problems]
tags: [green-functions, differential-operators, linear-equations]
aliases: [funzioni di Green per operatori differenziali, funzioni di Green]
references:
  - title: "Green's function"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Green%27s_function"
    license: "CC-BY-SA-4.0"
    note: "Non-uniqueness up to homogeneous solutions, the opposite sign convention, eigenfunction construction, and the response of the first-order decay operator."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Hold a flame under one point of a long metal rod and wait. The rod is hottest at the flame and cools off on both sides in a fixed pattern. Two flames give two such patterns added together, and a wide burner is a row of tiny flames. So a single measurement, the response to one concentrated source, is enough to predict the response to every source. That response to a point source is the **Green's function** of the problem. The idea works whenever the governing equation is linear, and it turns solving a differential equation into doing an integral. This page defines the Green's function, shows why it works, finds it in two ways, and uses it on the heated rod.

## Definition

Many problems have the form $Lu=f$, where $L$ is a linear differential operator, $f(x)$ is a known source and $u(x)$ is the unknown field. The Green's function $G(x,x')$ of $L$ is a solution of

$$
L_x\,G(x,x')=\delta(x-x'),
$$

where $x'$ is the position of a unit point source, $x$ is the point where the effect is observed, and $\delta$ is the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md). The subscript on $L_x$ says that $L$ differentiates with respect to $x$ and treats $x'$ as a constant.

**Units.** Because $\int\delta(x)\,\dd x=1$, the delta has the units of $1/x$. If $u=\int Gf\,\dd x'$ is to come out in the units of $u$, then $G$ has units $[u]/([f]\,[x])$: effect per unit of total source.

The equation alone does not fix $G$. Adding any solution of $L_xh=0$ gives another Green's function. What selects one is extra information: conditions at the ends, decay at infinity, or causality in time.

## Why it solves every source

The sifting property of the delta writes any source as a continuous sum of point sources, each of strength $f(x')\,\dd x'$:

$$
f(x)=\int f(x')\,\delta(x-x')\,\dd x' .
$$

By linearity the responses add with the same weights, which suggests

$$
u(x)=\int G(x,x')\,f(x')\,\dd x' .
$$

To check it, apply $L_x$. It acts on $x$ only, so it passes under the integral and through $f(x')$:

$$
L_xu(x)=\int L_xG(x,x')\,f(x')\,\dd x'=\int\delta(x-x')\,f(x')\,\dd x'=f(x).
$$

In this sense integration against $G$ is the inverse of $L$, as multiplication by $A^{-1}$ solves a matrix equation $A\vec u=\vec f$. If $L$ has constant coefficients and there are no boundaries, shifting the source shifts the response, so $G$ depends only on $x-x'$ and the integral is a [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md).

## The rod: finding the Green's function by matching

A thin rod loses heat through its side to the surrounding air. Let $u(x)$ be its steady temperature above that of the air, in kelvin. Let $k$ be the conductivity, $A$ the cross-section, $P$ the perimeter, $h$ the heat-transfer coefficient in $\mathrm{W/(m^2\,K)}$ and $q(x)$ the heating power per unit length, in $\mathrm{W/m}$. In each slice, the net power conducted in is $kA\,u''$, the loss is $hP\,u$, and the balance is

$$
-kA\,u''+hP\,u=q,\qquad\text{so}\qquad L=kA\left(-\frac{\dd^2}{\dd x^2}+\kappa^2\right),\quad \kappa=\sqrt{\frac{hP}{kA}} .
$$

Here $1/\kappa$ is a length. Take an infinitely long rod and require $u\to0$ far away.

**Away from the source** $G''=\kappa^2G$, with solutions $e^{\pm\kappa x}$. Decay on both sides leaves $G=B\,e^{\kappa(x-x')}$ for $x<x'$ and $G=C\,e^{-\kappa(x-x')}$ for $x>x'$.

**Continuity.** $G$ cannot jump, because the second derivative of a jump would be more singular than a delta. So $B=C$.

**Jump of the slope.** Integrate $-kA\,G''+hP\,G=\delta(x-x')$ from $x'-\varepsilon$ to $x'+\varepsilon$. The term with $G$ is finite and contributes nothing as $\varepsilon\to0$, leaving

$$
-kA\left[\frac{\partial G}{\partial x}\right]_{x'^-}^{x'^+}=1 .
$$

The slope goes from $+\kappa C$ to $-\kappa C$, a jump of $-2\kappa C$, so $C=1/(2\kappa kA)$ and

$$
G(x,x')=\frac{e^{-\kappa|x-x'|}}{2\kappa kA},\qquad\text{in }\mathrm{K/W}.
$$

![Left: temperature rise of a long aluminium rod heated with 5 W at one point. The curve has a kink of 32.7 K at the source and falls by a factor e every 24 cm. Right: three point heaters of 3, 5 and 2 W give three curves of the same shape (dashed); the actual temperature (solid) is their sum.](../../../figures/differential-equations/greens-functions/point-response-and-superposition.svg)

## Worked example: point heater and wide heater

An aluminium rod has $k=237\unit{W/(m\,K)}$, radius $5\unit{mm}$ and $h=10\unit{W/(m^2\,K)}$. Then $kA=0.01861\unit{W\,m/K}$, $hP=0.3142\unit{W/(m\,K)}$, $\kappa=4.108\unit{m^{-1}}$ and $1/\kappa=0.243\unit{m}$.

**Point heater, $5\unit{W}$.** The rise at the heater is $5/(2\kappa kA)=32.7\unit{K}$. At $0.5\unit{m}$ it is $32.7\,e^{-2.054}=4.2\unit{K}$, as in the left panel of the figure.

**The same $5\unit{W}$ spread over a length $2b=20\unit{cm}$.** Now $q=5/(2b)=25\unit{W/m}$ for $|x'|<b$. At the centre

$$
u(0)=\frac{q}{2\kappa kA}\int_{-b}^{b}e^{-\kappa|x'|}\,\dd x'=\frac{q}{\kappa^2kA}\left(1-e^{-\kappa b}\right)=26.8\unit{K}.
$$

Spreading the power lowers the peak. As $b\to0$, $1-e^{-\kappa b}\to\kappa b$ and the point value returns.

**Energy check.** All the heat must leave through the side. For the point heater of power $Q$, $\int hP\,u\,\dd x=hP\,Q\cdot\frac{1}{2\kappa kA}\cdot\frac2\kappa=Q\,\frac{hP}{\kappa^2kA}=Q$, as required.

## Two other ways to find it

**Fourier transform.** With constant coefficients, derivatives become multiplications by $\mathrm is$, where $s$ is the wavenumber. The rod equation turns into $kA\,(s^2+\kappa^2)\,\hat G=1$, so $\hat G=1/[kA(s^2+\kappa^2)]$. Transforming back, for instance with the [residue theorem](../../analysis/complex-analysis/residue-theorem.md), returns the same exponential. The Green's function is the inverse transform of one over the operator.

**Eigenfunctions.** Suppose $L\phi_n=\lambda_n\phi_n$, with the $\phi_n$ orthonormal and complete, as in a [Sturm–Liouville problem](../ordinary-differential-equations/sturm-liouville-problems.md) with unit weight. Then

$$
G(x,x')=\sum_n\frac{\phi_n(x)\,\phi_n^*(x')}{\lambda_n},
$$

since applying $L_x$ cancels each $\lambda_n$ and leaves $\sum_n\phi_n(x)\phi_n^*(x')=\delta(x-x')$, the completeness relation. The formula fails if some $\lambda_n=0$: the operator then has no inverse.

## Other standard Green's functions

| Operator | Extra condition | $G$ |
|---|---|---|
| $\dd^2/\dd x^2$ on the line | symmetric about the source | $\tfrac12\lvert x-x'\rvert$ |
| $\dd/\dd t+a$, $a>0$ | zero before the source | $\Theta(t-t')\,e^{-a(t-t')}$ |
| $-\nabla^2$ in three dimensions | zero at infinity | $1/(4\pi\lvert\vec r-\vec r'\rvert)$ |

The step function $\Theta$ is $1$ for positive argument and $0$ otherwise. In a first-order equation, $G$ itself jumps by $1$, because only one derivative is available to make the delta. For $\dd^2/\dd x^2$ the slope jumps by $1$.

**A limit that fails.** Insulate the rod, $h\to0$. Then $\kappa\to0$ and $G\to\infty$: with no way out, the heat has no steady state. This matches the first row, where $\tfrac12|x-x'|$ grows without bound and cannot be made to vanish at both infinities.

## Common mistakes

- **Using it for a nonlinear equation.** Superposition is the whole argument. If the rod lost heat as the fourth power of temperature, two flames would not add.
- **Mixing sign conventions.** Some books define $LG=-\delta$. Check which one before copying a formula.
- **Forgetting the conditions.** A Green's function belongs to an operator *and* its conditions. The free-line result is wrong near the end of a short rod.
- **Getting the jump wrong.** The jump of the slope is one over the coefficient of the second derivative, sign included; here it is $-1/(kA)$, not $1$.

## Connections

This page builds on the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md) and on the eigenfunctions of [Sturm–Liouville problems](../ordinary-differential-equations/sturm-liouville-problems.md). On a finite interval the construction by matching becomes a general recipe in [Green's functions for boundary value problems](greens-functions-for-boundary-value-problems.md). For equations in time, the Green's function describes evolution and is called a [propagator](propagators.md); for waves, causality selects the [retarded Green's function](retarded-and-advanced-greens-functions.md). The three-dimensional function in the table is the starting point of [Green's functions in electrostatics](../../electromagnetism/boundary-value-problems/greens-functions-in-electrostatics.md).
