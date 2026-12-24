---
id: relativity/solutions/perihelion-precession
title: Perihelion precession
summary: The anomalous advance of planetary orbits, notably Mercury's, explained by general relativity.
prerequisites: [relativity/solutions/schwarzschild-solution]
tags: [general-relativity, perihelion, mercury, orbits, schwarzschild-metric, tests-of-relativity]
aliases: [precessione del perielio, avanzamento del perielio, precessione del perielio di Mercurio]
references:
  - title: "The advance of Mercury's perihelion"
    author: Bertrand Berche, Ernesto Medina
    url: https://arxiv.org/abs/2402.04643
    license: CC-BY-4.0
    note: "Contributions to Mercury's advance: equinoxes 5025.6, planets 531.5, solar asphericity 0.01, remainder 42.6, relativity 42.98 arcseconds per century; special relativity alone gives a sixth."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Under a pure inverse-square force a planet retraces the same ellipse for ever, and its perihelion, the point closest to the Sun, always lies in the same direction. This is an accident of the inverse square: almost any small change in the force makes the ellipse turn slowly in its own plane. The orbit becomes a rosette. Astronomers of the nineteenth century found that the perihelion of Mercury advances a little more than the pull of the other planets can explain. The excess is only 43 seconds of arc in a century. In November 1915 Einstein showed that his theory gives this number, with nothing to adjust.

## Statement

A small body moves on a bound orbit around a spherical non-rotating mass $M$. Its semi-major axis is $a$ and its eccentricity $e$. If the orbit lies everywhere far outside the Schwarzschild radius $r_\text s = 2GM/c^2$, then at each revolution the perihelion advances, in the direction of motion, by the angle

$$
\Delta\varphi = \frac{6\pi GM}{c^2a\,(1-e^2)}
$$

in radians, to first order in $GM/(c^2p)$, where $p = a(1-e^2)$ is the *semi-latus rectum* of the ellipse. Here $G$ is the gravitational constant in $\mathrm{m^3\,kg^{-1}\,s^{-2}}$ and $c$ the speed of light. In terms of $p$ the angle is $\Delta\varphi = 3\pi r_\text s/p$.

## The orbit equation

From the [Schwarzschild solution](schwarzschild-solution.md) we take the constants of free motion in the plane $\theta = \pi/2$, both per unit mass: the energy $\mathcal E$ and the angular momentum $L = r^2\,\dd\varphi/\dd\tau$, with $\tau$ the proper time of the planet. They satisfy

$$
\left(\frac{\dd r}{\dd\tau}\right)^2 = \frac{\mathcal E^2}{c^2}-\left(1-\frac{r_\text s}r\right)\left(c^2+\frac{L^2}{r^2}\right).
$$

As in the Newtonian [orbit equation](../../mechanics/gravitation-and-central-forces/orbit-equation.md), use $u = 1/r$ as a function of $\varphi$. Then

$$
\frac{\dd r}{\dd\tau} = \frac{\dd r}{\dd u}\,\frac{\dd u}{\dd\varphi}\,\frac{\dd\varphi}{\dd\tau} = -\frac1{u^2}\,u'\,Lu^2 = -Lu',
$$

where a prime means $\dd/\dd\varphi$. Insert this and multiply out the brackets:

$$
L^2u'^2 = \frac{\mathcal E^2}{c^2}-c^2+c^2r_\text su-L^2u^2+r_\text sL^2u^3 .
$$

Differentiate with respect to $\varphi$ and divide by $2L^2u'$, which is not zero except at isolated points:

$$
u''+u = \frac{GM}{L^2}+\frac{3GM}{c^2}\,u^2 .
$$

Up to here nothing has been approximated. The first term on the right is Newton's. The second is the whole relativistic correction. Its ratio to the first is $3L^2u^2/c^2$, about three times the square of the transverse velocity over $c$: roughly $10^{-7}$ for Mercury.

## Solving it to first order

**Zeroth order.** Without the last term the solution is the ellipse

$$
u_0 = \frac1p\,(1+e\cos\varphi),\qquad p = \frac{L^2}{GM},
$$

with the perihelion at $\varphi = 0$.

**First order.** Write $u = u_0+u_1$, and in the small term replace $u$ by $u_0$:

$$
u_1''+u_1 = \frac{3GM}{c^2p^2}\left(1+2e\cos\varphi+e^2\cos^2\varphi\right).
$$

This is an oscillator of unit frequency driven by three forces. The constant and the last one, $\cos^2\varphi = \tfrac12(1+\cos2\varphi)$, are off resonance. They give a constant and a term in $\cos2\varphi$, which change the shape by a tiny amount and repeat at every turn. The middle one has exactly the natural frequency, and its effect grows with each revolution. Since

$$
\frac{\dd^2}{\dd\varphi^2}(\varphi\sin\varphi)+\varphi\sin\varphi = 2\cos\varphi ,
$$

its contribution is $u_1 = \dfrac{3GM}{c^2p^2}\,e\,\varphi\sin\varphi$. Keep only this growing part and define $\delta = 3GM/(c^2p)$:

$$
u\approx\frac1p\left[1+e\,(\cos\varphi+\delta\,\varphi\sin\varphi)\right]\approx\frac1p\left[1+e\cos\big((1-\delta)\varphi\big)\right].
$$

The last step uses $\cos(\varphi-\delta\varphi)\approx\cos\varphi+\delta\varphi\sin\varphi$, valid while $\delta\varphi\ll1$. (A systematic treatment, the subject of [singular perturbation theory](../../analysis/variational-and-asymptotic-methods/singular-perturbation-theory.md), shows that the cosine form stays good for much longer.)

**Reading the result.** Perihelion comes when the cosine is $1$ again: $(1-\delta)\varphi = 2\pi$, or $\varphi\approx2\pi(1+\delta)$. The planet must turn by $2\pi\delta$ more than a full circle, so

$$
\Delta\varphi = 2\pi\delta = \frac{6\pi GM}{c^2p} .
$$

![Left: exact orbit in the Schwarzschild metric with closest approach at 12 and greatest distance at 36 Schwarzschild radii, for three radial periods; the black disc is the horizon. The perihelia 1, 2, 3 advance in the direction of motion, anticlockwise. Right: computed advance per century for the inner planets, on logarithmic scales; the dashed line is the law for circular orbits, falling as the power 5/2 of the distance. Mercury lies slightly above it because of its eccentricity](../../../figures/relativity/solutions/precessing-orbit-and-planets.svg)

## Worked example: Mercury

Take $GM = 1.32712\times10^{20}\unit{m^3/s^2}$ for the Sun, and for Mercury $a = 5.7909\times10^{10}\unit m$, $e = 0.20563$ and a period of $87.969$ days. Then $1-e^2 = 0.95772$, $p = 5.5460\times10^{10}\unit m$, and

$$
\Delta\varphi = \frac{6\pi\times1.32712\times10^{20}}{(2.99792\times10^8)^2\times5.5460\times10^{10}} = 5.019\times10^{-7}\unit{rad} = 0.1035'' .
$$

At perihelion this moves the closest point by about $23\unit{km}$ per orbit. In a century of $36\,525$ days Mercury makes $415.20$ revolutions, so the total is

$$
0.10352''\times415.20 = 42.98''\ \text{per century}.
$$

The motion seen from the Earth is much larger. Most of it is apparent: the reference direction, the equinox, itself moves by about $5000''$ per century because of the [precession](../../mechanics/rigid-body/precession-and-nutation.md) of the Earth's axis. The other planets, mainly Venus, Jupiter and the Earth, really turn the ellipse by a little more than $530''$. A remainder is left over. Urbain Le Verrier noticed it in 1859 and put it at $38''$; Simon Newcomb corrected it to $43''$ in 1882. The flattening of the Sun adds less than a tenth of a second of arc.

**Other systems.** The formula gives $8.6''$ per century for Venus, $3.8''$ for the Earth and $1.4''$ for Mars. For two comparable masses the same formula holds to this order, with $M$ the total mass and $a$ the semi-major axis of the relative orbit. The binary pulsar PSR B1913+16 has a total mass of $2.83\,M_\odot$, a period of $0.323$ days and $e = 0.617$. Kepler's third law gives $a = 1.95\times10^9\unit m$, and the advance is $4.2$ degrees *per year*. There the logic is reversed: the measured rate is used to find the total mass.

## Checks and limiting cases

- **Dimensions.** $GM/c^2$ and $a$ are lengths, so $\Delta\varphi$ is a pure number.
- **Newtonian limit.** For $c\to\infty$ the correction vanishes and the ellipse closes.
- **Circular limit.** For $e\to0$ the angle tends to $6\pi GM/(c^2a)$, not to zero. It still describes how a slightly disturbed circle oscillates in and out.
- **Strong field.** For the orbit in the figure, $p = 18\,r_\text s$. First order gives $3\pi/18\unit{rad} = 30.0^\circ$, while numerical integration of the exact equation gives $34.4^\circ$. The formula underestimates near the mass. For Mercury the same integration agrees with $42.98''$ to all digits shown.

## Common mistakes

- **Attributing all of Mercury's precession to relativity.** Relativity supplies the last 43 seconds of arc out of more than 570 of real motion.
- **Comparing advances per orbit and per century.** Venus has a smaller value per orbit and also fewer orbits.
- **Forgetting $1-e^2$.** For Mercury it matters by 4 percent, for the binary pulsar by 38 percent.
- **Explaining it as the growth of mass with speed.** Special relativity added to Newton's force gives only about a sixth of the observed excess. The whole Schwarzschild metric is needed.
- **Reading "advance" as a change of the orbital plane.** The ellipse turns within its plane. The Sun's rotation, neglected here, has a further and much smaller effect.

## Connections

The starting point is the radial equation of the [Schwarzschild solution](schwarzschild-solution.md). Newton's closed ellipse is explained by the conserved [Runge-Lenz vector](../../mechanics/gravitation-and-central-forces/runge-lenz-vector.md), which here slowly rotates. Setting the Newtonian term to zero in the same orbit equation describes light, and leads to the *gravitational deflection of light*. Close to the mass, where the expansion fails, orbits can spiral in, as the page on *astrophysical black holes* shows.
