---
id: optics/geometrical-optics/optical-instruments
title: Optical instruments
summary: 'Magnifier, microscope, telescope and camera: design principles, magnification and aperture.'
prerequisites: [optics/geometrical-optics/compound-optical-systems, optics/geometrical-optics/optical-aberrations]
tags: [optics, geometrical-optics, magnification, microscope, telescope, camera]
aliases: [strumenti ottici, "microscopio, cannocchiale e macchina fotografica"]
references:
  - title: Magnification
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Magnification
    license: CC-BY-SA-4.0
    note: Checked the 25 cm near point, the resolution of 200 nm with oil immersion and about 1200x, empty magnification, and the rule of thumb of 120x for a 60 mm telescope.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The eye is a camera with a fixed sensor. What it sees of an object depends on the size of the image on the retina, and that depends on the *angle* the object subtends. To see more of a coin you bring it closer, and the angle grows. Two things stop you. The eye cannot focus on objects that are too close, and some objects, such as the Moon, cannot be brought closer. Instruments for looking solve these two problems. A magnifier or a microscope lets you look at a near object as if from a few millimetres away. A telescope makes the angle of a far object larger.

A camera is different: its image falls on a sensor, so what matters is its real size and brightness.

In every case, a second quantity is as important as the magnification: the **aperture**, the width of the bundle of light the instrument accepts. It decides how bright the image is, how strong the [aberrations](optical-aberrations.md) are, and how much detail exists to be magnified.

## Angular magnification

The instruments are treated as thin lenses in air, and angles as small. Let $\theta_0$ be the angle at which the bare eye sees the object and $\theta$ the angle at which it sees the image. The **angular magnification** is the pure number

$$
\mathcal M = \frac{\theta}{\theta_0} ,
$$

negative if the image is inverted. For a near object, $\theta_0$ refers by convention to the distance $d_0 = 250\unit{mm}$, a typical **near point**, the closest distance of comfortable sharp vision. For a far object, $\theta_0$ is simply the angle in the sky.

A useful number: a good eye distinguishes directions about $1'$ (one arcminute, $2.9\times10^{-4}\unit{rad}$) apart, which at $250\unit{mm}$ is $0.07\unit{mm}$. Seeing two or three arcminutes is more comfortable.

## The magnifier

An object of height $y$ at the near point subtends $\theta_0 = y/d_0$. Put it in the focal plane of a converging lens of focal length $f$. Light from its tip leaves the lens as a parallel bundle, inclined by $\theta = y/f$, and a relaxed eye focuses it. Therefore

$$
\mathcal M = \frac{d_0}{f} .
$$

If the object is moved slightly closer, the image comes from infinity to the near point, $s' = -d_0$. Then $1/s = 1/f + 1/d_0$, and with the eye close to the lens $\theta = y/s$, so $\mathcal M = d_0/s = d_0/f + 1$. The gain is small, and the eye has to work. For $f = 50\unit{mm}$ the two values are 5 and 6.

A stronger magnifier needs a shorter $f$, hence strongly curved, small surfaces, and it must be held very near the eye. A single lens becomes impractical beyond a few tens.

## The microscope

The way out is to magnify twice. The **objective**, of focal length $f_\text{ob}$, forms a real, enlarged image. The **eyepiece**, of focal length $f_\text{e}$, is a magnifier used to look at that image.

Let the intermediate image lie at a distance $\Delta$ beyond the rear focal point of the objective, so $s' = f_\text{ob} + \Delta$. The length $\Delta$ is the **optical tube length**. From $1/s = 1/f_\text{ob} - 1/s'$ we have $s'/s = s'/f_\text{ob} - 1 = \Delta/f_\text{ob}$. The transverse magnification of the objective is therefore $-\Delta/f_\text{ob}$, and

$$
\mathcal M = -\frac{\Delta}{f_\text{ob}}\,\frac{d_0}{f_\text{e}} .
$$

**A check with the two-lens formula.** The lenses are $d = f_\text{ob} + \Delta + f_\text{e}$ apart. The formula of [compound systems](compound-optical-systems.md) gives

$$
\frac1f = \frac{f_\text{ob} + f_\text{e} - d}{f_\text{ob}f_\text{e}} = -\frac{\Delta}{f_\text{ob}f_\text{e}} ,
$$

and $d_0/f$ is again the result above. A microscope *is* a magnifier, with a focal length of a fraction of a millimetre that no single lens could offer.

![Top: a microscope. Three rays from the tip of the object pass through the objective, cross in the inverted intermediate image and leave the eyepiece parallel to one another. Bottom: a telescope. Parallel light from a star on the axis (solid) and from one off the axis (dashed) comes to a focus in the common focal plane and leaves parallel again, narrower and at a larger angle. All the light passes through the exit pupil, where the observer's eye should be.](../../../figures/optics/geometrical-optics/microscope-and-telescope-rays.svg)

## The telescope

For a distant object the objective forms its image in the focal plane, and the eyepiece is placed so that its front focal plane is there too. The lenses are $f_\text{ob} + f_\text{e}$ apart and the system is afocal. Light arriving at an angle $\theta_0$ comes to a focus at a distance $f_\text{ob}\theta_0$ from the axis. Seen through the eyepiece this height subtends $f_\text{ob}\theta_0/f_\text{e}$, on the opposite side, so

$$
\mathcal M = -\frac{f_\text{ob}}{f_\text{e}} .
$$

With a diverging eyepiece, $f_\text{e} < 0$, the image is upright and the tube shorter: this is the arrangement of Galileo and of opera glasses. The objective may equally be a concave mirror. Large telescopes use mirrors, which have no chromatic aberration and can be supported from behind.

**Exit pupil.** The edge of the objective, of diameter $D$, limits the bundle: it is the **aperture stop**. A parallel bundle that enters with width $D$ leaves with width

$$
D' = \frac{D}{|\mathcal M|} ,
$$

by similar triangles with their common vertex at the focus. All bundles, from every direction, cross in the image of the objective made by the eyepiece, the **exit pupil**. By the lens equation with $s = f_\text{ob}+f_\text{e}$, it lies $f_\text{e}(1 + f_\text{e}/f_\text{ob})$ behind the eyepiece. The pupil of the eye must be there to see the whole field. With a diverging eyepiece the exit pupil is virtual and lies inside the tube, where the eye cannot go, so the field of a Galilean telescope is narrow.

**Brightness.** If $D'$ is larger than the pupil of the eye (about $7\unit{mm}$ at most in the dark), light is wasted. If it is equal or smaller, the light collected from an extended object grows as $D^2$ and is spread over a retinal image larger in area by $\mathcal M^2$. So the brightness of the image is reduced by $(D'/d_\text{eye})^2 \le 1$ compared with the bare eye, where $d_\text{eye}$ is the diameter of its pupil. No telescope makes the Moon's *surface* look brighter. Stars are different: their image remains a point, so they gain by the whole ratio of areas $(D/d_\text{eye})^2$ if $D' \le d_\text{eye}$.

## The camera

A distant object of angular size $\theta_0$ has an image of size $f\theta_0$. A long focal length gives a large image, and a small part of the scene on a given sensor.

**Exposure.** Let a small patch of the scene, of area $a$, at distance $s \gg f$, lie near the axis, face the lens and emit towards it the radiance $L$, in $\mathrm{W/(m^2\,sr)}$. The lens, of diameter $D$, subtends the solid angle $\pi D^2/(4s^2)$ and collects the power $La\,\pi D^2/(4s^2)$. The image has area $a(f/s)^2$. Neglecting losses, the power per unit area on the sensor is

$$
E = \frac{\pi L}{4}\left(\frac Df\right)^2 = \frac{\pi L}{4N^2}, \qquad N = \frac fD .
$$

The distance has cancelled. Only the **f-number** $N$ matters. The usual steps, $f/2$, $f/2.8$, $f/4$, $f/5.6$, are factors $\sqrt2$, each halving the light.

**Depth of field.** The camera is focused at distance $s$, with the sensor at $s'$. A point at another distance $a$ is imaged at $a'$, and the cone of light, of width $D$ at the lens, makes a disc on the sensor of diameter

$$
c = D\,\frac{|a'-s'|}{a'} = Ds'\left|\frac1{s'}-\frac1{a'}\right| = Ds'\left|\frac1a-\frac1s\right| ,
$$

using the lens equation twice. For $s \gg f$, $s' \approx f$. If discs up to $c$ are accepted as sharp, the limits of the sharp region are

$$
\frac1a = \frac1s \pm \frac1{H}, \qquad H = \frac{f^2}{Nc} .
$$

Focusing at the *hyperfocal distance* $H$ makes everything sharp from $H/2$ to infinity.

## Worked examples

**A microscope.** $f_\text{ob} = 4\unit{mm}$, $\Delta = 160\unit{mm}$, $f_\text{e} = 25\unit{mm}$. The objective magnifies 40 times, the eyepiece 10, and $\mathcal M = -400$. The equivalent magnifier has $|f| = 0.625\unit{mm}$. The object is $4 + 4^2/160 = 4.1\unit{mm}$ from the objective.

**A small telescope.** $D = 60\unit{mm}$, $f_\text{ob} = 900\unit{mm}$, $f_\text{e} = 10\unit{mm}$: $|\mathcal M| = 90$, and the exit pupil is $0.67\unit{mm}$ wide, $10.1\unit{mm}$ behind the eyepiece. Jupiter, $45''$ across, is seen under $68'$, twice the Moon seen by the bare eye.

**A portrait.** $f = 50\unit{mm}$, $c = 0.03\unit{mm}$, subject at $3.0\unit{m}$. At $f/2$, $H = 41.7\unit{m}$, and the sharp region goes from $2.80$ to $3.23\unit{m}$. At $f/16$, $H = 5.2\unit{m}$, and it goes from $1.9$ to $7.1\unit{m}$. The price is 64 times less light.

## How much magnification is useful

Diffraction limits every aperture. A telescope of diameter $D$ separates directions no closer than about $1.22\,\lambda/D$. For $60\unit{mm}$ and $550\unit{nm}$ this is $2.3''$. To bring it to the $1'$ of the eye one needs $\mathcal M = 26$; with $90$ it becomes $3.5'$, comfortable to see. A common rule of thumb puts the useful maximum for this telescope at $120$. Beyond that, the blur is magnified as well as the image, and exit pupil and brightness shrink: **empty magnification**.

For a microscope the smallest visible distance is about $0.61\,\lambda/\mathrm{NA}$, where the *numerical aperture* $\mathrm{NA} = n\sin\alpha$ contains the half-angle $\alpha$ of the cone of light accepted and the index $n$ in front of the lens. With $\mathrm{NA} = 0.65$ it is $0.52\unit{\mu m}$, which at $400$ times appears under $2.8'$. Oil immersion reaches about $0.2\unit{\mu m}$ and justifies roughly $1200$ times.

## Which aberrations matter where

- **Microscope objective**: a very wide cone, a tiny field. Spherical aberration and coma must be removed, with many elements.
- **Telescope objective**: narrow cone, small field. A doublet or a parabolic mirror is often enough.
- **Eyepiece**: thin bundles, but far from the axis. Astigmatism, distortion and lateral colour dominate.
- **Camera lens**: wide aperture *and* wide field. All the aberrations count, hence ten or more elements.

## Checks, common mistakes and limits

- **Limits.** For $\Delta \to 0$ the microscope becomes afocal, $1/f = 0$. For $f_\text{ob} = f_\text{e}$ a telescope has $|\mathcal M| = 1$ and only inverts.
- **Confusing the two magnifications.** The transverse $M$ of a telescope, image size over object size, is minute. What helps is the angle.
- **Judging a telescope by its magnification.** Any value can be had by changing the eyepiece. The objective's diameter fixes light and detail.
- **Thinking that a small stop is always sharper.** It reduces aberrations and out-of-focus blur, but diffraction adds a spot of radius $1.22\,\lambda N$, already $11\unit{\mu m}$ at $f/16$.
- **Small angles.** For wide fields, tangents replace angles, and distortion decides which of the two is magnified uniformly.

## Connections

The page applies the two-lens formula of [compound systems](compound-optical-systems.md) and the inventory of [aberrations](optical-aberrations.md). *Ray transfer matrices* gives the same results by multiplication. The diffraction limits quoted here are derived in *resolving power*, and *image formation* explains what an aperture does to fine detail.
