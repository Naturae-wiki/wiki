---
id: electromagnetism/electromagnetic-waves/wave-polarization
title: Polarization of waves
summary: "The orientation of the electric field of a wave: linear, circular and elliptical states."
prerequisites: [electromagnetism/electromagnetic-waves/plane-waves]
tags: [electromagnetism, electromagnetic-waves, polarization, stokes-parameters, circular-polarization, antennas]
aliases: [polarizzazione delle onde elettromagnetiche, stati di polarizzazione, polarizzazione ellittica]
references:
  - title: "Polarization (waves)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Polarization_(waves)"
    license: "CC-BY-SA-4.0"
    note: "Linear, circular (equal amplitudes, 90 degrees) and elliptical states, two senses of rotation, degree of polarization from 0 to 1 obtained from the Stokes parameters."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Turn a portable radio's rod aerial and the signal may fade, although nothing has moved nearer or farther. The wave has a direction *across* its line of travel, the direction of its electric field, and the rod responds only to the field along itself. This sideways direction, and the way it changes during each cycle, is the polarization of the wave.

A wave travelling along $z$ has two independent ways to vibrate, along $x$ and along $y$. If they swing in step the field moves to and fro along a line. If they are out of step the tip of the field runs round an ellipse, or in a special case a circle. There is nothing else that a wave of a single frequency can do.

## Where the freedom comes from

For a [plane wave](plane-waves.md) in vacuum Maxwell's equations require $\vec k\cdot\vec E = 0$ and fix the magnetic field as $\vec B = \vers k\times\vec E/c$. They say nothing about the direction of $\vec E$ in the plane perpendicular to $\vec k$. With $\vec k$ along $z$ the general sinusoidal wave is

$$
\vec E = \text{Re}\left[\vec{\mathcal E}\,e^{i(kz-\omega t)}\right],\qquad \vec{\mathcal E} = A_x\,\uI + A_ye^{i\delta}\,\uJ
$$

with amplitudes $A_x, A_y \ge 0$ in $\mathrm{V/m}$ and a relative phase $\delta$. A phase common to both components only shifts the origin of time. In real form, at $z = 0$,

$$
E_x = A_x\cos\omega t,\qquad E_y = A_y\cos(\omega t - \delta)
$$

So three numbers describe the state: two amplitudes and a phase.

- **Linear:** $\delta = 0$ or $\pi$, or one amplitude is zero. The field keeps to one line.
- **Circular:** $A_x = A_y$ and $\delta = \pm90^\circ$. The field has constant size and turns at the angular frequency $\omega$.
- **Elliptical:** every other case.

The magnetic field, always perpendicular to $\vec E$ and $c$ times smaller, traces the same figure turned by $90^\circ$. By convention the polarization is named after $\vec E$.

## Why the path is always an ellipse

The square of the complex vector, $\vec{\mathcal E}\cdot\vec{\mathcal E} = A_x^2 + A_y^2e^{2i\delta}$, is a complex number; write it as $|\vec{\mathcal E}\cdot\vec{\mathcal E}|\,e^{2i\beta}$. Take out the phase $\beta$ and split what remains into real and imaginary parts, two real vectors $\vec a$ and $\vec b$:

$$
\vec{\mathcal E} = e^{i\beta}(\vec a + i\vec b)
$$

Then $(\vec a + i\vec b)^2 = a^2 - b^2 + 2i\,\vec a\cdot\vec b$ is real and not negative. Hence $\vec a\cdot\vec b = 0$ and $a \ge b$. At $z = 0$ the physical field is

$$
\vec E = \text{Re}\left[(\vec a + i\vec b)\,e^{-i(\omega t - \beta)}\right] = \vec a\cos(\omega t - \beta) + \vec b\sin(\omega t - \beta)
$$

Two perpendicular vectors, one multiplied by a cosine and the other by a sine: this is an ellipse with semi-axes $a$ and $b$. It is run through once per period, from $\vec a$ towards $\vec b$. If $b = 0$ it shrinks to a segment, if $a = b$ it is a circle. (When $\vec{\mathcal E}\cdot\vec{\mathcal E} = 0$ the phase $\beta$ is undefined; this is exactly the circular case, in which every diameter is an axis.)

## The Stokes parameters

Phases of light cannot be followed directly, but intensities can. George Stokes's four parameters contain only quantities quadratic in the field:

$$
S_0 = A_x^2 + A_y^2,\quad S_1 = A_x^2 - A_y^2,\quad S_2 = 2A_xA_y\cos\delta,\quad S_3 = 2A_xA_y\sin\delta
$$

They satisfy $S_0^2 = S_1^2 + S_2^2 + S_3^2$, since $\cos^2\delta + \sin^2\delta = 1$. The mean intensity is $\tfrac12\varepsilon_0c\,S_0$. The ellipse follows from them:

$$
a^2 + b^2 = S_0,\qquad 2ab = |S_3|,\qquad \tan2\psi = \frac{S_2}{S_1}
$$

with $\psi$ the angle from the $x$ axis to the major axis. The first relation is $|\vec{\mathcal E}|^2$ written in the two ways. For the second, the $z$ component of $\text{Im}(\vec{\mathcal E}^*\times\vec{\mathcal E})$ is $2A_xA_y\sin\delta$ in one form and $2(\vec a\times\vec b)_z = \pm2ab$ in the other. For the third, the direction of $\vec a$ is that in which the mean square field, $\tfrac12(A_x^2\cos^2\alpha + A_y^2\sin^2\alpha + 2A_xA_y\cos\delta\sin\alpha\cos\alpha) = \tfrac14(S_0 + S_1\cos2\alpha + S_2\sin2\alpha)$, is greatest as the angle $\alpha$ varies; that happens where $(\cos2\alpha, \sin2\alpha)$ is parallel to $(S_1, S_2)$.

The sign of $S_3$ gives the sense of rotation.

## Circular waves and their names

With $\delta = +90^\circ$ and $A_x = A_y = A$ we have $E_x = A\cos\omega t$, $E_y = A\sin\omega t$. The field turns from $+x$ to $+y$. Someone whom the wave approaches sees it turn *anticlockwise*. Curl the fingers of the right hand that way and the thumb points along the travel. The wave is said to have **positive helicity**; antenna engineers call it right-handed, while many optics books call it left-handed. The word helicity avoids the ambiguity.

Circular states can serve as building blocks just as well as linear ones. With $\vers e_\pm = (\uI \pm i\,\uJ)/\sqrt2$, any amplitude can be written

$$
\vec{\mathcal E} = c_+\vers e_+ + c_-\vers e_-,\qquad c_\pm = \frac{A_x \mp iA_ye^{i\delta}}{\sqrt2}
$$

(insert $c_\pm$ and add to check). Every state is thus the sum of two vectors that turn in opposite senses, with lengths $|c_\pm|/\sqrt2$. Where they are parallel the field is greatest, $a = (|c_+| + |c_-|)/\sqrt2$; where they are opposite it is least, $b = \big||c_+| - |c_-|\big|/\sqrt2$. Two equal circular waves of opposite sense make a linear one.

![Left: path of the tip of the electric field for amplitudes 3 and 2 and a phase of 60 degrees, as seen by someone the wave approaches; semi-axes a and b, tilt ψ. Middle: the same ellipse as the sum of a long vector turning anticlockwise (dashed circle) and a short one turning clockwise (dotted circle). Right: square of the field during one period, for three states of equal mean intensity: it falls to zero twice per period for a linear wave, and is constant for a circular one](../../../figures/electromagnetism/electromagnetic-waves/ellipse-circles-and-flux.svg)

**Energy.** The energy flux of the wave is $\varepsilon_0cE^2$ along $\vers k$. In a linear wave it pulsates at frequency $2\omega$ between zero and twice the mean. In a circular wave $E^2$ is constant, and so is the flux.

## Worked example: one elliptical wave

A wave has $A_x = 3.0\unit{V/m}$, $A_y = 2.0\unit{V/m}$ and $\delta = 60^\circ$. In $\mathrm{V^2/m^2}$,

$$
S_0 = 13,\qquad S_1 = 5.0,\qquad S_2 = 12\cos60^\circ = 6.0,\qquad S_3 = 12\sin60^\circ = 10.4
$$

(check: $25 + 36 + 108 = 169 = 13^2$). From $(a + b)^2 = S_0 + S_3 = 23.4$ and $(a - b)^2 = S_0 - S_3 = 2.61$,

$$
a = 3.23\unit{V/m},\qquad b = 1.61\unit{V/m},\qquad \psi = \tfrac12\arctan\frac{6.0}{5.0} = 25.1^\circ
$$

The arctangent is taken in the quadrant fixed by the signs of $S_1$ and $S_2$. The rotation is from $x$ to $y$, because $S_3 > 0$. In circular parts $|c_+|^2/S_0 = \tfrac12(1 + S_3/S_0) = 0.90$: ninety per cent of the intensity is in the positive-helicity wave. The intensity is $\tfrac12\varepsilon_0cS_0 = 17\unit{mW/m^2}$.

## Worked example: matching an antenna

A short straight rod aerial, set across the direction of travel, delivers a signal proportional to the field along it. For a linear wave at an angle $\theta$ to the rod the received power is therefore proportional to $\cos^2\theta$:

- at $30^\circ$ the fraction is $0.75$, a loss of $1.2\unit{dB}$, hardly noticeable;
- at $80^\circ$ it is $0.030$, a loss of $15\unit{dB}$;
- at $90^\circ$ it is ideally zero; in practice reflections from the surroundings leave something.

For a *circular* wave the mean square of the field along any rod is half the total, so the rod receives half the power, a loss of $3.0\unit{dB}$, at *every* angle. This is useful when the orientation of the receiver cannot be controlled, for example with a tumbling satellite.

## Checks

- **Axes along $x$ and $y$.** For $\delta = 90^\circ$, $S_2 = 0$ and $S_0 \pm S_3 = (A_x \pm A_y)^2$, so $a$ and $b$ are just the two amplitudes, as expected.
- **Linear limit.** For $\delta = 0$, $S_3 = 0$, $b = 0$ and $a^2 = A_x^2 + A_y^2$. From $\tan\psi = A_y/A_x$, $\tan2\psi = 2A_xA_y/(A_x^2 - A_y^2) = S_2/S_1$.
- **Dimensions.** All $S_i$ are squares of fields; $\varepsilon_0cS_0$ is in $\mathrm{W/m^2}$.

## Common mistakes and limits

- **Confusing rotation in time with the shape in space.** At a fixed place the positive-helicity field turns anticlockwise for the receiver. A snapshot along $z$ is a helix, and with increasing $z$ at fixed time the field turns the *other* way, because $kz$ and $\omega t$ enter with opposite signs.
- **Carrying signs between books.** With the phase written $\omega t - kz$, the sign of $\delta$ changes; some authors also define $S_3$ with the opposite sign.
- **Adding intensities of parallel components.** Two waves of the same frequency polarized *at right angles* do not interfere in intensity, $S_0 = A_x^2 + A_y^2$ whatever $\delta$; two with parallel fields do.
- **Applying one ellipse to ordinary light.** A strictly monochromatic wave is always fully polarized. In light from the Sun or a lamp, amplitudes and phase change at random within a tiny fraction of a second. Averaged Stokes parameters then satisfy only $S_0^2 \ge S_1^2 + S_2^2 + S_3^2$, and the ratio $\sqrt{S_1^2 + S_2^2 + S_3^2}/S_0$ is the **degree of polarization**, from 0 (unpolarized) to 1.
- **Extending this to any wave.** The two states rely on transversality. Sound in a gas is longitudinal and has no polarization, and inside waveguides a component along the axis may appear.

## Connections

The page develops the free choice of $\vec E_0$ left open by [plane waves](plane-waves.md). Filters, Malus's law and glare are treated in [polarization of light](../../optics/wave-optics/polarization-of-light.md). At the surface of a medium the components parallel and perpendicular to the plane of incidence are reflected differently, the subject of the *Fresnel equations*, so reflection changes the state. In quantum theory the two circular states correspond to the two helicity states of the photon, with its spin along or against the direction of travel.
