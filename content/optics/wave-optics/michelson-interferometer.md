---
id: optics/wave-optics/michelson-interferometer
title: Michelson interferometer
summary: An amplitude-splitting interferometer measuring path differences and coherence.
prerequisites: [optics/wave-optics/youngs-double-slit]
tags: [optics, interferometry, interference, coherence, beam-splitter, michelson-morley]
aliases: [interferometro di Michelson]
references:
  - title: Michelson interferometer
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Michelson_interferometer
    license: CC-BY-SA-4.0
    note: Checked the layout, compensating plate, circular and straight fringes, white light and sodium fringes fading, Fourier spectroscopy, 4 km LIGO arms.
  - title: Michelson–Morley experiment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Michelson%E2%80%93Morley_experiment
    license: CC-BY-SA-4.0
    note: Checked 1887, effective arm 11 m, wavelength about 500 nm, expected shift 0.44 fringe, observed at most 0.02, and the 1881 trial in Potsdam.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Send a beam of light onto a half-silvered mirror, so that half of it goes one way and half another. Let each half travel to a mirror, come back, and join the other half again. If the two round trips have the same length, the two waves arrive in step. Move one of the mirrors by a quarter of a wavelength, about $150\unit{nm}$, and its light has half a wavelength more to travel. The waves arrive out of step and the output goes dark. The Michelson interferometer turns a displacement that no ruler could show into the difference between bright and dark.

In [Young's experiment](youngs-double-slit.md) the path difference was fixed by the geometry of two slits, and it varied from point to point on a screen. Here it is a length under the experimenter's control, and can be anything from zero to kilometres. This makes two kinds of measurement possible. With light of known wavelength, counting fringes measures *lengths*. With known displacements, watching how the fringes fade measures the *light*: its spectrum and its coherence.

## Layout and result

![Left: light from the source is divided at the beam splitter; one half (solid) goes to the mirror M1 and back, the other (dashed) to the mirror M2 and back, and both reach the detector. Outgoing and returning beams are drawn slightly apart. Right: the computed output, as a fraction of the input, when M1 is displaced from equal arms. The laser line gives fringes of constant contrast; the band of white light gives only a few, centred on equal arms.](../../../figures/optics/wave-optics/michelson-layout-and-interferogram.svg)

The mirrors are at distances $L_1$ and $L_2$ from the beam splitter (in metres). Call $\ell = L_1 - L_2$ the difference between the arms. Each arm is travelled twice, so in vacuum or air the path difference between the beams is

$$
\Delta = 2\ell .
$$

For a parallel beam of wavelength $\lambda$ and intensity $I_0$ (in $\mathrm{W/m^2}$), an ideal splitter that divides the power equally, and perfect mirrors, the intensity at the detector is

$$
I = \frac{I_0}{2}\left(1 + \cos\frac{4\pi\ell}{\lambda}\right) = I_0\cos^2\frac{2\pi\ell}{\lambda} .
$$

One full fringe, from bright to bright, corresponds to a mirror displacement of $\lambda/2$. If the mirror moves by $s$ while $N$ fringes pass, then

$$
s = \frac{N\lambda}{2} .
$$

## Derivation

An equal splitter sends half the power each way, so it multiplies the amplitude by $1/\sqrt2$ both in reflection and in transmission. Follow the two beams to the detector. The first is reflected by the splitter, returns from $M_1$ and is *transmitted*. The second is transmitted, returns from $M_2$ and is *reflected*. Each has met the splitter twice, once in each way, so each arrives with amplitude $E_0/2$, where $E_0$ is the incident amplitude. Each beam alone would give the intensity $I_1 = I_2 = I_0/4$.

The first beam has travelled $\Delta = 2\ell$ farther, which gives the phase difference $\delta = 2\pi\Delta/\lambda = 4\pi\ell/\lambda$. The two-beam formula of Young's experiment then gives

$$
I = I_1 + I_2 + 2\sqrt{I_1I_2}\cos\delta = \frac{I_0}{4} + \frac{I_0}{4} + \frac{I_0}{2}\cos\delta = \frac{I_0}{2}(1 + \cos\delta) .
$$

**Where the light goes when the detector is dark.** The mirrors absorb nothing, so the light must leave somewhere else. The beams also recombine on the way back to the source, and there the intensity is what is missing:

$$
I_\text{back} = I_0 - I = \frac{I_0}{2}(1 - \cos\delta) .
$$

The two outputs are complementary: when one is bright, the other is dark. It follows that the splitter must give the two beams different phase shifts in the two outputs, by a total of $\pi$. How this $\pi$ is shared depends on the coating of the splitter. The formulas above assume that the two beams receive the same shift on the way to the detector. In a real instrument $\delta$ contains an extra constant, and equal arms may give a dark fringe rather than a bright one. The fringe *count* is not affected.

## Rings and stripes

Seen from the detector, the splitter forms an image of $M_2$ close to $M_1$. The light seems to be reflected by two parallel surfaces a distance $|\ell|$ apart, exactly as by an air film. With an extended source, light also arrives at an angle $\theta$ to the axis. The extra path is then the one found for a film in *thin-film interference*,

$$
\Delta = 2\ell\cos\theta .
$$

It depends only on $\theta$, so directions of equal phase form cones about the axis, and the pattern is a set of **circular fringes**. As $\ell$ is reduced, the ring of a given order $m$ needs a larger $\cos\theta$ to keep $2\ell\cos\theta = m\lambda$, so it shrinks and vanishes at the centre. One ring disappears for every $\lambda/2$ of displacement. If one mirror is slightly tilted and $\ell$ is nearly zero, the equivalent film is a wedge and the fringes are nearly **straight and parallel**.

## What fading fringes reveal

A real source emits a range of wavelengths. Different wavelengths do not interfere steadily with one another, so their fringe patterns add as intensities. At $\ell = 0$ they all agree. As $\ell$ grows, their maxima drift apart and the visibility $V = (I_\text{max} - I_\text{min})/(I_\text{max} + I_\text{min})$ falls.

Take the simplest case, two lines of equal strength with wavelengths $\lambda_1 < \lambda_2$, each carrying half of the input. Adding the outputs,

$$
I = \frac{I_0}{4}\left[2 + \cos\frac{2\pi\Delta}{\lambda_1} + \cos\frac{2\pi\Delta}{\lambda_2}\right] .
$$

The identity $\cos a + \cos b = 2\cos\frac{a+b}{2}\cos\frac{a-b}{2}$ turns this into

$$
I = \frac{I_0}{2}\left[1 + \cos\left(\pi\Delta\left(\tfrac1{\lambda_1} - \tfrac1{\lambda_2}\right)\right)\cos\left(\pi\Delta\left(\tfrac1{\lambda_1} + \tfrac1{\lambda_2}\right)\right)\right] .
$$

The second cosine gives the rapid fringes. The first varies slowly, and its modulus is the visibility. It vanishes when its argument is $\pi/2$, at $\Delta = \lambda_1\lambda_2/[2(\lambda_2 - \lambda_1)]$, and from there on at every further increase of $\lambda_1\lambda_2/(\lambda_2 - \lambda_1)$.

For a continuous band of width $\Delta\lambda$ around $\lambda$, the fringes never come back at full strength. They fade once the path difference exceeds roughly

$$
\ell_c \sim \frac{\lambda^2}{\Delta\lambda} ,
$$

the **coherence length**; the time $\tau_c = \ell_c/c$ is the coherence time. The interferometer compares the wave with a copy of itself delayed by $\tau = \Delta/c$, and fringes exist only while the wave still resembles its copy. More generally, the complete record of the output against $\Delta$ contains a cosine for every wavelength present, and a [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) recovers the spectrum. That is the working principle of Fourier-transform spectrometers.

## Worked examples

**Counting fringes.** With a helium-neon laser, $\lambda = 632.8\unit{nm}$, a mirror is moved until $100$ fringes have passed. The displacement is $s = 100\times632.8/2\unit{nm} = 31.64\unit{\mu m}$. Reading the position within a fringe to one tenth gives an uncertainty of about $30\unit{nm}$.

**Refractive index of a gas.** An evacuated cell of length $h = 5.00\unit{cm}$ stands in one arm. Air is let in slowly and $43$ fringes pass. The light crosses the cell twice, so the optical path grows by $2(n-1)h = 43\lambda$, and

$$
n - 1 = \frac{43\times632.8\times10^{-9}}{2\times0.0500} = 2.7\times10^{-4} .
$$

**The sodium doublet.** Sodium light has two strong lines at $589.0$ and $589.6\unit{nm}$. Then $\lambda_1\lambda_2/(\lambda_2-\lambda_1) = 0.579\unit{mm}$. The fringes first disappear at $\Delta = 0.289\unit{mm}$, about $490$ fringes from equal arms. They then return, and vanish again each time the mirror moves another $0.289\unit{mm}$. A splitting of one part in a thousand is measured with a screw and a naked eye. The two lines are not really equally strong: a thin sodium vapour emits the $589.0\unit{nm}$ line twice as strongly as the other. The visibility then falls to $(2-1)/(2+1) = 1/3$ instead of zero, but the minima are at the same places.

**White light.** For a band $100\unit{nm}$ wide around $550\unit{nm}$, $\ell_c \sim 550^2/100\unit{nm} \approx 3\unit{\mu m}$. Only a few fringes are visible, as in the figure. This is hard to find but useful, because it marks the position of equal arms without ambiguity.

## The Michelson-Morley experiment

Suppose light had speed $c$ only relative to a medium, the ether, through which the Earth moves at speed $v$, and let both arms have length $L$. Along the motion, the round trip would take

$$
t_\parallel = \frac{L}{c-v} + \frac{L}{c+v} = \frac{2L}{c}\,\frac{1}{1 - v^2/c^2} \approx \frac{2L}{c}\left(1 + \frac{v^2}{c^2}\right) .
$$

Across it, the light would have to aim slightly upstream, with a speed $\sqrt{c^2 - v^2}$ across the motion, so

$$
t_\perp = \frac{2L}{\sqrt{c^2 - v^2}} \approx \frac{2L}{c}\left(1 + \frac{v^2}{2c^2}\right) .
$$

The path difference would be $c(t_\parallel - t_\perp) \approx Lv^2/c^2$. Turning the apparatus by $90^\circ$ exchanges the arms and reverses the sign, so the pattern should shift by $N = 2Lv^2/(\lambda c^2)$ fringes. In 1887 Michelson and Morley used repeated reflections to reach $L \approx 11\unit{m}$. With $\lambda \approx 500\unit{nm}$ and the orbital speed $v = 30\unit{km/s}$, for which $v/c = 10^{-4}$, the prediction is $N = 0.44$. The shift they saw was at most about $0.02$. The result is explained by special relativity, in which the speed of light is the same in every inertial frame.

## Checks

- **Dimensions.** $4\pi\ell/\lambda$ is a ratio of lengths. $\lambda^2/\Delta\lambda$ is a length.
- **Energy.** $I + I_\text{back} = I_0$ for every $\ell$.
- **Equal arms.** At $\ell = 0$ the output does not depend on $\lambda$: every colour agrees.
- **One line only.** If $\lambda_1 = \lambda_2$, the slow cosine is always $1$ and the contrast never fades.

## Common mistakes and limits

- **Forgetting the double passage.** One fringe is $\lambda/2$ of mirror travel, not $\lambda$. For a gas cell the factor is $2(n-1)h$.
- **Ignoring the glass.** If the splitter is coated on one face of a plate, one beam crosses the plate three times and the other once. Since $n$ depends on wavelength, no mirror position compensates for all colours. An identical uncoated plate in the arm of the beam that crosses only once, the *compensator*, restores the balance. It is essential for white light and unnecessary for a laser.
- **Reading a direction from the count.** The intensity alone does not tell whether the arm grew or shrank. A second signal shifted by a quarter of a fringe is needed.
- **Thinking that fading fringes mean less light.** The average output is always $I_0/2$. Only the contrast is lost.

## Connections

The interferometer uses the two-beam formula of [Young's double-slit experiment](youngs-double-slit.md) with amplitude division. *Temporal coherence* turns the fading of the fringes into a precise measure of the light, and *spatial coherence* is its counterpart for two points of the wavefront. The gravitational-wave detectors of LIGO are Michelson interferometers with arms $4\unit{km}$ long, in which each arm is also a *Fabry-Perot* cavity.
