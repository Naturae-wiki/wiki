---
id: optics/optics-of-media/plasmonics
title: Plasmonics
summary: Collective electron oscillations at metal surfaces and nanoparticles that confine light below the diffraction limit.
prerequisites: [optics/optics-of-media/optics-of-metals]
tags: [optics, plasmonics, surface-plasmon, nanoparticles, field-enhancement, metals]
aliases: [plasmonica, plasmoni di superficie]
references:
  - title: Surface plasmon polariton
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Surface_plasmon_polariton
    license: CC-BY-SA-4.0
    note: Checked the propagation length (1/e of the intensity, about 84 micrometres for silver at 650 nm), the bending dispersion curve, and the Kretschmann and Otto prism configurations.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Glass coloured with gold is ruby red, although gold is yellow and a gold film looks green in transmission. The metal in the glass is in grains of a few tens of nanometres, far too small for the light to see their shape. What the light finds is the free electrons of each grain, which can slosh from side to side as one body, like water in a basin. The basin has its own frequency. When light arrives at that frequency the electrons respond strongly, and the colour is absorbed.

On a flat metal surface the same electrons can carry a *travelling* wave, a ripple of charge with an electric field attached to it. Both phenomena are called **plasmons**, and they share a useful property. Light in a transparent medium cannot be concentrated into a region much smaller than half a wavelength. When it is tied to moving electrons it can. The picture to keep in mind is that part of the energy, instead of going back and forth between electric and magnetic field, goes into the motion of the electrons, and the wavelength no longer sets the size.

## What is needed: a negative permittivity

Below the plasma frequency a metal has a relative permittivity $\varepsilon_m(\omega) = \varepsilon_m' + i\varepsilon_m''$ with a *negative* real part, as shown in [optics of metals](optics-of-metals.md). For silver a workable model is

$$
\varepsilon_m = \varepsilon_b - \frac{\omega_p^2}{\omega^2 + i\Gamma\omega}, \qquad \varepsilon_b = 5,\quad \hbar\omega_p = 9.0\unit{eV},\quad \hbar\Gamma = 0.03\unit{eV} ,
$$

where $\varepsilon_b$ describes the bound electrons and $\Gamma$ the damping. The model is meant for photon energies below about $3.8\unit{eV}$. The value of $\Gamma$ is chosen here to agree with a propagation length quoted below. The metal is in contact with a transparent medium of permittivity $\varepsilon_d > 0$. Fields vary as $e^{-i\omega t}$, and all media are non-magnetic.

## The wave on a flat surface

Let the metal fill $z < 0$ and the dielectric $z > 0$. Look for a wave that travels along $x$ and dies away on both sides, with its magnetic field along $y$:

$$
H_y = H_0\,e^{i(kx-\omega t)}\times\begin{cases}e^{-q_dz} & z>0\\ e^{\,q_mz} & z<0\end{cases}, \qquad q_j^2 = k^2 - \varepsilon_j\frac{\omega^2}{c^2} ,
$$

with $j = d$ or $m$. The expression for $q_j$ is the wave equation in each medium, and the real parts of $q_d$ and $q_m$, in $\mathrm{m^{-1}}$, must be positive. The amplitude $H_0$ is common because $H_y$ is continuous. The Ampère-Maxwell law gives the field along the surface, $E_x = \frac{1}{i\omega\varepsilon_0\varepsilon}\,\partial H_y/\partial z$. It must be continuous too, so

$$
-\frac{q_d}{\varepsilon_d} = \frac{q_m}{\varepsilon_m} .
$$

Without losses this is possible only if $\varepsilon_m$ and $\varepsilon_d$ have opposite signs. That is where the metal is essential. Square the condition and insert $q_j^2$:

$$
\varepsilon_m^2\left(k^2 - \varepsilon_d\frac{\omega^2}{c^2}\right) = \varepsilon_d^2\left(k^2 - \varepsilon_m\frac{\omega^2}{c^2}\right)
\;\Rightarrow\;
k^2(\varepsilon_m^2 - \varepsilon_d^2) = \frac{\omega^2}{c^2}\,\varepsilon_m\varepsilon_d(\varepsilon_m - \varepsilon_d) ,
$$

$$
k = \frac\omega c\sqrt{\frac{\varepsilon_m\varepsilon_d}{\varepsilon_m+\varepsilon_d}} .
$$

This is the dispersion relation of the **surface plasmon polariton**. For $k$ to be real, without losses, one needs $\varepsilon_m < -\varepsilon_d$.

**With the electric field along $y$** there is no such wave. Then $E_y$ and $\partial E_y/\partial z$ would both have to be continuous, which requires $-q_d = q_m$, impossible with two positive numbers. A charge ripple needs an electric field perpendicular to the surface.

**Properties.**

- *Slower than light.* Since $\varepsilon_m$ is negative, the root is larger than $\sqrt{\varepsilon_d}$. The wave number exceeds that of light in the dielectric, and the wavelength $2\pi/k$ is shorter.
- *Upper limit.* As $\varepsilon_m \to -\varepsilon_d$, $k \to \infty$. In the model this occurs at $\omega_p/\sqrt{\varepsilon_b+\varepsilon_d}$. Near this limit the wave is most compressed, but losses keep $k$ finite.
- *Loss.* A small $\varepsilon_m''$ gives $k$ an imaginary part $k''$. The intensity falls to $1/e$ in the **propagation length** $\ell_p = 1/(2k'')$. Expanding the root for $\varepsilon_m'' \ll |\varepsilon_m'|$,

$$
k'' \approx \frac\omega c\left(\frac{\varepsilon_m'\varepsilon_d}{\varepsilon_m'+\varepsilon_d}\right)^{3/2}\frac{\varepsilon_m''}{2\varepsilon_m'^2} .
$$

**Launching it.** Light in the dielectric always has a smaller wave number along the surface than the plasmon, so it cannot excite it directly. One way is a glass prism of index $n_p$ on the other side of a thin metal film. In the glass, light at the angle $\theta$ has $k_x = n_p(\omega/c)\sin\theta$, and beyond the critical angle this can match the plasmon through the film. The reflected light then shows a sharp minimum. A grating or a sharp edge also works.

![Left: photon energy against wave number for the surface plasmon of a silver-vacuum interface (solid), computed with the model of the text without losses. It lies to the right of the line of light in vacuum (dashed) and tends to 3.67 eV (thin dotted). Light in glass (dotted green line, for propagation parallel to the surface) reaches larger wave numbers and can excite it. Right: absorption cross-section of a silver sphere of radius 10 nm divided by its geometrical area, in vacuum (solid) and in water (dashed).](../../../figures/optics/optics-of-media/surface-and-particle-plasmons.svg)

## The oscillation of a small sphere

Take a metal sphere of radius $a$ much smaller than the wavelength and than the penetration depth. At each instant the field is nearly uniform over the sphere, and the problem is electrostatic, with the permittivities at the frequency $\omega$. Far away the field is $E_0$ along the polar axis. With $r$ the distance from the centre and $\theta$ the polar angle, the solutions of Laplace's equation of the right symmetry are

$$
\phi_\text{in} = -AE_0\,r\cos\theta, \qquad \phi_\text{out} = -E_0\,r\cos\theta + BE_0\,\frac{a^3}{r^2}\cos\theta .
$$

At $r = a$ the potential is continuous, $A = 1 - B$, and so is the normal component of $\varepsilon E$, $\varepsilon_mA = \varepsilon_d(1+2B)$. Solving,

$$
A = \frac{3\varepsilon_d}{\varepsilon_m+2\varepsilon_d}, \qquad B = \frac{\varepsilon_m-\varepsilon_d}{\varepsilon_m+2\varepsilon_d} .
$$

The term in $B$ is the field of a dipole $p = 4\pi\varepsilon_0\varepsilon_da^3B\,E_0$. If $\varepsilon_m''$ is small and varies slowly, the response is largest when

$$
\varepsilon_m'(\omega) = -2\varepsilon_d ,
$$

the **Fröhlich condition**, for a **localized surface plasmon**. In the model, with weak damping, $\omega = \omega_p/\sqrt{\varepsilon_b+2\varepsilon_d}$. The frequency does not depend on the size, only on the metal, the surroundings and the shape. The curved surface provides the restoring force, and no prism is needed to excite the oscillation.

**Near field and absorption.** At the poles, just outside, the field is $E_0(1+2B) = 3\varepsilon_mE_0/(\varepsilon_m+2\varepsilon_d)$. The power absorbed by an oscillating dipole, divided by the intensity of the wave, gives the cross-section

$$
C_\text{abs} = 4\pi k_da^3\,\mathrm{Im}\,B, \qquad k_d = \sqrt{\varepsilon_d}\,\frac\omega c .
$$

It is proportional to the volume. Scattering is proportional to $a^6$, so small particles mainly absorb and larger ones mainly scatter.

## Worked examples

**A silver film in red light.** At $650\unit{nm}$ in vacuum ($1.91\unit{eV}$) the model gives $\varepsilon_m = -17.3 + 0.35i$. In contact with vacuum or air, $ck/\omega = 1.030 + 0.00064i$. The plasmon wavelength is $631\unit{nm}$. The field extends $1/q_d = 417\unit{nm}$ into the air and only $24\unit{nm}$ into the metal, and $\ell_p = 80\unit{\mu m}$, over a hundred wavelengths; a published value for silver is about $84\unit{\mu m}$. With a prism of index $1.515$, neglecting the shift due to the finite film, the angle is $\arcsin(1.030/1.515) = 42.8^\circ$, just beyond the critical angle of $41.3^\circ$.

**A silver sphere of radius 10 nm.** In vacuum the resonance is at $9.0/\sqrt7 = 3.40\unit{eV}$, that is $364\unit{nm}$. In water, with $\varepsilon_d = 1.77$, it moves to $403\unit{nm}$. In a sphere so small the electrons also hit the surface, at a rate of about $v_F/a$. With the Fermi speed $v_F = 1.39\times10^6\unit{m/s}$ of silver this adds $0.09\unit{eV}$ to $\hbar\Gamma$, for a total of $0.12\unit{eV}$. Then $\varepsilon_m = -1.99 + 0.25i$ in vacuum, and:

- the field at the poles is 24 times the incident one, and the intensity about 580 times. Without the surface collisions the factor for the field would be 97;
- $C_\text{abs}$ is 8.3 times the geometrical area $\pi a^2$. The sphere collects light from an area larger than itself;
- scattering is only $4\%$ of absorption;
- the strong field fills a region of about $10\unit{nm}$, one thirty-sixth of the wavelength.

## What it is used for

The resonance depends on $\varepsilon_d$ within a few tens or hundreds of nanometres of the metal. A layer of molecules that binds to a gold film changes the angle of the reflection minimum, and is detected without labels: this is *surface plasmon resonance* sensing. The strong field near particles, and above all in the narrow gaps between them, multiplies weak optical signals, such as Raman scattering from molecules. Absorption turns the particles into tiny sources of heat.

## Checks and limiting cases

- **Low frequency.** For $|\varepsilon_m| \to \infty$, $k \to \sqrt{\varepsilon_d}\,\omega/c$ and $q_d \to 0$: the wave becomes ordinary light grazing a nearly perfect conductor, hardly bound.
- **No sphere.** For $\varepsilon_m = \varepsilon_d$, $A = 1$ and $B = 0$.
- **Perfect conductor.** For $|\varepsilon_m| \to \infty$ the field at the poles is $3E_0$, the electrostatic value for a conducting sphere.
- **Dimensions.** $k_da^3$ is an area.

## Common mistakes and limits

- **Confusing the three plasmons.** The bulk oscillation of free electrons is at $\omega_p$; the surface wave exists at all frequencies up to $\omega_p/\sqrt{1+\varepsilon_d}$; the sphere resonates at $\omega_p/\sqrt{1+2\varepsilon_d}$ (values for $\varepsilon_b = 1$).
- **Expecting confinement without a price.** The more the field is compressed, the more of the energy is in the metal, and the faster it is lost. Near the upper limit $\ell_p$ shrinks to less than a micrometre.
- **Saying that the diffraction limit is violated.** That limit concerns waves propagating in a uniform medium. The field of a plasmon on a flat surface is evanescent: it decays away from the surface and does not radiate into the space around it. The concentrated field of a small particle is a near field as well, although its dipole also radiates the scattered light.
- **Applying the sphere formula to large particles.** Beyond a radius of about 20 or $30\unit{nm}$ the field is not uniform over the particle, radiation adds damping, and the resonance shifts to the red.
- **Trusting local permittivities at every scale.** For gaps or particles of one or two nanometres, quantum and non-local effects become important.

## Connections

The page uses the negative permittivity of [optics of metals](optics-of-metals.md), with the background of bound electrons that comes from the [Lorentz oscillator model](lorentz-oscillator-model.md). The matching of wave numbers beyond the critical angle belongs to [reflection and refraction](../geometrical-optics/reflection-and-refraction.md). A mode bound to one interface is the metallic relative of the modes of *dielectric waveguides*.
