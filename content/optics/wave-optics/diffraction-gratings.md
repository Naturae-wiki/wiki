---
id: optics/wave-optics/diffraction-gratings
title: Diffraction gratings
summary: Periodic structures producing sharp diffraction orders used to disperse light into spectra.
prerequisites: [optics/wave-optics/fraunhofer-diffraction, optics/wave-optics/youngs-double-slit]
tags: [optics, diffraction, grating, spectroscopy, dispersion, interference]
aliases: [reticolo di diffrazione, reticoli di diffrazione]
references:
  - title: "Diffraction grating"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Diffraction_grating"
    license: "CC-BY-SA-4.0"
    note: "History (Gregory's feather, Rittenhouse about 1785, Fraunhofer 1821), sign conventions, blazed and holographic gratings, typical groove densities, colours of optical discs."
  - title: "Fraunhofer diffraction equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fraunhofer_diffraction_equation"
    license: "CC-BY-SA-4.0"
    note: "Principal maxima of a grating with smaller maxima between them, product of the single-slit pattern and the interference pattern."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Tilt a compact disc under a lamp and it shows bands of pure colour. Its surface has no pigment, only thousands of narrow parallel tracks at equal distances. A **diffraction grating** is the same thing made with care: a plate with a large number of identical, equally spaced slits or grooves. It sends each wavelength into a few precise directions, so white light is spread into a spectrum and the light of a gas lamp into separate bright lines. Most spectrometers are built around one.

The idea builds on two slits. With two, the fringes are broad: moving slightly away from a maximum puts the two waves only slightly out of step, and they still nearly add. With ten thousand slits, a slight change of direction puts each slit a little behind the one before, and the errors accumulate. The first slit may be only a thousandth of a cycle out of step with the second, but it is half a cycle out of step with one five hundred places further on, and cancels it. Only directions in which *all* neighbours are in step by a whole number of cycles survive. More slits do not move the maxima; they sharpen them.

## The grating equation

Let the slits be a distance $d$ apart, the **grating period** (in metres; its inverse $1/d$ is quoted in lines per millimetre). Light of wavelength $\lambda$ arrives travelling at an angle $\theta_\text{i}$ to the normal and leaves travelling at an angle $\theta$. Both angles describe the direction of travel and have the same sign when they lean the same way, so light that goes straight through has $\theta = \theta_\text{i}$. Of two neighbouring slits, the one farther along in the direction of positive angles is reached later, by a path $d\sin\theta_\text{i}$, but has a shorter way out, by $d\sin\theta$. The total path difference is $d(\sin\theta - \sin\theta_\text{i})$, and all slits add in step when

$$
d\,(\sin\theta_m - \sin\theta_\text{i}) = m\lambda,\qquad m = 0, \pm1, \pm2,\dots
$$

This is the **grating equation**, and $m$ is the **order**. In the zeroth order, $\theta = \theta_\text{i}$ for every wavelength: the grating acts as a window (or, for a reflection grating with the angles suitably defined, as a mirror) and gives no colours. At normal incidence the equation is $d\sin\theta_m = m\lambda$, the condition for the bright fringes of [Young's double slit](youngs-double-slit.md). Since $|\sin\theta| \le 1$, only orders with $|m| \le d/\lambda$ exist at normal incidence.

## The intensity pattern

Take $N$ slits of width $a$ at normal incidence, and let the pattern be observed far away or in the focal plane of a lens. From the [Fraunhofer theory](fraunhofer-diffraction.md), one slit sends an amplitude proportional to $\sin\beta/\beta$ into the direction $\theta$, with $\beta = \pi a\sin\theta/\lambda$. Number the slits from the one with the shortest path. Each following slit sends the same, with an extra phase $\delta = 2\pi d\sin\theta/\lambda$. The sum over the slits is a geometric series,

$$
\sum_{n=0}^{N-1}e^{in\delta} = \frac{e^{iN\delta} - 1}{e^{i\delta} - 1} .
$$

Take $e^{iN\delta/2}$ out of the numerator and $e^{i\delta/2}$ out of the denominator. What is left is $2i\sin(N\delta/2)$ above and $2i\sin(\delta/2)$ below, so the sum equals

$$
e^{i(N-1)\delta/2}\,\frac{\sin(N\delta/2)}{\sin(\delta/2)} .
$$

The leading factor has modulus one. With $I_1$ the intensity that a single slit gives straight ahead,

$$
I(\theta) = I_1\left(\frac{\sin\beta}{\beta}\right)^2\left(\frac{\sin(N\delta/2)}{\sin(\delta/2)}\right)^2 .
$$

The first factor is a broad **envelope** set by the shape of one slit. The second is the comb of maxima set by the repetition.

- **Principal maxima.** When $\delta = 2\pi m$, numerator and denominator both vanish, but every term of the series is 1 and the sum is $N$. The intensity is $N^2I_1$ times the envelope.
- **Zeros.** The numerator vanishes while the denominator does not at $\delta = 2\pi m + 2\pi q/N$, with $q = 1, 2, \dots, N-1$. There are $N-1$ zeros between neighbouring principal maxima and $N-2$ weak subsidiary maxima between the zeros. For large $N$ the strongest of these, next to a principal maximum, reaches $4.7\%$ of it.
- **Missing orders.** If a principal maximum falls on a zero of the envelope, it disappears. For $d = 4a$ the zero $a\sin\theta = \lambda$ coincides with $d\sin\theta = 4\lambda$, so the fourth order is absent.

![Computed intensity, divided by the square of the number of slits N, for gratings with N = 2, 5 and 12 slits whose spacing d is four times the slit width. The principal maxima stay at whole values of d sin θ/λ (for small N the sloping envelope shifts them slightly) and become narrower as N grows. The dashed line is the single-slit envelope, whose zero removes the fourth order](../../../figures/optics/wave-optics/grating-orders-and-slit-number.svg)

**Width of a line.** The first zero beside the order $m$ is at $\delta = 2\pi m + 2\pi/N$, which means a change $\Delta(\sin\theta) = \lambda/(Nd)$. For a small change $\Delta(\sin\theta) = \cos\theta\,\Delta\theta$, so the angular half-width of a principal maximum is

$$
\Delta\theta = \frac{\lambda}{Nd\cos\theta_m}.
$$

Here $Nd = W$ is the full width of the grating. The line is as narrow as the main beam of a single opening of width $W\cos\theta_m$, the width of the grating as seen from the direction $\theta_m$. Light in the principal maxima is $N^2$ times as intense but $N$ times narrower, so the energy grows as $N$, as it must.

## Separating wavelengths

Differentiate $d\sin\theta = m\lambda$ at fixed $m$: $d\cos\theta\,\dd\theta = m\,\dd\lambda$. The **angular dispersion** is

$$
\frac{\dd\theta}{\dd\lambda} = \frac{m}{d\cos\theta_m},
$$

in radians per metre. It improves with finer grooves and higher order. Note that it does not depend on $N$: the period sets how far apart two colours land, the number of slits how sharp each is. Red is deviated *more* than blue, the opposite of a glass prism.

High orders overlap. The wavelength $\lambda + \Delta\lambda$ in order $m$ falls on the wavelength $\lambda$ in order $m+1$ if $m(\lambda + \Delta\lambda) = (m+1)\lambda$, so the range free of overlap, the **free spectral range**, is $\Delta\lambda = \lambda/m$.

**Blazed gratings.** With plain slits the brightest order is the useless zeroth, and the rest of the light is shared among many others. A blazed grating has sawtooth grooves, each a tiny tilted mirror. Tilting the facets by an angle $\gamma$ moves the centre of the envelope to the direction of ordinary reflection from the facets, while the orders stay where the period puts them. If light arrives perpendicular to the facets and returns along its own path, neighbouring facets lie at depths differing by $d\sin\gamma$, and the order $m$ is at the peak of the envelope when $2d\sin\gamma = m\lambda$.

## Worked example: the sodium doublet

A grating with $600$ lines per millimetre has $d = 10^{-3}/600\unit{m} = 1.667\unit{\mu m}$. It is $20\unit{mm}$ wide, so $N = 12\,000$, and is lit at normal incidence.

**Directions.** For $\lambda = 500\unit{nm}$, $\sin\theta_m = 0.300\,m$. The orders are at $17.5^\circ$, $36.9^\circ$ and $64.2^\circ$. The fourth would need $\sin\theta = 1.2$ and does not exist. In first order the visible range, from $400$ to $700\unit{nm}$, extends from $13.9^\circ$ to $24.8^\circ$; the second order begins at $28.7^\circ$, so there is no overlap. The second order ends at $57.1^\circ$, beyond the start of the third at $46.1^\circ$: these two do overlap.

**The two yellow lines.** Sodium emits at $589.0$ and $589.6\unit{nm}$. In first order $\theta_1 = 20.70^\circ$, and the dispersion is

$$
\frac{1}{d\cos\theta_1} = \frac{1}{1.667\times10^{-6}\times0.935}\unit{rad/m} = 6.41\times10^{5}\unit{rad/m},
$$

or $6.41\times10^{-4}\unit{rad}$ per nanometre. The lines are therefore separated by $0.6\times6.41\times10^{-4} = 3.85\times10^{-4}\unit{rad}$, which a lens of focal length $0.50\unit{m}$ turns into $0.19\unit{mm}$ in its focal plane. Each has a half-width of $\lambda/(Nd\cos\theta_1) = 3.15\times10^{-5}\unit{rad}$, twelve times less than the separation. The two lines are clearly apart.

**A blaze.** To send $500\unit{nm}$ back along its path in first order, the facets of this grating need $\sin\gamma = \lambda/(2d) = 0.150$, a tilt of $8.6^\circ$.

## Checks

- **Dimensions.** $m\lambda/d$ is a ratio of lengths. The dispersion is an angle over a length.
- **Two slits.** For $N = 2$, $\sin\delta/\sin(\delta/2) = 2\cos(\delta/2)$, and the pattern is $4I_1\cos^2(\delta/2)$ under the envelope: Young's fringes.
- **One slit.** For $N = 1$ the second factor is 1.
- **No gaps.** If $a = d$ the slits merge into one opening. The envelope then has zeros at every order except $m = 0$, and only the beam straight ahead is left.
- **Period below the wavelength.** For $d < \lambda$ at normal incidence no order but the zeroth exists.

## Common mistakes

- **Confusing $d$ and $a$.** The period gives the positions of the orders; the width of each slit gives only their relative brightness.
- **Confusing lines per millimetre with period.** $600$ per millimetre is $1/d$, not $d$.
- **Crediting more slits with more dispersion.** More slits make the lines sharper, not farther apart.
- **Dropping the sign of the angle of incidence.** Other books write $\sin\theta + \sin\theta_\text{i}$, with angles counted differently. Any convention works if it is kept throughout.
- **Using small angles.** In gratings $\sin\theta$ is often $0.3$ or more, and $\sin\theta \approx \theta$ is not good enough.

The calculation assumes perfectly regular grooves lit over their full width by one plane wave. Periodic errors in the ruling produce false lines, and for periods close to the wavelength the efficiency depends on polarization and needs the full electromagnetic theory.

## Connections

The page multiplies the envelope of [Fraunhofer diffraction](fraunhofer-diffraction.md) by the many-slit version of [Young's fringes](youngs-double-slit.md). James Gregory saw the effect in the seventeenth century with a bird's feather; David Rittenhouse made a grating from hairs around 1785, and Joseph Fraunhofer used one made of wires in 1821 to measure wavelengths. *Resolving power* asks how close two wavelengths may be and still be told apart. In a crystal the regular planes of atoms play the role of the grooves for X-rays, the subject of *Bragg and Laue diffraction*, and *photonic crystals* are periodic structures that control light in their interior.
