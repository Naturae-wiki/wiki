---
id: mechanics/gravitation-and-central-forces/orbits
title: Orbits
summary: "Bound and unbound trajectories in an inverse-square force are conic sections, ellipses, parabolas or hyperbolas, with shape set by the energy and angular momentum."
prerequisites: [mechanics/gravitation-and-central-forces/orbit-equation]
tags: [gravitation, orbits, conic-sections]
aliases: [orbite]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Throw a stone, launch a satellite, watch a comet: all three are following the same family of curves. Under a single attracting centre whose pull falls as the inverse square of the distance, there are only three kinds of path, **ellipse, parabola and hyperbola**. They are called conic sections because they are what appears when a cone is cut by a plane. A closed path means the body is bound and will return; an open one means it passes once and leaves. This page describes the shapes: how to recognise them in the orbit formula, what lengths characterise them, and how to find them from a position and a velocity.

## One formula, three shapes

A body of mass $m$ moves around a fixed mass $M \gg m$. Let $r$ be its distance from the centre of attraction, in metres, and $\theta$ the angle from the direction of closest approach. The [orbit equation](orbit-equation.md) gives

$$
r(\theta) = \frac{p}{1 + e\cos\theta}, \qquad p = \frac{L^2}{GMm^2},
$$

where $L$ is the angular momentum, in $\mathrm{kg\,m^2/s}$. The length $p$, the **semi-latus rectum**, is the distance at $\theta = 90^\circ$. The pure number $e \ge 0$ is the **eccentricity**, and it alone decides the shape.

To recognise the curves, go to Cartesian coordinates with the centre of attraction at the origin and $x = r\cos\theta$. The formula says $r = p - ex$. Squaring, $x^2 + y^2 = (p - ex)^2$, or

$$
(1 - e^2)\,x^2 + 2epx + y^2 = p^2 .
$$

- **$e < 1$: ellipse.** Define $a = p/(1 - e^2)$ and $b = a\sqrt{1 - e^2}$. Completing the square in $x$ and dividing by $b^2$ gives

$$
\frac{(x + ea)^2}{a^2} + \frac{y^2}{b^2} = 1 ,
$$

an ellipse with semi-axes $a$ and $b$, whose centre is displaced from the origin by $ea$. The origin is therefore a *focus*. For $e = 0$ it is a circle.

- **$e = 1$: parabola.** The $x^2$ term vanishes and $y^2 = p^2 - 2px$.
- **$e > 1$: hyperbola.** The coefficient of $x^2$ is negative. With $a = p/(e^2 - 1)$ and $b = a\sqrt{e^2 - 1}$, the same steps give $(x - ea)^2/a^2 - y^2/b^2 = 1$. The body follows only the branch that bends round the attracting centre.

Which case occurs depends on the energy $E$: negative for an ellipse, zero for a parabola, positive for a hyperbola. The relation between $E$ and $e$ is derived in [orbital energy](orbital-energy.md).

## The measures of an ellipse

The closest distance, at $\theta = 0$, and the farthest, at $\theta = 180^\circ$, are

$$
r_\text{min} = \frac{p}{1 + e} = a(1 - e), \qquad r_\text{max} = \frac{p}{1 - e} = a(1 + e).
$$

They are called *perihelion* and *aphelion* around the Sun, *perigee* and *apogee* around the Earth. Their mean is $a$, and $e = (r_\text{max} - r_\text{min})/(r_\text{max} + r_\text{min})$.

On the left of the figure, the segment from the focus to the end of the short axis has length $a$. The right-angled triangle with sides $b$ and $ea$ makes this clear: $b^2 + e^2a^2 = a^2$. The same triangle explains why planetary orbits look circular. The Earth has $e = 0.0167$, so $b$ differs from $a$ by only $0.014\,\%$, while the Sun is off centre by $1.7\,\%$ of $a$. **A small eccentricity shifts the centre long before it flattens the curve.**

![Left: an ellipse with e = 0.6. The attracting body sits at the focus F, a distance ea from the centre; p is the distance from F to the orbit at right angles to the long axis, and the line from F to the end of the short axis has length a. Right: a hyperbola with e = 1.5. Without attraction the body would follow the horizontal asymptote and miss F by the distance b; it is turned through the angle δ.](../../../figures/mechanics/gravitation-and-central-forces/orbit-anatomy.svg)

## The measures of a hyperbola

Far away on a hyperbola, the path approaches a straight line, an *asymptote*. The distance $r$ becomes infinite where $1 + e\cos\theta = 0$, that is at the angle $\theta_\infty$ with $\cos\theta_\infty = -1/e$. Between arriving and leaving, the body has swept the angle $2\theta_\infty$. A straight path would sweep $180^\circ$, so the velocity has been turned through $\delta = 2\theta_\infty - 180^\circ$. Taking the sine of half of this,

$$
\sin\frac\delta2 = \sin(\theta_\infty - 90^\circ) = -\cos\theta_\infty = \frac1e .
$$

An eccentricity just above $1$ means a sharp turn; a large one means an almost straight path. The length $b$ is also the distance by which the body would miss the centre if it were not attracted, called the **impact parameter**. The size follows from the speed $v_\infty$ left at infinity: $a = GM/v_\infty^2$.

## Worked example: a satellite

A satellite is at perigee, $r_\text{min} = 7000\unit{km}$ from the centre of the Earth, moving at $8.00\unit{km/s}$ at right angles to the radius. Use $GM_\oplus = 3.986\times10^{14}\unit{m^3/s^2}$.

- Angular momentum per unit mass: $L/m = 7.00\times10^6\times8000 = 5.60\times10^{10}\unit{m^2/s}$.
- Semi-latus rectum: $p = (L/m)^2/(GM_\oplus) = 7.868\times10^6\unit{m}$.
- Eccentricity: from $r_\text{min} = p/(1 + e)$, $e = 7868/7000 - 1 = 0.124$. It is an ellipse.
- Semi-major axis: $a = p/(1 - e^2) = 7990\unit{km}$.
- Apogee: $r_\text{max} = a(1 + e) = 8981\unit{km}$, which is $2610\unit{km}$ above the surface.
- Period, from the third of [Kepler's laws](keplers-laws.md): $T = 2\pi\sqrt{a^3/(GM_\oplus)} = 7108\unit{s}$, about $118\unit{min}$.

**Check.** The [circular speed](circular-orbits.md) at $7000\unit{km}$ is $7.55\unit{km/s}$ and the [escape velocity](escape-velocity.md) $10.67\unit{km/s}$. The given speed lies between them, so a bound orbit that starts at its lowest point is what we expect.

## Worked example: a flyby

A probe approaches the Earth with $v_\infty = 4.00\unit{km/s}$ and is to pass at $r_\text{min} = 7000\unit{km}$. Where should it aim, and how much is it turned?

First $a = GM_\oplus/v_\infty^2 = 24\,910\unit{km}$. For a hyperbola $r_\text{min} = a(e - 1)$, so $e = 1 + 7000/24\,910 = 1.281$. The impact parameter is $b = a\sqrt{e^2 - 1} = 19\,940\unit{km}$: the probe must aim almost three times wider than the distance at which it will pass, because gravity pulls it in. The deflection is $\delta = 2\arcsin(1/1.281) = 103^\circ$.

**Check with angular momentum.** At closest approach energy conservation gives $v = \sqrt{v_\infty^2 + 2GM_\oplus/r_\text{min}} = 11.40\unit{km/s}$. Then $r_\text{min}v = 7.98\times10^{10}\unit{m^2/s}$, equal to $b\,v_\infty$.

## Special cases and limits

- **No angular momentum.** As $L \to 0$ with fixed negative energy, $e \to 1$ and $p \to 0$: the ellipse shrinks to a segment, and the body falls straight in. So $e = 1$ does not always mean a parabola.
- **Two comparable masses.** The relative position follows the same conic, with $m$ replaced by the [reduced mass](reduced-mass.md) and $M$ by the total mass.
- **Other influences.** Other planets, a body that is not a sphere, air drag and relativity all disturb the conic slowly. Three comparable masses have, in general, no such simple orbits: see the [three-body problem](three-body-problem.md).

## Common mistakes

- **Putting the attracting body at the centre of the ellipse.** It is at a focus. A force pointing to the *centre* of an ellipse is that of a spring.
- **Using altitude for $r$.** Distances are measured from the centre of the Earth: add $6371\unit{km}$.
- **"A thrown stone follows a parabola."** Its path is a very thin piece of an ellipse with the Earth's centre at the far focus. The parabola is an excellent approximation when the [range is small](../kinematics/projectile-motion.md).
- **Thinking the other focus holds something.** It is empty and has no effect.

## Connections

The [effective potential](effective-potential.md) gives the turning points without the shape. That an ellipse keeps its direction in space is a special property of the inverse square, explained by the [Runge–Lenz vector](runge-lenz-vector.md). Hyperbolas return, with a repulsive force, in [Rutherford scattering](rutherford-scattering.md).
