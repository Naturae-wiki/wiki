---
id: observational-astronomy/photometry-astrometry-and-spectroscopy/astronomical-polarimetry
title: Astronomical polarimetry
summary: How astronomers measure the small polarization of light from celestial sources with Stokes parameters, half-wave plates and dual-beam analysers, and what the result reveals about dust, magnetic fields and scattering.
prerequisites: [optics/wave-optics/polarization-of-light]
tags: [astronomy, polarimetry, stokes-parameters, instrumentation, interstellar-medium]
aliases: [polarimetria astronomica, parametri di Stokes]
references:
  - title: "The Behavior of Electromagnetic Radiation"
    author: OpenStax
    url: https://github.com/openstax/osbooks-physics/blob/56e71824e73e371c0d20eb68a77611aa438b5f89/modules/m54346/index.cnxml
    license: CC-BY-4.0
    note: Checked the definition of polarized light and the action of a polarizing filter.
  - title: "The Solar Cycle"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59878/index.cnxml
    license: CC-BY-4.0
    note: Checked that the Zeeman splitting of spectral lines is how the Sun's magnetic field, for example in sunspots, is measured.
  - title: "Quasars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59962/index.cnxml
    license: CC-BY-4.0
    note: Checked that the light of the M87 jet is synchrotron radiation from electrons spiralling along magnetic field lines.
  - title: "Cosmic Dust"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59911/index.cnxml
    license: CC-BY-4.0
    note: Checked that dust grains both absorb and scatter starlight, causing interstellar extinction and reddening, and that dust emits in the infrared.
  - title: "3D ISM structure challenges the Serkowski relation"
    author: Mandarakas, Tassis and Skalidis
    url: https://arxiv.org/abs/2409.10317
    license: CC-BY-4.0
    note: Checked grain alignment by the magnetic field, dichroic extinction, polarized far-infrared emission, the angle tracing the field, and q, u of clouds adding.
  - title: "Improving polarimetric accuracy of RoboPol to < 0.05 % using a half-wave plate calibrator system"
    author: Maharana, Blinov, Ramaprakash, Pavlidou and Tassis
    url: https://arxiv.org/abs/2407.13470
    license: CC-BY-4.0
    note: Checked Wollaston prisms with half-wave plates splitting beams at 0, 45, 90 and 135 degrees, and q and u from relative photometry of the beams.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Most stars emit light that is very nearly unpolarized: the electric field of the wave points in every direction across the beam, changing at random. Yet the light that reaches us is often slightly polarized, and sometimes much more. Something along the way, or in the source itself, has picked out a preferred direction. Dust grains lined up by a magnetic field, electrons or molecules that scatter light, fast electrons spiralling in a magnetic field and the splitting of spectral lines in a magnetic field all leave such a signature. **Polarimetry** is the measurement of that signature. Because the effects are small and the instruments themselves can polarize light, the art lies in measuring a difference of a few parts in a thousand between two nearly equal intensities.

## Stokes parameters

A beam of partly polarized light needs four numbers to describe it completely, the **Stokes parameters**. Imagine ideal filters placed in the beam, each passing one polarization state, and write $I_{0}$, $I_{45}$, $I_{90}$ and $I_{135}$ for the intensities passed by linear polarizers at those angles, measured from a reference direction (in astronomy, north, with angles increasing through east), and $I_\text R$, $I_\text L$ for right and left circular analysers. Then

$$
I = I_{0}+I_{90}, \qquad Q = I_{0}-I_{90}, \qquad U = I_{45}-I_{135}, \qquad V = I_\text R - I_\text L .
$$

$I$ is the total intensity, $Q$ and $U$ describe linear polarization and $V$ circular polarization. All four have the units of intensity, so they add when independent beams are combined, which is their great practical advantage. Astronomers usually quote the normalised values $q = Q/I$, $u = U/I$ and $v = V/I$, the **degree of linear polarization** and the **polarization angle**

$$
p = \sqrt{q^2+u^2}, \qquad \theta = \tfrac12\arctan\frac{u}{q},
$$

with the quadrant of $\theta$ chosen from the signs of $q$ and $u$.

## Why $Q$ and $U$ depend on twice the angle

Describe the light as an unpolarized part of intensity $(1-p)I$ plus a fully linearly polarized part of intensity $pI$ with its electric field at angle $\theta$. An ideal analyser at angle $\psi$ passes half of the unpolarized part and, by [Malus's law](../../optics/wave-optics/polarization-of-light.md), a fraction $\cos^2(\psi-\theta)$ of the polarized part:

$$
I(\psi) = \tfrac12(1-p)I + pI\cos^2(\psi-\theta) = \tfrac12 I\left[1 + p\cos2(\psi-\theta)\right],
$$

using $\cos^2x = \tfrac12(1+\cos2x)$. Expanding $\cos2(\psi-\theta)$,

$$
I(\psi) = \tfrac12\left[I + pI\cos2\theta\,\cos2\psi + pI\sin2\theta\,\sin2\psi\right].
$$

Setting $\psi = 0^\circ$ and $90^\circ$ and subtracting gives $Q = pI\cos2\theta$; setting $\psi = 45^\circ$ and $135^\circ$ gives $U = pI\sin2\theta$. So $I(\psi) = \tfrac12(I + Q\cos2\psi + U\sin2\psi)$. A polarization direction is a line, not an arrow: turning it by $180^\circ$ changes nothing, and the doubled angle makes that automatic. In the $q$–$u$ plane a source is a point at distance $p$ from the origin and polar angle $2\theta$, as the figure shows.

![Left, the intensity passed by an ideal analyser as it turns through 180 degrees, for light 20 percent polarized at 30 degrees, a degree exaggerated for visibility: the curve oscillates twice per turn about the unpolarized level and peaks at the polarization angle. Right, the same light as a point in the q-u plane, at distance p from the origin and polar angle twice the polarization angle.](../../../figures/observational-astronomy/photometry-astrometry-and-spectroscopy/polarimetry-modulation.svg)

## How the measurement is made

Simply rotating a polarizer in front of a detector would work in a laboratory, but not under a twinkling, variable sky: a change of transparency of one percent between two exposures would look like one percent of polarization. Modern polarimeters avoid this by measuring both orthogonal polarizations *at the same time*. A Wollaston prism, a [birefringent](../../optics/wave-optics/birefringence.md) element, splits the beam into two images, the ordinary ($o$) and extraordinary ($e$) beams, polarized at right angles. Their normalised difference $(I_o-I_e)/(I_o+I_e)$ is immune to anything that dims both equally.

Rather than turn the prism, which would also turn any instrumental effects, a half-wave plate is rotated in front of it. A half-wave plate whose fast axis is at angle $h$ reflects the plane of linear polarization about that axis, turning a direction $\theta$ into $2h-\theta$. Turning the plate by $22.5^\circ$ therefore turns the polarization by $45^\circ$, and four plate positions, $0^\circ$, $22.5^\circ$, $45^\circ$ and $67.5^\circ$, give $+q$, $+u$, $-q$ and $-u$ in the normalised difference. Combining the pairs, $q = \tfrac12(r_0-r_{45})$ and $u = \tfrac12(r_{22.5}-r_{67.5})$, where $r_h$ is the normalised difference at plate angle $h$; this *double difference* also cancels a difference in sensitivity between the two beams. Circular polarization is measured the same way with a quarter-wave plate, which converts circular into linear polarization.

The limit is usually photon noise. With $N$ detected photons in total for one of $q$ or $u$, the uncertainty is about $\sigma_q \approx 1/\sqrt N$, so measuring a polarization of $0.1$ percent to ten percent precision needs of order $10^8$ photons. Because $p$ is a length in the $q$–$u$ plane it is always positive, and noise therefore biases it upwards: a truly unpolarized source measured with noise $\sigma$ shows on average $p\approx1.25\sigma$. Values of $p$ below a few $\sigma$ have to be corrected for this bias.

## Worked example: a reddened star

The counts below are illustrative, chosen to show the arithmetic without noise. A star is observed with a dual-beam polarimeter, $2\times10^6$ photons per plate position split between the two beams:

| plate angle | $I_o$ | $I_e$ | $r_h$ |
|---|---|---|---|
| $0^\circ$ | 1 012 000 | 988 000 | $+0.0120$ |
| $22.5^\circ$ | 980 000 | 1 020 000 | $-0.0200$ |
| $45^\circ$ | 988 000 | 1 012 000 | $-0.0120$ |
| $67.5^\circ$ | 1 020 000 | 980 000 | $+0.0200$ |

Then $q = \tfrac12(0.0120+0.0120) = 0.0120$ and $u = \tfrac12(-0.0200-0.0200) = -0.0200$, so $p = \sqrt{0.0120^2+0.0200^2} = 0.0233$, or $2.33$ percent. Since $q>0$ and $u<0$, $2\theta$ lies in the fourth quadrant: $2\theta = -59.0^\circ$, $\theta = -29.5^\circ$, equivalent to $150.5^\circ$. Each of $q$ and $u$ rests on $4\times10^6$ photons, so $\sigma_q = \sigma_u = 1/\sqrt{4\times10^6} = 5\times10^{-4}$, and the angle is uncertain by $\sigma_\theta = \sigma_p/(2p) = 0.0107\,\mathrm{rad} = 0.6^\circ$.

```python
import math
o = {0: 1_012_000, 22.5: 980_000, 45: 988_000, 67.5: 1_020_000}
e = {0: 988_000, 22.5: 1_020_000, 45: 1_012_000, 67.5: 980_000}
r = {h: (o[h] - e[h]) / (o[h] + e[h]) for h in o}
q, u = (r[0] - r[45]) / 2, (r[22.5] - r[67.5]) / 2
p = math.hypot(q, u)
theta = 0.5 * math.degrees(math.atan2(u, q)) % 180
sigma = 1 / math.sqrt(o[0] + e[0] + o[45] + e[45])
print(f"q = {q:.4f}, u = {u:.4f}, p = {100*p:.2f} %, theta = {theta:.1f} deg")
print(f"sigma = {sigma:.1e}, sigma_theta = {math.degrees(sigma/(2*p)):.1f} deg")
```

```output
q = 0.0120, u = -0.0200, p = 2.33 %, theta = 150.5 deg
sigma = 5.0e-04, sigma_theta = 0.6 deg
```

## What polarization reveals

Starlight passing through interstellar dust becomes polarized because elongated grains are partly aligned by the interstellar magnetic field, so that light polarized along one direction is absorbed more than light polarized at right angles to it. Maps of polarization angles of many stars therefore trace the direction of the Galactic magnetic field as projected on the sky, and several clouds with different field directions along one line of sight combine by adding their $q$ and $u$. The same aligned grains emit polarized thermal radiation in the far infrared and submillimetre.

Scattering polarizes light perpendicular to the plane containing the incoming and scattered rays. Reflection nebulae, the dusty discs round young stars, the atmospheres of planets and the electron-scattering regions round active galactic nuclei all show it, and polarization can reveal light from a source hidden from direct view but seen by reflection.

Synchrotron radiation from relativistic electrons spiralling in a magnetic field, as in the jets of active galaxies, is intrinsically strongly linearly polarized. And the Zeeman splitting of spectral lines produces circular polarization within the lines, the main way of measuring magnetic fields on the Sun and, with more difficulty, on other stars.

## Checks

For unpolarized light, $I_0 = I_{90}$ and $I_{45} = I_{135}$, so $Q = U = 0$ and $I(\psi) = I/2$ at every angle. For fully linearly polarized light, $p = 1$ and the minimum of $I(\psi)$ is zero, recovering Malus's law. Every physical beam satisfies $Q^2+U^2+V^2\le I^2$, with equality only for fully polarized light. The values in the example obey this comfortably.

## Common misconceptions

The polarization angle is not the direction in which the light travels; it is the direction of the electric field across the beam. Nor is it a vector direction: $\theta$ and $\theta+180^\circ$ are the same.

A measured polarization is not automatically a property of the source. Interstellar dust, the telescope's mirrors and the instrument all add their own, and they must be calibrated with standard stars of known polarization, both polarized and unpolarized.

Adding degrees of polarization is wrong; adding Stokes parameters is right. Two beams polarized at right angles with equal intensity combine into unpolarized light, which $p$ would never show but $Q$ and $U$ do.

## Connections

The page builds on the [polarization of light](../../optics/wave-optics/polarization-of-light.md) and uses [birefringence](../../optics/wave-optics/birefringence.md) for its analysers. Its accounting of photon noise and normalised differences is shared with *aperture and PSF photometry* and *photometric calibration*, and its reading of interstellar polarization connects to the dust that also causes interstellar reddening.
