---
id: stellar-astronomy/binary-stars-and-stellar-parameters/eclipsing-binaries
title: Eclipsing binaries and their light curves
summary: When a binary orbit is seen nearly edge-on the stars eclipse each other; the timing of the contacts gives the radii and the inclination, and the depths of the two eclipses give the ratio of the stars' surface brightnesses.
prerequisites: [stellar-astronomy/binary-stars-and-stellar-parameters/binary-and-multiple-star-systems]
tags: [stellar-astronomy, binary-stars, stellar-radii, photometry, light-curves]
aliases: [binarie a eclisse, stelle binarie ad eclisse, curva di luce]
references:
  - title: "Diameters of Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59900/index.cnxml
    license: CC-BY-4.0
    note: Checked the four contacts and the radii from speed times contact intervals, the deeper eclipse when the hotter small star is hidden, and Algol (period 2 d 20 h 49 min, fading to one third).
  - title: "Measuring Stellar Masses"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59899/index.cnxml
    license: CC-BY-4.0
    note: Checked Kepler's third law in solar units and the use of both Doppler-shifted spectra to get the orbital speeds.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

If a binary orbit happens to lie almost edge-on to us, each star passes in front of the other once per orbit, and the combined light of the system dips twice per period. The two stars are usually far too close together to be seen separately, yet the shape of these dips is a map of the system. How long an eclipse lasts tells us how large the stars are compared with their orbit; whether its bottom is flat or pointed tells us how nearly edge-on the orbit is; and how deep each dip is tells us how bright each star's surface is. Combined with the orbital speeds from the Doppler shifts of both stars, an eclipsing binary yields radii and masses in metres and kilograms, without any need for the distance.

## The geometry of an eclipse

Take two stars on a circular orbit of radius $a$ (their separation), seen at inclination $i$, where $i = 90^\circ$ is exactly edge-on. Call the larger star L with radius $R_L$ and the smaller star s with radius $R_s$. At orbital phase angle $\phi$, measured from the moment of mid-eclipse, the separation of the two discs projected on the sky is

$$
\delta(\phi)=a\sqrt{\sin^2\phi+\cos^2 i\,\cos^2\phi}.
$$

At $\phi=0$ this is $a\cos i$, the smallest projected distance. An eclipse happens only if the discs overlap at that moment, $a\cos i < R_L+R_s$. This is why eclipsing systems are mostly close binaries: for wide pairs the allowed range of inclinations becomes tiny.

Four instants define the eclipse. At **first contact** the discs touch from outside, $\delta = R_L+R_s$, and the light starts to drop. At **second contact** the small disc lies wholly inside the large one, $\delta = R_L-R_s$; this happens only if $a\cos i < R_L-R_s$. Between second and **third contact** the eclipse is total (small star hidden) or annular (small star crossing the face of the large one), and the light is constant: the light curve has a flat bottom. At **fourth contact** the discs separate. If $a\cos i$ lies between $R_L-R_s$ and $R_L+R_s$, there are no second and third contacts, the eclipse is partial, and the bottom is pointed.

![Computed light curve of the illustrative binary in the worked example, with uniform stellar discs. Left, the whole orbit: the deep primary eclipse when the smaller, hotter star is hidden and the shallower secondary eclipse half an orbit later. Right, the primary eclipse in hours, with the four contacts marked; the flat floor between contacts 2 and 3 shows that the eclipse is total.](../../../figures/stellar-astronomy/binary-stars-and-stellar-parameters/eclipsing-binary-light-curve.svg)

## Radii from the timing

For an edge-on circular orbit ($\cos i = 0$) the small star moves across the sky, relative to the large one, at the relative orbital speed $v = 2\pi a/P$. Between first and second contact it advances by its own diameter, and between first and third contact by the diameter of the large star:

$$
R_s=\tfrac12\,v\,(t_2-t_1),\qquad R_L=\tfrac12\,v\,(t_3-t_1).
$$

These follow from the contact conditions: from $\delta=R_L+R_s$ to $\delta=R_L-R_s$ the separation falls by $2R_s$, and from $\delta = R_L+R_s$ to $\delta=-(R_L-R_s)$, on the far side of centre, it changes by $2R_L$. The speed $v$ is the sum of the two stars' radial-velocity amplitudes when both spectra are visible (a double-lined system), which for $i\approx90^\circ$ need no correction.

Light curve alone, without velocities, gives the radii as fractions of the separation. Dividing by $v = 2\pi a/P$:

$$
\frac{R_s}{a}=\pi\,\frac{t_2-t_1}{P},\qquad \frac{R_L}{a}=\pi\,\frac{t_3-t_1}{P},
$$

valid when the stars are small compared with $a$, so that the arc travelled during the eclipse is nearly straight. If the orbit is not edge-on, the total duration and the duration of the flat part are both shortened by different amounts, and the two equations from $\delta(\phi)$ at the contacts, with $\sin\phi\approx\phi$, give $R_L/a$, $R_s/a$ and $i$ together.

## Surface brightness from the depths

Treat each star as a uniform disc of surface brightness $J$ (light emitted per unit projected area). The total light out of eclipse is $\pi R_L^2J_L+\pi R_s^2J_s$. In a circular orbit, the same overlap area $A$ is covered at both eclipses at a given $\delta$. When the small star is behind, the light lost is $AJ_s$; half an orbit later, when it is in front, the light lost is $AJ_L$. So the ratio of the depths is

$$
\frac{\Delta F_\text{primary}}{\Delta F_\text{secondary}}=\frac{J_s}{J_L}.
$$

The deeper eclipse occurs when the star of higher surface brightness is hidden, whichever star is larger. For bolometric light $J\propto T_\text{eff}^4$, so the depth ratio gives the ratio of effective temperatures; in a filter it gives the ratio at that wavelength.

## Worked example

Take an illustrative double-lined system, with values chosen for the example, seen edge-on with a circular orbit: period $P = 4.00\unit{d}$, relative orbital speed $v=200\unit{km/s}$, contacts at $t_2-t_1 = 1.93\unit{h}$ and $t_3-t_1=3.87\unit{h}$, and a flat-bottomed primary eclipse removing 40 percent of the light and a secondary removing 15 percent.

```python
import math
Rsun, au = 6.957e8, 1.496e11
P, v = 4.00 * 86400, 2.00e5
Rs = 0.5 * v * 1.93 * 3600 / Rsun
RL = 0.5 * v * 3.87 * 3600 / Rsun
a = v * P / (2 * math.pi)
M = (a / au)**3 / (P / 86400 / 365.25)**2
print(f"Rs = {Rs:.2f} Rsun, RL = {RL:.2f} Rsun, a = {a / Rsun:.1f} Rsun, M1+M2 = {M:.1f} Msun")
print(f"Js/JL = {0.40 / 0.15:.2f}, Ts/TL = {(0.40 / 0.15)**0.25:.2f}")
```

```output
Rs = 1.00 Rsun, RL = 2.00 Rsun, a = 15.8 Rsun, M1+M2 = 3.3 Msun
Js/JL = 2.67, Ts/TL = 1.28
```

The small star has one solar radius and the large one two. Because the primary eclipse is total, the 40 percent lost is the whole light of the small star, so the large one supplies 60 percent. Its surface brightness is $0.60/(\pi R_L^2)$, and the light it loses when a disc of radius $R_s$ covers it is $0.60\times(R_s/R_L)^2 = 0.60\times0.25 = 0.15$, matching the secondary depth: the numbers are consistent. The smaller star is the hotter, by a factor of $1.28$ in effective temperature.

## Checks and limits

Eclipses require $\cos i<(R_L+R_s)/a = 3.0/15.8$, that is $i>79^\circ$ for this system. A random orientation has $\cos i$ uniformly distributed, so only about one such system in five eclipses; for two stars of one solar radius each, one astronomical unit (215 solar radii) apart, it is $2/215$, about one percent. The dimensional check is simple: speed times time is a length.

Real light curves need more physics. Stars are darker towards the limb, which rounds the shoulders of the eclipses; close stars are tidally stretched and reflect each other's light, so the brightness varies between eclipses; and eccentric orbits make the two eclipses unequal in duration and not half a period apart. Modern analyses fit models that include all of these. The textbook case of Algol, which fades to about one third of its normal brightness every 2 days 20 hours 49 minutes while its secondary eclipse is barely noticeable, shows how unequal the two surface brightnesses can be.

## Misconceptions

The deeper eclipse is not necessarily the one in which the bigger star is hidden: it is the one in which the star of higher surface brightness is hidden. A flat bottom does not mean the two stars are the same size; it means one disc lies wholly within the other. Eclipses do not depend on the distance, but radii in metres need the orbital speed from spectra; photometry alone gives only sizes relative to the orbit.

## Connections

This page uses the classification and statistics of [binary and multiple star systems](binary-and-multiple-star-systems.md) and is a companion to [visual binaries and orbit determination](visual-binaries.md). The orbital speeds come from *spectroscopic binaries and the mass function*; the eclipse fixes $\sin i\approx1$, which turns that page's minimum masses into true masses. The radii feed *measuring stellar radii*, the masses *measuring stellar masses*, and distorted, interacting pairs return in *close binaries and Roche lobes*.
