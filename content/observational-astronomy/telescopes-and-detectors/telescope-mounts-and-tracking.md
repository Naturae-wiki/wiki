---
id: observational-astronomy/telescopes-and-detectors/telescope-mounts-and-tracking
title: Telescope mounts and tracking
summary: How equatorial and altazimuth mounts point a telescope and follow the sky's daily turning, why an altazimuth telescope sees its field rotate, how fast it rotates, and why tracking fails near the zenith.
prerequisites: [observational-astronomy/telescopes-and-detectors/telescope-optical-designs, observational-astronomy/spherical-astronomy/diurnal-motion]
tags: [observational-astronomy, telescopes, spherical-astronomy, instrumentation]
aliases: [montatura equatoriale, montatura altazimutale, rotazione di campo]
references:
  - title: "Keeping Time (Astronomy 2e, section 4.3)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59786/index.cnxml
    license: CC-BY-4.0
    note: Checked that the stars complete a circle in about 23 hours 56 minutes, four minutes less than a solar day.
  - title: "The Sky Above (Astronomy 2e, section 2.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59770/index.cnxml
    license: CC-BY-4.0
    note: Checked that the sky appears to turn about the celestial poles, on the extension of Earth's axis, and that the appearance of this motion depends on latitude.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A telescope bolted to the ground would watch the stars drift out of its field in a minute or two, because the whole sky turns about the celestial poles once a sidereal day. The mount is the machine that undoes this motion. It must hold a mirror and instruments that can weigh many tonnes, point them anywhere above the horizon, and then move them smoothly enough that a star stays on the same pixel for an hour. There are two basic designs. An *equatorial* mount turns about an axis parallel to Earth's, so that following a star needs one steady rotation. An *altazimuth* mount turns about a vertical and a horizontal axis, which is mechanically simpler but needs two changing rates and leaves the image slowly rotating. Most large telescopes built in recent decades use the second design, with computers doing the extra work.

## The two mount geometries

The sky's daily motion, described on the page on [diurnal motion](../spherical-astronomy/diurnal-motion.md), is a rigid rotation about the line through the celestial poles at the sidereal rate. Since the stars complete a turn in $23\,\mathrm{h}\,56\,\mathrm{min}$, or $86\,164\,\mathrm{s}$,

$$
\omega = \frac{2\pi}{86\,164\,\mathrm{s}} = 7.292\times10^{-5}\,\mathrm{rad/s} \approx 15.04''\ \text{per second of time}.
$$

An **equatorial mount** has a *polar axis* pointed at the celestial pole, inclined at the observer's latitude $\varphi$ to the horizontal, and a *declination axis* at right angles to it. Rotation about the polar axis changes the hour angle; rotation about the declination axis changes the declination. To follow a star one sets the declination once and turns the polar axis at exactly $\omega$ in the westward sense. The field of view keeps its orientation on the sky throughout, because the telescope turns with the sky as a rigid body. The price is mechanical: the polar axis is tilted, so the weight of the tube and its counterweights loads the bearings asymmetrically, and the loads change as the telescope moves. Large equatorial telescopes needed massive yokes or forks for this reason.

An **altazimuth mount** turns about the local vertical (azimuth $A$) and a horizontal axis (altitude $h$). Gravity always acts along one axis and perpendicular to the other, so the structure can be compact and stiff, and it can be built far larger for the same mass. Its drawback is that neither axis matches the sky's rotation.

## Rates needed by an altazimuth mount

Use a right-handed frame at the observer with unit vectors east $\hat e$, north $\hat n$ and up $\hat z$, and measure azimuth from north towards east. The direction to a star is

$$
\hat s = \cos h\sin A\,\hat e + \cos h\cos A\,\hat n + \sin h\,\hat z .
$$

Earth's angular velocity is $\omega(\cos\varphi\,\hat n + \sin\varphi\,\hat z)$, so the sky turns with $\vec\Omega = -\omega(\cos\varphi\,\hat n + \sin\varphi\,\hat z)$, and the star moves with velocity $\dot{\hat s} = \vec\Omega\times\hat s$. Expanding the cross product and projecting onto the direction of increasing azimuth, $\cos A\,\hat e - \sin A\,\hat n$, which corresponds to a speed $\cos h\,\dot A$, gives

$$
\dot A = \omega\left(\sin\varphi - \cos\varphi\cos A\tan h\right).
$$

Projecting onto $\hat z$ gives $\cos h\,\dot h = \omega\cos\varphi\cos h\sin A$, so $\dot h = \omega\cos\varphi\sin A$, which vanishes on the meridian ($A = 0^\circ$ or $180^\circ$), where the star culminates. As $h\to90^\circ$ the factor $\tan h$ makes $\dot A$ grow without bound: an object passing near the zenith requires the telescope to swing round in azimuth almost instantly. Every altazimuth telescope has a small *zenith blind spot* for this reason, set by the fastest azimuth speed its drives can reach.

## Field rotation

The image of a star field rotates in an altazimuth telescope because the sky's rotation has a component along the line of sight that the two axes do not cancel. The sky rotates about $\hat s$ at the rate $\vec\Omega\cdot\hat s$. The altitude axis is perpendicular to $\hat s$ and does not turn the field. The azimuth axis turns the whole telescope with angular velocity $-\dot A\,\hat z$ (azimuth increases clockwise seen from above), whose component along $\hat s$ is $-\dot A\sin h$. The field turns relative to the instrument at the difference of the two:

$$
\dot q = \vec\Omega\cdot\hat s + \dot A\sin h
= -\omega(\cos\varphi\cos h\cos A + \sin\varphi\sin h) + \omega\sin h(\sin\varphi - \cos\varphi\cos A\tan h),
$$

and the $\sin\varphi$ terms cancel, leaving

$$
\dot q = -\,\omega\,\frac{\cos\varphi\cos A}{\cos h}.
$$

Large altazimuth telescopes therefore carry a *derotator*: a rotating instrument flange, or an optical element, turned at $\dot q$ to keep the image fixed on the detector. The figure shows how much the rate depends on how close the star passes to the zenith.

![Field rotation rate in degrees per minute, on a logarithmic scale, against hour angle for an altazimuth telescope at latitude 30 degrees north, for stars of declination 28, 0 and minus 20 degrees; the star that passes two degrees from the zenith needs a rotation rate peaking near six degrees per minute at the meridian, while the southern star stays below 0.3 degrees per minute; the dips mark the moments when a star crosses the east-west vertical, where the rate passes through zero.](../../../figures/observational-astronomy/telescopes-and-detectors/field-rotation-rate.svg)

## A worked example

Take an altazimuth telescope at an illustrative latitude of $\varphi = 30^\circ$ north, observing a star on the celestial equator as it crosses the meridian due south, at altitude $h = 90^\circ - 30^\circ = 60^\circ$ and azimuth $A = 180^\circ$.

The field rotates at $|\dot q| = \omega\cos30^\circ/\cos60^\circ = 7.292\times10^{-5}\times0.866/0.5 = 1.263\times10^{-4}\,\mathrm{rad/s}$, which is $0.434^\circ$ per minute. In a 10-minute exposure without a derotator the field turns by $4.34^\circ = 0.0758\,\mathrm{rad}$. A star $10'$, or $600''$, from the centre of the field then traces an arc of $600''\times0.0758 = 45''$, far larger than any seeing disc. The azimuth rate at that moment is $\dot A = \omega(\sin30^\circ + \cos30^\circ\tan60^\circ) = 2\omega$, or $0.50^\circ$ per minute.

Now take a star of declination $29^\circ$, which culminates at $h = 89^\circ$, one degree from the zenith. On the meridian $\dot A = \omega\cos\delta/\cos h$, obtained by substituting $h = 90^\circ - \varphi + \delta$ into the general formula. This gives $\omega\times0.875/0.0175$, or $12.6^\circ$ per minute: the telescope must swing through more than $90^\circ$ in azimuth, from east of the zenith to west of it, within about five minutes either side of culmination.

## Limiting cases and checks

At a pole, $\varphi = 90^\circ$, the vertical axis is the polar axis, the altazimuth mount becomes an equatorial one, and indeed $\dot q = 0$ and $\dot A = \omega$. On the meridian the formula for $\dot A$ reduces to $\omega\cos\delta/\cos h$, which is $\omega$ times the ratio of the star's diurnal circle to its altitude circle, as geometry requires. All the rates are $\omega$ times dimensionless trigonometric factors, so they have units of angular velocity. An equatorial mount is the special altazimuth mount tilted until its vertical axis meets the pole.

## Misconceptions and practicalities

Field rotation is not caused by a flawed mount or poor alignment; it is geometry, and a perfectly built altazimuth telescope shows it. Conversely, an equatorial mount with a misaligned polar axis also shows field rotation, slowly, which is why polar alignment matters for long exposures. Tracking at the sidereal rate is right for stars but not for the Moon, planets, comets or artificial satellites, which have their own motions and need additional rates. Atmospheric refraction lifts objects near the horizon and changes with altitude, so precise tracking includes it in the pointing model. Many large altazimuth telescopes add a flat mirror that sends the light from the secondary of one of the reflector designs on the page on [telescope optical designs](telescope-optical-designs.md) out along the altitude axis, to a so-called Nasmyth focus, where heavy instruments stay level and only the derotator turns. The pointing and tracking errors that remain feed directly into image quality, alongside the atmospheric blur discussed on the page on [seeing](astronomical-seeing.md).
