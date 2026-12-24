---
id: electromagnetism/radiation/synchrotron-radiation
title: Synchrotron radiation
summary: Radiation from relativistic charges in circular motion, beamed forward with a broad spectrum.
prerequisites:
- electromagnetism/radiation/larmor-formula
- electromagnetism/radiation/lienard-wiechert-potentials
tags: [electromagnetism, radiation, synchrotron, relativistic-beaming, storage-rings, x-rays]
aliases: [radiazione di sincrotrone, luce di sincrotrone]
references:
  - title: "High-Intensity Synchrotron Radiation Effects"
    author: "Y. Suetsugu"
    url: https://arxiv.org/abs/1608.02462
    license: CC-BY-4.0
    note: "Checked the power, the 88.5 keV loss constant, the 1/m^4 law, the 1/gamma cone, and the critical frequency that halves the power."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A magnet bends the path of a fast electron, and the electron shines. If it is slow, it radiates at the frequency at which it goes round, a radio wave or microwave in ordinary laboratory fields, spread over nearly all directions. If it moves at almost the speed of light, everything changes. The light comes out along the tangent to the path, like the beam of a car's headlamp on a bend. It is far more intense. And its spectrum stretches from radio waves to X-rays, although the electron goes round only a few million times a second.

This is **synchrotron radiation**, named after the type of accelerator in which it was first seen as visible light. It is a burden for the builders of electron accelerators and a gift for everyone who needs bright X-rays. This page takes a single charge on a circular arc and derives the power, the beam and the length of the pulse from the exact fields of a moving charge.

## Setting

A charge $q$ of mass $m$ moves in vacuum on an arc of radius $\rho$ at constant speed $v = \beta c$, with $\gamma = 1/\sqrt{1 - \beta^2} \gg 1$ and energy $E = \gamma mc^2$. Its acceleration $a = v^2/\rho$ is perpendicular to the velocity. We assume that the energy radiated in one turn is a small part of $E$, that each photon carries much less than $E$, and that the charges of a beam radiate independently.

If a field $B$ perpendicular to the motion holds the charge on the arc, $\gamma mv^2/\rho = |q|vB$, so $\rho = \gamma mv/|q|B$.

## Total power

The relativistic form of the [Larmor formula](larmor-formula.md) is

$$
P = \frac{q^2\gamma^6}{6\pi\varepsilon_0c^3}\left[a^2 - \left|\frac{\vec v\times\vec a}{c}\right|^2\right]
$$

For $\vec v \perp \vec a$ the bracket is $a^2(1 - \beta^2) = a^2/\gamma^2$. With $a = \beta^2c^2/\rho$,

$$
P = \frac{q^2c\,\beta^4\gamma^4}{6\pi\varepsilon_0\rho^2}
$$

One full turn takes $2\pi\rho/\beta c$, so the energy lost per turn is

$$
U = \frac{q^2\beta^3\gamma^4}{3\varepsilon_0\rho}
$$

For electrons, with $\beta \approx 1$, this is $U = 88.5\unit{keV}\times E^4/\rho$, with $E$ in $\mathrm{GeV}$ and $\rho$ in metres. The fourth power is merciless: double the energy at the same radius and the loss is sixteen times as great. At given energy $\gamma \propto 1/m$, so $U \propto 1/m^4$: a proton loses $1836^4 \approx 10^{13}$ times less than an electron.

## The beam

The [acceleration field](lienard-wiechert-potentials.md) of a moving charge gives the power per unit solid angle, per unit time of the charge:

$$
\frac{\dd P}{\dd\Omega} = \frac{q^2}{16\pi^2\varepsilon_0c^3}\,\frac{\left|\vers d\times[(\vers d - \vec\beta)\times\vec a]\right|^2}{\kappa^5},\qquad \kappa = 1 - \vers d\cdot\vec\beta
$$

Let $\theta$ be the angle of $\vers d$ from the velocity, and $\varphi$ the angle of $\vers d$ around it, starting from the direction of $\vec a$. Then $\vers d\cdot\vec\beta = \beta\cos\theta$ and $\vers d\cdot\vec a = a\sin\theta\cos\varphi$. The double product is $(\vers d\cdot\vec a)(\vers d - \vec\beta) - \kappa\vec a$. Square it, using $|\vers d - \vec\beta|^2 = 1 - 2\beta\cos\theta + \beta^2 = 2\kappa - 1/\gamma^2$ and $\vec\beta\cdot\vec a = 0$:

$$
(\vers d\cdot\vec a)^2\left(2\kappa - \frac{1}{\gamma^2}\right) - 2\kappa(\vers d\cdot\vec a)^2 + \kappa^2a^2 = \kappa^2a^2 - \frac{(\vers d\cdot\vec a)^2}{\gamma^2}
$$

Therefore

$$
\frac{\dd P}{\dd\Omega} = \frac{q^2a^2}{16\pi^2\varepsilon_0c^3}\,\frac{1}{(1 - \beta\cos\theta)^3}\left[1 - \frac{\sin^2\theta\cos^2\varphi}{\gamma^2(1 - \beta\cos\theta)^2}\right]
$$

For $\gamma \gg 1$ and small $\theta$, $\cos\theta \approx 1 - \theta^2/2$ and $1 - \beta \approx 1/2\gamma^2$, so

$$
1 - \beta\cos\theta \approx \frac{1 + \gamma^2\theta^2}{2\gamma^2}
$$

It is tiny only for $\theta \lesssim 1/\gamma$, and there $\kappa^{-3}$ is of order $\gamma^6$. The radiation is squeezed into a cone of half-angle about $1/\gamma$ around the velocity. In the plane of the orbit ($\cos^2\varphi = 1$) the bracket vanishes at $\gamma\theta = 1$, exactly at $\cos\theta = \beta$: a dark direction separates the main beam from weak side lobes.

## The pulse

An observer in the plane of the orbit sees the beam sweep past. How long is the flash? Let the charge emit at time $t'$, when its velocity makes the angle $\theta = vt'/\rho$ with the line of sight. The field that leaves during $\dd t'$ arrives during $\dd t = \kappa\,\dd t'$, because the charge runs after its own light. With $u = \gamma\theta$ and $\dd t' \approx \rho\,\dd u/\gamma c$,

$$
t = \int\frac{1 + u^2}{2\gamma^2}\,\frac{\rho}{\gamma c}\,\dd u = \frac{\rho}{2\gamma^3c}\left(u + \frac{u^3}{3}\right)
$$

The field in the plane of the orbit is proportional to $(\cos\theta - \beta)/\kappa^3$, which in the same approximation gives

$$
E(t) \propto \frac{1 - u^2}{(1 + u^2)^3}
$$

The field is strong and of one sign between its two zeros at $u = \pm1$, and weak and reversed outside. The time between the zeros is

$$
\Delta t = 2\cdot\frac{\rho}{2\gamma^3c}\cdot\frac43 = \frac{4\rho}{3\gamma^3c} = \frac{2}{\omega_c},\qquad \omega_c = \frac{3\gamma^3c}{2\rho}
$$

A pulse this short contains angular frequencies up to about $\omega_c$, the **critical frequency**. One factor $1/\gamma$ comes from the narrow beam, and $1/\gamma^2$ from the charge chasing its light. Compared with the angular frequency of the orbit, $c/\rho$, it is higher by $\tfrac32\gamma^3$.

![Left: angular pattern of the radiated power in the plane of the orbit for a slow charge (dashed) and at 0.9 c (solid); the two are not on the same scale. The acceleration points up, the velocity to the right; the side lobes at 0.9 c are too weak to be seen. Right: electric field received by an observer in the plane of the orbit as the beam sweeps past, against time in units of the inverse critical frequency. The field changes sign where the dark direction crosses the observer](../../../figures/electromagnetism/radiation/synchrotron-beam-and-pulse.svg)

## Spectrum and polarization

Resolving the exact pulse into frequencies, and adding over all directions, gives the spectrum, which we quote without proof:

$$
\frac{\dd P}{\dd\omega} = \frac{P}{\omega_c}\,\frac{9\sqrt3}{8\pi}\,F\!\left(\frac{\omega}{\omega_c}\right),\qquad F(x) = x\int_x^\infty K_{5/3}(y)\,\dd y
$$

Here $K_{5/3}$ is a modified [Bessel function](../../differential-equations/special-functions/bessel-functions.md). The spectrum rises as $\omega^{1/3}$, has its maximum at $0.29\,\omega_c$ and falls exponentially above $\omega_c$. Exactly half of the power lies below $\omega_c$, which is why the odd factor $\tfrac32$ is chosen.

Strictly, a single charge on a perfect circle radiates only at multiples of the orbital frequency. With $\gamma^3$ of order $10^{11}$, as in the first example below, the lines are so dense, and in practice so blurred by small variations of the orbit, that the spectrum is continuous.

**Polarization.** In the plane of the orbit $\vers d$, $\vec\beta$ and $\vec a$ all lie in one plane, and so does the field: the light is *completely linearly polarized* in the plane of the orbit. Above and below it the polarization is elliptical. Over all directions and frequencies, $\tfrac78$ of the power belongs to the component parallel to the orbital plane.

## Worked examples

**An X-ray source.** Electrons of $3.0\unit{GeV}$ in magnets that bend them with $\rho = 7.0\unit m$ have $\gamma = 5871$ and need $B = 1.43\unit T$. The cone has the half-angle $1/\gamma = 0.17\unit{mrad}$: at $30\unit m$ from the source it is $5\unit{mm}$. The photon energy at the critical frequency is

$$
\hbar\omega_c = \frac{3\hbar c\gamma^3}{2\rho} = 8.6\unit{keV}
$$

a wavelength of $0.145\unit{nm}$, the size of an atom. The pulse of one electron lasts $\Delta t = 1.5\times10^{-19}\unit s$. In these magnets each electron loses $U = 1.02\unit{MeV}$ per turn. A stored current of $0.50\unit A$ therefore radiates $0.51\unit{MW}$, which radio-frequency cavities must replace.

**Electrons and protons at the energy frontier.** In a tunnel $27\unit{km}$ round, the electron-positron collider LEP ran at up to $104.5\unit{GeV}$ per beam. With $\rho \approx 3.0\unit{km}$ the loss is $3.5\unit{GeV}$ per turn, over $3\%$ of the energy. The same tunnel now holds the LHC. A proton of $6.8\unit{TeV}$ with $\rho \approx 2.8\unit{km}$ loses only $5.9\unit{keV}$ per turn. This is why the most energetic circular machines use protons, and why electrons of still higher energy call for larger rings or straight accelerators.

## Checks and limiting cases

- **Total from pattern.** Integrating $\dd P/\dd\Omega$ over all directions gives the total $P$; done numerically for $\beta = 0.5$ and $0.9$, it agrees.
- **Slow charge.** For $\beta \to 0$ the pattern becomes $1 - \sin^2\theta\cos^2\varphi$, that is the squared sine of the angle from $\vec a$, as Larmor found.
- **Dimensions.** $q^2/\varepsilon_0\rho$ is an energy, and so is $U$. $\gamma^3c/\rho$ is a frequency.
- **Straight path.** For $\rho \to \infty$ at fixed energy, $P$, $U$ and $\omega_c$ go to zero.

## Common mistakes and limits

- **Expecting radiation at the orbital frequency.** This holds for $\gamma \approx 1$ only (cyclotron radiation).
- **Taking the $1/\gamma$ cone for all wavelengths.** It is typical of light near $\omega_c$. At $\omega \ll \omega_c$ the light spreads over a wider angle.
- **Comparing with linear acceleration carelessly.** For equal *force*, a force across the motion radiates $\gamma^2$ times more than one along it. Relativistic electrons lose very little by radiation in a linear accelerator.
- **Forgetting coherence.** Electrons in a bunch shorter than the wavelength radiate in step, with a power proportional to the square of their number. In storage rings this can matter at long wavelengths, not for X-rays.
- **Classical limits.** If $\hbar\omega_c$ approached $E$, each photon would take away a large part of the energy, and quantum theory would be needed.

## Connections

The page applies the exact [fields of a moving charge](lienard-wiechert-potentials.md), and the generalized [Larmor formula](larmor-formula.md), to an arc. Magnets of alternating polarity, called *undulators*, make the pulses of successive bends interfere and concentrate the light in narrow lines. In space, electrons with a wide range of energies in weak magnetic fields give *astrophysical synchrotron emission*. The gradual loss of energy also shrinks the oscillations of electrons around their orbit, an effect used in *accelerator physics*, and is a mild form of *radiation reaction*.
