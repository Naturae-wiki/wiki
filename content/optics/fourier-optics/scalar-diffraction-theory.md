---
id: optics/fourier-optics/scalar-diffraction-theory
title: Scalar diffraction theory
summary: Diffraction treated by Fresnel and Fraunhofer integrals and the angular spectrum of plane waves.
prerequisites: [optics/wave-optics/fresnel-diffraction, optics/wave-optics/fraunhofer-diffraction]
tags: [optics, fourier-optics, diffraction, angular-spectrum, evanescent-waves, helmholtz-equation]
aliases: [teoria scalare della diffrazione, spettro angolare di onde piane]
references:
  - title: Fourier optics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fourier_optics
    license: CC-BY-SA-4.0
    note: Checked the plane-wave spectrum as the basis of the method, the decay of components with spatial frequency above that of the light, the paraxial approximation and the link with the diffraction limit.
  - title: Kirchhoff's diffraction formula
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Kirchhoff's_diffraction_formula
    license: CC-BY-SA-4.0
    note: Checked Kirchhoff's assumption of zero field and derivative on the screen, its approximate character, and the terms kept in the Fresnel and Fraunhofer limits.
  - title: Talbot effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Talbot_effect
    license: CC-BY-SA-4.0
    note: Checked the discovery by Talbot in 1836, the explanation by Rayleigh, the half-period shift at half the Talbot length and the halved period at a quarter of it.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [Huygens-Fresnel principle](../wave-optics/huygens-fresnel-principle.md) builds the field behind an opening from spherical wavelets, one for every point. There is another way to take the same field apart. Just as a sound can be written as a sum of pure tones, the field on a plane can be written as a sum of sinusoidal stripes, some broad and some fine, in all orientations. Each pattern of stripes belongs to one plane wave: broad stripes to a wave that travels almost straight on, fine stripes to one that travels at a large angle. And a plane wave is the easiest thing in the world to propagate. It does not change shape; it only gains phase.

So diffraction becomes a recipe in three steps. Decompose the field into plane waves; give each the phase that corresponds to its direction and to the distance; add them up again. The method is exact for a scalar wave, and [Fresnel](../wave-optics/fresnel-diffraction.md) and [Fraunhofer](../wave-optics/fraunhofer-diffraction.md) diffraction follow from it as two successive approximations. It also shows something the wavelets hide: details finer than the wavelength do not travel at all.

## The angular spectrum

A monochromatic scalar field of wavelength $\lambda$ has the complex amplitude $U(x,y,z)$, and in empty space it satisfies the [Helmholtz equation](../../differential-equations/partial-differential-equations/helmholtz-equation.md)

$$
\nabla^2U + k^2U = 0, \qquad k = \frac{2\pi}\lambda .
$$

All sources and obstacles are at $z \le 0$, the field $U(x,y,0)$ just behind them is known, and we want $U$ at $z > 0$. Lengths are in metres. The **angular spectrum** is the two-dimensional [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of the field on a plane of constant $z$,

$$
A(f_x,f_y;z) = \int U(x,y,z)\,e^{-2\pi i(f_xx+f_yy)}\,\dd x\,\dd y ,
$$

where $f_x$, $f_y$ are **spatial frequencies**, in cycles per metre. The inverse transform is

$$
U(x,y,z) = \int A(f_x,f_y;z)\,e^{2\pi i(f_xx+f_yy)}\,\dd f_x\,\dd f_y .
$$

The central result is that propagation over a distance $z$ is a multiplication:

$$
A(f_x,f_y;z) = A(f_x,f_y;0)\,H(f_x,f_y), \qquad H = \exp\left[2\pi iz\sqrt{\frac1{\lambda^2}-f_x^2-f_y^2}\,\right] .
$$

$H$ is the **transfer function of free space**.

**Derivation.** Insert the inverse transform in the Helmholtz equation. Two derivatives with respect to $x$ multiply each component by $(2\pi if_x)^2 = -4\pi^2f_x^2$, and likewise for $y$. Since the components are independent, each must satisfy the equation separately:

$$
\frac{\dd^2A}{\dd z^2} + 4\pi^2\left(\frac1{\lambda^2} - f_x^2 - f_y^2\right)A = 0 .
$$

This is an ordinary equation in $z$ with solutions $e^{\pm2\pi iz\sqrt{\dots}}$. With the time dependence $e^{-i\omega t}$, the sign $+$ gives waves that travel away from the sources, and the sign $-$ waves that arrive from infinity. There are none of the latter, and only $H$ remains.

## Travelling and evanescent waves

![Left: a plane wave is an arrow of length 1/λ, and its transverse frequency is the height of the tip. Frequencies up to 1/λ correspond to a direction of travel; higher ones, in the shaded bands, to waves that die out. Right: computed intensity behind a slit lit by light of 600 nm, at three distances, with the geometrical shadow dotted. The slit is 1 mm wide. Close by the pattern is a shadow with fringes; far away it follows the Fraunhofer formula (dashed, nearly covered by the solid line).](../../../figures/optics/fourier-optics/angular-spectrum-propagation.svg)

If $f_x^2 + f_y^2 < 1/\lambda^2$ the root is real. The component is the plane wave $e^{i(k_xx+k_yy+k_zz)}$ with $k_x = 2\pi f_x$, $k_y = 2\pi f_y$, and it travels in a direction with

$$
\sin\theta_x = \lambda f_x, \qquad \sin\theta_y = \lambda f_y ,
$$

where $\theta_x$ and $\theta_y$ are measured from the planes $x=0$ and $y=0$. A pattern of period $\Lambda = 1/f_x$ sends light at $\sin\theta = \lambda/\Lambda$, the first order of a grating. Since $|H| = 1$, only the phase changes.

If $f_x^2 + f_y^2 > 1/\lambda^2$, the root is imaginary. The solution that does not grow is

$$
H = \exp\left[-2\pi z\sqrt{f_x^2+f_y^2-\frac1{\lambda^2}}\,\right] .
$$

These are **evanescent waves**. They exist only near the surface and carry no energy along $z$. Except for frequencies very close to $1/\lambda$, they have practically disappeared a few wavelengths away, and with them the information on details finer than $\lambda$. Free space is a filter that passes low spatial frequencies. This is the deepest root of the limit of resolution of a microscope.

## Back to wavelets

By the [convolution theorem](../../analysis/fourier-analysis-and-transforms/convolution.md), multiplying spectra means convolving fields:

$$
U(x,y,z) = \int U(\xi,\eta,0)\,h(x-\xi,\,y-\eta)\,\dd\xi\,\dd\eta ,
$$

where $h$, the transform of $H$, is the field produced by a single bright point. To find it, start from the outgoing spherical wave $e^{iks}/s$, with $s = \sqrt{x^2+y^2+z^2}$. It satisfies the Helmholtz equation for $z>0$, and so does its derivative with respect to $z$. Try

$$
h = -\frac1{2\pi}\frac{\partial}{\partial z}\left(\frac{e^{iks}}s\right) = \frac1{2\pi}\,\frac zs\left(\frac1s - ik\right)\frac{e^{iks}}s .
$$

We must check that it reduces to a point source as $z \to 0$. The factor $z$ makes it vanish everywhere except at $s \to 0$. Its integral over a disc of radius $a$, with $\rho\,\dd\rho = s\,\dd s$, is

$$
\int_z^{s_a}z\left(\frac1{s^2} - \frac{ik}s\right)e^{iks}\,\dd s = \left[-\frac zs\,e^{iks}\right]_z^{s_a} = e^{ikz} - \frac z{s_a}\,e^{iks_a}, \qquad s_a = \sqrt{z^2+a^2} ,
$$

which tends to 1 as $z \to 0$ for every $a$. So $h$ tends to a [delta function](../../analysis/distributions-and-function-spaces/dirac-delta.md), as required. For $s \gg \lambda$ the term $1/s$ is negligible beside $k$, and

$$
h \approx -\frac i\lambda\,\frac{e^{iks}}s\,\cos\chi, \qquad \cos\chi = \frac zs .
$$

This is the Huygens-Fresnel integral, *derived* from the wave equation, with its factor $-i/\lambda$ and an obliquity factor $K = \cos\chi$. This version is called the **Rayleigh-Sommerfeld** integral. Kirchhoff's version has $K = (1+\cos\chi)/2$. The two differ because Kirchhoff prescribes both the field and its normal derivative on the screen, which is more than can be freely chosen. At small angles, both factors are 1.

## Fresnel and Fraunhofer as approximations

**Fresnel.** Let only small angles be present, $\lambda f \ll 1$ with $f^2 = f_x^2+f_y^2$. Expanding the root as $\sqrt{1-\epsilon} \approx 1 - \epsilon/2 - \epsilon^2/8$,

$$
2\pi z\sqrt{\frac1{\lambda^2}-f^2} = kz - \pi\lambda zf^2 - \frac{\pi\lambda^3zf^4}4 - \dots
$$

If the third term is much less than 1 for all the frequencies that matter, then

$$
H \approx e^{ikz}\,e^{-i\pi\lambda z(f_x^2+f_y^2)} .
$$

Its transform follows from the Gaussian integral $\int e^{i\pi x^2/a}e^{-2\pi ifx}\,\dd x = \sqrt a\,e^{i\pi/4}e^{-i\pi af^2}$ with $a = \lambda z$, one for each coordinate. The two factors $e^{i\pi/4}$ make $i$, so

$$
h \approx -\frac{i\,e^{ikz}}{\lambda z}\,\exp\left[\frac{i\pi(x^2+y^2)}{\lambda z}\right] ,
$$

which is the kernel of the Fresnel integral.

**Fraunhofer.** In that integral, expand $(x-\xi)^2 = x^2 - 2x\xi + \xi^2$, and the same for $y$. If the opening is so small that $\pi(\xi^2+\eta^2)/(\lambda z) \ll 1$, the last terms can be dropped, and

$$
U(x,y,z) \approx -\frac{i\,e^{ikz}}{\lambda z}\,e^{i\pi(x^2+y^2)/(\lambda z)}\,A\left(\frac x{\lambda z},\frac y{\lambda z};0\right) .
$$

The far field is the angular spectrum itself. Each plane wave has had room to separate from the others, and arrives alone at its own place on the screen, $x = z\lambda f_x$.

## Worked examples

**A grating that images itself.** A plane wave crosses a plate that leaves the field $U = 1 + m\cos(2\pi x/\Lambda)$, with $m$ a real constant smaller than 1. It has three components: $f_x = 0$ and $f_x = \pm1/\Lambda$. After a distance $z$, in the Fresnel approximation and apart from the common factor $e^{ikz}$,

$$
U = 1 + m\,e^{-i\pi\lambda z/\Lambda^2}\cos\frac{2\pi x}\Lambda .
$$

At $z_T = 2\Lambda^2/\lambda$ the phase factor is 1 and the original field reappears, without any lens. This is the **Talbot effect**, observed by Henry Fox Talbot in 1836. For $\Lambda = 50\unit{\mu m}$ and $\lambda = 633\unit{nm}$, $z_T = 7.9\unit{mm}$. At $z_T/2$ the factor is $-1$, and the image is shifted by half a period. At $z_T/4$ it is $-i$ and $|U|^2 = 1 + m^2\cos^2(2\pi x/\Lambda)$: the stripes are weaker and twice as many. The neglected phase, $\pi\lambda^3z/(4\Lambda^4)$, is $2.5\times10^{-4}\unit{rad}$ at $z_T$.

**Details below the wavelength.** A surface with stripes of period $200\unit{nm}$ is illuminated perpendicularly with light of $500\unit{nm}$. The amplitude of that component falls as $e^{-z/\ell}$ with $\ell = \left(2\pi\sqrt{1/200^2 - 1/500^2}\right)^{-1}\unit{nm} = 35\unit{nm}$. At $20\unit{nm}$ from the surface it is $56\%$ of the initial value, at $500\unit{nm}$ it is $6\times10^{-7}$. A very fine probe held close to the surface can detect it; a lens cannot.

**A small hole, exactly.** The integral over the disc is the on-axis field behind a circular hole lit by a unit plane wave. With $a = 2.0\unit{\mu m}$, $z = 5.0\unit{\mu m}$ and $\lambda = 500\unit{nm}$, it gives $I/I_0 = 1.63$. The Huygens-Fresnel page, with obliquity factor 1, has $4\sin^2[k(s_a-z)/2] = 1.75$. At such short distances the obliquity factor $z/s_a = 0.93$ already counts.

## Checks and limiting cases

- **Dimensions.** $z\sqrt{1/\lambda^2 - f^2}$ is a pure number, and $h$ is the inverse of an area.
- **Energy.** For travelling waves $|H| = 1$, so by [Parseval's theorem](../../analysis/fourier-analysis-and-transforms/parseval-and-plancherel-theorems.md) $\int|U|^2\,\dd x\,\dd y$ is the same on every plane, once evanescent waves have died out.
- **Two steps.** Propagating by $z_1$ and then by $z_2$ multiplies the exponentials and gives the same as $z_1+z_2$.
- **No obstacle.** If $U = 1$ on the plane, only $f_x = f_y = 0$ is present, and $U = e^{ikz}$.

## Common mistakes and limits

- **Confusing spatial and temporal frequency.** The light has one temporal frequency throughout. $f_x$ describes how the field varies *across* the plane.
- **Thinking that the Fresnel approximation is a condition on distance only.** It limits the angles. A field with only broad details can be propagated with it even very close to the plane.
- **Forgetting sampling in a computer.** With the [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md) the field is treated as periodic. If the calculation window is too small, light that leaves on one side comes back on the other.
- **Taking the field in the opening for granted.** The propagation is exact, the initial field is not. It is usually assumed equal to the incident wave inside the opening and zero outside, which fails near the edges and for openings as small as $\lambda$.
- **Forgetting polarization.** Light is a vector field. In empty space each Cartesian component obeys the scalar theory, but at the edges the components mix. At large angles, as in strong focusing, their directions matter.

## Connections

The page unites [Fresnel](../wave-optics/fresnel-diffraction.md) and [Fraunhofer diffraction](../wave-optics/fraunhofer-diffraction.md) as two approximations of one multiplication. *Transfer functions* extends the idea of $H$ from empty space to whole optical systems, *image formation* and *holography* use it with lenses and recorded waves, and the *Van Cittert-Zernike theorem* applies the same integrals to the coherence of light.
