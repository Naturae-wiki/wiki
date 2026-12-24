---
id: optics/lasers/gaussian-beams
title: Gaussian beams
summary: The fundamental transverse mode of laser resonators, with beam waist, divergence and Rayleigh range.
prerequisites: [optics/lasers/optical-resonators, optics/geometrical-optics/ray-transfer-matrices]
tags: [optics, lasers, gaussian-beam, paraxial-optics, beam-waist, divergence]
aliases: [fasci gaussiani, fascio gaussiano]
references:
  - title: "Gaussian beam"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gaussian_beam"
    license: "CC-BY-SA-4.0"
    note: "Beam radius at 1/e of the axial amplitude, flat wavefront at the waist, Gouy phase arctan(z/zR), complex beam parameter, 86% of the power in the far-field cone, 99% within 1.52 w, M2."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A laser beam looks like the ray of the textbooks: a straight line of light. But a beam of finite width cannot stay parallel for ever. Diffraction makes it spread, and the narrower it is, the faster it spreads. If it is focused, it does not shrink to a point either. It reaches a smallest width, the **waist**, and opens again.

The Gaussian beam is the simplest wave that does this, and the one that a good laser emits. Its brightness falls off smoothly from the axis as a bell curve, and it keeps the same shape at every distance, changing only its scale. This is why it is the natural guest of an [optical resonator](optical-resonators.md): after a round trip, a stable cavity can return it exactly as it was. The picture to keep in mind is an hourglass with very gentle sides. Two lengths fix everything, the wavelength and the radius of the neck.

## The beam

Let the beam travel along $z$, with its waist at $z = 0$, in a medium where the wavelength is $\lambda$, and let $k = 2\pi/\lambda$ and $r = \sqrt{x^2+y^2}$. The complex amplitude, with time dependence $e^{-i\omega t}$, is

$$
U(r,z) = U_0\,\frac{w_0}{w(z)}\,\exp\left[-\frac{r^2}{w(z)^2}\right]\exp\left[i\left(kz + \frac{kr^2}{2R(z)} - \zeta(z)\right)\right] ,
$$

$$
w(z) = w_0\sqrt{1 + \frac{z^2}{z_R^2}}, \qquad R(z) = z + \frac{z_R^2}{z}, \qquad \zeta(z) = \arctan\frac{z}{z_R}, \qquad z_R = \frac{\pi w_0^2}{\lambda} .
$$

- $w(z)$, in metres, is the **beam radius**: the distance from the axis at which the amplitude is $1/e$ and the intensity $1/e^2 = 13.5\%$ of the value on the axis. Its minimum $w_0$ is the **waist radius**.
- $z_R$ is the **Rayleigh range**, the distance from the waist at which the radius has grown by $\sqrt2$ and the area has doubled.
- $R(z)$ is the radius of curvature of the wavefronts, positive when they diverge towards $+z$.
- $\zeta(z)$ is the **Gouy phase**. Along the axis the phase grows a little less than the $kz$ of a plane wave, so near the waist the crests are slightly more than $\lambda$ apart.

This is an approximate solution of the wave equation, valid if the beam is much wider than the wavelength, $w_0 \gg \lambda/\pi$, and if polarization effects are neglected.

![Left: radius of a Gaussian beam around its waist (thick curves), with the straight lines it approaches far away (dashed) and the wavefronts (thin lines), flat at the waist and curved elsewhere. The transverse scale and the curvature are strongly exaggerated. Right: intensity against distance from the axis at the waist (solid) and one Rayleigh range away (dashed) for the same power; the dots mark the beam radius, where the intensity is 13.5 per cent of that on the axis.](../../../figures/optics/lasers/gaussian-beam-profile.svg)

## Derivation

**The paraxial equation.** A monochromatic wave obeys the [Helmholtz equation](../../differential-equations/partial-differential-equations/helmholtz-equation.md) $\nabla^2U + k^2U = 0$. Write $U = u(x,y,z)\,e^{ikz}$, where $u$ changes slowly along $z$. Then

$$
\frac{\partial^2U}{\partial z^2} = \left(\frac{\partial^2u}{\partial z^2} + 2ik\frac{\partial u}{\partial z} - k^2u\right)e^{ikz} .
$$

The terms in $k^2$ cancel. If $|\partial^2u/\partial z^2| \ll 2k|\partial u/\partial z|$, the second derivative can be dropped:

$$
\frac{\partial^2u}{\partial x^2} + \frac{\partial^2u}{\partial y^2} + 2ik\frac{\partial u}{\partial z} = 0 .
$$

**A trial solution.** Near the axis, a spherical wave that has spread from a point at a distance $q$ has the phase $kr^2/2q$. Try this form with an unknown, possibly complex, function $q(z)$:

$$
u = A(z)\,\exp\left[\frac{ikr^2}{2q(z)}\right] .
$$

The derivatives are, with a prime for $\dd/\dd z$,

$$
\frac{\partial^2u}{\partial x^2} + \frac{\partial^2u}{\partial y^2} = \left(\frac{2ik}{q} - \frac{k^2r^2}{q^2}\right)u, \qquad \frac{\partial u}{\partial z} = \left(\frac{A'}{A} - \frac{ikr^2q'}{2q^2}\right)u .
$$

Inserting them,

$$
2ik\left(\frac1q + \frac{A'}{A}\right) + \frac{k^2r^2}{q^2}\left(q' - 1\right) = 0 .
$$

This must hold for every $r$, so both brackets vanish: $q' = 1$ and $A'/A = -1/q$. Hence $q(z) = q(0) + z$ and $A \propto 1/q$.

**The complex constant.** A real $q(0)$ gives a spherical wave, whose amplitude does not fall off sideways. For a beam, choose the origin of $z$ so that $q(0)$ is purely imaginary, $q(0) = -iz_R$ with $z_R > 0$. Then

$$
q(z) = z - iz_R, \qquad \frac1q = \frac{z + iz_R}{z^2 + z_R^2} .
$$

Define $R$ and $w$ by

$$
\frac1q = \frac1R + \frac{i\lambda}{\pi w^2} .
$$

The real part gives $R = z + z_R^2/z$ and the phase $kr^2/2R$. The imaginary part gives the exponent $\frac{ik}{2}\cdot\frac{i\lambda}{\pi w^2}r^2 = -r^2/w^2$, and

$$
w^2 = \frac{\lambda}{\pi}\,\frac{z^2+z_R^2}{z_R} .
$$

At $z = 0$ this is $w_0^2 = \lambda z_R/\pi$, the definition of $z_R$, and dividing the two gives $w(z)$. For the amplitude, normalised to $U_0$ at the origin,

$$
\frac{q(0)}{q(z)} = \frac{-iz_R}{z - iz_R} = \frac{1}{1 + iz/z_R} = \frac{1}{\sqrt{1 + z^2/z_R^2}}\,e^{-i\arctan(z/z_R)} = \frac{w_0}{w}\,e^{-i\zeta} .
$$

All the factors of the formula have appeared.

## Power, spreading and focusing

**Power.** The intensity is $I(r,z) = I_0(w_0/w)^2e^{-2r^2/w^2}$, with $I_0$ the value at the centre of the waist. The power within a radius $a$ is

$$
P(a) = \int_0^a I\,2\pi r\,\dd r = \frac{\pi w_0^2I_0}{2}\left(1 - e^{-2a^2/w^2}\right) .
$$

The total, $P = \tfrac12\pi w_0^2I_0$, does not depend on $z$, as energy conservation requires. A circle of radius $w$ holds $86.5\%$ of it, one of radius $1.5\,w$ holds $98.9\%$.

**Divergence.** For $z \gg z_R$, $w \approx w_0z/z_R$: the beam becomes a cone of half-angle

$$
\theta = \frac{w_0}{z_R} = \frac{\lambda}{\pi w_0} .
$$

The product $w_0\theta = \lambda/\pi$ is the same for all Gaussian beams of a given wavelength. A real beam has a larger one, $M^2\lambda/\pi$ with $M^2 \ge 1$, and $M^2$ measures its quality.

**The ABCD law.** A gap of length $L$ changes $q$ into $q + L$. A thin lens multiplies the field by $e^{-ikr^2/2f}$, so $1/q$ becomes $1/q - 1/f$. These are the rules for the radius of a spherical wave found with [ray transfer matrices](../geometrical-optics/ray-transfer-matrices.md). Since combining elements works in the same way for real and complex numbers, a whole system in air acts as

$$
q_2 = \frac{Aq_1 + B}{Cq_1 + D} .
$$

**A lens at the waist.** With $1/q_1 = i/z_R$, after the lens $1/q_2 = -1/f + i/z_R$. Inverting,

$$
q_2 = -\frac{f}{1 + f^2/z_R^2} - i\,\frac{z_R}{1 + z_R^2/f^2} .
$$

The new waist is at a distance $f/(1+f^2/z_R^2)$ behind the lens, a little *before* the focal point, and the new Rayleigh range is $z_R/(1+z_R^2/f^2)$. If $z_R \gg f$, the waist radius is $w_0' \approx \lambda f/(\pi w_0)$. To get a small spot one needs a *wide* beam on the lens.

## The mode of a cavity

A beam fits a cavity if $q$ is the same after a round trip: $q = (Aq+B)/(Cq+D)$, that is $Cq^2 + (D-A)q - B = 0$. With $AD - BC = 1$ the discriminant is $(D-A)^2 + 4BC = (A+D)^2 - 4$. A beam of finite width requires a complex $q$, and so $|A+D| < 2$. This is the stability condition for rays: with $A + D = 2(2g_1g_2-1)$, it is $0 < g_1g_2 < 1$. Apart from special cases on the boundary, such as the confocal cavity, exactly the stable cavities have a Gaussian mode.

In practice it is simpler to say that *each mirror must coincide with a wavefront*. Take a flat mirror and a concave one of radius $R_2$ at a distance $L$. Wavefronts are flat only at the waist, so the waist is on the flat mirror. At $z = L$ we need $L + z_R^2/L = R_2$, and

$$
z_R = \sqrt{L(R_2 - L)} ,
$$

which is real if $L < R_2$, as expected.

**Frequencies.** The phase on the axis from one mirror to the other must be a multiple of $\pi$: $kL - \arctan(L/z_R) = j\pi$, with $j$ an integer (the letter $q$ is taken here). In a cavity with refractive index 1, $k = 2\pi\nu/c$ gives

$$
\nu_j = \frac{c}{2L}\left[j + \frac1\pi\arctan\frac{L}{z_R}\right] .
$$

The Gouy phase shifts all the frequencies of the simple formula $jc/2L$ by the same amount and leaves their spacing unchanged. There is also a family of wider modes, the **Hermite-Gaussian** ones, in which the Gaussian is multiplied by [Hermite polynomials](../../differential-equations/special-functions/hermite-polynomials.md) of orders $m$ and $n$ in $x$ and $y$. Their Gouy phase is $(m+n+1)\zeta$, so each has its own frequencies.

## Worked example: a helium-neon laser

A cavity has a flat mirror and one with $R_2 = 1.00\unit{m}$, $L = 0.30\unit{m}$ apart; $\lambda = 632.8\unit{nm}$.

- Rayleigh range: $\sqrt{0.30\times0.70}\unit{m} = 0.458\unit{m}$.
- Waist on the flat mirror: $w_0 = \sqrt{\lambda z_R/\pi} = 0.304\unit{mm}$. On the curved one $w = 0.363\unit{mm}$.
- Divergence: $\theta = 0.66\unit{mrad}$. After $100\unit{m}$ the beam has a radius of $66\unit{mm}$.
- Shift by the Gouy phase: $\arctan(0.30/0.458) = 0.580\unit{rad}$, or $0.18$ of the spacing $500\unit{MHz}$. Modes with $m + n$ one unit higher lie $92\unit{MHz}$ above.

Now let the beam leave through the flat mirror, assumed not to act as a lens, and meet close to it a lens with $f = 50\unit{mm}$. The new waist has a radius $33\unit{\mu m}$ and a Rayleigh range of $5.4\unit{mm}$, and is $49.4\unit{mm}$ behind the lens. With a power of $1.0\unit{mW}$ the intensity at its centre is $2P/(\pi w_0'^2) = 5.9\times10^5\unit{W/m^2}$, several hundred times that of sunlight.

## Checks and limiting cases

- **Dimensions.** $w_0^2/\lambda$ is a length, $\lambda/w_0$ a pure number.
- **Wide beam.** For $w_0 \to \infty$, $z_R \to \infty$: near the axis $U \to U_0e^{ikz}$, a plane wave.
- **Far away.** For $z \gg z_R$, $R \to z$: the wavefronts are spheres centred on the waist.
- **Strongest curvature.** $R$ has its minimum $2z_R$ at $z = z_R$, not at the waist, where the wavefront is flat.
- **Through the focus.** From far before to far behind the waist the Gouy phase changes by $\pi$: the beam ends half a cycle away from a plane wave.

## Common mistakes and limits

- **Taking $w$ as a diameter**, or as the width at half maximum. The diameter at half maximum is $\sqrt{2\ln2}\,w = 1.18\,w$.
- **Thinking of $w$ as an edge.** An aperture of radius $w$ cuts $13.5\%$ of the power and adds diffraction rings.
- **Placing the new waist at the focal point in every case.** With the old waist on the lens, it is so only for $z_R \gg f$. In general the position depends on where the old waist is.
- **Mixing sign conventions.** With $e^{+i\omega t}$, many books write $q = z + iz_R$ and $1/q = 1/R - i\lambda/(\pi w^2)$. Physical results are the same.
- **Using the formulas for very tight focusing.** When $w_0$ approaches $\lambda$, $\theta$ is no longer small and the paraxial equation fails.

## Connections

The page combines the stability of [optical resonators](optical-resonators.md) with the matrices of [ray transfer](../geometrical-optics/ray-transfer-matrices.md). The far-field cone is the diffraction of a Gaussian opening. Beams of this kind excite the modes of optical fibres and give the high intensities needed in nonlinear optics, for example for *second-harmonic generation*, where the Rayleigh range limits the useful length of the crystal.
