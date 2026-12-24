---
id: analysis/variational-and-asymptotic-methods/lagrange-multipliers
title: "Lagrange multipliers"
summary: "Constrained extremization by adding multiplied constraint terms to the function or functional."
prerequisites: [analysis/variational-and-asymptotic-methods/euler-lagrange-equation]
tags: [variational-methods, constraints, optimisation]
aliases: [moltiplicatori di Lagrange]
references:
  - title: "Lagrange multiplier"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lagrange_multiplier"
    license: "CC-BY-SA-4.0"
    note: "Condition of linearly independent constraint gradients, multiplier as rate of change and shadow price, saddle point of the Lagrangian."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Many extremum problems come with a side condition: the largest area for a given length of fence, the most probable distribution for a given energy. Imagine walking along a marked trail on a hillside. The highest point of the *trail* is usually not the top of the hill; it is the point where the trail stops climbing, because there it runs along a contour line. At that point the uphill direction is perpendicular to the trail. Lagrange's method writes this observation as an equation. It introduces one new unknown for each condition, the **multiplier**, and in exchange lets us treat all the original variables as if they were free. The multiplier is more than a device: it says how much the best value would improve if the condition were relaxed.

## The method and why it works

We look for the stationary points of $f(x_1,\dots,x_n)$ among the points that satisfy $g(x_1,\dots,x_n)=c$, where $f$ and $g$ are continuously differentiable and $c$ is a given constant. Suppose $P$ is such a point and that $\nabla g\ne0$ there.

Take any smooth curve $\vec r(s)$ that lies in the constraint surface and passes through $P$. Along it $g$ is constant, so by the chain rule

$$
\nabla g\cdot\frac{\dd\vec r}{\dd s}=0 .
$$

And because $f$ is stationary at $P$ along every such curve,

$$
\nabla f\cdot\frac{\dd\vec r}{\dd s}=0 .
$$

The directions $\dd\vec r/\dd s$ fill the whole plane tangent to the surface at $P$. Both gradients are perpendicular to that plane, and since only one direction is perpendicular to it, $\nabla f$ must be a multiple of $\nabla g$:

$$
\nabla f=\lambda\,\nabla g,\qquad g=c .
$$

These are $n+1$ equations for the $n$ coordinates and the multiplier $\lambda$. They are easy to remember as the conditions for the function

$$
\Phi(x_1,\dots,x_n,\lambda)=f-\lambda\,(g-c)
$$

to be stationary in all its variables: $\partial\Phi/\partial x_i=0$ gives the first equation and $\partial\Phi/\partial\lambda=0$ the second. With several conditions $g_j=c_j$, use one multiplier each, $\nabla f=\sum_j\lambda_j\nabla g_j$, provided that the gradients $\nabla g_j$ are linearly independent. The units of $\lambda$ are those of $f$ divided by those of $g$. Some books write $f+\lambda(g-c)$, which only reverses the sign of $\lambda$.

## Worked example: a rectangular field

With $20\unit{m}$ of fence, which rectangle encloses the most area? The sides satisfy $g=x+y=10\unit{m}$ and the area is $f=xy$. The gradients are $\nabla f=(y,x)$ and $\nabla g=(1,1)$, so

$$
y=\lambda,\qquad x=\lambda,\qquad x+y=10\unit{m},
$$

and $x=y=\lambda=5\unit{m}$: a square, with area $25\unit{m^2}$.

![Level curves of the area xy and the constraint line x + y = 10 m. At P = (5, 5) the level curve of 25 m² touches the line, and the gradients of f (solid arrow) and g (dashed arrow) are parallel. At Q = (8, 2) they point in different directions, and moving along the line towards P increases the area.](../../../figures/analysis/variational-and-asymptotic-methods/constrained-maximum-tangent-contours.svg)

The figure shows the geometry. At $Q=(8,2)$ the gradient of $f$ has a component along the line, so sliding along the line changes the area. At $P$ that component has vanished, because a level curve of $f$ is tangent to the line. To see that $P$ is a maximum, move along the constraint: $x=5+s$, $y=5-s$ (in metres) gives $f=25-s^2$, lower for every $s\ne0$.

## What the multiplier means

Let the constraint value $c$ change slowly and follow the solution $\vec r(c)$ with best value $f_\text{best}(c)$. Then

$$
\frac{\dd f_\text{best}}{\dd c}=\nabla f\cdot\frac{\dd\vec r}{\dd c}=\lambda\,\nabla g\cdot\frac{\dd\vec r}{\dd c}=\lambda\,\frac{\dd g}{\dd c}=\lambda ,
$$

where the last step uses $g(\vec r(c))=c$. So $\lambda$ is the rate at which the best value changes when the constraint is relaxed. In the example $f_\text{best}=c^2/4$ and $\dd f_\text{best}/\dd c=c/2=5\unit{m}$, equal to $\lambda$. Raising $c$ to $10.1\unit{m}$ gives $25.50\unit{m^2}$, a gain of $0.50\approx5\times0.1$. Economists call this number a *shadow price*. In mechanics it becomes a [constraint force](../../mechanics/lagrangian-mechanics/constraint-forces-and-lagrange-multipliers.md).

## Two constraints: the Boltzmann distribution

A system has three states of energy $0$, $u$ and $2u$, where $u$ is a fixed energy. Its mean energy is known to be $0.6\,u$. The least biased probabilities $p_i$ are those that maximise the entropy $S=-\sum_ip_i\ln p_i$ subject to $\sum_ip_i=1$ and $\sum_ip_iE_i=0.6\,u$. With multipliers $\alpha$ and $\beta$,

$$
\frac{\partial}{\partial p_i}\Big[S-\alpha\Big(\sum_jp_j-1\Big)-\beta\Big(\sum_jp_jE_j-0.6\,u\Big)\Big]=-\ln p_i-1-\alpha-\beta E_i=0 .
$$

Hence $p_i\propto e^{-\beta E_i}$, the **Boltzmann distribution**. Write $q=e^{-\beta u}$. The energy condition is $(q+2q^2)/(1+q+q^2)=0.6$, or $1.4q^2+0.4q-0.6=0$, whose positive root is $q=0.527$. So

$$
p=(0.554,\;0.292,\;0.154),\qquad \beta u=-\ln q=0.640,\qquad S=0.975 .
$$

Other distributions with the same mean have lower entropy: $(0.6,0.2,0.2)$ gives $0.950$ and $(0.5,0.4,0.1)$ gives $0.943$. In statistical mechanics $\beta=1/(k_BT)$, where $k_B$ is Boltzmann's constant, so the multiplier of the energy constraint is an inverse temperature: here $k_BT=1.56\,u$.

## Constraints on functionals

The idea carries over to the [Euler-Lagrange equation](euler-lagrange-equation.md). To make $J[y]=\int F\,\dd x$ stationary while $K[y]=\int G\,\dd x=\ell$ is held fixed, apply the equation to $F-\lambda G$ and choose $\lambda$ at the end so that $K=\ell$. As with $\nabla g\ne0$, this assumes that the solution does not itself make $K$ stationary. The multiplier is a single number, because $K$ is a single condition. A condition imposed at every point, such as $g(x,y,z)=0$ along a curve, needs a multiplier function $\lambda(x)$.

**Example.** A rope of length $\ell=3\unit{m}$ joins two points of a straight wall $a=2\unit{m}$ apart. Which shape $y(x)$ encloses the most area? Here $F=y$ and $G=\sqrt{1+y'^2}$, and the equation reads

$$
\frac{\dd}{\dd x}\left(-\frac{\lambda y'}{\sqrt{1+y'^2}}\right)=1
\quad\Longrightarrow\quad \frac{\lambda y'}{\sqrt{1+y'^2}}=-(x-x_0).
$$

Solving for $y'$ and integrating once more gives $(x-x_0)^2+(y-y_0)^2=\lambda^2$, an arc of a circle of radius $\lambda$. If the arc subtends an angle $2\theta$, then $a=2\lambda\sin\theta$ and $\ell=2\lambda\theta$, so $\sin\theta/\theta=2/3$. Numerically $\theta=1.496$ and $\lambda=1.003\unit{m}$, and the area is $\lambda^2(\theta-\sin\theta\cos\theta)=1.429\unit{m^2}$. A triangle made with the same rope encloses at most $1.118\unit{m^2}$. As always, $\lambda$ is a sensitivity: one more centimetre of rope adds about $0.010\unit{m^2}$.

## Common mistakes and limits

- **Forgetting the condition $\nabla g\ne0$.** Minimise $f=x$ on the curve $y^2-x^3=0$. The curve exists only for $x\ge0$, so the minimum is at the origin, but there $\nabla g=(0,0)$ while $\nabla f=(1,0)$, and no $\lambda$ exists. Points where $\nabla g=0$ must be checked separately.
- **Looking for a maximum of $\Phi$.** The solution is a stationary point of $\Phi$, in general a saddle, so climbing uphill on $\Phi$ does not find it.
- **Stopping at stationary points.** The equations give candidates, both maxima and minima. Compare the values of $f$, and check the ends of the constraint set: in the rectangle problem, $x=0$ or $y=0$ gives the minimum area, and the method does not list it.
- **Using the method unchanged for inequalities.** If the condition is $g\le c$, the best point may lie inside, where the constraint plays no role and $\lambda=0$.

## Connections

The gradient used here is that of [vector calculus](../../geometry/vector-and-tensor-calculus/gradient.md). The method extends the [calculus of variations](calculus-of-variations.md) to problems with side conditions. In mechanics it handles [constraints](../../mechanics/lagrangian-mechanics/constraints.md). In quantum mechanics, making the mean energy stationary at fixed normalisation of the state gives the stationary Schrödinger equation, with the energy as the multiplier. Applied to a quadratic form on the unit sphere, it gives the [eigenvalue problem](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) of a symmetric matrix.
