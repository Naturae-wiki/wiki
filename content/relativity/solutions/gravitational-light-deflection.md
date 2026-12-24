---
id: relativity/solutions/gravitational-light-deflection
title: Gravitational deflection of light
summary: The bending of light rays by a mass, the basis of gravitational lensing.
prerequisites: [relativity/solutions/schwarzschild-solution]
tags: [general-relativity, light-deflection, gravitational-lensing, null-geodesics, tests-of-relativity]
aliases: [deflessione gravitazionale della luce, deflessione della luce, curvatura dei raggi luminosi]
references:
  - title: "Two-Point Padé Approximants for the Deflection of Light in the Schwarzschild Black Hole Metric"
    author: Don N. Page
    url: https://arxiv.org/abs/2604.19952
    license: CC-BY-4.0
    note: "Weak-field deflection 4GM/(c^2 b), twice the Newtonian value; divergence at the critical impact parameter 3 sqrt(3) GM/c^2; confirmation at the 1919 eclipse."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Light travels along the straightest paths that spacetime offers. Near a mass those paths are bent, and a star seen just beside the Sun appears slightly displaced, away from the Sun. The angle is tiny, less than two seconds of arc, but it decides between theories. If only clocks were affected by gravity, the angle would have one value. Einstein's theory says that space is curved too, and the angle is exactly twice as large. Around galaxies the same bending produces arcs, rings and multiple images: the mass acts as a lens.

## Statement

A ray of light passes a spherical non-rotating mass $M$, coming from very far and going very far. Its **impact parameter** $b$, in metres, is the distance between the centre of the mass and the straight line along which the ray arrives. If $b$ is much larger than the Schwarzschild radius $r_\text s = 2GM/c^2$, the direction of the ray turns towards the mass by the angle

$$
\alpha = \frac{4GM}{c^2b} = \frac{2r_\text s}{b}
$$

in radians, to first order in $r_\text s/b$. Here $G$ is the gravitational constant and $c$ the speed of light. The angle does not depend on the frequency, as long as the wavelength is much smaller than the lengths over which the field varies, so that rays make sense. The path must lie entirely in the vacuum outside the mass.

![Left: exact light ray passing a mass (black disc with the Schwarzschild radius) with closest approach of 7 Schwarzschild radii. The dashed asymptotes cross at the deflection angle; the observer, looking back along the final direction, sees the star higher than it is. Right: exact deflection (solid) and first-order formula (dashed) against the impact parameter. The exact one grows without limit at the dotted line, b = 2.60, below which light is captured](../../../figures/relativity/solutions/light-ray-bending.svg)

## Derivation from the Schwarzschild metric

The [Schwarzschild solution](schwarzschild-solution.md) gives, for light moving in the plane $\theta = \pi/2$ with parameter $\lambda$ along the ray, two constants $\mathcal E$ and $L = r^2\,\dd\varphi/\dd\lambda$, and

$$
\left(\frac{\dd r}{\dd\lambda}\right)^2 = \frac{\mathcal E^2}{c^2}-\left(1-\frac{r_\text s}{r}\right)\frac{L^2}{r^2} .
$$

Put $u = 1/r$, so that $\dd r/\dd\lambda = -L\,\dd u/\dd\varphi$, and divide by $L^2$. With a prime for $\dd/\dd\varphi$,

$$
u'^2+u^2-r_\text su^3 = \frac{\mathcal E^2}{c^2L^2} = \frac1{b^2} .
$$

Why is the constant $1/b^2$? Far away $u\to0$ and the ray is a straight line at distance $b$ from the centre. In flat space such a line is $u = \sin\varphi/b$, for which $u'^2+u^2 = 1/b^2$.

Differentiate and divide by $2u'$:

$$
u''+u = \frac{3GM}{c^2}\,u^2 .
$$

**Zeroth order.** Drop the right-hand side. The solution $u_0 = \sin\varphi/b$ is the straight line that comes from $\varphi = 0$ and leaves at $\varphi = \pi$.

**First order.** Put $u = u_0+u_1$ and use $u_0$ on the right:

$$
u_1''+u_1 = \frac{3GM}{c^2b^2}\sin^2\varphi = \frac{3GM}{2c^2b^2}\,(1-\cos2\varphi).
$$

Try $u_1 = k_1+k_2\cos2\varphi$. The left side is $k_1-3k_2\cos2\varphi$, so $k_1 = 3GM/(2c^2b^2)$ and $k_2 = k_1/3$. Hence

$$
u = \frac{\sin\varphi}{b}+\frac{3GM}{2c^2b^2}\left(1+\frac13\cos2\varphi\right).
$$

We have chosen the solution symmetric about $\varphi = \pi/2$, the closest approach. A further term proportional to $\sin\varphi$ would also be symmetric, but it would change the value $1/b^2$ of the constant $u'^2+u^2-r_\text su^3$, so it is absent.

**The angle.** The ray is at infinity where $u = 0$. Near $\varphi = 0$ set $\varphi = -\varepsilon$ with $\varepsilon$ small. Then $\sin\varphi\approx-\varepsilon$ and $\cos2\varphi\approx1$, so

$$
0 = -\frac{\varepsilon}{b}+\frac{3GM}{2c^2b^2}\cdot\frac43\quad\Longrightarrow\quad \varepsilon = \frac{2GM}{c^2b} .
$$

By symmetry the other end is at $\pi+\varepsilon$. The ray sweeps $\pi+2\varepsilon$ instead of $\pi$, and the deflection is $\alpha = 2\varepsilon = 4GM/(c^2b)$.

## Half from time, half from space

A second derivation shows where the factor 4 comes from. Far from the horizon, with a radial coordinate $\rho = r-GM/c^2$, the metric to first order is

$$
\dd s^2\approx-\left(1-\frac{2GM}{c^2\rho}\right)c^2\dd t^2+\left(1+\frac{2GM}{c^2\rho}\right)\dd\ell^2 ,
$$

where $\dd\ell$ is the ordinary Euclidean length. Light has $\dd s = 0$, so in these coordinates it moves at the speed $\dd\ell/\dd t = c/n$ with

$$
n\approx\underbrace{1+\frac{GM}{c^2\rho}}_\text{time}+\underbrace{\frac{GM}{c^2\rho}}_\text{space} .
$$

The field behaves like a glass of refractive index $n$, and [Fermat's principle](../../optics/geometrical-optics/fermats-principle.md) applies. A nearly straight ray along $x$, at distance $b$, turns by the integral of the transverse gradient of $n$. With $\rho = \sqrt{x^2+b^2}$,

$$
\alpha = \int_{-\infty}^{\infty}\left|\frac{\partial n}{\partial b}\right|\dd x = \frac{2GM}{c^2}\int_{-\infty}^{\infty}\frac{b\,\dd x}{(x^2+b^2)^{3/2}} = \frac{2GM}{c^2b}\left[\frac{x}{\sqrt{x^2+b^2}}\right]_{-\infty}^{\infty} = \frac{4GM}{c^2b} .
$$

The slowing of clocks and the stretching of space contribute equally. The first alone gives $2GM/(c^2b)$. This is also the Newtonian answer for a particle that flies past at speed $c$, and the answer Einstein published in 1911, before he had the full theory.

## Worked examples

**Starlight at the edge of the Sun.** With $GM = 1.327\times10^{20}\unit{m^3/s^2}$ and $b = 6.957\times10^8\unit m$,

$$
\alpha = \frac{4\times1.327\times10^{20}}{(2.998\times10^8)^2\times6.957\times10^8} = 8.49\times10^{-6}\unit{rad} = 1.75'' .
$$

The half value would be $0.88''$. During the total eclipse of 29 May 1919 two British expeditions, one with Arthur Eddington on the island of Príncipe and one at Sobral in Brazil, photographed stars near the darkened Sun. Their results favoured the larger value, with an uncertainty of about 30 percent. Radio telescopes, which need no eclipse, have since confirmed the formula much more precisely.

**Far from the Sun.** For an observer at a finite distance $D$, who sees the star at angle $\chi$ from the Sun, only part of the bending has taken place. Stopping the integral above at the observer gives $\alpha = \frac{2GM}{c^2b}(1+\cos\chi)$, with $b = D\sin\chi$. At $90^\circ$ from the Sun, with $D = 1\unit{AU}$, this is $4.1$ milliarcseconds, which space astrometry cannot neglect.

**A star as a lens.** Let a source lie exactly behind a lens of mass $M$. Let $D_\text L$ and $D_\text S$ be the distances of lens and source from us and $D_\text{LS}$ that between them. By symmetry we see a ring of angular radius $\theta_\text E$. The ray passes at $b = D_\text L\theta_\text E$. For small angles the geometry requires $D_\text S\theta_\text E = D_\text{LS}\,\alpha$, so

$$
\theta_\text E = \sqrt{\frac{4GM}{c^2}\,\frac{D_\text{LS}}{D_\text LD_\text S}} .
$$

A lens of one solar mass half way to a star at $8\unit{kpc}$ gives $\theta_\text E = 1.0$ milliarcsecond. That is too small for most telescopes to resolve, but the star brightens as the lens passes. A galaxy, $10^{12}$ times heavier and $10^5$ to $10^6$ times farther, produces rings of the order of one second of arc.

## Checks and limiting cases

- **Dimensions.** $GM/c^2$ and $b$ are lengths; $\alpha$ is a pure number.
- **No mass, or a distant ray.** $\alpha\to0$, as it must.
- **Strong field.** For closest approach at $10\,r_\text s$, $b = 10.54\,r_\text s$. Numerical integration of the exact equation gives $12.7^\circ$ and the formula $10.9^\circ$. As $b$ falls to $\tfrac{3\sqrt3}2r_\text s = 2.60\,r_\text s$ the ray winds round the mass more and more, and below that it is captured.

## Common mistakes

- **Moving the star the wrong way.** The ray bends *towards* the Sun, so the image shifts *away* from it.
- **Quoting half the angle.** The equivalence principle, applied to a chain of small falling laboratories, misses the curvature of space.
- **Confusing $b$ with the closest approach $r_0$.** From $u' = 0$, $b = r_0/\sqrt{1-r_\text s/r_0}$. They agree to first order only.
- **Expecting a focus.** In a glass lens rays far from the axis bend more. Here they bend *less*, as $1/b$, so there is no single focal point.
- **Blaming the solar atmosphere.** The plasma of the corona also bends radio waves, but by an amount that depends on frequency, which allows it to be separated.

## Connections

The page follows light through the [Schwarzschild solution](schwarzschild-solution.md); the same orbit equation with a Newtonian term gives *perihelion precession*. The refractive index $n$ also makes light take longer, which is the *Shapiro delay*. The ray that winds round the mass belongs to the page on *event horizons*. Extended lenses and their use in cosmology are the subject of *gravitational lensing*.
