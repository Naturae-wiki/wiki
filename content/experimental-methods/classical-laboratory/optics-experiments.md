---
id: experimental-methods/classical-laboratory/optics-experiments
title: Optics experiments
summary: Typical laboratory measurements in optics such as refraction, interference and diffraction.
prerequisites: []
tags: [laboratory, measurement, refraction, lenses, interference, diffraction, grating, uncertainty]
aliases: [esperienze di laboratorio di ottica, misura dell'indice di rifrazione, reticolo di diffrazione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: "Refractive index"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Refractive_index"
    license: "CC-BY-SA-4.0"
    note: "Definition n = c/v; indices at 589 nm of water (1.333), window glass (1.52), flint glass (1.69) and air (1.000293)."
  - title: "Minimum deviation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Minimum_deviation"
    license: "CC-BY-SA-4.0"
    note: "At minimum deviation the ray crosses the prism symmetrically (equal refraction angles); example n = 1.5, A = 60 degrees."
  - title: "Double-slit experiment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Double-slit_experiment"
    license: "CC-BY-SA-4.0"
    note: "Young's work on interference, 1801 to 1803; far-field geometry; fringe spacing example (0.5 mm, 0.6 µm, 1 m gives 1.2 mm)."
  - title: "Helium–neon laser"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Helium%E2%80%93neon_laser"
    license: "CC-BY-SA-4.0"
    note: "Red He-Ne line at 632.8 nm in air; typical output 0.5 to 50 mW."
---

Optics is the friendliest laboratory subject for the eye and one of the most demanding for the hands. Light can be seen, a laser beam can be followed across a room, and the patterns of interference are beautiful. But the quantities measured are either angles, which must be read to a fraction of a degree, or lengths of the order of the wavelength of light, half a micrometre, which no ruler can reach. The classic experiments of a first course answer the second problem with a trick: interference and diffraction turn a wavelength into a pattern of fringes millimetres or centimetres apart, which a ruler can measure. The other experiments, refraction through a block or a prism and the focal length of a lens, are exercises in measuring angles and distances well and in choosing a method whose errors cancel.

## Refraction

When light passes from one transparent medium into another it bends, following Snell's law,

$$
n_1\sin\theta_1=n_2\sin\theta_2 ,
$$

where the angles are measured from the normal to the surface and $n=c/v$ is the refractive index, the ratio of the speed of light in vacuum to that in the medium. The law follows from [Fermat's principle](../../optics/geometrical-optics/fermats-principle.md): light takes a path along which the travel time is stationary. Air has $n=1.000293$ at $0^\circ\mathrm{C}$ and atmospheric pressure, so for most purposes $n_\text{air}=1$; window glass has about $1.52$, water $1.333$, both for yellow light of $589\unit{nm}$.

**Glass block.** A narrow beam, from a laser or a ray box, enters a rectangular block at an angle of incidence $i$; the refracted ray is traced by marking where it leaves, and its angle $r$ inside the glass is measured with a protractor. A plot of $\sin i$ against $\sin r$ for several angles is a straight line through the origin with slope $n$. Each angle can be read to perhaps half a degree, which limits $n$ to a couple of percent.

**Prism at minimum deviation.** A prism of apex angle $A$ on a spectrometer table deviates a beam by an angle $D$ that depends on the angle of incidence and passes through a minimum, $D_\text{min}$, when the ray crosses the prism symmetrically: the angle of incidence equals the angle of emergence, and the ray inside is parallel to the base. In that case each internal angle of refraction is $r=A/2$, because the two internal angles add up to the apex angle. Each face then deviates the ray by $i-r$, so $D_\text{min}=2i-A$ and $i=(A+D_\text{min})/2$. Snell's law at either face gives

$$
n=\frac{\sin\bigl(\tfrac12(A+D_\text{min})\bigr)}{\sin\bigl(\tfrac12A\bigr)} .
$$

The minimum is easy to find, because the image of the slit moves, stops and turns back as the table is rotated, and a spectrometer's vernier reads angles to a minute of arc or so. That makes this method far more precise than the glass block, and it measures $n$ separately for each colour.

## Lenses

A thin converging lens of focal length $f$ forms a real image of an object at distance $u$ at a distance $v$ on the other side, with $1/u+1/v=1/f$ (both distances positive for a real object and a real image). Measuring $u$ and $v$ for several object distances and plotting $1/v$ against $1/u$ gives a straight line of slope $-1$ whose intercepts are both $1/f$.

The difficulty is that the "position of the lens" is not well defined for a thick lens in a holder. **Bessel's method** avoids it. With object and screen a fixed distance $D$ apart, there are two lens positions that give a sharp image, because the lens equation is symmetric in $u$ and $v$: if $(u,v)$ works, so does $(v,u)$. Call $d$ the distance between the two positions. Then $u+v=D$ and $v-u=d$, so $u=(D-d)/2$, $v=(D+d)/2$, and

$$
\frac1f=\frac1u+\frac1v=\frac{u+v}{uv}=\frac{4D}{D^2-d^2}\quad\Longrightarrow\quad f=\frac{D^2-d^2}{4D}.
$$

Only $D$ and the displacement $d$ are measured, and a constant error in where the lens's centre is taken to be cancels in $d$. Two positions exist only if $D\ge4f$.

## Interference and diffraction

**Two slits.** Light from a single source falls on two narrow slits a distance $d$ apart, and a screen a distance $L\gg d$ away shows bright and dark bands. Thomas Young presented interference of light as evidence that it is a wave in work of 1801 to 1803, although whether he actually used two slits is debated. Waves from the two slits reach a point at angle $\theta$ with a path difference $d\sin\theta$, and they add in phase, by the [superposition of waves](../../mechanics/mechanical-waves/superposition-of-waves.md), when that difference is a whole number of wavelengths, $d\sin\theta=m\lambda$. For small angles $\sin\theta\approx\tan\theta=y/L$, so bright fringes appear at $y_m=m\lambda L/d$, equally spaced by

$$
\Delta y=\frac{\lambda L}{d}.
$$

Measuring $d$ with a travelling microscope and $L$ and $\Delta y$ with a ruler gives $\lambda$. Because each slit has a width $a$, the fringes sit under a broader pattern, the diffraction of a single slit, which is zero where $a\sin\theta=m\lambda$ ($m\ne0$); fringes that fall on those zeros are missing (figure).

![Intensity on a screen 1.50 m from two slits 0.25 mm apart and 0.05 mm wide, lit by 632.8 nm He-Ne light: fringes 3.80 mm apart under the single-slit envelope, whose zeros at 19.0 mm remove the fifth-order fringes](../../../figures/experimental-methods/classical-laboratory/double-slit-fringes.svg)

**Diffraction grating.** A grating has many equally spaced slits, a spacing $d$ apart. The same condition $d\sin\theta=m\lambda$ now gives sharp bright lines at large angles, measured with a spectrometer, and no small-angle approximation is needed. The more slits $N$ the beam covers, the sharper each line: two wavelengths $\Delta\lambda$ apart are resolved in order $m$ when $\lambda/\Delta\lambda\lesssim mN$. Since $|\sin\theta|\le1$, the highest order visible is the largest whole $m$ below $d/\lambda$.

## Worked examples

**Snell's law.** A beam at $i=45.0^\circ$ gives $r=27.7^\circ$ in a glass block: $n=\sin45.0^\circ/\sin27.7^\circ\approx1.52$. An error of $0.5^\circ$ in $r$ changes $n$ by $n\,\delta r/\tan r\approx1.52\times0.0087/0.525\approx0.025$, so $n=1.52\pm0.03$.

**Prism.** For an equilateral prism, $A=60.0^\circ$, of glass with $n=1.52$, the deviation is smallest, $D_\text{min}\approx38.9^\circ$, at an angle of incidence of $49.5^\circ$. Conversely a measured $D_\text{min}=38.9^\circ$ gives $n=\sin49.45^\circ/\sin30^\circ\approx1.520$, and an error of $0.1^\circ$ in $D_\text{min}$ changes $n$ by only $0.0011$, twenty times better than the glass block.

**Bessel's method.** With object and screen $1.000\unit{m}$ apart, the two sharp positions are $0.400\unit{m}$ apart, so $f=(1.000^2-0.400^2)/(4\times1.000)=0.210\unit{m}$.

**Young's fringes.** He-Ne light of $632.8\unit{nm}$ passes through slits $0.25\unit{mm}$ apart onto a screen $1.50\unit{m}$ away: $\Delta y=632.8\times10^{-9}\times1.50/0.25\times10^{-3}\approx3.80\unit{mm}$. Measuring across ten fringe spacings is better than one: if ten spacings span $38.0\unit{mm}$, $\lambda=3.80\times10^{-3}\times0.25\times10^{-3}/1.50\approx633\unit{nm}$. With slit width $0.05\unit{mm}$, the envelope's first zero is at $\lambda L/a\approx19.0\unit{mm}$, five fringe spacings out, because $d/a=5$.

**Grating.** A grating of 600 lines per millimetre has $d=1.667\unit{\mu m}$. The He-Ne line appears in first order at $\theta=\arcsin(0.6328/1.667)\approx22.3^\circ$ and in second order at $49.4^\circ$; there is no third order, since $3\lambda>d$. If the beam covers $10\unit{mm}$ of the grating, $N=6000$, and in first order lines about $589/6000\approx0.1\unit{nm}$ apart can be separated near $589\unit{nm}$.

## Checks

- **Dimensions.** $\lambda L/d$ is a length; $(D^2-d^2)/(4D)$ is a length; $n$ is a ratio of sines, dimensionless.
- **Limits.** For $n_1=n_2$ Snell's law gives no bending. For $n\to1$ the prism formula gives $D_\text{min}\to0$. In Bessel's method, $D=4f$ gives $d=0$: the two positions merge at $u=v=2f$. Shrinking the slit width $a\to0$ makes the envelope flat, and all fringes equally bright.
- **Small angles.** At the fifth fringe of the example, $y/L\approx0.013$, and $\tan\theta$ and $\sin\theta$ differ by less than $0.01\%$, so the small-angle formula is safe; for a grating at $22^\circ$ it is not.

## Common mistakes

- **Measuring angles from the surface** instead of from the normal.
- **Counting fringes wrongly:** ten spacings lie between eleven bright fringes.
- **Using the small-angle formula for a grating,** where angles of tens of degrees are normal.
- **Confusing the slit width with the slit separation:** $d$ sets the fringe spacing, $a$ the envelope.
- **Judging focus by eye only once.** Approaching the sharp image from both sides and averaging reduces the error of the lens experiments.
- **Laser safety.** The beam, or a reflection of it from a glass surface, must never enter the eye.

## Connections

These experiments rest on [Fermat's principle](../../optics/geometrical-optics/fermats-principle.md), from which Snell's law and the lens equation follow, and on the [superposition](../../mechanics/mechanical-waves/superposition-of-waves.md) of [harmonic waves](../../mechanics/mechanical-waves/harmonic-waves.md), which explains interference and diffraction for light as for sound or waves on a string. Their data are treated as in the *Mechanics experiments* and in the [electromagnetism experiments](electromagnetism-experiments.md): linearize, fit, average over many fringes or many readings, and separate random from systematic errors. The grating spectrometer built here is the instrument that, pointed at a gas discharge lamp, reveals the line spectra of atoms.
