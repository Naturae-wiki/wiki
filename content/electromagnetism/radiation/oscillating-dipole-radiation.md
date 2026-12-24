---
id: electromagnetism/radiation/oscillating-dipole-radiation
title: Oscillating dipole radiation
summary: Radiation field, angular pattern and total power emitted by an oscillating electric dipole.
prerequisites:
- electromagnetism/radiation/retarded-potentials
- electromagnetism/electrostatics-in-vacuum/electric-dipole
tags: [electromagnetism, radiation, electric-dipole, hertzian-dipole, near-and-far-field, radiation-resistance]
aliases: [radiazione di dipolo elettrico, dipolo oscillante, dipolo hertziano]
references:
- title: Dipole
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Electric_Dipole_Radiation
  license: CC-BY-SA-4.0
  note: Checked in words the setting, the far-zone condition, the sine pattern around the plane perpendicular to the moment, the fourth power of the frequency and the link with the blue sky.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Push the electrons in a short metal rod up and down, and first one end is positive, then the other. The rod is an electric dipole whose moment swings to and fro. Near it the field is simply that of a dipole, following every swing. Farther out the field cannot keep up. Before the news of one swing has travelled far, the dipole has already reversed. The field lines that were stretching outwards close on themselves, detach, and travel away at the speed of light.

This is the model behind almost every small source of radiation: a short antenna, a molecule that vibrates, an atom shaken by a light wave. When the source is much smaller than the wavelength, its details matter little. Only its total dipole moment counts, and the result is one universal pattern and one formula for the power.

## Setting

Charges and currents in vacuum are confined to a region of size $\ell$ around the origin. Their [dipole moment](../electrostatics-in-vacuum/electric-dipole.md) $\vec p(t)$, in $\mathrm{C\,m}$, oscillates with angular frequency $\omega$:

$$
\vec p(t) = p_0\cos\omega t\;\uK
$$

The field is wanted at a distance $r$ in the direction $\vers r$, at angle $\theta$ from the $z$ axis. Let $k = \omega/c = 2\pi/\lambda$. We assume

$$
\ell \ll \lambda\qquad\text{and}\qquad \ell \ll r
$$

The first condition says that the source is crossed by light in a small part of a period, and so its charges move much more slowly than light. No assumption is made yet about $r$ compared with $\lambda$.

## The potentials

With $\ell \ll \lambda$ a single retarded time $t_r = t - r/c$ serves for the whole source, and with $\ell \ll r$ a single distance. The [retarded vector potential](retarded-potentials.md) becomes $\frac{\mu_0}{4\pi r}\int\vec J(\vec r\,', t_r)\,\dd V'$. For a set of charges the integral of $\vec J$ is $\sum q_i\vec v_i = \dot{\vec p}$. Hence

$$
\vec A = \frac{\mu_0}{4\pi}\,\frac{\dot{\vec p}(t_r)}{r}
$$

The scalar potential follows from the Lorenz condition, $\partial\phi/\partial t = -c^2\,\nabla\cdot\vec A$. Since $\nabla t_r = -\vers r/c$,

$$
\nabla\cdot\frac{\dot{\vec p}(t_r)}{r} = -\vers r\cdot\left[\frac{\dot{\vec p}}{r^2} + \frac{\ddot{\vec p}}{cr}\right]
$$

Multiply by $-c^2\mu_0/4\pi = -1/4\pi\varepsilon_0$ and integrate in time. The source is neutral, so no constant Coulomb term is added:

$$
\phi = \frac{1}{4\pi\varepsilon_0}\,\vers r\cdot\left[\frac{\vec p}{r^2} + \frac{\dot{\vec p}}{cr}\right]
$$

Here and below, $\vec p$ and its derivatives are taken at $t_r$. The first term is the static dipole potential.

## The fields

**Magnetic field.** The curl acts on $1/r$ and on $t_r$, as it did above:

$$
\vec B = \nabla\times\vec A = \frac{\mu_0}{4\pi}\left[\frac{\dot{\vec p}}{r^2} + \frac{\ddot{\vec p}}{cr}\right]\times\vers r
$$

**Electric field.** Write $\phi \propto \vec r\cdot\vec g$, with $\vec g = \vec p/r^3 + \dot{\vec p}/(cr^2)$ depending only on $r$ and $t$. Its gradient is $\vec g + \vers r\,(\vec r\cdot\partial\vec g/\partial r)$, and

$$
\frac{\partial\vec g}{\partial r} = -\frac{3\vec p}{r^4} - \frac{3\dot{\vec p}}{cr^3} - \frac{\ddot{\vec p}}{c^2r^2}
$$

(one of the three parts of the middle term comes from differentiating $\vec p(t_r)$). Then $\vec E = -\nabla\phi - \partial\vec A/\partial t$ gives

$$
\vec E = \frac{1}{4\pi\varepsilon_0}\left[\frac{3(\vers r\cdot\vec p)\vers r - \vec p}{r^3} + \frac{3(\vers r\cdot\dot{\vec p})\vers r - \dot{\vec p}}{cr^2} + \frac{(\vers r\cdot\ddot{\vec p})\vers r - \ddot{\vec p}}{c^2r}\right]
$$

These fields are exact for a point dipole. The three terms of $\vec E$ are in the proportion $1 : kr : (kr)^2$, so the distance $r = 1/k = \lambda/2\pi$ separates two regimes.

- **Near zone,** $kr \ll 1$: the first term dominates. It is the electrostatic dipole field, following the present value of $\vec p$ almost without delay.
- **Far or radiation zone,** $kr \gg 1$: only the last terms survive.

![Left: electric field lines of a dipole oscillating along the vertical, at an instant when its moment is near zero and changing fastest. Closed loops have detached and travel outwards; the bar shows one wavelength. Nothing is drawn very close to the dipole. Right: amplitude of the electric field in the equatorial plane against kr, on logarithmic scales, in units of its static value at kr = 1. The total (solid) follows the static term (dotted) near the source and the radiation term (dashed) far away](../../../figures/electromagnetism/radiation/dipole-loops-and-zones.svg)

## The radiation field

In the far zone, with $\ddot{\vec p} = -\omega^2p_0\cos\omega t_r\,\uK$, the vector $(\vers r\cdot\uK)\vers r - \uK$ is perpendicular to $\vers r$ and equals $\sin\theta\,\vers\theta$. So

$$
\vec E = -\frac{p_0\omega^2}{4\pi\varepsilon_0c^2}\,\frac{\sin\theta}{r}\cos(\omega t - kr)\,\vers\theta,\qquad \vec B = \frac1c\,\vers r\times\vec E
$$

This is a spherical wave. Locally it looks like a plane wave: $\vec E$ and $\vec B$ are perpendicular to each other and to $\vers r$, in phase, with $E = cB$. It is linearly polarized in the plane containing the dipole and the line of sight. It vanishes along the axis of the dipole.

## Angular pattern and power

The energy flux is $\vec S = \varepsilon_0cE^2\,\vers r$. Its average over a period, with $\langle\cos^2\rangle = \tfrac12$, is

$$
\langle S\rangle = \frac{p_0^2\omega^4}{32\pi^2\varepsilon_0c^3}\,\frac{\sin^2\theta}{r^2}
$$

Integrate over a sphere, using $\int\sin^2\theta\,\dd\Omega = 2\pi\int_{-1}^1(1 - u^2)\,\dd u = 8\pi/3$ with $u = \cos\theta$:

$$
\langle P\rangle = \frac{p_0^2\omega^4}{12\pi\varepsilon_0c^3}
$$

in watts. The radius has cancelled, as energy conservation demands.

The intensity in the equatorial plane is $\tfrac32$ times the average over all directions, because the mean of $\sin^2\theta$ over the sphere is $\tfrac23$. For given $p_0$ the power grows as the *fourth power* of the frequency.

**What about the near field?** It contains much energy, but the energy goes out and comes back. The averaged flux through a sphere of any radius is the same $\langle P\rangle$. In the equatorial plane, for example, with $x = kr$, the amplitudes of $E_\theta$ and $B$ are proportional to $\frac{1}{x^3} - \frac{i}{x^2} - \frac1x$ and $-\frac{i}{x^2} - \frac1x$. The real part of the first times the conjugate of the second is

$$
-\frac{1}{x^4} + \frac{1}{x^4} + \frac{1}{x^2} = \frac{1}{x^2}
$$

at every distance: the near-field terms cancel in the average.

## Worked examples

**A short antenna.** A rod of length $\ell$ carries the current $I_0\cos\omega t$, taken uniform along it, with charge collecting on its ends. Then $\dot p = I\ell$, so $p_0 = I_0\ell/\omega$ and

$$
\langle P\rangle = \frac{I_0^2\ell^2\omega^2}{12\pi\varepsilon_0c^3} = \tfrac12R_\text{rad}I_0^2,\qquad R_\text{rad} = \frac{2\pi}{3\varepsilon_0c}\left(\frac\ell\lambda\right)^2 = 789\unit\Omega\left(\frac\ell\lambda\right)^2
$$

The **radiation resistance** is that of a resistor which would absorb the same power at the same current. Take $\ell = 1.0\unit m$, $f = 10\unit{MHz}$ and $I_0 = 1.0\unit A$. Here $\lambda = 30\unit m$, $\ell/\lambda = 0.033$, $R_\text{rad} = 0.88\unit\Omega$ and $\langle P\rangle = 0.44\unit W$. The near zone ends at about $\lambda/2\pi = 4.8\unit m$. At $10\unit{km}$ in the equatorial plane the amplitude is $0.63\unit{mV/m}$. Short antennas are poor radiators, since $R_\text{rad}$ can easily be smaller than the ohmic resistance of the circuit that feeds them.

**An atom as a classical oscillator.** Let one electron swing with amplitude $0.10\unit{nm}$, so $p_0 = 1.6\times10^{-29}\unit{C\,m}$, at the frequency of light of wavelength $500\unit{nm}$. Then $\langle P\rangle = 5.7\times10^{-12}\unit W$. At that rate the energy of one photon, $2.48\unit{eV}$, is given off in $7\times10^{-8}\unit s$, about $4\times10^7$ oscillations. The model is only classical, but the order of magnitude is reasonable: excited atoms often take some $10^{-8}\unit s$ to emit.

**Blue against red.** Two dipoles of equal amplitude $p_0$ at wavelengths of $450$ and $700\unit{nm}$ radiate powers in the ratio $(700/450)^4 = 5.9$. Air molecules driven by sunlight behave roughly in this way, which is the main reason why the sky is blue.

## Checks and limiting cases

- **Dimensions.** $p_0^2\omega^4/\varepsilon_0c^3$: $\mathrm{C^2\,m^2\,s^{-4}}$ divided by $\mathrm{C^2\,N^{-1}\,m^{-2}\cdot m^3\,s^{-3}}$ is $\mathrm{N\,m/s = W}$.
- **Static limit.** For $\omega \to 0$ the fields reduce to the electrostatic dipole field, $\vec B \to 0$ and $\langle P\rangle \to 0$.
- **A single charge.** One charge $q$ oscillating along $z$ has $\ddot p = qa$. The instantaneous power is $\ddot p^2/6\pi\varepsilon_0c^3 = q^2a^2/6\pi\varepsilon_0c^3$, the *Larmor formula*.

## Common mistakes and limits

- **Putting the maximum along the dipole.** A vertical antenna radiates best horizontally, and not at all straight up.
- **Calling $r > \ell$ the far zone.** For a small source the far zone begins at $r \gg \lambda/2\pi$, however small the source is.
- **Using the formulas for a half-wave antenna.** There $\ell$ is not small compared with $\lambda$, and waves from different parts arrive with different phases.
- **Taking $\omega^4$ as the rule for every antenna.** It holds at fixed $p_0$. At fixed current the power goes as $\omega^2$.
- **Assuming uniform current without thinking.** In a real thin rod fed at the centre the current falls to zero at the ends. For a short rod it falls almost linearly, the effective $\ell$ is halved, and $R_\text{rad}$ is a quarter as large.
- **Forgetting the other multipoles.** If $\ddot{\vec p} = 0$, as for two equal charges moving symmetrically, the much weaker magnetic dipole and electric quadrupole radiation remain.

## Connections

The page expands the [retarded potentials](retarded-potentials.md) for a small source and extends the static [electric dipole](../electrostatics-in-vacuum/electric-dipole.md) to one that varies in time. Superposing many such dipoles, with their phases, gives the field of real *antennas*. A small particle driven by a light wave is an oscillating dipole, and its re-emission is *Rayleigh scattering*.
