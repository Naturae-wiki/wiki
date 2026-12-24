---
id: optics/wave-optics/huygens-fresnel-principle
title: Huygens-Fresnel principle
summary: Each point of a wavefront acts as a source of secondary spherical waves whose superposition gives the next wavefront.
prerequisites: []
tags: [optics, waves, diffraction, wavefront, fresnel-zones, interference]
aliases: [principio di Huygens-Fresnel, principio di Huygens]
references:
  - title: Huygens–Fresnel principle
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Huygens%E2%80%93Fresnel_principle
    license: CC-BY-SA-4.0
    note: Checked the history (Huygens 1678, Fresnel 1818, Poisson and Arago, Kirchhoff 1882), the -i/lambda factor and its quarter-cycle lead, the obliquity factor, the backward-wave problem and the limits.
  - title: Fresnel zone
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fresnel_zone
    license: CC-BY-SA-4.0
    note: Checked the definition of the zones by path differences of successive half wavelengths, and that blocking the first zone weakens a signal even with a clear line of sight.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Drop a stone in a pond and a circular ripple spreads out. Put a wall with a gap in its way and, beyond the gap, a new circular ripple spreads from the gap as if it were a fresh source. Christiaan Huygens turned this observation into a rule for constructing how any wave moves: treat every point of the present wavefront as a little source of spherical wavelets, wait a short time, and the new wavefront is the surface that touches all the wavelets. Augustin Fresnel added the missing ingredient, that the wavelets *interfere*: the wave at a point is the sum of all wavelets arriving there, each with its own phase. The resulting Huygens-Fresnel principle is the working tool behind every diffraction calculation, from the double slit to the resolution of a telescope.

## The idea in words

Huygens's construction, published in his *Treatise on Light* (written in 1678), explains why light travels in straight lines in an open medium and how it reflects and refracts: the envelope of the wavelets reproduces a plane or spherical wave, and at an interface the change of speed tilts the envelope. What it cannot explain is why light ever spreads into shadows, or why fringes appear. Fresnel's step in 1818 was to add the wavelets as waves with phases rather than as outlines. Where they arrive in step, they reinforce; where out of step, they cancel. In an unobstructed wave, almost everything cancels except the contributions from a small patch of the wavefront straight ahead, so the wave seems to go straight. When an obstacle removes part of the wavefront, the cancellation is incomplete, and light appears where geometry says there should be darkness.

The picture to keep in mind is a wavefront tiled into rings centred on the point you are looking at, each ring a half wavelength farther away than the last. Neighbouring rings nearly cancel. What you see at the point depends on which rings the obstacles let through.

## Precise statement

For a monochromatic scalar wave of wavelength $\lambda$ and wavenumber $k = 2\pi/\lambda$, let $U(Q)$ be the complex amplitude on a surface $S$ that the wave crosses. The amplitude at a point $P$ beyond it is

$$
U(P) = -\frac{i}{\lambda}\int_S U(Q)\,\frac{e^{iks}}{s}\,K(\chi)\,\dd S
$$

where $s$ is the distance from $Q$ to $P$, $e^{iks}/s$ is an outgoing spherical wavelet, and $K(\chi)$ is an *obliquity factor* that depends on the angle $\chi$ between the normal to the wavefront at $Q$ and the direction to $P$. It equals 1 straight ahead and falls off sideways; Kirchhoff's rigorous treatment gives $K = (1 + \cos\chi)/2$, which vanishes for wavelets heading backwards. The factor $-i/\lambda$ gives each wavelet an amplitude scaled by $1/\lambda$ and a phase lead of a quarter cycle on the incident wave.

**Fresnel zones.** Seen from $P$ at distance $z$ from a plane wavefront, the $n$-th Fresnel zone is the ring of points whose distance to $P$ lies between $z + (n-1)\lambda/2$ and $z + n\lambda/2$. For $z \gg \lambda$ its outer radius is

$$
\rho_n \approx \sqrt{n\lambda z},
$$

and all zones have nearly the same area, $\pi\lambda z$.

## Where it comes from

**Refraction from Huygens's construction.** A plane wavefront meets a flat interface at angle $\theta_1$. Let one end of the wavefront touch the surface while the other end still has a distance $v_1 t$ to travel in the first medium. In that time the wavelet from the first point spreads a distance $v_2 t$ into the second medium. If the two points of contact are a distance $L$ apart along the surface, then $\sin\theta_1 = v_1 t/L$ and $\sin\theta_2 = v_2 t/L$, so $\sin\theta_1/v_1 = \sin\theta_2/v_2$. With $n = c/v$ this is $n_1\sin\theta_1 = n_2\sin\theta_2$, the same law that [Fermat's principle](../geometrical-optics/fermats-principle.md) gives.

**Fresnel's integral reproduces a free plane wave.** Take a plane wave $U_0$ on the plane $z = 0$ and a point $P$ on the axis at distance $z$. Use polar coordinates $\rho$ on the plane, so $\dd S = 2\pi\rho\,\dd\rho$ and $s^2 = z^2 + \rho^2$, hence $\rho\,\dd\rho = s\,\dd s$. Near the axis $K \approx 1$, and the integral over a ring from $s_1$ to $s_2$ becomes

$$
-\frac{i}{\lambda}U_0\int \frac{e^{iks}}{s}\,2\pi s\,\dd s = -\frac{2\pi i}{\lambda}U_0\,\frac{e^{iks_2} - e^{iks_1}}{ik} = -U_0\left(e^{iks_2} - e^{iks_1}\right).
$$

For the first zone, $s_1 = z$ and $s_2 = z + \lambda/2$, so $e^{iks_2} = -e^{ikz}$ and the zone contributes $2U_0e^{ikz}$. Each further zone contributes the same with the opposite sign: the series is $2 - 2 + 2 - \dots$ times $U_0e^{ikz}$. The obliquity factor makes the terms shrink very slowly, and such a slowly decreasing alternating series sums to half its first term. The result, $U(P) = U_0e^{ikz}$, is exactly the plane wave that should arrive. This is why the strange factor $-i/\lambda$ is needed: it is what makes the wavelets add up to the right wave.

**Holes and discs.** The same calculation, stopped at a radius $a$ with $s_a = \sqrt{z^2 + a^2}$, gives the on-axis field behind a circular hole, $U = U_0\left(e^{ikz} - e^{iks_a}\right)$, and so

$$
\frac{I}{I_0} = |1 - e^{ik(s_a - z)}|^2 = 4\sin^2\frac{k(s_a - z)}{2} \approx 4\sin^2\frac{\pi N}{2},\qquad N = \frac{a^2}{\lambda z},
$$

where $N$ is the number of zones in the hole. Behind an opaque disc of radius $a$, the integral runs from $s_a$ outwards, giving $U = U_0e^{iks_a}$ and $I = I_0$ on the axis, whatever the size of the disc.

## Worked example: zones of a pinhole

Green light of wavelength $500\unit{nm}$ falls on a screen with a circular hole, and the intensity is measured on the axis $z = 1\unit{m}$ beyond it.

**Zone radii.** $\rho_1 = \sqrt{500\times10^{-9}\times1}\unit{m} = 0.71\unit{mm}$, $\rho_2 = 1.00\unit{mm}$, $\rho_3 = 1.22\unit{mm}$, $\rho_4 = 1.41\unit{mm}$. Each zone has area $\pi\lambda z = 1.57\unit{mm^2}$.

**A hole of radius $0.71\unit{mm}$** lets through exactly the first zone. Its contribution is twice the free wave, so the on-axis intensity is $4I_0$: four times brighter than with no screen at all.

**A hole of radius $1.00\unit{mm}$** passes two zones, which cancel: the axis is dark, although the hole is bigger. Moving the observation point changes $N = a^2/(\lambda z)$ and makes the axis flash bright and dark.

**A disc of radius $1.00\unit{mm}$** blocks the first two zones. The rest of the wavefront still sums to half the contribution of the first unblocked zone, so a bright spot of intensity $I_0$ appears in the centre of the shadow. Poisson derived this consequence of Fresnel's theory in 1818 as an absurdity; Arago looked, and found the spot.

![On-axis intensity, relative to the unobstructed wave, 1 m behind a circular hole (solid) and behind an opaque disc (dashed) in light of wavelength 500 nm, against their radius. The top axis counts the Fresnel zones the radius encloses: an odd number gives four times the free intensity behind the hole, an even number gives darkness, while behind the disc the centre always shows the free intensity](../../../figures/optics/wave-optics/on-axis-aperture-and-disc.svg)

## Checks

- **Dimensions.** $\dd S/(\lambda s)$ is an area divided by two lengths, so $U(P)$ has the same units as $U(Q)$.
- **Free wave.** With no obstacle the integral gives back the incident wave exactly, as shown above, including its phase $e^{ikz}$.
- **Short-wavelength limit.** As $\lambda \to 0$ the first zone shrinks to a point ($\rho_1 \propto \sqrt\lambda$), so only the wavefront straight ahead matters and light travels in straight lines: geometrical optics.
- **Energy.** A hole giving $4I_0$ on the axis does not create energy: the extra brightness on the axis is balanced by dark rings around it.

## Common mistakes

- **Treating the wavelets as physical sources.** Nothing actually re-emits at each point of empty space. The principle is a mathematical way of solving the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md), justified by Kirchhoff from the [Helmholtz equation](../../differential-equations/partial-differential-equations/helmholtz-equation.md) with [Green's functions](../../differential-equations/greens-functions/greens-functions-for-boundary-value-problems.md).
- **Forgetting the backward wave.** Huygens simply ignored the backward-going half of each wavelet; the obliquity factor removes it, and only Kirchhoff's theory justifies its form.
- **Using the envelope where interference matters.** The envelope construction gives directions of rays. Diffraction patterns need the full sum with phases.
- **Ignoring the limits.** The scalar principle neglects polarization and assumes the aperture is much larger than $\lambda$ and the field in it is the undisturbed incident field. Near edges and for apertures comparable to the wavelength, it is only approximate.
- **Expecting a bigger hole to give more light on the axis.** As the example shows, on-axis brightness oscillates with the number of open zones.

## Connections

The principle is [superposition of waves](../../mechanics/mechanical-waves/superposition-of-waves.md) applied to a whole wavefront, and the refraction law it gives agrees with [Fermat's principle](../geometrical-optics/fermats-principle.md). *Young's double-slit experiment* keeps only two strips of the wavefront. *Fraunhofer diffraction* evaluates the integral far from the aperture, where it becomes a Fourier transform, and *Fresnel diffraction* evaluates it close up, where the zones of this page appear directly.
