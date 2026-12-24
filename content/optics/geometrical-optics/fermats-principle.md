---
id: optics/geometrical-optics/fermats-principle
title: "Fermat's principle"
summary: "Light follows paths of stationary optical path length between two points."
prerequisites: []
tags: [optics, geometrical-optics, fermats-principle, optical-path-length, variational-principle]
aliases: [principio di Fermat]
references:
  - title: "Fermat's principle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fermat%27s_principle"
    license: "CC-BY-SA-4.0"
    note: "History (Hero, Ibn al-Haytham, Fermat's letter of 1 January 1662, Huygens), optical path length, and the stationary rather than least-time form."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Shine a torch into a pool and the beam bends at the surface. Look at a mirror and the light that reaches your eye bounced at just the point where the angles match. Both rules, and many more, follow from one idea that goes back to Pierre de Fermat, who in 1662 spoke of the least time. In its modern form: **of all the paths light could take between two points, it takes one whose travel time is stationary**, which in simple cases means the quickest. The picture to keep in mind is a lifeguard running to a swimmer: since running on sand is faster than swimming, the quickest route is not the straight line but one that runs a bit further on the beach and swims a shorter distance. Light in air and water makes the same choice. This page states the principle precisely, derives the laws of reflection and refraction from it, works an example, and explains why "stationary" rather than "least" is the right word.

## Optical path length

In a medium of **refractive index** $n$, light travels at speed $v = c/n$, where $c = 299\,792\,458\unit{m/s}$ is its speed in vacuum. A short stretch of path of length $\dd s$ therefore takes a time $\dd t = \dd s/v = n\,\dd s/c$. Adding up along a whole path $\Gamma$ from $A$ to $B$,

$$
t = \frac{1}{c}\int_\Gamma n\,\dd s = \frac{L}{c}, \qquad L = \int_\Gamma n\,\dd s .
$$

The quantity $L$ is the **optical path length**: the distance light would cover in vacuum in the same time. It has the dimensions of a length, since $n$ is a pure number. Comparing travel times is the same as comparing optical path lengths, so the principle is usually stated in terms of $L$.

**Fermat's principle.** The path followed by a ray of light between two points is one for which the optical path length is stationary: any small change $\delta\Gamma$ of the path changes $L$ only at second order,

$$
\delta L = \delta\int_\Gamma n\,\dd s = 0 .
$$

This is a problem in the [calculus of variations](../../analysis/variational-and-asymptotic-methods/calculus-of-variations.md): among all curves joining $A$ and $B$, pick those that make a functional stationary. In a uniform medium, where $n$ is constant, $L$ is just $n$ times the geometric length, and the stationary path is the straight line: the principle contains the rectilinear propagation of light.

## Reflection

Let a ray go from $A$ to a flat mirror and then to $B$, both on the same side. Put the mirror along the $x$-axis, $A$ at $(0, a)$ and $B$ at $(d, b)$, and let the ray hit the mirror at $(x, 0)$. In air, with $n = 1$, the optical path length is

$$
L(x) = \sqrt{a^2 + x^2} + \sqrt{b^2 + (d - x)^2}.
$$

Setting $\dd L/\dd x = 0$:

$$
\frac{x}{\sqrt{a^2 + x^2}} - \frac{d - x}{\sqrt{b^2 + (d - x)^2}} = 0 .
$$

The first fraction is $\sin\theta_i$, the sine of the angle between the incoming ray and the normal to the mirror; the second is $\sin\theta_r$ for the outgoing ray. So $\sin\theta_i = \sin\theta_r$, and since both angles lie between $0$ and $90^\circ$, $\theta_i = \theta_r$: the angle of incidence equals the angle of reflection. Hero of Alexandria had already obtained this in the first century from the idea that the reflected path is the shortest one.

## Refraction

Now let $A$ be in a medium of index $n_1$ at height $a$ above a flat interface, and $B$ in a medium of index $n_2$ at depth $b$ below it, a horizontal distance $d$ further along. A path crossing the interface at $x$ has

$$
L(x) = n_1\sqrt{a^2 + x^2} + n_2\sqrt{b^2 + (d - x)^2}.
$$

Differentiating and setting the result to zero,

$$
\frac{\dd L}{\dd x} = n_1\,\frac{x}{\sqrt{a^2 + x^2}} - n_2\,\frac{d - x}{\sqrt{b^2 + (d - x)^2}} = n_1\sin\theta_1 - n_2\sin\theta_2 = 0,
$$

where $\theta_1$ and $\theta_2$ are the angles of the two segments with the normal. This is **Snell's law**,

$$
n_1\sin\theta_1 = n_2\sin\theta_2 .
$$

In the slower medium (larger $n$) the ray is closer to the normal. Fermat obtained this result by assuming that light is slower in water than in air; Descartes, reasoning from mechanical analogies, had reached the same sine law with the opposite assumption about the speeds. The question was settled in favour of Fermat's picture only in the nineteenth century, when the speed of light in water was measured directly.

![Left: three trial paths from a point A, 1 m above water, to a point B, 1 m below the surface and 2 m further along: the straight line (dashed), a path crossing further along (dotted) and the ray actually taken (solid), which bends at the surface with angles $\theta_1$ and $\theta_2$. Right: the optical path length of every trial path against the crossing point; the ray sits at the minimum, where the curve is flat.](../../../figures/optics/geometrical-optics/fermat-refraction-path.svg)

## Worked example: from air into water

Take the numbers of the figure: $a = 1\unit{m}$, $b = 1\unit{m}$, $d = 2\unit{m}$, $n_1 = 1.00$ for air and $n_2 = 1.33$ for water. The condition $\dd L/\dd x = 0$ has no tidy closed form, but solving it numerically (by bisection, for example) gives $x = 1.268\unit{m}$. Then

- $\tan\theta_1 = 1.268/1$, so $\theta_1 = 51.7^\circ$ and $\sin\theta_1 = 0.785$;
- $\tan\theta_2 = 0.732/1$, so $\theta_2 = 36.2^\circ$ and $\sin\theta_2 = 0.590$;
- the ratio is $0.785/0.590 = 1.33$, as Snell's law requires.

The optical path length is $L = \sqrt{1 + 1.268^2} + 1.33\sqrt{1 + 0.732^2} = 1.615 + 1.648 = 3.263\unit{m}$, a travel time $t = L/c = 10.88\unit{ns}$. The straight line from $A$ to $B$, crossing at $x = 1\unit{m}$, is geometrically shorter but has $L = 1.414 + 1.33\times1.414 = 3.295\unit{m}$ and takes $10.99\unit{ns}$, about $0.1\unit{ns}$ longer, because more of it lies in the slow medium.

**Check of stationarity.** Moving the crossing point by $\pm0.1\unit{m}$ changes $L$ by only about $5\unit{mm}$ (to $3.268$ and $3.268\unit{m}$), while it changes the geometry by $10\unit{cm}$. The change is quadratic in the displacement, as it must be at a stationary point: halving the displacement would cut the change by four.

## Stationary, not always least

For the flat interface the stationary path is a true minimum, but that is not the general rule. Consider an ellipse with a mirrored inside. Every path from one focus to the wall and on to the other focus has the same length, $2$ times the semi-major axis, so every reflection point is stationary. A mirror curved more strongly than this ellipse, touching it at one point, makes the actual reflected path a local *maximum* among neighbouring reflected paths. In a perfect lens, likewise, every ray from an object point to its image has the same optical path length, so there is a whole family of stationary paths rather than one minimum. What all real rays share is only that small changes of path leave $L$ unchanged to first order.

Why stationarity? Wave optics gives the answer. Light reaching $B$ is a sum of contributions from all paths, each with a phase $2\pi L/\lambda_0$, where $\lambda_0$ is the vacuum wavelength. Where $L$ changes rapidly from path to path, neighbouring contributions have wildly different phases and cancel. Near a stationary path, a whole bundle of paths has nearly the same phase and adds up. Geometrical optics, and Fermat's principle with it, is the limit in which the wavelength is small compared with everything else, which is also why it fails for diffraction around small obstacles.

## Smoothly varying media

When $n$ changes continuously, rays curve. Suppose $n$ depends only on height $y$, as in air warmed by a hot road, and describe the ray as $y(x)$. Then $\dd s = \sqrt{1 + y'^2}\,\dd x$ and

$$
L = \int n(y)\sqrt{1 + y'^2}\,\dd x .
$$

The integrand $F = n(y)\sqrt{1 + y'^2}$ does not depend on $x$ explicitly, so the [Euler–Lagrange equation](../../analysis/variational-and-asymptotic-methods/euler-lagrange-equation.md) has the first integral $F - y'\,\partial F/\partial y' = \text{const}$. Here $\partial F/\partial y' = n\,y'/\sqrt{1 + y'^2}$, so

$$
F - y'\frac{\partial F}{\partial y'} = \frac{n(y)}{\sqrt{1 + y'^2}} = n(y)\sin\theta = \text{const},
$$

where $\theta$ is the angle of the ray with the vertical, the normal to the layers. This is Snell's law applied to a stack of thin layers. Above a hot road $n$ is slightly smaller near the ground, so a ray heading down grows more nearly horizontal and eventually turns up again: the *mirage* that looks like water on the road.

## Checks

- **Dimensions.** $n$ is dimensionless, so $L = \int n\,\dd s$ is a length and $t = L/c$ a time.
- **Equal media.** If $n_1 = n_2$, Snell's law gives $\theta_1 = \theta_2$ and the ray goes straight through, as it should.
- **Reversibility.** $L$ is the same whichever way the path is travelled, so a ray from $B$ to $A$ follows the same path backwards.

## Common mistakes

- **"Light takes the shortest path."** It takes the path of stationary optical length, not geometric length; in the example the straight line is shorter but slower.
- **"Light takes the quickest path, always."** Often true for simple cases, but the actual ray can be a maximum or a saddle point.
- **Thinking light "knows" where it is going.** The principle is a compact summary of wave interference, not a statement about intentions.
- **Measuring angles from the surface.** In Snell's law the angles are measured from the normal.

## Connections

This page needs no prerequisites; it uses the [calculus of variations](../../analysis/variational-and-asymptotic-methods/calculus-of-variations.md) and the [Euler–Lagrange equation](../../analysis/variational-and-asymptotic-methods/euler-lagrange-equation.md). Its closest relative in mechanics is the [principle of least action](../../mechanics/lagrangian-mechanics/principle-of-least-action.md), which describes particle paths in the same stationary way. The next page, [reflection and refraction](reflection-and-refraction.md), builds on the two laws derived here and adds what Fermat's principle cannot give, such as how much light is reflected and how much transmitted.
