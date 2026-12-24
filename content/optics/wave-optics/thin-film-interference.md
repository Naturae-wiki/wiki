---
id: optics/wave-optics/thin-film-interference
title: Thin-film interference
summary: Interference between waves reflected from the two surfaces of a thin film, as in soap bubbles and coatings.
prerequisites: [optics/wave-optics/youngs-double-slit]
tags: [optics, interference, thin-films, anti-reflective-coating, phase-shift, wave-optics]
aliases: [interferenza su lamine sottili, interferenza da film sottili, lamine sottili]
references:
  - title: Thin-film interference
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Thin-film_interference
    license: CC-BY-SA-4.0
    note: Checked the half-cycle phase rule on reflection, which surfaces give it for soap, oil on water and coated glass, and the resulting bright and dark conditions in words.
  - title: Anti-reflective coating
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Anti-reflective_coating
    license: CC-BY-SA-4.0
    note: Checked the quarter-wave layer, the ideal index 1.23 for crown glass, index 1.38 of magnesium fluoride, reflectance 4% bare and about 1% coated, and the shift to shorter wavelengths on tilting.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A soap bubble is made of colourless water, yet it shimmers with green, magenta and gold. The colours come from its thickness. Light falling on the film is reflected twice, once at the front surface and once at the back, and the two reflected waves travel on together. The second has made a detour through the film, so it arrives late. For some wavelengths the delay puts the two waves in step and the film reflects strongly; for others it puts them out of step and the film hardly reflects at all. White light therefore comes back with some colours missing, and which ones are missing depends on a thickness of a few hundred nanometres.

This is the same two-wave interference as in [Young's double-slit experiment](youngs-double-slit.md), obtained in another way. Young's slits take two different parts of a wavefront. A film takes one wave and divides its *amplitude* between two reflections. The picture to keep in mind is two nearly equal mirrors, one just behind the other. Two questions decide everything: how much later is the second wave, and did either wave get turned upside down when it was reflected?

## The two contributions to the phase

Take a flat film of thickness $d$ and refractive index $n$. The light comes from a medium of index $n_1$, and behind the film is a medium of index $n_2$. The vacuum wavelength is $\lambda_0$, the angle of incidence is $\theta_1$ and the angle of refraction inside the film is $\theta_2$, both measured from the normal.

**The detour.** The wave reflected at the back surface lags by the optical path difference

$$
\Delta = 2nd\cos\theta_2 ,
$$

a length in metres, which gives a phase difference $2\pi\Delta/\lambda_0$ in radians.

**The reflections.** At normal incidence, a wave going from index $n_a$ to index $n_b$ is reflected with an amplitude multiplied by

$$
r_{ab} = \frac{n_a - n_b}{n_a + n_b} .
$$

If $n_b > n_a$, this number is negative: the reflected field is reversed, which is a phase shift of $\pi$, or half a wavelength. If $n_b < n_a$, there is no shift. It is the optical version of a pulse on a string, which returns [inverted from a heavier string and upright from a lighter one](../../mechanics/mechanical-waves/reflection-and-transmission-of-waves.md).

What matters is whether the two reflections differ. The rules for the *reflected* light, with $m$ an integer, are:

| Reversed reflections | Example | Bright | Dark |
|---|---|---|---|
| one of the two | soap film in air; oil on water | $\Delta = (m + \tfrac12)\lambda_0$ | $\Delta = m\lambda_0$ |
| none or both | coating of low index on glass | $\Delta = m\lambda_0$ | $\Delta = (m + \tfrac12)\lambda_0$ |

## Deriving the path difference

![Left: a ray meets a film at 45 degrees; ray 1 (solid) is reflected at A, ray 2 (dashed) goes through B and leaves at C, parallel to ray 1. CD is perpendicular to both rays, so beyond it they travel equal paths. Right: the percentage of light reflected at normal incidence by a soap film 300 nm thick (solid), by bare glass (dotted) and by glass with a quarter-wave layer of index 1.38 (dashed).](../../../figures/optics/wave-optics/thin-film-rays-and-reflectance.svg)

In the figure, the incident ray splits at $A$. Ray 1 is reflected there. Ray 2 enters the film, is reflected at $B$ and leaves at $C$. Draw from $C$ the perpendicular to ray 1, meeting it at $D$. The segment $CD$ is part of a wavefront of the outgoing light, so from there on the two rays have equal paths. The difference is what happened before:

$$
\Delta = n\,(AB + BC) - n_1\,AD .
$$

The triangle below $A$ gives $AB = BC = d/\cos\theta_2$, and the horizontal distance is $AC = 2d\tan\theta_2$. In the right triangle $ADC$, the angle at $C$ equals $\theta_1$, so $AD = AC\sin\theta_1 = 2d\tan\theta_2\sin\theta_1$. Then

$$
\Delta = \frac{2nd}{\cos\theta_2} - 2d\tan\theta_2\;n_1\sin\theta_1 .
$$

Snell's law, $n_1\sin\theta_1 = n\sin\theta_2$, turns the last factor into $n\sin\theta_2$:

$$
\Delta = \frac{2nd}{\cos\theta_2}\left(1 - \sin^2\theta_2\right) = 2nd\cos\theta_2 .
$$

The path difference is largest at normal incidence and *decreases* as the film is tilted. That is surprising at first, since the path inside the film gets longer, but the head start $AD$ of ray 1 grows faster.

## How much light is reflected

Let the incident amplitude be $E_0$, and let $r_1$ and $r_2$ be the reflection factors of the front and back surfaces. If both are small, the light that crosses the front surface has almost the full amplitude, and light reflected three or more times inside can be ignored. The reflected amplitude is then $E_0(r_1 + r_2e^{i\delta})$ with $\delta = 2\pi\Delta/\lambda_0$, where waves are written as $e^{i(kz - \omega t)}$, so that a longer path is a positive phase. The reflected fraction of the power, the **reflectance**, is

$$
R = |r_1 + r_2e^{i\delta}|^2 = r_1^2 + r_2^2 + 2r_1r_2\cos\delta .
$$

**Same medium on both sides.** For a soap film $r_2 = -r_1$, so

$$
R = 2r_1^2(1 - \cos\delta) = 4r_1^2\sin^2\frac{\delta}{2} ,
$$

zero when $\Delta = m\lambda_0$ and four times the reflectance of a single surface halfway between, as in the table.

**Anti-reflection coating.** On glass with a layer of intermediate index, $r_1$ and $r_2$ are both negative. The reflections cancel if $\cos\delta = -1$ and $r_1 = r_2$. The thinnest layer satisfying the first condition at normal incidence has $2nd = \lambda_0/2$, so

$$
d = \frac{\lambda_0}{4n} ,
$$

a quarter of the wavelength inside the layer. The second condition reads $(n_1 - n)(n + n_2) = (n - n_2)(n_1 + n)$. Multiplying out, the terms $n_1n$ and $-nn_2$ appear on both sides and cancel, leaving $n_1n_2 - n^2 = n^2 - n_1n_2$, that is

$$
n = \sqrt{n_1n_2} .
$$

## Worked examples

**A soap film.** A film with $n = 1.33$ and $d = 300\unit{nm}$ is seen in air at normal incidence. The path difference is $\Delta = 2\times1.33\times300 = 798\unit{nm}$. Only the front reflection is reversed, so the bright wavelengths are

$$
\lambda_0 = \frac{\Delta}{m + \frac12} = 1596,\ 532,\ 319\unit{nm},\dots
$$

Only $532\unit{nm}$ is visible: the film looks green. The dark ones are $798$ and $399\unit{nm}$, at the two edges of the visible range. A single surface has $r_1 = -0.142$ and reflects $2.0\,\%$; at $532\unit{nm}$ the formula gives $4\times2.0 = 8.0\,\%$. Including all internal reflections lowers this to $7.7\,\%$, so two waves are a good approximation.

Viewed at $\theta_1 = 45^\circ$, the same film has $\sin\theta_2 = 0.707/1.33$, so $\theta_2 = 32.1^\circ$ and $\cos\theta_2 = 0.847$. The bright wavelength becomes $532\times0.847 = 451\unit{nm}$, blue. This is why a bubble changes colour with the viewing angle.

**A coated lens.** Magnesium fluoride has $n = 1.38$. To suppress reflection at $550\unit{nm}$ on glass with $n_2 = 1.52$, the layer needs $d = 550/(4\times1.38) = 99.6\unit{nm}$. The factors are $r_1 = -0.160$ and $r_2 = -0.048$, which do not match, because the ideal index would be $\sqrt{1.52} = 1.23$. The reflections cancel only partly: $R = (0.160 - 0.048)^2 = 1.2\,\%$, against $4.3\,\%$ for bare glass. The gain adds up: with ten bare surfaces in a row, a fraction $0.957^{10} = 65\,\%$ of the light gets through, and with ten coated ones about $88\,\%$.

**An air wedge.** Two glass plates touch along one edge and are held apart by a $50\unit{\mu m}$ wire at the other end, $10\unit{cm}$ away. The film is now the air between them. Neighbouring dark fringes differ by $\lambda_0$ in $\Delta = 2d$, so by $\lambda_0/2$ in thickness. The wedge angle is $\alpha = 50\unit{\mu m}/10\unit{cm} = 5.0\times10^{-4}\unit{rad}$, and in yellow light of $589\unit{nm}$ the fringes are $\lambda_0/(2\alpha) = 0.59\unit{mm}$ apart, about $170$ across the plate. Each fringe is a contour line of equal thickness, which makes this a sensitive test of flatness: a bump half a wavelength high shifts the pattern by a whole fringe.

## Checks and limiting cases

- **Dimensions.** $\Delta$ is a pure number times a length, and $\delta = 2\pi\Delta/\lambda_0$ is a pure number, as a phase must be.
- **Vanishing film.** As $d \to 0$ a soap film gives $R \to 0$ at every wavelength. With no film there is no reflection. This is why a draining soap film turns black at the top just before it breaks. A film $20\unit{nm}$ thick already reflects only $9\,\%$ of its maximum at $550\unit{nm}$.
- **Vanishing coating.** For the coated glass, $d \to 0$ gives $R = (r_1 + r_2)^2 = 4.3\,\%$, in agreement with bare glass to this accuracy.
- **Energy.** Nothing absorbs light here, so what is missing from the reflection is transmitted. The transmitted light shows the complementary colours, much paler, because it varies only between about $92$ and $100\,\%$.

## Common mistakes and limits

- **Forgetting the reversal.** Using "$\Delta = m\lambda_0$ is bright" for a soap film swaps bright and dark. Count the reversed reflections first.
- **Using the vacuum wavelength for the detour.** The film contains $2d$ divided by $\lambda_0/n$ wavelengths. The factor $n$ belongs in $\Delta$.
- **Using $\theta_1$ in the cosine.** The angle in $2nd\cos\theta_2$ is the one inside the film.
- **Thinking the coating absorbs the reflected light.** It redirects the energy into the transmitted beam.
- **Expecting colours from thick films.** A window pane is thousands of wavelengths thick. Neighbouring wavelengths then alternate between bright and dark so quickly that the eye sees only the average. The colours need a film no thicker than a few wavelengths.
- **Applying the sign rule at any angle.** The rule for $r_{ab}$ was stated at normal incidence. At large angles the reflected amplitudes depend on the polarization, and one of them changes sign.

The two-wave formula also assumes weakly reflecting surfaces. If they are silvered, light bounces many times and all the reflections count.

## Connections

This page applies the [superposition of waves](../../mechanics/mechanical-waves/superposition-of-waves.md) and the two-beam formula of [Young's double slit](youngs-double-slit.md) to two reflections. The next step is the *Fabry-Perot interferometer*, a film with strongly reflecting surfaces, where the sum over all the reflections turns the gentle $\sin^2$ curve into very sharp peaks. The *Michelson interferometer* also divides the amplitude, but separates the two beams so that their path difference can be varied at will; it behaves like an air film of adjustable thickness. Why thick films lose their colours is made precise by *temporal coherence*.
