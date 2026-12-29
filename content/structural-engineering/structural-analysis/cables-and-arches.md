---
id: structural-engineering/structural-analysis/cables-and-arches
title: "Cables and arches"
summary: "Shapes that carry load in pure tension or compression: parabola, catenary, horizontal thrust and the line of thrust."
prerequisites: [structural-engineering/strength-of-materials/shear-and-moment-diagrams]
tags: [cables, arches, catenary, thrust]
aliases: [funi e archi, catenaria, curva delle pressioni]
references:
  - title: "Catenary"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Catenary
    license: CC-BY-SA-4.0
    note: "Checked: catenary under own weight, parabola under a load even along the span, constant horizontal tension, inversion into an arch, Hooke's statement."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Hang a washing line between two posts and put a wet coat on it. The line cannot resist bending, so it moves until every part of it is simply pulled along its own direction. The shape is chosen by the load. Now imagine that shape frozen and turned upside down: every pull becomes a push, and the result is an arch in pure compression. Robert Hooke stated this in one sentence: "As hangs a flexible cable so, inverted, stand the touching pieces of an arch." Structures of this kind use the whole cross-section at nearly the same stress, while a beam works hard only near its edges. The price is a horizontal force at the supports.

## The cable equation

Take a perfectly flexible cable, so that the bending moment is zero everywhere. Let $x$ be the horizontal distance and $y$ the height above the lowest point, both in metres, and let the load act downward with intensity $w(x)$, in $\mathrm{N/m}$ measured **along the horizontal**. The tension $T$, in $\mathrm{N}$, acts along the tangent, at an angle $\theta$ to the horizontal.

Isolate the piece between $x$ and $x + \Delta x$. The load has no horizontal component, so the horizontal components at the two ends must be equal:

$$
T\cos\theta = H = \text{constant} .
$$

$H$ is the **horizontal thrust** (for a cable, a horizontal pull). The vertical component is $T\sin\theta = H\tan\theta = H\,\dd y/\dd x$. Its increase over the piece supports the load $w\,\Delta x$. Dividing by $\Delta x$ and letting $\Delta x \to 0$,

$$
H\,\frac{\dd^2 y}{\dd x^2} = w(x), \qquad T = H\sqrt{1 + \left(\frac{\dd y}{\dd x}\right)^2} .
$$

The tension is least where the cable is horizontal and greatest where it is steepest, normally at the higher support.

## Parabola and catenary

**Load even along the span.** The deck of a suspension bridge, much heavier than the cable, gives $w$ constant. Integrating twice, with $y = 0$ and $\dd y/\dd x = 0$ at $x = 0$,

$$
y = \frac{w x^2}{2H} .
$$

The curve is a **parabola**. For supports at equal height, span $L$ and sag $f$, setting $y(L/2) = f$ gives

$$
H = \frac{wL^2}{8f} .
$$

The numerator $wL^2/8$ is the largest [bending moment](../strength-of-materials/shear-and-moment-diagrams.md) in a simply supported beam with the same load. The beam resists it with stresses separated by at most its own height; the cable resists it with the force $H$ and the much larger lever arm $f$.

**Load even along the cable.** For its own weight $q$, in newtons per metre of cable, a piece of horizontal length $\Delta x$ has length $\Delta x\sqrt{1 + y'^2}$, where $y' = \dd y/\dd x$. The equation becomes $H y'' = q\sqrt{1 + y'^2}$. With $a = H/q$, a length, separate the variables:

$$
\frac{\dd y'}{\sqrt{1 + y'^2}} = \frac{\dd x}{a} \quad\Rightarrow\quad y' = \sinh\frac xa \quad\Rightarrow\quad y = a\left(\cosh\frac xa - 1\right) .
$$

This is the **catenary**, built from the [hyperbolic functions](../../calculus/functions-and-numbers/hyperbolic-functions.md). Since $1 + \sinh^2 = \cosh^2$, the tension is $T = H\cosh(x/a) = H + qy$: it exceeds its lowest value by the weight of a cable hanging down through the height $y$.

For $x \ll a$, $\cosh(x/a) - 1 \approx x^2/2a^2$ and the catenary becomes $y \approx qx^2/2H$, the parabola again. A shallow cable is nearly horizontal, so load per metre of cable and load per metre of span are nearly the same.

![Left: a catenary and a parabola with the same supports and a sag equal to the span. The catenary is fuller. Right: a three-hinged arch of span 40 m and rise 8 m under an even load and a point load. The line of thrust lies above the axis on the left and slightly below it on the right, and passes through the three hinges (circles).](../../../figures/structural-engineering/structural-analysis/catenary-parabola-and-thrust-line.svg)

## Example: a suspended cable

One cable of a footbridge spans $L = 200\unit{m}$ with sag $f = 20\unit{m}$ and carries $w = 30\unit{kN/m}$ of span. Then

$$
H = \frac{30\times200^2}{8\times20} = 7500\unit{kN}, \qquad V = \frac{wL}{2} = 3000\unit{kN}, \qquad T_\text{max} = \sqrt{7500^2 + 3000^2} = 8078\unit{kN} .
$$

At a working stress of $600\unit{MPa}$, taken here for illustration, the cable needs $8078\times10^3/600 = 13\,460\unit{mm^2}$ of steel.

If the same $30\unit{kN/m}$ were instead spread along the cable, the catenary with this span and sag has $a = 253.3\unit{m}$, so $H = 7598\unit{kN}$, only $1.3\%$ more. The two curves are nowhere more than $65\unit{mm}$ apart. With a sag equal to the span, as in the figure, the thrust of the catenary is $62\%$ larger than that of the parabola.

Expanding $\sqrt{1 + y'^2}$ for small slopes gives the length of the parabola, $s \approx L\left[1 + \tfrac83(f/L)^2\right] = 205.3\unit{m}$. Differentiating, a small stretch $\Delta s$ increases the sag by $\Delta f = 3L\,\Delta s/(16f) = 1.9\,\Delta s$. A cable that warms or stretches by $0.10\unit{m}$ sinks by about $0.19\unit{m}$.

## Arches and the line of thrust

Reverse the vertical direction and the cable equation describes an arch in pure compression, with $H$ now pushing inward from the supports. There is one decisive difference. A cable moves to suit a new load; an arch cannot, so any load that does not match its shape causes bending.

Consider a **three-hinged arch**, with hinges at the two supports and at the crown. It is statically determinate. Let $y_a(x)$ be the height of its axis above the supports and $M_0(x)$ the moment that the same vertical loads would cause in a simply supported beam. Cutting at $x$ and taking moments, the thrust $H$ acts at the level of the support, with lever arm $y_a$, and opposes the sagging:

$$
M(x) = M_0(x) - H\,y_a(x) .
$$

The crown hinge requires $M = 0$ there, so $H = M_0(\text{crown})/f$, with $f$ the rise. Now define the curve $y_t(x) = M_0(x)/H$, the **line of thrust**. It is the path along which the resultant compression travels, and

$$
M(x) = H\,(y_t - y_a) .
$$

The moment is $H$ times the vertical distance between the line of thrust and the axis. Where the two coincide there is no bending.

**Numbers.** A parabolic arch has $L = 40\unit{m}$ and $f = 8\unit{m}$. Under $w = 20\unit{kN/m}$ alone, $H = 20\times40^2/(8\times8) = 500\unit{kN}$ and $M = 0$ everywhere, whereas a beam would need $4000\unit{kN\,m}$. Add a load $P = 200\unit{kN}$ at $x = 10\unit{m}$. Its beam reactions are $150$ and $50\unit{kN}$, so its moment at midspan is $50\times20 = 1000\unit{kN\,m}$ and it adds $1000/8 = 125\unit{kN}$ of thrust, for a total $H = 625\unit{kN}$. At the load, $M_0 = 4500\unit{kN\,m}$ and $y_a = 6\unit{m}$, so

$$
M = 4500 - 625\times6 = 750\unit{kN\,m}, \qquad y_t = \frac{4500}{625} = 7.2\unit{m} .
$$

The line of thrust is $1.2\unit{m}$ above the axis there. On the other side, at $x = 30\unit{m}$, it is $0.4\unit{m}$ below, and the moment is $-250\unit{kN\,m}$.

**Masonry.** Stone joints carry almost no tension. The arch can stand if some line of thrust in balance with the loads fits inside its thickness, provided the blocks do not slide or crush. To keep a rectangular joint compressed over its full depth, the thrust must pass through the middle third. A large dead load helps because it keeps the line near the axis when a moving load arrives.

## Checks, mistakes and connections

- **Dimensions.** $wL^2/f$ is $[\mathrm{N/m}][\mathrm{m^2}]/[\mathrm{m}]$, a force.
- **Flat limit.** As $f \to 0$, $H \to \infty$. No real cable can be pulled perfectly straight across a span while carrying transverse load.
- **"The catenary is the shape of suspension bridges."** A free cable hangs in a catenary. Once a heavy even deck is hung from it, the curve is close to a parabola.
- **Forgetting the thrust.** Anchorages, abutments or a tie between the supports must take $H$. If the supports of an arch spread, the rise falls and the arch may crack or collapse.
- **Assuming that pure compression is safe.** A slender arch can buckle, as a [column](../strength-of-materials/column-buckling.md) does. A cable has no such problem.

An arch without hinges is [statically indeterminate](statically-indeterminate-structures.md): the thrust then depends on stiffness, temperature and movements of the supports as well. A curved [prestressing](prestressed-concrete.md) tendon uses the cable equation in reverse, pressing on the concrete to balance its load. How these systems compare over different spans is the subject of [bridges](bridges.md).
