---
id: optics/coherence/van-cittert-zernike-theorem
title: Van Cittert-Zernike theorem
summary: The spatial coherence of light from an incoherent source is the Fourier transform of the source intensity.
prerequisites: [optics/coherence/spatial-coherence, optics/fourier-optics/scalar-diffraction-theory]
tags: [optics, coherence, fourier-transform, interferometry, aperture-synthesis, incoherent-source]
aliases: [teorema di Van Cittert-Zernike]
references:
  - title: "Van Cittert–Zernike theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Van_Cittert%E2%80%93Zernike_theorem"
    license: "CC-BY-SA-4.0"
    note: "Fourier transform of the intensity of an incoherent source, assumptions, authors (1934, 1938), use by telescope arrays. Formulas not compared."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A star is a chaos of atoms, each emitting without regard for the others. Yet its light, when it reaches us, is so orderly that two telescopes many metres apart can combine it and see fringes. The page on [spatial coherence](spatial-coherence.md) showed why for a strip and a pair of slits. The Van Cittert-Zernike theorem is the general statement, for a source of any shape and brightness: apart from a phase factor, the degree of coherence between two points depends only on their separation, and as a function of that separation it is the *Fourier transform* of the picture of the source.

The consequence is remarkable. To know what a source looks like it is not necessary to form an image of it. One can measure how the fields at pairs of points are correlated, for many separations, and compute the picture. This is how arrays of radio telescopes see. The theorem carries the names of two Dutch physicists, Pieter Hendrik van Cittert and Frits Zernike, who obtained it in the 1930s.

## Statement

A flat source lies in the plane with coordinates $(\xi,\eta)$, with intensity $I(\xi,\eta)$. The light is observed in a parallel plane at a distance $D$, at two points $P_1 = (x_1,y_1)$ and $P_2 = (x_2,y_2)$. Their separation has the components $\Delta x = x_2-x_1$ and $\Delta y = y_2-y_1$. All lengths are in metres and $\lambda$ is the mean wavelength. Assume that

1. the source is **incoherent**: the fields at different points of it are uncorrelated;
2. the light is **quasi-monochromatic**: the difference between the travel times from any source point to $P_1$ and to $P_2$ is much shorter than the coherence time;
3. the source and the region of observation are small compared with $D$, so that the Fresnel approximation holds;
4. the space between is empty or uniform.

Then the complex degree of coherence $\gamma_{12} = \langle E_1^*E_2\rangle/\sqrt{I_1I_2}$ is

$$
\gamma_{12} = e^{i\psi}\,\frac{\displaystyle\int I(\xi,\eta)\,e^{-2\pi i(\Delta x\,\xi+\Delta y\,\eta)/(\lambda D)}\,\dd\xi\,\dd\eta}{\displaystyle\int I(\xi,\eta)\,\dd\xi\,\dd\eta}, \qquad \psi = \frac{\pi}{\lambda D}\left(x_2^2+y_2^2-x_1^2-y_1^2\right) .
$$

**In angles.** For a distant source, use the angular coordinates $l = \xi/D$ and $m = \eta/D$, in radians, and measure the separation, or **baseline**, in wavelengths: $u = \Delta x/\lambda$, $v = \Delta y/\lambda$. Then, apart from the factor $e^{i\psi}$,

$$
\gamma(u,v) = \frac{\int I(l,m)\,e^{-2\pi i(ul+vm)}\,\dd l\,\dd m}{\int I(l,m)\,\dd l\,\dd m} .
$$

The distance has disappeared. Only the appearance of the source in the sky matters.

## Derivation

Let $U(\xi,\eta)$ be the fluctuating complex amplitude on the source. By [scalar diffraction theory](../fourier-optics/scalar-diffraction-theory.md), in the Fresnel approximation the field at $P_j$ is

$$
E_j = -\frac{i\,e^{ikD}}{\lambda D}\int U(\xi,\eta)\,\exp\left\{\frac{i\pi}{\lambda D}\left[(x_j-\xi)^2+(y_j-\eta)^2\right]\right\}\dd\xi\,\dd\eta .
$$

By assumption 2 the different delays do not matter for the statistical average, so all amplitudes can be taken at the same time. Multiply $E_1^*$ by $E_2$, with integration variables $(\xi,\eta)$ in the first and $(\xi',\eta')$ in the second. The factors in front give $1/(\lambda D)^2$, and

$$
\langle E_1^*E_2\rangle = \frac{1}{(\lambda D)^2}\int\langle U^*(\xi,\eta)\,U(\xi',\eta')\rangle\,e^{i\Phi}\,\dd\xi\,\dd\eta\,\dd\xi'\,\dd\eta' ,
$$

$$
\Phi = \frac{\pi}{\lambda D}\left[(x_2-\xi')^2+(y_2-\eta')^2-(x_1-\xi)^2-(y_1-\eta)^2\right] .
$$

**Incoherence.** The correlation at the source is zero unless the two points coincide:

$$
\langle U^*(\xi,\eta)\,U(\xi',\eta')\rangle = \kappa\,I(\xi,\eta)\,\delta(\xi-\xi')\,\delta(\eta-\eta') .
$$

The constant $\kappa$, an area, is needed because the [delta function](../../analysis/distributions-and-function-spaces/dirac-delta.md) of an area has units $\mathrm{m^{-2}}$. It stands for the tiny region, of the order of $\lambda^2$, over which the field of a real source is correlated. The integrals over $\xi'$ and $\eta'$ can then be done at once: they set $\xi'=\xi$ and $\eta'=\eta$.

**The phase.** Now the terms $\xi^2$ and $\eta^2$ cancel:

$$
\Phi = \frac{\pi}{\lambda D}\left[x_2^2+y_2^2-x_1^2-y_1^2 - 2\xi(x_2-x_1) - 2\eta(y_2-y_1)\right] = \psi - \frac{2\pi}{\lambda D}\left(\Delta x\,\xi+\Delta y\,\eta\right) .
$$

Therefore

$$
\langle E_1^*E_2\rangle = \frac{\kappa}{(\lambda D)^2}\,e^{i\psi}\int I(\xi,\eta)\,e^{-2\pi i(\Delta x\,\xi+\Delta y\,\eta)/(\lambda D)}\,\dd\xi\,\dd\eta .
$$

For $P_1 = P_2$ this gives the intensity, $I_1 = I_2 = \kappa\int I\,\dd\xi\,\dd\eta/(\lambda D)^2$, the same everywhere in this approximation. Dividing, $\kappa$ and $\lambda D$ cancel in front, and the theorem follows.

The cancellation of $\xi^2$ is the heart of the matter. For a single wave, a Fourier transform appears only in the far field, where the quadratic phase is negligible. For the *correlation* of an incoherent source it appears already in the Fresnel region.

**The phase $\psi$** comes from the curvature of the wavefronts. It vanishes for points at equal distances from the axis, as in Young's experiment. It never affects the visibility of the fringes, $|\gamma_{12}|$ for equal beams.

## Reading the transform

The formula has the form of a Fraunhofer pattern: $|\gamma|$ varies with the separation as the *amplitude* diffracted by an opening of the shape of the source, if the transmission of the opening were proportional to $I$. Known results can thus be reused, but nothing is really diffracted.

- **Uniform disc** of angular diameter $\theta_s$. As for the circular opening, with $J_1$ the first-order [Bessel function](../../differential-equations/special-functions/bessel-functions.md) and $B$ the length of the baseline,

$$
|\gamma| = \left|\frac{2J_1(v_B)}{v_B}\right|, \qquad v_B = \frac{\pi\theta_sB}{\lambda} ,
$$

  with the first zero at $B = 1.22\,\lambda/\theta_s$.
- **Two equal points** separated by an angle $\beta$ along the baseline. The transform is the mean of two phase factors, and $|\gamma| = |\cos(\pi\beta B/\lambda)|$. The first zero is at $B = \lambda/(2\beta)$, and coherence *returns* completely at $\lambda/\beta$.
- **Displaced source.** Moving the source by an angle $l_0$ multiplies $\gamma$ by $e^{-2\pi iul_0}$. The position is in the phase, the shape in the modulus and the phase.

![Left: two sources, a uniform disc and a pair of equal points, both 5 milliarcseconds wide. Right: the modulus of the degree of coherence that each produces at a wavelength of 2.2 micrometres, against the distance between the two points of observation. The disc (solid) loses coherence gradually and has its first zero at 111 m; the pair (dashed) has a zero at 45 m and full coherence again at 91 m.](../../../figures/optics/coherence/source-shape-and-coherence.svg)

**Coherence area.** A natural measure is $A_c = \int|\gamma|^2\,\dd(\Delta x)\,\dd(\Delta y)$. By [Parseval's theorem](../../analysis/fourier-analysis-and-transforms/parseval-and-plancherel-theorems.md) with frequencies $\Delta x/(\lambda D)$ and $\Delta y/(\lambda D)$,

$$
A_c = (\lambda D)^2\,\frac{\int I^2\,\dd\xi\,\dd\eta}{\left(\int I\,\dd\xi\,\dd\eta\right)^2} .
$$

For a uniform source of area $A_s$ and *any* shape, the ratio is $1/A_s$, and $A_c = \lambda^2D^2/A_s = \lambda^2/\Omega_s$ with $\Omega_s$ its solid angle. The estimate given for spatial coherence is exact with this definition.

## Worked examples

**A double star.** At $\lambda = 2.2\unit{\mu m}$ the fringes of a star seen with two telescopes disappear when the projected baseline is $45.4\unit{m}$ and are strong again at $91\unit{m}$. A disc could not do this: a disc $5\unit{mas}$ wide would give $|\gamma| = 0.72$ and $0.18$. The star is a pair of nearly equal points, with $\beta = \lambda/(2B) = 2.42\times10^{-8}\unit{rad} = 5.0\unit{mas}$ in the direction of the baseline. If one component had a quarter of the brightness of the other, the minimum would not be zero but $(1-0.25)/(1+0.25) = 0.60$. So the depth of the minimum gives the ratio of brightness.

**A pinhole as a source.** A hole $0.10\unit{mm}$ wide, filled with incoherent light of $600\unit{nm}$, stands $0.50\unit{m}$ away. The coherence vanishes at a separation of $1.22\,\lambda D/(0.10\unit{mm}) = 3.7\unit{mm}$, and it is at least $0.88$ within $0.95\unit{mm}$. The coherence area is $\lambda^2D^2/A_s = 11\unit{mm^2}$.

**A radio array.** Each pair of antennas measures $\gamma$ at one point of the $(u,v)$ plane. As the Earth rotates, the projected baseline changes and traces an arc. With many pairs the plane is partly filled, and an inverse transform gives the picture. The finest detail is about $\lambda/B_\text{max}$: at $21\unit{cm}$, with antennas up to $36\unit{km}$ apart, $1.2''$. This is **aperture synthesis**.

## Checks and limiting cases

- **Dimensions.** $\Delta x\,\xi/(\lambda D)$ is an area over an area, and $ul$ is a pure number.
- **Point source.** If $I \propto \delta(\xi)\delta(\eta)$, $|\gamma| = 1$ for all separations.
- **Same point.** For $\Delta x = \Delta y = 0$, $\gamma = 1$.
- **Strip and slits.** With $\Delta y = 0$, $x_1 = d/2$, $x_2 = -d/2$, we have $\Delta x = -d$ and $\psi = 0$: the integral found for [spatial coherence](spatial-coherence.md).
- **Numerical test.** Summing $e^{ik(r_2-r_1)}$ over 400 000 random points of the pinhole above, with exact distances, reproduces both modulus and phase of the formula within $0.002$.

## Common mistakes and limits

- **Expecting the modulus to be enough.** $|\gamma|$ alone does not distinguish a source from the same one rotated by $180^\circ$, and in general does not fix its shape. An image needs the phase too, which the atmosphere disturbs.
- **Taking the transform of the field.** What is transformed is the *intensity* of the source, not its amplitude.
- **Applying it to a laser.** Its emission is coherent across the beam, and assumption 1 fails.
- **Forgetting the bandwidth.** With wide bandwidth and long delays, temporal coherence lowers the fringes as well. Astronomers compensate the mean delay, and only small differences across the source remain.
- **Using the actual baseline.** For a source not overhead, only its projection perpendicular to the line of sight counts.

## Connections

The page combines the correlations of [spatial coherence](spatial-coherence.md) with the propagation of [scalar diffraction theory](../fourier-optics/scalar-diffraction-theory.md). *Intensity interferometry* measures $|\gamma|^2$ without combining the fields, and so loses the phase. The [sampling theorem](../../analysis/fourier-analysis-and-transforms/sampling-theorem.md) tells how closely the $(u,v)$ plane must be covered for a source of given size.
