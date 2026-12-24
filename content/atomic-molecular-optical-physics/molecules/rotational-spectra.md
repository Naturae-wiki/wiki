---
id: atomic-molecular-optical-physics/molecules/rotational-spectra
title: Rotational spectra
summary: Absorption and emission lines from transitions between rotational levels of a molecule.
prerequisites: [atomic-molecular-optical-physics/molecules/born-oppenheimer-approximation]
tags: [molecules, spectroscopy, rigid-rotor, microwave, selection-rules]
aliases: [spettri rotazionali, rotatore rigido]
references:
  - title: Rotational spectroscopy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Rotational_spectroscopy
    license: CC-BY-SA-4.0
    note: Checked the dipole requirement, the rule on J, the 2B line spacing, the effect of centrifugal distortion, the 2J+1 degeneracy and the classes of rotors.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A molecule in a gas tumbles freely, but quantum mechanics allows it to rotate only with certain energies. When it passes from one of these energies to the next, it absorbs or emits a photon, usually in the microwave or far infrared. The resulting lines are almost equally spaced, and their spacing gives the distance between the atoms with a precision of many digits. The same lines reach us from cold gas in space: the emission of carbon monoxide at a wavelength of $2.6\unit{mm}$ is a standard tool for mapping the clouds in which stars form.

## The idea in words

Think of a diatomic molecule as a dumbbell of fixed length. Classically it could spin at any rate. In quantum mechanics its angular momentum is quantized, and so is its energy. The steps between neighbouring levels grow as the rotation becomes faster.

To absorb light, the molecule needs a handle for the electric field. If one end is slightly positive and the other slightly negative, the rotating molecule is a rotating electric dipole, and it exchanges energy with a wave of the right frequency. A photon carries one unit of angular momentum, so the rotation changes by one step at a time. Since each step is a little larger than the last by a constant amount, the lines form an even ladder in frequency.

![Left: rotational levels of a rigid molecule in units of B, with the allowed absorptions and their energies. Right: calculated absorption spectrum of carbon monoxide at 300 K, solid lines, and at 10 K, dashed lines with dots shifted slightly to the left; each spectrum is scaled to its strongest line](../../../figures/atomic-molecular-optical-physics/molecules/co-rotational-spectrum.svg)

## Precise statement

Let two nuclei of masses $m_1$, $m_2$ be at a fixed distance $r$. Their relative motion is that of one particle with the [reduced mass](../../mechanics/gravitation-and-central-forces/reduced-mass.md) $\mu=m_1m_2/(m_1+m_2)$, and the [moment of inertia](../../mechanics/rigid-body/moment-of-inertia.md) about the centre of mass is $I=\mu r^2$. The energy levels of this **rigid rotor** are

$$
E_J=B\,J(J+1),\qquad B=\frac{\hbar^2}{2I},\qquad J=0,1,2,\dots
$$

where $J$ is the rotational quantum number and $B$ the **rotational constant**, here an energy. Spectroscopists often quote $B/h$ in hertz or $B/hc$ in $\mathrm{cm^{-1}}$, where $h$ is the Planck constant, $\hbar=h/2\pi$ and $c$ the speed of light. Each level contains $2J+1$ states, distinguished by the component of the angular momentum along a fixed axis, $M\hbar$ with $M=-J,\dots,J$.

Absorption and emission by the electric dipole of the molecule obey the selection rule $\Delta J=\pm1$ and require a **permanent dipole moment**. The absorption line $J\to J+1$ has the frequency

$$
\nu_J=\frac{E_{J+1}-E_J}{h}=\frac{2B}{h}(J+1).
$$

## Derivation

**Levels.** In the [Born-Oppenheimer approximation](born-oppenheimer-approximation.md) the nuclei move on a potential curve $U(r)$. If $r$ is held at a fixed value, the only energy that can vary is the kinetic energy of rotation. Classically this is $L^2/2I$, with $L$ the magnitude of the angular momentum. In quantum mechanics $L^2$ has the eigenvalues $\hbar^2J(J+1)$, and its eigenfunctions are the spherical harmonics $Y_{JM}(\theta,\varphi)$, where $\theta$ and $\varphi$ are the polar angles of the molecular axis. Substitution gives $E_J=\hbar^2J(J+1)/2I$.

**Selection rule.** A molecule of dipole moment $d$ pointing along its axis has the component $d\cos\theta$ along the electric field of the light, taken as the polar axis. The probability of a transition is proportional to the square of

$$
d\int Y^*_{J'M'}\cos\theta\,Y_{JM}\sin\theta\,\dd\theta\,\dd\varphi .
$$

The spherical harmonics satisfy $\cos\theta\,Y_{JM}=a\,Y_{J+1,M}+b\,Y_{J-1,M}$, with coefficients $a$ and $b$ that depend on $J$ and $M$. As they are orthogonal to each other, the integral vanishes unless $J'=J\pm1$. For $d=0$ it always vanishes.

**Line frequencies.** The difference $(J+1)(J+2)-J(J+1)=2(J+1)$ gives the formula above, and neighbouring lines are separated by $2B/h$.

**Stretching.** A real bond is a spring, with force constant $k$, and rotation stretches it. The centrifugal force at angular momentum $L$ is $L^2/\mu r^3$, so the length grows by $x=L^2/k\mu r^3$. To first order, a constant force $f$ acting on a spring lowers the energy by $f^2/2k$, here by $L^4/2k\mu^2r^6$. Inserting $L^2=\hbar^2J(J+1)$, $\hbar^2/\mu r^2=2B$ and the vibrational angular frequency $\omega=\sqrt{k/\mu}$,

$$
E_J=BJ(J+1)-D\,J^2(J+1)^2,\qquad D=\frac{4B^3}{(\hbar\omega)^2}.
$$

The line frequencies become $\nu_J=[2B(J+1)-4D(J+1)^3]/h$: the lines move slightly closer together as $J$ grows.

## Line strengths and temperature

The levels are populated by thermal collisions. At absolute temperature $T$ the fraction of molecules in level $J$ is

$$
\frac{N_J}{N}=\frac{(2J+1)\,e^{-E_J/k_\text BT}}{Z},\qquad Z=\sum_J(2J+1)\,e^{-E_J/k_\text BT},
$$

where $k_\text B$ is the Boltzmann constant. The number of states grows with $J$ while the exponential falls, so the population has a maximum. Setting to zero the derivative of the logarithm, $2/(2J+1)-(2J+1)B/k_\text BT$, gives

$$
J_\text{max}\approx\sqrt{\frac{k_\text BT}{2B}}-\frac12 .
$$

The strongest *absorption* lies at higher $J$. The strength of a line also contains its frequency and a factor $J+1$ from the dipole integral, and stimulated emission must be subtracted, which penalizes the lines of low frequency.

## Worked example: carbon monoxide

The first three lines of $^{12}\mathrm C^{16}\mathrm O$ are measured at $115.271$, $230.538$ and $345.796\unit{GHz}$.

**Constants.** Dividing by $J+1$ gives $115.271$, $115.269$ and $115.265\unit{GHz}$: almost constant, as the rigid rotor predicts, with the small decrease expected from stretching. The fit gives $B/h=57.636\unit{GHz}$, or $B/hc=1.9225\unit{cm^{-1}}$, and $D/h=0.18\unit{MHz}$.

**Bond length.** The moment of inertia is $I=h/[8\pi^2(B/h)]=1.4560\times10^{-46}\unit{kg\,m^2}$. The reduced mass is $\mu=12.000\times15.995/27.995=6.8562\unit u=1.1385\times10^{-26}\unit{kg}$. Therefore

$$
r=\sqrt{I/\mu}=1.131\times10^{-10}\unit m=0.1131\unit{nm}.
$$

This is an average over the zero-point vibration, slightly more than the distance at the minimum of the potential, $0.1128\unit{nm}$.

**Temperature.** For the $J=1$ level, $E_1/k_\text B=2B/k_\text B=5.5\unit K$, so even a cloud at $10\unit K$ excites it. There the fractions in $J=0,1,2,3$ are $25$, $43$, $24$ and $6$ per cent. At $300\unit K$ the most populated level is $J=7$, with $8.2$ per cent of the molecules, and the strongest absorption is $J=12\to13$ near $50\unit{cm^{-1}}$, as in the figure.

## Checks

**Stretching from the vibration.** Carbon monoxide vibrates with $\hbar\omega/hc=2170\unit{cm^{-1}}$. The formula, with the constant $1.931\unit{cm^{-1}}$ that belongs to the minimum of the potential, predicts $D/hc=4(1.931)^3/2170^2=6.12\times10^{-6}\unit{cm^{-1}}$, or $0.183\unit{MHz}$, in agreement with the value from the lines.

**Isotopes.** Replacing $^{12}\mathrm C$ by $^{13}\mathrm C$ leaves the bond length nearly unchanged and raises $\mu$. The first line should move to $115.271\times6.8562/7.1724=110.19\unit{GHz}$. It is observed at $110.20\unit{GHz}$; the difference reflects the slightly smaller vibration of the heavier molecule.

**Classical limit.** For large $J$, $\nu_J\approx2BJ/h=\hbar J/2\pi I$. With $L\approx\hbar J$ this is $L/2\pi I$, the rotation frequency of a classical dumbbell, which would radiate at just that frequency.

**Dimensions.** $\hbar^2/I$ has units $\mathrm{J^2\,s^2/(kg\,m^2)}=\mathrm J$, as an energy must.

## Common mistakes

- **Expecting a spectrum from every molecule.** $\mathrm{N_2}$, $\mathrm{O_2}$ and $\mathrm{H_2}$ rotate too, but by symmetry they have no electric dipole, and so no ordinary rotational absorption of this kind. Their rotation is seen in *Raman scattering*, where the rule is $\Delta J=0,\pm2$.
- **Confusing equal spacing of lines with equal spacing of levels.** The levels spread out as $J(J+1)$; it is their *differences* that increase in equal steps.
- **Forgetting the degeneracy.** Without the factor $2J+1$, the lowest level would seem the most populated at every temperature. In carbon monoxide at $300\unit K$ it holds less than $1$ per cent of the molecules.
- **Looking for rotational zero-point energy.** The lowest energy is exactly zero. A molecule with $J=0$ has no preferred direction, so the uncertainty principle is not violated.
- **Using one constant for every molecule shape.** A non-linear molecule has three principal moments of inertia. Methane, with three equal ones, has no permanent dipole; water, with three different ones, has an irregular and dense spectrum.

## Connections

The page studies one part of the nuclear motion that the [Born-Oppenheimer approximation](born-oppenheimer-approximation.md) separates from the electrons. *Vibrational spectra* treats the other part, and shows rotational lines on both sides of each vibrational one. Both structures appear again in *electronic spectra*. The classical counterpart of the energy used here is the [rotational kinetic energy](../../mechanics/rigid-body/rotational-kinetic-energy.md) of a rigid body.
