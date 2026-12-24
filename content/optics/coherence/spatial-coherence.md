---
id: optics/coherence/spatial-coherence
title: Spatial coherence
summary: Correlation of the field at different points, characterized by coherence area and fringe visibility.
prerequisites: [optics/wave-optics/youngs-double-slit]
tags: [optics, coherence, fringe-visibility, interferometry, extended-sources, correlation]
aliases: [coerenza spaziale, coerenza trasversale]
references:
  - title: Coherence (physics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Coherence_(physics)
    license: CC-BY-SA-4.0
    note: Checked the definition of spatial coherence as correlation between points, coherence area as the range with significant interference, visibility as its measure, and the filament and pinhole examples.
  - title: Betelgeuse
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Betelgeuse
    license: CC-BY-SA-4.0
    note: Checked the 1920 measurement by Michelson and Pease with a six-metre interferometer at Mount Wilson, the uniform-disc diameter of 0.047 arcseconds, and later values.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Look at the surface of a lake. On a calm day a long swell passes, and two corks a few metres apart rise and fall together: seeing one tells you what the other is doing. In a harbour crossed by the wakes of a hundred boats, two corks close together still move alike, but two distant ones move independently. The field of a light wave has the same property. At two points close enough together it oscillates in step, or at least with a steady phase difference; at points too far apart, the relation changes randomly from moment to moment. **Spatial coherence** describes how far apart two points can be, at the same instant, and still have fields that are related.

It has a direct test. Put a pinhole or a slit at each of the two points and let the light from both overlap, as in [Young's experiment](../wave-optics/youngs-double-slit.md). If the fields are related there are fringes; if not, there are none. The contrast of the fringes measures the relation. Ordinary light turns out to be spatially coherent over a distance that depends on how *small the source looks*. This makes a star, however large, a better source for interference than a lamp on the desk, and makes it possible to measure the size of the star.

## The degree of coherence

Let $E_1(t)$ and $E_2(t)$ be the complex field amplitudes at the points $P_1$ and $P_2$, and let $\langle\dots\rangle$ be an average over a time long compared with the random fluctuations of the light. The intensities are $I_1 = \langle|E_1|^2\rangle$ and $I_2 = \langle|E_2|^2\rangle$, with constant factors left out. The **complex degree of coherence** is

$$
\gamma_{12} = \frac{\langle E_1^*E_2\rangle}{\sqrt{I_1I_2}} .
$$

It is a pure number. The Cauchy-Schwarz inequality gives $0 \le |\gamma_{12}| \le 1$. The light at the two points is fully coherent if $|\gamma_{12}| = 1$, incoherent if it is $0$, and partially coherent in between, which is the usual case.

**The connection with fringes.** Open slits at $P_1$ and $P_2$ and look at a point of the screen where the wave from $P_2$ arrives with an additional phase $\delta$. The total field is proportional to $E_1 + E_2e^{i\delta}$. Its average squared modulus is

$$
\langle|E_1 + E_2e^{i\delta}|^2\rangle = \langle|E_1|^2\rangle + \langle|E_2|^2\rangle + 2\,\mathrm{Re}\left[\langle E_1^*E_2\rangle e^{i\delta}\right] .
$$

With $\gamma_{12} = |\gamma_{12}|e^{i\varphi}$, and with $I_1$, $I_2$ now the intensities each slit alone gives on the screen,

$$
I = I_1 + I_2 + 2\sqrt{I_1I_2}\,|\gamma_{12}|\cos(\delta + \varphi) .
$$

This is Young's formula with one new factor. The maxima and minima are reached when the cosine is $\pm1$, so the **visibility** is

$$
V = \frac{I_\text{max} - I_\text{min}}{I_\text{max} + I_\text{min}} = \frac{2\sqrt{I_1I_2}}{I_1 + I_2}\,|\gamma_{12}| .
$$

For slits of equal intensity, $V = |\gamma_{12}|$: the degree of coherence is what one reads on the screen. The phase $\varphi$ is a sideways shift of the fringes.

## Why the size of the source matters

![Top left: a source of width w illuminates two slits; light from its upper edge (solid) and lower edge (dashed) reaches them with opposite path differences. Bottom left: the resulting fringes for a point source (solid), for a source of half the critical width (dashed) and for one of the critical width, where they vanish (dotted). Right: visibility against slit separation, multiplied by the angular size of the source and divided by the wavelength, for a uniform strip (solid) and a uniform disc (dashed).](../../../figures/optics/coherence/source-size-and-visibility.svg)

Take a strip of width $w$ at a distance $D$ in front of two slits, which are a distance $d$ apart, with $w, d \ll D$. The atoms of a lamp emit independently, so different points of the source have no fixed phase relation. Such a source is called **incoherent**.

A source point at height $s$ from the axis is at distances $r_1$ and $r_2$ from the slits, and by the geometry of Young's experiment $r_2 - r_1 = sd/D$. If the point emits with a random amplitude $a_s$, the fields at the slits are sums over all points,

$$
E_1 \propto \sum_s a_s e^{ikr_1(s)}, \qquad E_2 \propto \sum_s a_s e^{ikr_2(s)} ,
$$

with $k = 2\pi/\lambda$. Each is a random jumble. In the product $E_1^*E_2$, the terms $a_s^*a_{s'}$ with $s \ne s'$ average to zero because the points are independent. Only the terms with $s = s'$ survive, and they contain $\langle|a_s|^2\rangle$, the brightness $B(s)$ of that point:

$$
\langle E_1^*E_2\rangle \propto \int B(s)\,e^{ik(r_2 - r_1)}\,\dd s = \int B(s)\,e^{2\pi i\,sd/(\lambda D)}\,\dd s .
$$

Dividing by the total brightness,

$$
\gamma_{12} = \frac{\int B(s)\,e^{2\pi i\,sd/(\lambda D)}\,\dd s}{\int B(s)\,\dd s} .
$$

So independent sources produce *correlated* fields. Each source point sends the same wave train to both slits. For points at different heights the phase difference between the slits is different, and the correlation is the average of all these phase factors.

**Uniform strip.** With $B$ constant from $-w/2$ to $w/2$ and $q = 2\pi d/(\lambda D)$,

$$
\gamma_{12} = \frac1w\int_{-w/2}^{w/2}e^{iqs}\,\dd s = \frac{e^{iqw/2} - e^{-iqw/2}}{iqw} = \frac{\sin(qw/2)}{qw/2} ,
$$

$$
V = \left|\frac{\sin(\pi wd/\lambda D)}{\pi wd/\lambda D}\right| .
$$

The fringes first vanish when $wd/(\lambda D) = 1$. At that separation the fringes due to the two halves of the source are displaced by half a fringe and cancel. In terms of the angular size of the source seen from the slits, $\theta_s = w/D$ in radians, this happens at

$$
d_c = \frac{\lambda}{\theta_s} ,
$$

which is called the **coherence width**. For a uniform disc of angular diameter $\theta_s$ the average runs over circular strips of unequal length. The shape changes slightly and the first zero moves to $1.22\,\lambda/\theta_s$.

## Coherence area

In two dimensions, the region around a point where the field remains correlated is the **coherence area**. For a source of area $A_s$ at distance $D$, which covers a solid angle $\Omega_s = A_s/D^2$ in steradians,

$$
A_c \approx \frac{\lambda^2}{\Omega_s} = \frac{\lambda^2D^2}{A_s} .
$$

For a square source of side $w$, this is just $(\lambda D/w)^2 = d_c^2$. The relation is remarkable because light gains coherence by travelling. Close to a lamp $A_c$ is microscopic; as $D$ grows it increases as $D^2$, although nothing has been done to the light.

## Worked examples

**A slit lamp in the laboratory.** A slit $0.10\unit{mm}$ wide, illuminated by a lamp with a filter for $600\unit{nm}$, stands $D = 0.50\unit{m}$ from a double slit with $d = 0.50\unit{mm}$. Then $wd/(\lambda D) = 0.167$ and $V = 0.95$: excellent fringes. If the source slit is opened to $0.30\unit{mm}$, the ratio is $0.50$ and $V = 0.64$. At $0.60\unit{mm}$ the ratio is $1$ and the fringes vanish. At $0.90\unit{mm}$ weak fringes return with $V = 0.21$, and with bright and dark exchanged, since $\gamma_{12}$ is negative.

**Sunlight.** The Sun has an angular diameter of about $0.5^\circ = 8.7\times10^{-3}\unit{rad}$. For green light, $550\unit{nm}$, the coherence width is $\lambda/\theta_s = 63\unit{\mu m}$, about the thickness of a hair. The solid angle is $\Omega_s = \pi\theta_s^2/4 = 6.0\times10^{-5}\unit{sr}$ and $A_c \approx 5\times10^{-3}\unit{mm^2}$. To see Young's fringes in sunlight with slits farther apart than this, one must first pass it through a small hole, which acts as a new, smaller source.

**The size of a star.** In December 1920 Michelson and Pease mounted a six-metre interferometer on the large telescope at Mount Wilson and found a diameter of $0.047''$ for Betelgeuse, that is $2.28\times10^{-7}\unit{rad}$. For a uniform disc, and taking $550\unit{nm}$ as a typical visible wavelength, the fringes should vanish when the mirrors that collect the light are $1.22\,\lambda/\theta_s = 2.9\unit{m}$ apart. The star is only a point in the telescope, but its size can be read from the separation at which the fringes disappear.

## Checks and limiting cases

- **Point source.** For $w \to 0$, $V \to 1$ at every separation: a point source illuminates every pair of points coherently.
- **Close points.** For $d \to 0$, $V \to 1$ for every source. The field at a point is always coherent with itself.
- **Dimensions.** $wd/(\lambda D)$ is an area over an area. $\lambda^2/\Omega_s$ is an area, since the steradian is a pure number.
- **Agreement with a simple estimate.** The condition for clear fringes found in Young's experiment, $w \ll \lambda D/d$, is the same as $d \ll d_c$.

## Common mistakes and limits

- **Confusing it with temporal coherence.** Temporal coherence compares the field at *one point* at two times; it depends on the spectrum and is tested by delaying one beam. Spatial coherence compares *two points* at one time; it depends on the angular size of the source. A filter narrows the spectrum but does not make a large lamp spatially coherent.
- **Thinking that an incoherent source can never give fringes.** The word describes the source. At a distance, its light is partially coherent.
- **Using the size instead of the angular size.** Betelgeuse is hundreds of times larger than the Sun, but looks tens of thousands of times smaller, and its light is coherent over metres.
- **Expecting coherence to be free.** A pinhole selects a coherent part of the light and discards the rest. A laser that emits in a single transverse mode is different, because its light is coherent across the whole beam from the start.
- **Forgetting the assumptions.** The formula with $\gamma_{12}$ holds near the centre of the pattern, where the delay between the beams is shorter than the coherence time. The calculation of $\gamma_{12}$ assumes independent source points and small angles.

## Connections

This page gives a quantitative form to the remark on source size in [Young's double-slit experiment](../wave-optics/youngs-double-slit.md). The integral for $\gamma_{12}$ is a Fourier transform of the brightness of the source; its general form, in two dimensions, is the *Van Cittert-Zernike theorem*, the basis of radio astronomy with arrays of antennas. *Intensity interferometry* obtains $|\gamma_{12}|$ from fluctuations of intensity, without combining the fields. *Temporal coherence* treats the other half of the subject.
