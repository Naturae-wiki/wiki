---
id: optics/wave-optics/fraunhofer-diffraction
title: Fraunhofer diffraction
summary: Far-field diffraction from apertures such as slits and circular holes.
prerequisites: [optics/wave-optics/huygens-fresnel-principle]
tags: [optics, diffraction, far-field, single-slit, airy-disk, fourier-transform]
aliases: [diffrazione di Fraunhofer, diffrazione da una fenditura, diffrazione in campo lontano]
references:
  - title: "Fraunhofer diffraction equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fraunhofer_diffraction_equation"
    license: "CC-BY-SA-4.0"
    note: "Sinc pattern of a slit, product form for a rectangle, Airy pattern of a circular aperture, use in the far field or in the focal plane of a lens."
  - title: "Airy disk"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Airy_disk"
    license: "CC-BY-SA-4.0"
    note: "First ring at 1.75% of the centre, 83.8%, 91.0% and 93.8% of the light within the first three dark rings, Airy's treatment of 1835, far-field conditions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Send a laser beam through a narrow slit and catch it on a distant wall. The patch of light is much wider than the slit, and it is flanked by fainter patches with dark gaps between them. Narrow the slit and the pattern becomes *wider*. Far enough away, the pattern also stops changing its shape: it only grows in proportion to the distance, so it is really a pattern of *angles*. This regime, in which each point of the screen corresponds to one direction of travel, is **Fraunhofer** or **far-field** diffraction. It is the simplest case of diffraction to calculate and the most useful, since the image of a star in a telescope and the spectrum made by a grating are both patterns of this kind.

The idea in words: every point of the opening sends wavelets in all directions. Straight ahead they are in step. In a slanted direction, wavelets from one side of the opening have farther to go than those from the other side. For a slit, once this difference amounts to one wavelength across the opening, the wavelets can be paired so that every pair cancels, and that direction is dark. The wider the opening, the smaller the angle at which this happens.

## The far-field condition

Take an opaque sheet in the plane $z = 0$ with an opening, lit by a plane wave of wavelength $\lambda$ travelling along $z$. Let $(\xi, \eta)$ be the coordinates of a point $Q$ in the opening and $(x, y, z)$ those of the observation point $P$, at distance $R = \sqrt{x^2 + y^2 + z^2}$ from the origin. All are lengths in metres. The distance $s$ from $Q$ to $P$ obeys

$$
s^2 = (x-\xi)^2 + (y-\eta)^2 + z^2 = R^2 - 2(x\xi + y\eta) + \xi^2 + \eta^2 .
$$

For an opening much smaller than $R$, use $\sqrt{1+\epsilon} \approx 1 + \epsilon/2$:

$$
s \approx R - \frac{x\xi + y\eta}{R} + \frac{\xi^2 + \eta^2}{2R}.
$$

The square root's next term, $-\epsilon^2/8$, contributes further quadratic pieces, $-(x\xi + y\eta)^2/(2R^3)$, which are no larger than the last term. Multiply by $k = 2\pi/\lambda$ to get phases. The last term can be dropped if it is much less than a radian over the entire opening. For an opening of full width $a$, $\xi$ reaches $a/2$, and the condition is

$$
\frac{k}{2R}\left(\frac a2\right)^2 = \frac{\pi a^2}{4\lambda R} \ll 1, \qquad\text{that is}\qquad R \gg \frac{a^2}{\lambda}
$$

up to a factor of order one. What is left in the phase is *linear* in the position within the opening. Writing $\sin\theta_x = x/R$ and $\sin\theta_y = y/R$ for the direction of $P$, the [Huygens-Fresnel integral](huygens-fresnel-principle.md) becomes, close to the forward direction where the obliquity factor is 1,

$$
U(P) = -\frac{i\,e^{ikR}}{\lambda R}\int U(\xi,\eta)\,e^{-ik(\xi\sin\theta_x + \eta\sin\theta_y)}\,\dd\xi\,\dd\eta .
$$

This is the Fraunhofer integral. Apart from the factor in front, the far field is the two-dimensional [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of the field in the opening, evaluated at the spatial frequencies $\sin\theta_x/\lambda$ and $\sin\theta_y/\lambda$.

A converging lens behind the opening removes the need for a long room. It brings all light leaving in one direction to one point of its focal plane, so the pattern appears there at $x = f\tan\theta$, where $f$ is the focal length.

## The single slit

Let the slit have width $a$ along $\xi$ and be very long along $\eta$, so that only the $\xi$ direction spreads. Up to a constant factor,

$$
U(\theta) \propto \int_{-a/2}^{a/2} e^{-ik\xi\sin\theta}\,\dd\xi = \frac{e^{-ika\sin\theta/2} - e^{ika\sin\theta/2}}{-ik\sin\theta} = \frac{2\sin\left(\tfrac12 ka\sin\theta\right)}{k\sin\theta}.
$$

Define $\beta = \tfrac12ka\sin\theta = \pi a\sin\theta/\lambda$. The right side is $a\sin\beta/\beta$. As $\theta\to0$ it tends to $a$, so if $I_0$ is the intensity straight ahead,

$$
I(\theta) = I_0\left(\frac{\sin\beta}{\beta}\right)^2,\qquad \beta = \frac{\pi a\sin\theta}{\lambda}.
$$

**Dark directions** are those where $\sin\beta = 0$ but $\beta \ne 0$:

$$
a\sin\theta = m\lambda,\qquad m = \pm1, \pm2, \dots
$$

This agrees with the pairing argument. For $m = 1$ divide the slit into two halves: each point of the upper half has a partner $a/2$ below it, the path difference is $\tfrac a2\sin\theta = \lambda/2$, and they cancel.

**Side maxima.** Setting the derivative of $\sin\beta/\beta$ to zero gives $\beta\cos\beta - \sin\beta = 0$, or $\tan\beta = \beta$. The solutions, found numerically, are $\beta = 1.430\pi$, $2.459\pi$, $3.471\pi$, where the intensity is $4.72\%$, $1.65\%$ and $0.83\%$ of $I_0$. The central maximum is twice as wide as the others and holds about $90\%$ of the light.

## The circular opening

For a hole of radius $a_0$ and diameter $D = 2a_0$ the pattern has rings around the axis. Use polar coordinates $(\rho, \varphi)$ in the hole and choose the direction $\theta$ to lie in the plane $\varphi = 0$:

$$
U(\theta) \propto \int_0^{a_0}\int_0^{2\pi} e^{-ik\rho\sin\theta\cos\varphi}\,\dd\varphi\;\rho\,\dd\rho .
$$

The inner integral is the definition of the Bessel function $J_0$: it equals $2\pi J_0(k\rho\sin\theta)$. With $t = k\rho\sin\theta$ and the identity $tJ_0(t) = \frac{\dd}{\dd t}\left[tJ_1(t)\right]$,

$$
2\pi\int_0^{a_0}J_0(k\rho\sin\theta)\,\rho\,\dd\rho = \frac{2\pi}{(k\sin\theta)^2}\int_0^{u}tJ_0(t)\,\dd t = 2\pi a_0^2\,\frac{J_1(u)}{u},\qquad u = ka_0\sin\theta = \frac{\pi D\sin\theta}{\lambda}.
$$

Since $J_1(u)/u \to 1/2$ as $u\to0$,

$$
I(\theta) = I_0\left(\frac{2J_1(u)}{u}\right)^2 .
$$

This is the **Airy pattern**, after George Airy, who worked it out in 1835. The first zero of $J_1$ is at $u = 3.832 = 1.220\pi$, so the first dark ring lies at

$$
\sin\theta = 1.22\,\frac{\lambda}{D}.
$$

The bright spot inside it, the **Airy disc**, receives $83.8\%$ of the light. The first bright ring reaches only $1.75\%$ of the central intensity.

![Left, why the first dark direction of a slit is dark: the two halves of the slit are paired, and each pair of wavelets, solid and dashed, differs in path by half a wavelength. Right, computed far-field intensities on a logarithmic scale. Solid: a slit of width a, with zeros at whole values of a sin θ/λ. Dashed: a circular hole whose diameter is also a, with its first zero at 1.22 and weaker side maxima](../../../figures/optics/wave-optics/slit-and-airy-far-field.svg)

## Worked examples

**A slit.** Let $a = 0.10\unit{mm}$ and $\lambda = 500\unit{nm}$, with a wall at $2.0\unit{m}$. First check the regime: $a^2/\lambda = 2.0\unit{cm}$, a hundred times less than the distance, so the far field applies. The first minima are at $\sin\theta = \lambda/a = 5.0\times10^{-3}$, or $0.29^\circ$. On the wall they lie $2.0\unit{m}\times5.0\times10^{-3} = 10\unit{mm}$ from the centre. The central stripe is $20\unit{mm}$ wide, two hundred times the width of the slit. The first side maximum lies at $1.430\times10\unit{mm} = 14.3\unit{mm}$.

**A camera lens.** A lens of focal length $f = 100\unit{mm}$ and opening $D = 25\unit{mm}$ focuses starlight of $550\unit{nm}$. Even with perfect glass the image of a star is an Airy disc of radius

$$
1.22\,\frac{\lambda f}{D} = 1.22\times\frac{550\times10^{-9}\times0.100}{0.025}\unit{m} = 2.7\unit{\mu m}.
$$

At this wavelength, aperture and focal length, better glass cannot make it smaller.

## Checks

- **Dimensions.** $a\sin\theta/\lambda$ is a ratio of lengths, so $\beta$ and $u$ are pure numbers. In the Fraunhofer integral, area divided by $\lambda R$ is dimensionless, so $U$ keeps its units.
- **Wide opening.** As $a/\lambda \to \infty$ all the angles shrink to zero and the beam goes straight on: geometrical optics.
- **Narrow opening.** At $a = \lambda$ the first minimum is at $90^\circ$. For a smaller slit there is no dark direction, and as $a/\lambda \to 0$ the intensity becomes nearly the same in all directions, as for a single line of wavelets.
- **Intensity on the axis.** Doubling $a$ doubles the amplitude straight ahead and makes $I_0$ four times larger. Twice the light goes through, into a pattern half as wide, so energy is conserved.

## Common mistakes

- **Reading $a\sin\theta = m\lambda$ as the condition for maxima.** For two slits, $d\sin\theta = m\lambda$ gives bright fringes; for one slit of width $a$ the same form gives *dark* ones, and $m = 0$ is excluded.
- **Placing side maxima halfway between the zeros.** They lie slightly closer to the centre: $1.430$, not $1.5$.
- **Using 1.22 for slits.** The factor belongs to circular openings; for a slit it is 1.
- **Forgetting the distance.** For a hole $10\unit{mm}$ wide in light of $500\unit{nm}$, $a^2/\lambda = 200\unit{m}$. A screen in the same room is nowhere near the far field, unless a lens is used.
- **Applying the result to openings the size of a wavelength.** The scalar principle, with the undisturbed incident field in the opening, is then unreliable, and polarization matters.

## Connections

This page evaluates the integral of the [Huygens-Fresnel principle](huygens-fresnel-principle.md) in its simplest limit. *Fresnel diffraction* keeps the quadratic phase dropped here and covers shorter distances. *Diffraction gratings* repeat the slit many times: the single-slit pattern becomes the envelope of sharp lines. *Resolving power* turns the angle $1.22\lambda/D$ into a limit on what a telescope or a microscope can separate, and *scalar diffraction theory* develops the Fourier-transform view into a general tool.
