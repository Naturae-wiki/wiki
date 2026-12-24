---
id: optics/fourier-optics/image-formation
title: Image formation
summary: Coherent and incoherent imaging as filtering of spatial frequencies, and the role of the lens as a Fourier transformer.
prerequisites: [optics/fourier-optics/optical-transfer-functions, optics/geometrical-optics/mirrors-and-lenses]
tags: [optics, fourier-optics, imaging, spatial-filtering, abbe-theory, phase-contrast]
aliases: [formazione delle immagini, teoria di Abbe della formazione dell'immagine, ottica di Fourier delle lenti]
references:
  - title: "Fourier optics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fourier_optics"
    license: "CC-BY-SA-4.0"
    note: "Fourier transform of an object in the front focal plane formed in the back focal plane; 4f system; mask in the spectrum plane acting as the transfer function."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Shine a laser through a piece of fine mesh and place a lens behind it. In the focal plane of the lens there is no picture of the mesh, only a neat array of bright dots. Farther on the dots spread, overlap, and the mesh appears, sharp and upside down. The light has passed through a stage in which the picture was sorted into its ingredients: each dot collects one set of stripes that the mesh contains, and the image is made by the dots interfering with one another.

This is Ernst Abbe's view of the microscope. An image is formed in two steps, analysis and synthesis. In the first the lens separates the stripes, or *spatial frequencies*, of the object; in the second they are added again. It explains why a finite lens loses detail, since some dots miss it. It also suggests an experiment. If the ingredients are laid out side by side in a plane, one can reach in with a small piece of black paper and remove some of them.

## What a thin lens does to a wave

Use a monochromatic scalar field of wavelength $\lambda$ with the factor $e^{-i\omega t}$, and $k = 2\pi/\lambda$. All angles are assumed small, so that the Fresnel approximation of [scalar diffraction theory](scalar-diffraction-theory.md) holds. Here $f$ is the focal length, in metres, and spatial frequencies are written $f_x$, in cycles per metre. We write one transverse coordinate and add the second at the end.

A lens of glass, of index $n$ in air, is thickest on the axis. At a distance $x$ from it the thickness is

$$
\Delta(x) = \Delta_0 - \frac{x^2}2\left(\frac1{R_1}-\frac1{R_2}\right) ,
$$

each surface being replaced by a parabola, with the signs of [mirrors and lenses](../geometrical-optics/mirrors-and-lenses.md). If the lens is thin, a ray leaves it at the height at which it entered, and only the phase changes. The phase is $k[n\Delta + (\Delta_0-\Delta)]$, that is a constant plus $k(n-1)\Delta$. With the lensmaker's equation $(n-1)(1/R_1-1/R_2) = 1/f$, the field is multiplied by

$$
t_\text{lens}(x) = \exp\left(-\frac{ikx^2}{2f}\right) = \exp\left(-\frac{i\pi x^2}{\lambda f}\right) ,
$$

apart from a constant phase. A converging lens delays the centre more than the edge.

**The lens equation again.** Let an object point at height $y$ stand at a distance $s$ before the lens. At the point $X$ of the lens its Fresnel wave has the phase $\pi(X-y)^2/(\lambda s)$, and the step from $X$ to a point $x$ of a screen at a distance $s'$ adds $\pi(x-X)^2/(\lambda s')$. Together with the lens, the terms in $X^2$ are

$$
\frac{\pi X^2}\lambda\left(\frac1s+\frac1{s'}-\frac1f\right) .
$$

They vanish when $1/s+1/s' = 1/f$. What is left is linear in $X$, $-2\pi X(y/s+x/s')/\lambda$. All parts of the lens then contribute in phase at $x = -(s'/s)\,y$, which is the geometrical image point.

## The lens as a Fourier transformer

Put a transparent object at a distance $d$ in front of the lens and light it with a plane wave along the axis. Let $U_0(x)$ be the field just behind it and $A_0(f_x) = \int U_0(x)\,e^{-2\pi if_xx}\,\dd x$ its spectrum. The claim is that in the back focal plane the field is

$$
U_F(X) = C\,\exp\left[\frac{i\pi X^2}{\lambda f}\left(1-\frac df\right)\right]A_0\!\left(\frac X{\lambda f}\right) ,
$$

with $C$ a constant. The aperture of the lens is supposed large enough to catch all the light.

**Derivation.** Travelling the distance $d$ multiplies the spectrum by $e^{-i\pi\lambda df_x^2}$, up to a constant phase. Call $U_L$ the field that arrives at the lens and $A_L = A_0\,e^{-i\pi\lambda df_x^2}$ its spectrum. The lens multiplies $U_L$ by $t_\text{lens}$, and the Fresnel integral carries it over the distance $f$:

$$
U_F(X) = C\int U_L(\xi)\,e^{-i\pi\xi^2/(\lambda f)}\,e^{i\pi(X-\xi)^2/(\lambda f)}\,\dd\xi .
$$

Expand the square. The term $e^{i\pi\xi^2/(\lambda f)}$ is cancelled exactly by the lens, and

$$
U_F(X) = C\,e^{i\pi X^2/(\lambda f)}\int U_L(\xi)\,e^{-2\pi iX\xi/(\lambda f)}\,\dd\xi = C\,e^{i\pi X^2/(\lambda f)}\,A_L\!\left(\frac X{\lambda f}\right) .
$$

At $f_x = X/(\lambda f)$ the factor from the first stretch is $e^{-i\pi dX^2/(\lambda f^2)}$. Joining the two exponentials gives the claim.

Without a lens, the Fourier transform appears only very far away, as the Fraunhofer pattern. The lens brings infinity to its focal plane. The *intensity* there is $|A_0|^2$ for any $d$. If the object is in the front focal plane, $d = f$, the remaining phase disappears too, and the transform is exact within our approximations. With two transverse dimensions the result is the same, with $C = -i/(\lambda f)$ times a constant phase.

The rule to remember is $X = \lambda f f_x$: fine stripes go far from the axis.

## Two lenses: analysis and synthesis

Place a second lens, for simplicity of equal focal length, a distance $f$ beyond the Fourier plane, and observe a distance $f$ beyond it. This is the **4f system** of the figure. In the Fourier plane insert a mask that multiplies the field by $t(X)$. The second lens performs another transform. With $X = \lambda ff_x$,

$$
U_\text{im}(x) \propto \int A_0\!\left(\frac X{\lambda f}\right)t(X)\,e^{-2\pi ixX/(\lambda f)}\,\dd X \propto \int A_0(f_x)\,t(\lambda ff_x)\,e^{2\pi if_x(-x)}\,\dd f_x .
$$

If $t = 1$ this is the inverse transform evaluated at $-x$, so $U_\text{im}(x) = U_0(-x)$ apart from a phase: an inverted image of the same size. With a mask,

$$
H(f_x) = t(\lambda ff_x) .
$$

The mask *is* the coherent [transfer function](optical-transfer-functions.md). (A pupil without a mask is the special case of a mask that is 1 inside and 0 outside.) If the second focal length is $f_2$ instead of $f$, the image is magnified by $-f_2/f$.

![Top: a system of two equal lenses, each a focal length f from its neighbours. Parallel light diffracted by the grating at the left leaves in several directions, and each direction is collected at one spot of the Fourier plane; the second lens recombines them in an inverted image. Rays from two object points are drawn for the orders +1 (long dashes), 0 (solid) and −1 (short dashes). Bottom: computed image intensity when a mask lets through different orders. The dotted profile is the object. With the central order blocked, the stripes are twice as many.](../../../figures/optics/fourier-optics/four-f-system-and-filtering.svg)

## Worked example: editing a grating

A grating with equal bars and gaps, period $\Lambda = 100\unit{\mu m}$, is lit by a laser of $633\unit{nm}$ in a system with $f = 200\unit{mm}$. Its orders have $f_x = m/\Lambda$, so the spots are at

$$
X_m = \frac{m\lambda f}\Lambda = m\times1.27\unit{mm} ,
$$

far enough apart to be blocked one at a time. Measuring $x$ from the centre of a gap, where the field is 1, the Fourier series of the object is

$$
U_0 = \tfrac12 + \tfrac2\pi\cos\frac{2\pi x}\Lambda - \tfrac2{3\pi}\cos\frac{6\pi x}\Lambda + \dots
$$

- **Only $m = 0$ passes.** The field is $\tfrac12$ everywhere. The grating is invisible, although a quarter of the incident intensity still arrives. One order never makes an image.
- **$m = 0, \pm1$ pass.** $U = \tfrac12 + \tfrac2\pi\cos(2\pi x/\Lambda)$. The period is right, the sharp edges are gone. The peak intensity is $1.29$, higher than in the object.
- **$m = \pm1$ alone pass.** $U = \tfrac2\pi\cos(2\pi x/\Lambda)$ and $|U|^2 = \tfrac2{\pi^2}[1+\cos(4\pi x/\Lambda)]$. The image has a period of $50\unit{\mu m}$, a structure which the object does not have.

The last case is a warning: a microscope shows what the transmitted orders can build, not necessarily what is there.

**Abbe's limit.** An objective accepts light up to an angle $\theta_\text{max}$ from the axis; in air its *numerical aperture* is $\mathrm{NA} = \sin\theta_\text{max}$. With coherent light along the axis, a grating sends its first order to $\sin\theta = \lambda/\Lambda$, and its stripes are seen only if $\Lambda \ge \lambda/\mathrm{NA}$. For $\lambda = 550\unit{nm}$ and $\mathrm{NA} = 0.65$ this is $0.85\unit{\mu m}$. If the light arrives obliquely, at the edge of the aperture, the order 0 passes at one edge and the order $-1$ at the other. Two orders suffice for fringes, and the limit becomes $\lambda/(2\mathrm{NA}) = 0.42\unit{\mu m}$. This is also the cutoff $2f_c$ for incoherent light.

## Seeing transparent things

A living cell in water absorbs almost nothing. It only delays the light, by a phase $\varphi(x)$, and $U_0 = e^{i\varphi}$ has $|U_0|^2 = 1$ everywhere: nothing to see. For a small phase,

$$
U_0 \approx 1 + i\varphi(x) .
$$

The 1 is the undisturbed light, which goes to the central spot; $i\varphi$ is the light scattered by the cell, spread over the rest of the Fourier plane. They are a quarter of a cycle apart, so to first order their interference does not change the intensity. Frits Zernike's remedy was to put on the central spot a small plate that shifts its phase by a quarter of a cycle, $e^{i\pi/2} = i$. If it also reduces the amplitude by a factor $a \le 1$,

$$
|ia + i\varphi|^2 = (a+\varphi)^2 \approx a^2 + 2a\varphi .
$$

Now the intensity is *linear* in the phase. This is **phase contrast**. For $\varphi = 0.10\unit{rad}$ and $a = 0.5$ the cell is brighter than the background by $(0.6/0.5)^2-1 = 44\%$. A shift of $-i$ would make it darker instead. The calculation assumes $\varphi \ll 1$, and cells that cover a small part of the field, so that the average of $U_0$ is close to 1. Computing it without the approximation for cells that cover $5\%$ of the field also gives $44\%$.

Removing the central spot entirely ($a = 0$) gives **dark field**: intensity $\varphi^2$, bright objects on black, but here only $1\%$ of the incident light.

## Coherent or incoherent light

In all these examples the object was lit coherently, so the *fields* of different points add. If the phases at different points of the object vary independently, as when it emits its own light, the *intensities* add and the OTF replaces $H$. The difference shows best with two equal points at the Rayleigh distance, imaged by a circular pupil. Halfway between them each alone gives the amplitude $0.606$, relative to its own maximum.

| Light from the two points | Intensity halfway, relative to that at either point |
|---|---|
| incoherent | $2\times0.606^2 = 0.74$ |
| coherent, in phase | $(2\times0.606)^2 = 1.47$ |
| coherent, opposite phase | $0$ |

Incoherent light gives a dip of $26\%$, coherent light in phase a single blob, and coherent light in opposite phase a perfectly dark line. So neither kind of light is simply "better". Coherent images also show ringing at sharp edges, and speckle on rough surfaces.

## Checks

- **Dimensions.** $X/(\lambda f)$ is an inverse length, as a spatial frequency must be.
- **Uniform object.** $U_0 = 1$ has only $f_x = 0$, and the lens gives one spot on the axis: the focus of a plane wave.
- **Displaced object.** Moving the object by $b$ multiplies $A_0$ by $e^{-2\pi if_xb}$. The spots stay where they are, and only the image moves.
- **Numerical test.** Propagating a slit $0.5\unit{mm}$ wide with softened edges, placed at $d = 0.12\unit{m}$ before a lens of $f = 0.20\unit{m}$, by a discrete Fourier transform reproduces $U_F$, phase included, to better than one part in $10^5$.

## Common mistakes and limits

- **Looking for the Fourier plane at the image.** With a parallel beam it is the focal plane. In general it is the plane where the *source* is imaged.
- **Thinking that part of the Fourier plane is part of the picture.** Each point there receives light from the whole object. Covering half of it does not remove half of the image.
- **Applying the masks to incoherent light.** Then there is no field spectrum of the object to edit; a mask only changes the OTF.
- **Forgetting the approximations.** Angles are small, the lens is thin and has no aberrations. Microscope objectives work at large angles and need a more careful theory, though $\sin\theta = \lambda f_x$ still tells which orders enter.

## Connections

The page joins the wave behind a lens of [mirrors and lenses](../geometrical-optics/mirrors-and-lenses.md) to the filters of [transfer functions](optical-transfer-functions.md). *Holography* records the field itself, phase included, without a lens. *Resolving power* gives the limit in terms of two points, and *spatial coherence* describes the illumination between the two extremes used here.
