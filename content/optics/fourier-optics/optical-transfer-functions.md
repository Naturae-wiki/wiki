---
id: optics/fourier-optics/optical-transfer-functions
title: Transfer functions
summary: Describing optical systems as linear filters through impulse response and transfer functions in the Fourier domain.
prerequisites: [optics/fourier-optics/scalar-diffraction-theory]
tags: [optics, fourier-optics, impulse-response, optical-transfer-function, modulation-transfer-function, spatial-frequency]
aliases: [funzioni di trasferimento, funzione di trasferimento ottica, funzione di trasferimento della modulazione]
references:
  - title: Optical transfer function
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Optical_transfer_function
    license: CC-BY-SA-4.0
    note: Checked the OTF as transform of the point spread function and autocorrelation of the pupil, MTF and phase, zero contrast beyond a cutoff, contrast inversion, and gradual variation across the field.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

How good is a lens? One number, such as "it separates points two micrometres apart", says little. A lens may show fine details, but so faintly that they are useless. Sound engineers have the same problem with a loudspeaker, and they solve it with a curve: they play pure tones of all pitches and record how strongly each comes out. The optical version of a pure tone is a grating of sinusoidal stripes. Photograph stripes of every fineness and measure the contrast in each picture. The curve of contrast against fineness is the **transfer function** of the lens.

It works because an optical system is, to a good approximation, *linear*: the image of two things together is the sum of their images. Then stripes go in and stripes come out, with the same period, only weaker and perhaps displaced. Since every scene is a sum of stripes, the curve predicts the picture of anything. [Scalar diffraction theory](scalar-diffraction-theory.md) has already met one such curve, the function $H$ of empty space.

## Linear, shift-invariant systems

Let $g_\text{in}(x)$ be the input of a system and $g_\text{out}(x)$ its output. For an image, $x$ is measured in the image plane, in metres, and the input is the ideal geometrical image, already magnified and inverted. We write one coordinate; with two, every integral becomes double. Assume that the system is

- **linear**: a sum of inputs gives the sum of the outputs;
- **shift-invariant**: if the input is displaced, the output is displaced by as much and does not change shape.

Describe the input as a set of points, $g_\text{in}(x) = \int g_\text{in}(\xi)\,\delta(x-\xi)\,\dd\xi$. Let $h(x)$ be the output for a single point at the origin, the **impulse response**. By shift invariance a point at $\xi$ gives $h(x-\xi)$, and by linearity

$$
g_\text{out}(x) = \int g_\text{in}(\xi)\,h(x-\xi)\,\dd\xi .
$$

This is a [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md). Take the Fourier transform of both sides, $G(f) = \int g(x)\,e^{-2\pi ifx}\,\dd x$, with $f$ the spatial frequency in cycles per metre:

$$
G_\text{out}(f) = H(f)\,G_\text{in}(f), \qquad H(f) = \int h(x)\,e^{-2\pi ifx}\,\dd x .
$$

$H$ is the **transfer function**. A pure wave $e^{2\pi ifx}$ comes out as $H(f)\,e^{2\pi ifx}$: the modulus of $H$ changes its strength and the phase of $H$ displaces it. No new frequency is created.

What is $g$, though? It must be the quantity that adds. In optics there are two answers.

## Coherent light: the field adds

If all points of the object keep a fixed phase relation, as in laser light, the complex amplitudes $U$ add. Then $g = U$, and $H$ is the **coherent transfer function**.

For a lens it can be read off the aperture. Let $P(X)$ be the **pupil function**: 1 inside the exit pupil, 0 outside, or $e^{i\varphi(X)}$ inside if aberrations add a phase. A point object fills the pupil with a wave that converges on the image plane, at distance $s'$. In the image plane the field near the focus is the Fraunhofer pattern of the pupil:

$$
h(x) \propto \int P(X)\,e^{-2\pi iXx/(\lambda s')}\,\dd X .
$$

(We drop a phase factor quadratic in $x$, which is nearly constant over the small patch $h$.) So $h$ is a Fourier transform of $P$, and transforming again returns $P$ itself, reversed and with a change of scale:

$$
H(f) = P(-\lambda s'f) .
$$

For a circular pupil of diameter $D$ without aberrations, $H = 1$ up to the frequency

$$
f_c = \frac{D}{2\lambda s'} ,
$$

and zero beyond. A coherent system passes everything perfectly, then nothing. The reason is geometrical. Stripes of frequency $f$ in the image are made by light that crosses the pupil at the height $\lambda s'f$ from the axis. If the pupil does not reach that far, the light is stopped and the stripes are missing.

## Incoherent light: the intensity adds

Most scenes are lit by lamps or by the Sun, or they glow. The phases of different points vary independently and rapidly. When $|U_\text{out}|^2$ is averaged over time, the products of fields from different points average to zero, and only the squares remain:

$$
I_\text{out}(x) = \int I_\text{in}(\xi)\,|h(x-\xi)|^2\,\dd\xi .
$$

The system is linear in the *intensity*, with impulse response $|h|^2$, the **point spread function**. Its transform, divided by its value at $f = 0$, is the **optical transfer function** (OTF):

$$
\mathcal H(f) = \frac{\int|h|^2\,e^{-2\pi ifx}\,\dd x}{\int|h|^2\,\dd x} .
$$

To connect it with $H$, write $h(x) = \int H(f_1)\,e^{2\pi if_1x}\,\dd f_1$ and the corresponding conjugate for $h^*$, with $f_2$. Then

$$
\int|h|^2e^{-2\pi ifx}\,\dd x = \iint H(f_1)H^*(f_2)\left[\int e^{2\pi i(f_1-f_2-f)x}\,\dd x\right]\dd f_1\,\dd f_2 .
$$

The bracket is $\delta(f_1-f_2-f)$, so $f_1 = f_2+f$, and

$$
\mathcal H(f) = \frac{\int H(f_2+f)\,H^*(f_2)\,\dd f_2}{\int|H(f_2)|^2\,\dd f_2} .
$$

The OTF is the *autocorrelation* of the pupil. Without aberrations it is simply the area common to the pupil and a copy of it shifted by $\lambda s'f$, divided by the area of the pupil.

**Contrast.** Take an object $I_\text{in} = 1 + m\cos(2\pi fx)$ with contrast $m \le 1$. Write the cosine as two exponentials. Since $|h|^2$ is real, $\mathcal H(-f) = \mathcal H^*(f)$, and with $\mathcal H = |\mathcal H|e^{i\phi}$

$$
I_\text{out} \propto 1 + m\,|\mathcal H(f)|\cos(2\pi fx + \phi) .
$$

The modulus $|\mathcal H|$ is the ratio of the contrasts in the image and in the object, the **modulation transfer function** (MTF). The phase $\phi$ displaces the stripes.

**Circular pupil.** Two circles of radius $a = D/2$ whose centres are $d$ apart have in common the area $2a^2\arccos(d/2a) - \tfrac d2\sqrt{4a^2-d^2}$. With $d = \lambda s'f$ and $q = f/f_\text{max}$,

$$
\mathcal H = \frac2\pi\left[\arccos q - q\sqrt{1-q^2}\,\right], \qquad f_\text{max} = \frac{D}{\lambda s'} = 2f_c .
$$

![Left, top: without aberrations, the optical transfer function is the overlap of the pupil with a shifted copy. Left, bottom: a grating and its image in the band where a defocused lens reverses the contrast, with dark stripes in place of bright ones. Right: transfer functions of a circular pupil. For coherent light the function acts on the field and falls suddenly at half the maximum frequency. For incoherent light it acts on the intensity and falls gradually. One wavelength of defocus at the edge of the pupil (dashed) destroys most of the contrast; the dot marks the grating on the left.](../../../figures/optics/fourier-optics/pupil-overlap-and-transfer-functions.svg)

## Aberrations and false detail

With a phase $\varphi(X)$ in the pupil the overlap integral contains $e^{i[\varphi(X_1)-\varphi(X_2)]}$, whose average has modulus at most 1. So aberrations can only *lower* the MTF, never raise it above that of the same pupil without defects.

**Defocus**, for a slit pupil, can be integrated. Let the wavefront error be $w$ wavelengths at the edge, $\varphi = 2\pi wv^2$ with $v = X/a$ from $-1$ to $1$. Centre the overlap at $v = 0$, with the two pupils displaced by $\pm q$. The phase difference is $2\pi w[(v+q)^2-(v-q)^2] = 8\pi wqv$, and the overlap goes from $-(1-q)$ to $1-q$:

$$
\mathcal H = \frac12\int_{-(1-q)}^{1-q}e^{8\pi iwqv}\,\dd v = \frac{\sin[8\pi wq(1-q)]}{8\pi wq} .
$$

For $w > \tfrac12$ this becomes negative at some frequencies. A negative OTF is a phase $\phi = \pi$: bright and dark stripes change places. The image shows a crisp pattern that is wrong. A blurred lens is not only a lens with less detail.

## Worked examples

**A camera lens at $f/8$.** For a distant scene $s'/D \approx 8$. At $\lambda = 550\unit{nm}$, $f_\text{max} = 1/(550\times10^{-6}\times8) = 227$ cycles per millimetre. The perfect lens transmits $72\%$ of the contrast at $50$ cycles/mm, $46\%$ at $100$ and $23\%$ at $150$.

**Adding the sensor.** A square pixel of width $p$ averages the intensity over its width: another convolution, with transfer function $\sin(\pi pf)/(\pi pf)$. For $p = 4.0\unit{\mu m}$ it is $0.76$ at $100$ cycles/mm. The two processes follow one another, both linear in intensity, so the functions *multiply*: $0.46\times0.76 = 0.35$. If the pixels touch one another, they sample 250 times per millimetre and can represent at most $125$ cycles/mm without error, where the combined contrast is $0.21$.

**A small focusing error.** Moving the sensor by $\delta z$ from the focus gives at the edge of the pupil the error $\delta z\,D^2/(8s'^2)$. At $f/8$ one wavelength corresponds to $\delta z = 8\times64\times0.55\unit{\mu m} = 0.28\unit{mm}$. The curve in the figure shows the damage: at $0.3f_\text{max}$, $68$ cycles/mm, the contrast goes from $0.62$ to $-0.07$.

**Rayleigh's criterion.** Two points at the distance $1.22\,\lambda s'/D$ correspond to the frequency $q = 1/1.22 = 0.82$, where the perfect MTF is $0.09$. The criterion marks details that survive with only a tenth of their contrast.

## Checks

- **Zero frequency.** $\mathcal H(0) = 1$: a uniform scene gives a uniform image.
- **Bound.** $|h|^2 \ge 0$, so $|\int|h|^2e^{-2\pi ifx}\dd x| \le \int|h|^2\dd x$ and the MTF never exceeds 1.
- **Large aperture.** For $D \to \infty$, $\mathcal H \to 1$ at every fixed $f$, and the image is perfect, as in geometrical optics.
- **Dimensions.** $D/(\lambda s')$ is an inverse length.

## Common mistakes and limits

- **Concluding that incoherent light resolves twice as much.** $f_\text{max} = 2f_c$, but one refers to intensity and the other to field. The intensity of a coherent image, $|U|^2$, also contains frequencies up to $2f_c$. The comparison depends on the object.
- **Multiplying the MTFs of lenses inside one objective.** The rule holds for steps that are independent and linear in intensity, such as lens, sensor and motion blur. Inside an objective the *phases* add, and one lens may correct another.
- **Taking a transfer function for the whole field.** Aberrations change from the centre to the corners. Shift invariance holds in patches, each with its own curve.
- **Neglecting partial coherence.** In a microscope with a condenser neither limit is exact, and the image is not a linear function of either $U$ or $I$ of the object.
- **Forgetting non-linearity.** Film and image processing respond non-linearly, and then no transfer function exists in the strict sense.

## Connections

The page extends the filter $H$ of [scalar diffraction theory](scalar-diffraction-theory.md) from empty space to lenses and detectors. *Image formation* uses both transfer functions to explain what a microscope shows and how a filter in the Fourier plane alters it. *Resolving power* looks at the same limit through two points instead of stripes.
