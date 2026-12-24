---
id: optics/wave-optics/youngs-double-slit
title: Young's double-slit experiment
summary: Two-source interference producing fringes whose spacing depends on wavelength and slit separation.
prerequisites: [optics/wave-optics/huygens-fresnel-principle]
tags: [optics, interference, coherence, fringes, double-slit]
aliases: [esperimento di Young, esperimento della doppia fenditura, interferenza da due fenditure]
references:
  - title: "Young's interference experiment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Young%27s_interference_experiment"
    license: "CC-BY-SA-4.0"
    note: "Dates of Young's lectures, the split sunbeam and the two-slit description, whole and half-integer path differences, trends of the fringe width with distance and separation."
  - title: "Double-slit experiment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Double-slit_experiment"
    license: "CC-BY-SA-4.0"
    note: "Fringe spacing example (0.5 mm, 0.6 micrometres, 1 m gives 1.2 mm), single-slit envelope, Taylor 1909, Jönsson 1961, loss of fringes with which-path detection."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Let light from one small source pass through two narrow parallel slits, and put a screen some way behind them. If light were a stream of particles moving in straight lines, the screen would show two bright strips. Instead it shows many evenly spaced bright and dark stripes, the **fringes**, and some of the dark ones lie where light from either slit alone would be bright. Opening a second slit has made parts of the screen darker. Only something that can cancel can do this, and that is what waves do.

The picture to keep in mind is two taps dripping in step into a pond. Along some directions the crests from both arrive together and the water heaves; along others a crest always meets a trough and the water stays still. Which of the two happens depends only on how much farther one source is than the other, measured in wavelengths. The experiment therefore turns a length far too small to see, the wavelength of light, into a stripe width that can be read with a ruler.

## Setup and result

Monochromatic light of wavelength $\lambda$ (in metres) falls on an opaque sheet with two long slits $S_1$ and $S_2$, whose centres are a distance $d$ apart. A screen stands parallel to the sheet at a distance $L \gg d$. A point $P$ on the screen has coordinate $x$, measured from the point opposite the middle of the slits, in the direction perpendicular to them. Call $r_1$ and $r_2$ the distances from the slits to $P$, and $\theta$ the angle at which $P$ is seen from the midpoint, so $\tan\theta = x/L$.

If the slits are very narrow, equally wide and lit in phase, the intensity on the screen (in $\mathrm{W/m^2}$) is

$$
I(x) = 4I_1\cos^2\left(\frac{\pi d x}{\lambda L}\right),
$$

where $I_1$ is the intensity one slit would give alone. Bright fringes sit where the path difference is a whole number of wavelengths, $d\sin\theta = m\lambda$ with $m = 0, \pm1, \pm2, \dots$ (the **order** of the fringe), and dark ones where it is a whole number plus a half. Near the centre neighbouring bright fringes are separated by

$$
\Delta x = \frac{\lambda L}{d}.
$$

## Derivation

**The two waves.** By the [Huygens-Fresnel principle](huygens-fresnel-principle.md), each illuminated slit sends out secondary waves. A long narrow slit is a line of wavelets in step along its length, and all of it acts together as one source with a definite phase. With $k = 2\pi/\lambda$, the complex amplitudes that arrive at $P$ are $A_1e^{ikr_1}$ and $A_2e^{ikr_2}$, apart from a constant factor common to both, where $A_1$ and $A_2$ are positive because the slits are lit in phase. They vary slowly with position; the phases do not.

**The path difference.** Put the slits at $x = +d/2$ and $x = -d/2$. Pythagoras gives

$$
r_1^2 = L^2 + \left(x - \tfrac d2\right)^2,\qquad r_2^2 = L^2 + \left(x + \tfrac d2\right)^2 .
$$

Subtracting, the squares cancel and $r_2^2 - r_1^2 = 2xd$ exactly. Since $r_2^2 - r_1^2 = (r_2 - r_1)(r_2 + r_1)$,

$$
r_2 - r_1 = \frac{2xd}{r_1 + r_2}.
$$

For $d \ll L$ the sum $r_1 + r_2$ is very close to $2\sqrt{L^2 + x^2}$, and $x/\sqrt{L^2 + x^2} = \sin\theta$, so $r_2 - r_1 \approx d\sin\theta$. If in addition $|x| \ll L$, this becomes $xd/L$.

**The intensity.** Intensity is proportional to the squared modulus of the total amplitude. Write $\delta = k(r_2 - r_1)$ for the phase difference, and take out the common factor $e^{ikr_1}$, which has modulus one:

$$
|A_1 + A_2e^{i\delta}|^2 = \left(A_1 + A_2e^{i\delta}\right)\left(A_1 + A_2e^{-i\delta}\right) = A_1^2 + A_2^2 + 2A_1A_2\cos\delta .
$$

In terms of the intensities $I_1$ and $I_2$ of each slit alone,

$$
I = I_1 + I_2 + 2\sqrt{I_1I_2}\,\cos\delta .
$$

The first two terms are what two torches would give. The third is the **interference term**. For $I_1 = I_2$ the sum is $2I_1(1 + \cos\delta) = 4I_1\cos^2(\delta/2)$, and with $\delta/2 = \pi d x/(\lambda L)$ this is the result quoted above. The cosine squared repeats when its argument grows by $\pi$, that is when $x$ grows by $\lambda L/d$: the fringe spacing.

## Contrast of the fringes

The **visibility** measures how strongly the fringes stand out:

$$
V = \frac{I_\text{max} - I_\text{min}}{I_\text{max} + I_\text{min}} = \frac{2\sqrt{I_1I_2}}{I_1 + I_2}.
$$

It is 1 for equal slits, when the minima are perfectly dark. It is less sensitive to inequality than one might guess: if one slit gives half the *amplitude* of the other, $I_2 = I_1/4$, the visibility is still $2\times0.5/1.25 = 0.8$.

The formula assumes that the phase difference between the slits stays fixed. Two separate lamps emit wave trains with unrelated phases which change many millions of times a second, so $\cos\delta$ averages to zero, $I = I_1 + I_2$, and no fringes appear. Young's solution was to make both waves come from *one* source, so that every random jump of phase happens in both slits at once.

The source must also be small. Suppose it is a strip of width $w$ at a distance $D$ in front of the slits. A source point displaced sideways by $s$ reaches the slits with an extra path difference $sd/D$, by the same geometry as above, so its whole pattern is displaced. Points at opposite edges of the strip give patterns displaced by a complete fringe when $wd/D = \lambda$. The bright fringes of one part then fill the dark fringes of another and the contrast vanishes. Clear fringes need

$$
w \ll \frac{\lambda D}{d}.
$$

This is the first glimpse of *spatial coherence*.

![Left, the geometry, not to scale: two slits a distance d apart send waves to the point P; the lower path is longer by about d sin θ. Right, the computed intensity on a screen 1 m from slits 0.5 mm apart, in light of 600 nm. Solid: equal slits, with maxima at four times the intensity of one slit and dark minima. Dashed: the lower slit gives half the amplitude, so the minima are no longer dark. Dotted: two independent sources of equal strength, with no fringes](../../../figures/optics/wave-optics/double-slit-geometry-and-fringes.svg)

## Worked examples

**Fringe spacing.** Orange light with $\lambda = 600\unit{nm}$ passes through slits $d = 0.50\unit{mm}$ apart, and the screen is at $L = 1.0\unit{m}$. Then

$$
\Delta x = \frac{600\times10^{-9}\times1.0}{0.50\times10^{-3}}\unit{m} = 1.2\times10^{-3}\unit{m} = 1.2\unit{mm}.
$$

The separation of the slits is about 830 wavelengths, and the screen magnifies the wavelength by $L/d = 2000$. At $x = 0.30\unit{mm}$, a quarter of a fringe from the centre, $\delta = \pi/2$ and $I = 4I_1\cos^2(\pi/4) = 2I_1$, half the maximum.

**Measuring a wavelength.** In practice one measures across many fringes. If ten spacings of the same apparatus cover $10.6\unit{mm}$, then $\Delta x = 1.06\unit{mm}$ and $\lambda = d\,\Delta x/L = 530\unit{nm}$, which is green.

**A film over one slit.** Cover $S_1$ with a transparent film of thickness $t = 10\unit{\mu m}$ and refractive index $n = 1.50$. Inside the film the light covers $nt$ of optical path instead of $t$, so the wave from $S_1$ is delayed by $(n-1)t = 5.0\unit{\mu m}$, or $8.33$ wavelengths of $600\unit{nm}$. To compensate, the zero-order fringe moves $8.33$ fringes, or $10\unit{mm}$, towards the covered slit. A tiny optical delay has become a visible shift, the working idea of every interferometer.

## Checks

- **Dimensions.** $\lambda L/d$ is a length times a length over a length. The argument $\pi dx/(\lambda L)$ is a pure number.
- **Energy.** The average of $4I_1\cos^2(\delta/2)$ over a fringe is $2I_1$, the same as without interference. The light missing from the dark fringes is in the bright ones.
- **Slits brought together.** As $d \to 0$ the spacing grows without limit and the screen has uniform intensity $4I_1$: two slits side by side act as one of double width and double amplitude.
- **Limit of no fringes.** If $d < \lambda$ the equation $d\sin\theta = \pm\lambda$ has no solution, and only the central maximum exists.
- **Size of the approximation.** For the first example at $x = 10\unit{mm}$, replacing the exact $r_2 - r_1$ by $xd/L$ changes the phase by only $0.003\unit{rad}$.

## Common mistakes

- **Adding intensities.** Coherent waves add as amplitudes. Two equal slits give $4I_1$ at a maximum, not $2I_1$.
- **Swapping the trends.** Moving the slits *closer* spreads the fringes *apart*.
- **Expecting equal spacing at all angles.** The maxima are evenly spaced in $\sin\theta$. They are evenly spaced in $x$ only near the axis.
- **Forgetting the slit width.** Real slits of width $a$ give a pattern whose fringes fade away from the centre, because $I_1$ itself varies with angle over the scale $\lambda/a$. The formula with constant $I_1$ holds for $a \ll d$ and close to the centre.
- **Using white light and expecting many fringes.** Each colour has its own spacing. All agree at $m = 0$, which is white; a few coloured fringes follow, then the colours overlap and wash out.

## From Young to single photons

Thomas Young described interference of light in lectures to the Royal Society between 1800 and 1803; in one demonstration he split a thin beam of sunlight with the edge of a card. His own account mentions two slits, although it is unclear how much of that version he carried out. The result was strong evidence for the wave theory.

Fringes also appear when the light is so faint that photons arrive essentially one at a time, as G. I. Taylor showed with very weak light in 1909, and Claus Jönsson obtained them with electrons in 1961. Each particle is recorded at one point, and the fringes emerge from the accumulated points. If a detector registers which slit was used, the fringes disappear. The wave calculation on this page gives the correct pattern, but in quantum mechanics the quantity that interferes is a probability amplitude.

## Connections

The page applies the [Huygens-Fresnel principle](huygens-fresnel-principle.md) to the simplest obstacle that shows interference, using [superposition of waves](../../mechanics/mechanical-waves/superposition-of-waves.md). *Thin-film interference* and the *Michelson interferometer* use the same two-beam formula, but divide a wave by partial reflection instead of by two openings. *Fraunhofer diffraction* supplies the envelope due to the slit width, *diffraction gratings* extend two slits to thousands, and *spatial coherence* makes the visibility into a measure of the source.
