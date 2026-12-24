---
id: optics/fourier-optics/holography
title: Holography
summary: Recording the amplitude and phase of a wave by interference with a reference beam, then reconstructing it.
prerequisites: [optics/fourier-optics/image-formation, optics/wave-optics/youngs-double-slit]
tags: [optics, fourier-optics, holography, interference, wavefront-reconstruction, zone-plate]
aliases: [olografia, ologramma, ricostruzione del fronte d'onda]
references:
  - title: "Holography"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Holography"
    license: "CC-BY-SA-4.0"
    note: "Gabor's invention (1948) in search of better image resolution; Leith and Upatnieks's holograms of 1962; fringe spacing set by the beam angle and the wavelength."
  - title: "Physics of optical holography"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Physics_of_optical_holography"
    license: "CC-BY-SA-4.0"
    note: "Transmittance linear in intensity, conjugate beam at about twice the angle, point-source hologram as a zone plate acting as a lens, 6% limit for amplitude holograms."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Stand at a window and move your head. Near things slide in front of distant ones, and you see round their edges. All this is contained in the light that crosses the pane. If the pane could memorise that light and give it back later, with the garden gone, you would still see the garden, in depth, by looking *through* the glass. A photograph taken there without a lens would not do it. It records how bright the light is at each point and loses its phase, and the phase says where the light is going.

A hologram keeps the phase by a trick. Add to the light a second, simple wave, the **reference**. Where the two are in step the plate is brightly lit, where they are out of step it is dark. The position of these microscopic fringes stores the phase, their contrast stores the amplitude. The developed plate is an intricate grating, and when it is lit by the same reference it diffracts light into a copy of the original wave. Dennis Gabor proposed the idea in the late 1940s, hoping to improve electron microscopes. It flourished in the 1960s, when lasers supplied light coherent enough, and Emmett Leith and Juris Upatnieks introduced the oblique reference beam used below.

## Recording and reconstruction

All waves are monochromatic, of wavelength $\lambda$, and treated as scalars with the factor $e^{-i\omega t}$. On the plate, the plane $z = 0$, the object wave has the complex amplitude $O(x)$ and the reference $R(x)$. We write one transverse coordinate. Take the reference to be a plane wave of constant amplitude $R_0$ that arrives at the angle $\theta_R$ to the normal:

$$
R(x) = R_0e^{2\pi i\alpha x}, \qquad \alpha = \frac{\sin\theta_R}\lambda .
$$

The plate responds to intensity:

$$
I = |R+O|^2 = R_0^2 + |O|^2 + R^*O + RO^* .
$$

The third term contains $O$ itself, not only its modulus. If $O = |O|e^{i\varphi}$, the last two terms are

$$
2R_0|O|\cos[\varphi(x) - 2\pi\alpha x] .
$$

These are fringes of period $1/\alpha$, as in [Young's experiment](../wave-optics/youngs-double-slit.md) with two beams, displaced from place to place by the phase $\varphi$.

After development the plate transmits the field in a proportion $t(x)$. Assume that it responds linearly around the mean exposure, $t = t_0 + \beta I$, with $t_0$ and $\beta$ constants. This is reasonable if the reference is stronger than the object wave, so that $I$ varies moderately about $R_0^2$. Put the plate back and light it with the reference alone. Just behind it the field is

$$
tR = \underbrace{(t_0+\beta R_0^2)R}_{\text{reference}} + \underbrace{\beta|O|^2R}_{\text{halo}} + \underbrace{\beta R_0^2\,O}_{\text{object wave}} + \underbrace{\beta R^2O^*}_{\text{conjugate wave}} .
$$

The third term is the original wave times a constant. A wave with the same field on a plane has the same field everywhere beyond it, because propagation is determined by the field on the plane. An eye behind the plate cannot distinguish this wave from the one the object sent. It sees the object where it was, on the far side of the plate: a **virtual image**, with its depth and its parallax. The sign of $\beta$, negative for an ordinary negative, only changes the total phase and is invisible.

## Separating the beams

Gabor's first holograms had the reference along the same axis as the object, and all four terms arrived together at the eye. An oblique reference sends them in different directions.

Let the object wave contain only the spatial frequencies $|f_x| \le B$, that is directions within $\sin\theta \le \lambda B$ of the normal. Multiplying by $R$ displaces a spectrum by $\alpha$. So the four terms occupy these bands:

| Term | Centre | Half-width |
|---|---|---|
| reference | $\alpha$ | $0$ |
| halo $\lvert O\rvert^2R$ | $\alpha$ | $2B$ |
| object wave $O$ | $0$ | $B$ |
| conjugate $R^2O^*$ | $2\alpha$ | $B$ |

The halo has twice the width because $|O|^2 = OO^*$ is a product, so its spectrum is the autocorrelation of that of $O$. The object wave ends at $B$ and the halo begins at $\alpha-2B$. They do not overlap if

$$
\alpha \ge 3B, \qquad \sin\theta_R \ge 3\sin\theta_\text{max} ,
$$

with $\sin\theta_\text{max} = \lambda B$. The condition is sufficient. If the object wave is much weaker than the reference the halo is faint, and a smaller angle, little more than $\alpha = B$, may do.

![Top left: the plate receives light from an object point (solid) and an oblique plane reference wave (long dashes). Top right: the developed hologram, lit by the reference alone, sends out three beams. One seems to come from the point where the object was, one continues the reference, and the conjugate one (short dashes) converges to a real image. Bottom: average spectrum of the outgoing light for a diffuse object of half-width B, with the reference at 3B. The faint halo just touches the object wave; heights are not to scale.](../../../figures/optics/fourier-optics/hologram-recording-and-reconstruction.svg)

**What the conjugate wave does.** Changing $O$ into $O^*$ reverses all the phases, and a diverging wave becomes a converging one. With a perpendicular reference it would form a **real image** on the viewer's side of the plate, a mirror image of the object in the plane of the plate. The oblique reference also deflects it. This image is *pseudoscopic*: points that were nearer to the plate are again nearer to the plate, but now the viewer is on the other side, and relief is inverted.

## The hologram of a point is a lens

Let the object be one point at the distance $z_0$ from the plate, and the reference a plane wave along the axis, $R = R_0$. In the Fresnel approximation the object wave on the plate is $O = a\,e^{i\pi\rho^2/(\lambda z_0)}$, with $\rho$ the distance from the axis, $a$ taken as real, and constant phases omitted. Then

$$
I = R_0^2 + a^2 + 2R_0a\cos\frac{\pi\rho^2}{\lambda z_0} .
$$

It is a pattern of concentric rings, bright at $\rho_n = \sqrt{2n\lambda z_0}$, finer and finer towards the outside. The cosine is the sum of $e^{\pm i\pi\rho^2/(\lambda z_0)}$. Compare them with the factor $e^{-i\pi\rho^2/(\lambda f)}$ of a [lens](image-formation.md): the hologram acts at once as a diverging lens with $f = -z_0$, a converging one with $f = +z_0$, and a clear plate. The diverging part makes the virtual image and the converging part the real one. A hologram of a scene is a superposition of such ring patterns, one for each point.

**A different wavelength.** Read the plate with light of wavelength $\lambda'$. The rings are the same, so $\pi\rho^2/(\lambda z_0) = \pi\rho^2/(\lambda'z')$, and the image appears at

$$
z' = z_0\,\frac\lambda{\lambda'} .
$$

With plane waves along the axis for both steps, transverse sizes are unchanged. Depth and width are scaled differently, so the scene is distorted.

## Worked examples

**A plate for a helium-neon laser.** Let $\lambda = 633\unit{nm}$ and $\theta_R = 30^\circ$. Then $\alpha = 0.5/\lambda = 790$ fringes per millimetre, of period $1.27\unit{\mu m}$. Full separation requires $\sin\theta_\text{max} \le 0.5/3$, an object seen within $9.6^\circ$ of the normal. The finest fringes, made by the object rays on the far side from the reference, have the frequency $\alpha + B = 1053$ per millimetre. The emulsion must resolve details below a micrometre, far more than an ordinary photographic film needs.

**A camera instead of a plate.** A sensor with pixels $3.5\unit{\mu m}$ apart needs at least two per fringe, so at most $143$ fringes per millimetre. The angle between the two waves must stay below $\arcsin[\lambda/(2\times3.5\unit{\mu m})] = 5.2^\circ$. In *digital holography* the last step is done by a computer, which multiplies the recorded $I$ by $R$, selects the band around zero in its [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md), and propagates the field numerically to any distance. A test with a random object wave and $\alpha = 3B$ returns $O$ to the precision of the computer.

**Changing colour.** A hologram of a point at $200\unit{mm}$, recorded at $633\unit{nm}$ and read at $532\unit{nm}$, gives the image at $200\times633/532 = 238\unit{mm}$.

**A steady hand.** During the exposure an object recedes at constant speed from the plate, by a total $\delta$, lit and seen along the same line. The path changes by $2\delta$ and the phase by $\Delta\varphi = 4\pi\delta/\lambda$. The average of a cosine whose phase drifts evenly by $\Delta\varphi$ has its contrast reduced by $\sin(\Delta\varphi/2)/(\Delta\varphi/2)$. For $\delta = \lambda/8 = 79\unit{nm}$ this is $0.90$, for $\lambda/4$ it is $0.64$, and for $\lambda/2$ there are no fringes. This is why holograms are made on vibration-damped tables, or with pulses of nanoseconds.

## How much light goes into the image

Consider a thin plate with a sinusoidal pattern $t = \tfrac12+\tfrac12\cos(2\pi\alpha x)$, the strongest possible without gain, since $t$ must stay between 0 and 1. Its first-order term is $\tfrac14e^{\pm2\pi i\alpha x}$, so at most $1/16 = 6.25\%$ of the light goes into the image. If the plate changes instead only the *phase*, $t = e^{i\phi_m\cos(2\pi\alpha x)}$, the first order has the amplitude $J_1(\phi_m)$, a Bessel function. Its largest square, at $\phi_m = 1.84\unit{rad}$, is $33.9\%$. This is why holograms are often bleached, to turn absorption into a change of index.

A plate much thicker than the fringe period behaves as a stack of partial mirrors and may be more efficient still. If the reference comes from the side opposite to the object, the fringes are layers nearly parallel to the surface, $\lambda/(2n)$ apart: $211\unit{nm}$ in a gelatin with $n = 1.5$. Such a *reflection hologram* reflects mainly the colour that fits its layers, and can be viewed with an ordinary small white lamp.

## Checks and limiting cases

- **Dimensions.** $\alpha$ and $B$ are inverse lengths, $\rho^2/(\lambda z_0)$ is a pure number.
- **No object.** With $O = 0$ the plate is uniform and only the reference comes out.
- **No reference.** With $R = 0$ only $|O|^2$ is recorded: a photograph without a lens, with no phase.
- **Object plane wave.** If $O$ is a plane wave at the angle $\theta_O$, the fringes have the period $\lambda/|\sin\theta_R-\sin\theta_O|$, and the hologram is a grating that turns one direction into the other.

## Common mistakes and limits

- **Looking for the picture on the plate.** Under a microscope one sees irregular fringes. The image exists in the light, not in the emulsion.
- **Thinking that a broken hologram is half a picture.** If the object is diffuse, light from each of its points reaches the whole plate, so each fragment shows the entire scene, through a smaller window and with less resolution. At $z = 200\unit{mm}$ the detail is about $\lambda z/D$: $2.5\unit{\mu m}$ for a plate of $D = 50\unit{mm}$, $25\unit{\mu m}$ for a fragment of $5\unit{mm}$.
- **Neglecting coherence.** The fringes exist only if the path difference between object and reference light is shorter than the coherence length of the source. For a laser with several modes across $1.5\unit{GHz}$ this is roughly $c/(1.5\unit{GHz}) = 20\unit{cm}$.
- **Calling every three-dimensional picture a hologram.** Many stage "holograms" are reflections of a flat screen in a sheet of glass.
- **Forgetting the assumptions.** Real plates are not exactly linear, which adds weak higher-order images, and polarization is ignored: the two waves must have a common component of the electric field to interfere.

## Connections

The recording is the interference of [Young's experiment](../wave-optics/youngs-double-slit.md), and the separation of the beams uses the spatial frequencies of [image formation](image-formation.md). *Temporal coherence* explains the limit on path differences. *Diffraction gratings* are the simplest holograms, and many precision gratings are in fact made by recording the fringes of two laser beams.
