---
id: mechanics/work-and-energy/force-and-potential-energy
title: "Force from potential energy"
summary: "F = -grad U, and how to read forces from a potential."
prerequisites: [mechanics/work-and-energy/potential-energy, geometry/vector-and-tensor-calculus/gradient]
tags: [dynamics, energy, gradient]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"Force related to interaction energy\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"Gradients and line integrals (optional)\"."
aliases: [forza ed energia potenziale, "forza come gradiente dell'energia potenziale"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A potential energy is a single number at each point; a force is an arrow. The first contains the second. Picture $U$ as the height of a landscape: the force on the body points downhill, and it is strong where the ground is steep and weak where it is nearly flat. How high the ground is does not matter, only how fast the height changes. This page turns the picture into a formula, first along a line and then in space, and shows how to read a force from a graph or a map of the potential energy.

## Along a line

Let a body move along $x$, in metres, under a [conservative force](conservative-forces.md) with component $F_x(x)$, in newtons. By the definition of [potential energy](potential-energy.md) $U$, in joules, a displacement from $x$ to $x + \Delta x$ changes $U$ by minus the work done by the force:

$$
U(x + \Delta x) - U(x) = -\int_x^{x + \Delta x}F_x(x')\,\dd x' .
$$

If $F_x$ is continuous and $\Delta x$ is small, the force hardly varies over the step and the integral is $F_x(x)\,\Delta x$, with an error that shrinks faster than $\Delta x$. Divide by $\Delta x$ and let $\Delta x \to 0$:

$$
F_x = -\frac{\dd U}{\dd x} .
$$

The force is minus the slope of the graph of $U$. Where $U$ rises to the right, the force points to the left; where it falls to the right, the force points to the right. **Dimensions:** an energy divided by a length is a force, and $1\unit{J/m} = 1\unit{N}$.

**Two checks.** A spring of constant $k$ stretched by $x$ has $U = \tfrac12kx^2$, so $F_x = -kx$, which is [Hooke's law](../newtonian-dynamics/spring-force.md). For uniform gravity, with $y$ measured upwards, $U = mgy$ gives $F_y = -mg$, the weight.

## Worked example: high is not strong

A body sits in a well of finite depth,

$$
U(x) = U_0\,\frac{x^2}{x^2 + a^2}, \qquad U_0 = 4.0\unit{J}, \quad a = 0.50\unit{m} .
$$

The potential energy is zero at the centre and climbs towards $U_0$ far away. The quotient rule gives

$$
F_x = -U_0\,\frac{2x\,(x^2 + a^2) - x^2\cdot2x}{(x^2 + a^2)^2} = -\frac{2U_0a^2\,x}{(x^2 + a^2)^2} .
$$

At $x = 0.50\unit{m}$ the energy is $2.0\unit{J}$ and the force $-4.0\unit{N}$. At $x = 1.5\unit{m}$ the energy is higher, $3.6\unit{J}$, but the force is only $-0.48\unit{N}$, about eight times weaker, because the curve is already flattening out.

![Top: the potential energy of the example (solid) and the same curve raised by 1 J (dashed), with the tangents at 0.5 m and 1.5 m. Bottom: the force, minus the slope of either curve. At 0.5 m the energy is lower but the slope, and so the force, is greater.](../../../figures/mechanics/work-and-energy/force-as-minus-slope.svg)

The figure also shows that raising the whole curve changes no slope: the arbitrary constant in $U$ never reaches the force. The strongest pull is where the curve is steepest. Setting $\dd F_x/\dd x = 0$ gives $x = \pm a/\sqrt3 = \pm0.29\unit{m}$, where the force has magnitude $5.2\unit{N}$.

**Limiting case.** For $|x| \ll a$ the denominator is close to $a^4$ and $F_x \approx -(2U_0/a^2)\,x$: near the bottom the well acts like a spring of constant $32\unit{N/m}$.

## In space: the gradient

In three dimensions the force has three components. Move the body by $\Delta x$ along the $x$ axis alone, keeping $y$ and $z$ fixed. Only $F_x$ does work, so the argument above gives $F_x = -\partial U/\partial x$, now with a partial derivative. The same holds for the other two axes, and together

$$
\vec F = -\left(\frac{\partial U}{\partial x}\,\uI + \frac{\partial U}{\partial y}\,\uJ + \frac{\partial U}{\partial z}\,\uK\right) = -\nabla U ,
$$

where $\nabla U$ is the [gradient](../../geometry/vector-and-tensor-calculus/gradient.md) of $U$. Its properties carry over to the force.

- For a small displacement of length $\dd s$ along a unit vector $\vers n$, $\dd U = -\vec F\cdot\vers n\,\dd s$. So $-\dd U/\dd s$ is the component of the force along $\vers n$.
- Along an **equipotential surface**, $U = \text{const}$, that component is zero. The force is perpendicular to the surface.
- The force points where $U$ decreases fastest, and its magnitude is that rate of decrease per metre.

## Reading a map

![Equipotential lines of a two-dimensional potential energy and the force field $-\nabla U$. Each arrow is perpendicular to the equipotential through its tail and points towards lower $U$; arrows are longer where the lines are closer.](../../../figures/mechanics/work-and-energy/gradient-force-field.svg)

The map shows $U = \tfrac12x^2 + y^2 + 0.3\,xy$, taken here in joules with $x$ and $y$ in metres. Its derivatives give

$$
\vec F = -(x + 0.3y)\,\uI - (2y + 0.3x)\,\uJ .
$$

At $(1, 1)$ the force is $(-1.3, -2.3)\unit{N}$, of magnitude $2.64\unit{N}$. It does **not** point at the minimum in the origin, which lies in the direction $(-1, -1)$: the two directions differ by $16^\circ$. Downhill means the steepest way down from where you stand, not the way to the lowest point. A step of $0.010\unit{m}$ along the force lowers $U$ by $0.026\unit{J}$, equal to $2.64\cdot0.010$; a step of the same length at right angles to it changes $U$ by only $5\times10^{-5}\unit{J}$, a second-order effect.

A hiking map works in the same way, with height in place of $U/mg$. On frictionless ground the pull along the surface is $mg\sin\theta$, where $\theta$ is the slope angle: it is the fall of $mgh$ per metre measured *along the slope*. It is perpendicular to the contour lines and greatest where they crowd together.

## Forces that depend on distance

If $U$ depends only on the distance $r$ from a centre, use $r^2 = x^2 + y^2 + z^2$, so that $\partial r/\partial x = x/r$. The chain rule gives $\partial U/\partial x = (\dd U/\dd r)\,x/r$, and likewise for $y$ and $z$. The three components form the unit vector $\vers r = \vec r/r$:

$$
\vec F = -\frac{\dd U}{\dd r}\,\vers r .
$$

For $U = -GMm/r$ this gives $\vec F = -GMm\,\vers r/r^2$, the attraction of [universal gravitation](../gravitation-and-central-forces/universal-gravitation.md) between masses $M$ and $m$, with $G$ the gravitational constant.

When two bodies interact through $U(|\vec r_1 - \vec r_2|)$, the force on each is minus the gradient with respect to its own position. Changing $\vec r_1$ or $\vec r_2$ by the same step has opposite effects on $\vec r_1 - \vec r_2$, so the two forces are equal and opposite, as Newton's third law requires.

## Common mistakes and limits

- **Dropping the minus sign.** Test it with a stone: $U$ grows upwards, the weight points down.
- **"$U = 0$, so no force."** The value of $U$ says nothing about the force. What matters is a zero *slope*, which marks a position of equilibrium. Whether it is [stable](stability-of-equilibrium.md) depends on how the slope changes around it.
- **Differentiating a number.** To get the force at a point, first find $U$ as a function around that point, then insert the coordinates.
- **Corners.** Where $U$ has a corner, as $U = c\,|x|$ at the origin, the slope jumps and the formula assigns no force to that point.
- **Forces without a potential.** Friction and drag cannot be written as $-\nabla U(\vec r)$. They enter the energy balance through the [work of non-conservative forces](work-of-non-conservative-forces.md).

## Connections

The page inverts the definition of potential energy, using the gradient. It gives the rule "pushed downhill" of [energy diagrams](energy-diagrams.md), and dividing by the mass turns it into the relation $\vec g = -\nabla\phi$ between the gravitational field and the [gravitational potential](../gravitation-and-central-forces/gravitational-potential.md).
