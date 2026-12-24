---
id: atomic-molecular-optical-physics/radiation-matter-interaction/electric-dipole-transitions
title: "Electric dipole transitions"
summary: "Radiative transitions driven by the coupling of the atomic dipole moment to the electric field."
prerequisites: [atomic-molecular-optical-physics/one-electron-atoms/fine-structure]
tags: [electric-dipole, radiative-transitions, einstein-coefficients, spontaneous-emission, oscillator-strength, dipole-approximation]
aliases: [transizioni di dipolo elettrico, approssimazione di dipolo, transizioni radiative]
references:
  - title: "Einstein coefficients"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Einstein_coefficients"
    license: "CC-BY-SA-4.0"
    note: "Detailed-balance link between A and B, B from the dipole approximation in time-dependent perturbation theory, A needing the quantized field, oscillator strength."
  - title: "Selection rule"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Selection_rule"
    license: "CC-BY-SA-4.0"
    note: "Parity of electric and magnetic multipoles, spin rule and intercombination lines, forbidden meaning electric-dipole-forbidden."
  - title: "Lyman-alpha line"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lyman-alpha_line"
    license: "CC-BY-SA-4.0"
    note: "Wavelength 121.567 nm and fine-structure doublet of the hydrogen 2p to 1s line."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
An atom in an excited state does not stay there forever, and an atom in a light beam can absorb a photon and jump up. Almost all of the bright lines in atomic spectra come from one mechanism. The oscillating electric field of the light pushes the electron cloud back and forth and gives the atom an oscillating electric dipole moment. When the light's frequency matches the energy difference between two levels, that push drives the atom from one level to the other. Run in reverse, the same coupling lets an excited atom radiate like a tiny antenna. These **electric dipole transitions**, or E1 transitions, are the strongest radiative processes in atoms. They are fast, typically nanoseconds for visible and ultraviolet lines, and they obey a short list of selection rules. Whenever a transition is "forbidden", it means forbidden in this approximation, and it then proceeds by much weaker processes.

## The dipole approximation

An electron of charge $-e$ at position $\vec r$ relative to the nucleus, in an electric field $\vec E(t)$, has the extra energy

$$
H'(t) = -\vec d\cdot\vec E(t), \qquad \vec d = -e\,\vec r,
$$

where $\vec d$ is the electric dipole moment operator, in $\mathrm{C\,m}$ (for several electrons, sum $-e\vec r_i$). This form assumes the field is the same everywhere over the atom. A light wave varies as $e^{i\vec k\cdot\vec r}$, so the assumption is that $ka \ll 1$, with $a$ the size of the atom and $k = 2\pi/\lambda$ the wavenumber. For the hydrogen line at $121.6\unit{nm}$, $ka_0 = 2.7\times10^{-3}$, where $a_0 = 0.0529\unit{nm}$ is the Bohr radius. The next terms of the expansion, the magnetic dipole (M1) and electric quadrupole (E2) couplings, give rates smaller by a factor of order $(ka)^2$: about $10^{-5}$ to $10^{-7}$ for optical lines. The magnetic field of the wave also acts on the electron, but its force is smaller by the electron's speed over $c$, about $\alpha \approx 1/137$, and it belongs to the M1 term.

The key quantity is the **transition dipole moment** between a lower state $a$ and an upper state $b$,

$$
\vec d_{ba} = \langle b|\vec d|a\rangle = -e\,\langle b|\vec r|a\rangle .
$$

It is not the permanent dipole of either state: a hydrogen eigenstate of definite parity has none. It measures how strongly the field mixes the two states.

## Absorption and stimulated emission

Let a field $\vec E = E_0\,\hat\varepsilon\cos\omega t$ act on an atom in state $a$, where $\hat\varepsilon$ is the polarization. First-order time-dependent perturbation theory gives the amplitude to find the atom in $b$ after a time $t$. Keeping only the term that can be resonant, with detuning $\Delta = \omega - \omega_{ba}$ and $\hbar\omega_{ba} = E_b - E_a$,

$$
P_{a\to b}(t) = \frac{|\vec d_{ba}\cdot\hat\varepsilon|^2E_0^2}{4\hbar^2}\,\frac{\sin^2(\Delta t/2)}{(\Delta/2)^2}.
$$

For a strictly monochromatic field this oscillates; that regime leads to *Rabi oscillations*. For light spread over many frequencies, such as thermal radiation, add the probabilities of all frequency components. A component in $\dd\omega$ has energy density $\varepsilon_0E_0^2/2 = \rho(\omega)\,\dd\omega$, where $\rho(\omega)$ is the spectral energy density per unit angular frequency, in $\mathrm{J\,s\,m^{-3}}$. So replace $E_0^2$ by $2\rho\,\dd\omega/\varepsilon_0$ and integrate. Since $\int \sin^2(\Delta t/2)/(\Delta/2)^2\,\dd\Delta = 2\pi t$, the probability grows linearly in time, at the rate

$$
W_{a\to b} = \frac{\pi\,|\vec d_{ba}\cdot\hat\varepsilon|^2}{\varepsilon_0\hbar^2}\,\rho(\omega_{ba})
\;\xrightarrow{\text{isotropic}}\;
\frac{\pi\,|\vec d_{ba}|^2}{3\varepsilon_0\hbar^2}\,\rho(\omega_{ba}).
$$

The factor $1/3$ is the average of $\cos^2\theta$ over random directions of polarization. The coefficient $B = \pi|\vec d_{ba}|^2/(3\varepsilon_0\hbar^2)$ is the Einstein $B$ coefficient for absorption. The same calculation started in $b$ gives the same rate down to $a$. That is *stimulated emission*, with an equal $B$ for non-degenerate levels.

## Spontaneous emission

An isolated excited atom also decays with no light present. A classical field cannot explain this, since $H'$ vanishes with $\vec E$. A fully quantum treatment needs the quantized electromagnetic field, but Einstein found the answer in 1916–1917 by a thermodynamic argument. Put atoms in [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md) at temperature $T$. In equilibrium, upward and downward transitions balance, the populations follow the Boltzmann ratio, and $\rho$ must be Planck's spectrum $\rho(\omega) = (\hbar\omega^3/\pi^2c^3)/(e^{\hbar\omega/k_BT}-1)$. This works for every $T$ only if a spontaneous rate $A$ exists with $A/B = \hbar\omega^3/(\pi^2c^3)$. Hence

$$
A_{b\to a} = \frac{\omega_{ba}^3\,|\vec d_{ba}|^2}{3\pi\varepsilon_0\hbar c^3}.
$$

$A$ is in $\mathrm{s^{-1}}$. When the lower level has several degenerate sublevels, $|\vec d_{ba}|^2$ is summed over them. The lifetime of the upper level is $\tau = 1/\sum A$, summed over every lower level it can decay to. Two features stand out: the $\omega^3$ factor makes ultraviolet transitions far faster than infrared ones with similar matrix elements, and the rate is a property of the atom alone.

A convenient dimensionless measure of line strength is the **oscillator strength**,

$$
f_{ab} = \frac{2m\,\omega_{ba}}{3\hbar e^2}\sum_{b'}|\vec d_{b'a}|^2,
$$

summed over the sublevels $b'$ of the upper level, with $m$ the electron mass. The Thomas–Reiche–Kuhn sum rule says that the $f$ values from one state to all others add up to the number of electrons. For one electron in its ground state every term is positive, so no line can exceed $f = 1$; atoms with several outer electrons can have stronger ones.

## Which transitions are allowed

The operator $\vec r$ is odd under inversion, so $\langle b|\vec r|a\rangle$ vanishes unless $a$ and $b$ have **opposite parity**. Its components are proportional to the $\ell=1$ [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md), so for one electron the [Wigner–Eckart theorem](../../algebra/lie-groups-and-lie-algebras/wigner-eckart-theorem.md) allows only $\Delta\ell = \pm1$ and $\Delta m = 0, \pm1$. $\Delta m = 0$ couples to light polarized along the quantization axis, and $\Delta m = \pm1$ to circular polarization. The operator does not touch spin, so the spin is unchanged. For [fine-structure](../one-electron-atoms/fine-structure.md) levels, this gives $\Delta j = 0, \pm 1$, with no $j=0\to j=0$. The full set of rules, and how they bend in many-electron atoms, is the subject of *selection rules*.

## Worked example: the hydrogen $2p$ lifetime

The $2p$ state can decay only to $1s$. Take the upper sublevel $m=0$. The angular integrals leave only $z$, and the radial functions give

$$
\langle 1s|z|2p,0\rangle = \frac{128\sqrt2}{243}\,a_0 = 0.745\,a_0 ,
$$

so $|\vec d_{ba}| = 0.745\,ea_0 = 0.745\times8.478\times10^{-30} = 6.32\times10^{-30}\unit{C\,m}$. The energy difference is $\tfrac34\times13.606\unit{eV} = 10.204\unit{eV}$, so $\omega = 1.550\times10^{16}\unit{s^{-1}}$ and $\lambda = 121.5\unit{nm}$, the Lyman-α line. Then

$$
A = \frac{(1.550\times10^{16})^3\,(6.32\times10^{-30})^2}{3\pi\,(8.854\times10^{-12})(1.0546\times10^{-34})(2.998\times10^{8})^3}
= 6.27\times10^{8}\unit{s^{-1}},
$$

and $\tau = 1.60\unit{ns}$. The other sublevels give the same rate, as they must by rotational symmetry. With the reduced mass of the electron, $A$ scales like the reduced mass and drops to $6.26\times10^8\unit{s^{-1}}$, and $\lambda$ becomes the measured $121.57\unit{nm}$. In absorption, the oscillator strength of $1s\to2p$ is $f = 0.416$: summing over the three $2p$ sublevels gives $3\times(0.745\,a_0)^2$, and $2m\omega a_0^2/(3\hbar) = \tfrac23\times(10.204/27.211)$.

The figure collects the rates for $n\le3$. The $3p$ level decays both to $1s$ ($1.67\times10^8\unit{s^{-1}}$) and to $2s$ ($2.25\times10^7\unit{s^{-1}}$). Its lifetime is $1/(1.90\times10^8\unit{s^{-1}}) = 5.27\unit{ns}$, and $88\,\%$ of its decays emit Lyman-β. The $2s$ level has no E1 decay to $1s$, since $\ell=0\to0$ is forbidden; its only E1 channel, to the $2p_{1/2}$ level just below it across the Lamb shift, is negligibly slow because of the tiny frequency. It is metastable, emptied only by much slower processes or by collisions.

![Allowed electric dipole decays of the hydrogen levels with n = 2 and 3, arranged in columns by orbital angular momentum, with each spontaneous rate computed from the exact radial functions. Every arrow changes ℓ by one; the 2s level has no dipole decay to 1s.](../../../figures/atomic-molecular-optical-physics/radiation-matter-interaction/hydrogen-dipole-rates.svg)

## Checks

- **Dimensions.** $\omega^3|d|^2/(\varepsilon_0\hbar c^3)$ has units $\mathrm{s^{-3}\,C^2m^2/(C^2J^{-1}m^{-1}\cdot J\,s\cdot m^3s^{-3})} = \mathrm{s^{-1}}$.
- **Classical antenna.** A classical dipole $d_0\cos\omega t$ radiates the average Larmor power $\omega^4d_0^2/(12\pi\varepsilon_0c^3)$. Take $d_0 = 2|\vec d_{ba}|$, the amplitude of the real dipole $\vec d_{ba}e^{-i\omega t} + \vec d_{ab}e^{i\omega t}$ built from the two matrix elements. Dividing the power by the photon energy $\hbar\omega$ then gives exactly $A$, as the correspondence principle suggests.
- **Scaling with $Z$.** In a hydrogen-like ion $\omega\propto Z^2$ and $|\vec d|\propto 1/Z$, so $A\propto Z^4$. Lyman-α of He$^+$ decays 16 times faster.
- **Small parameter.** $A/\omega = 4\times10^{-8}$ for Lyman-α, so the level is very sharp compared with its own frequency. This is what justifies perturbation theory.
- **Strong fields.** In a laser of intensity $1\unit{W/cm^2}$ the field amplitude is $2.7\times10^3\unit{V/m}$ and $|\vec d|E_0/\hbar = 1.6\times10^8\unit{s^{-1}}$, about a quarter of $A$. At higher intensities it exceeds $A$: first-order theory then fails, and the populations oscillate instead of growing linearly.

## Common mistakes

- **Mixing spectral densities.** $\rho$ per unit frequency $\nu$ is $2\pi$ times $\rho$ per unit angular frequency, and the $B$ coefficient changes accordingly. Keep one convention.
- **Forgetting the orientation average.** For atoms aligned with a polarized beam, $|\vec d\cdot\hat\varepsilon|^2$ replaces $|\vec d|^2/3$.
- **Confusing matrix element and amplitude.** The classical dipole that reproduces $A$ has amplitude $2|\vec d_{ba}|$, not $|\vec d_{ba}|$, because a real oscillation is the sum of two complex exponentials.
- **Summing sublevels the wrong way.** For a rate, sum over final sublevels and average over initial ones.
- **Reading "forbidden" as "impossible".** A forbidden line can still appear through M1, E2 or two-photon decay, only far more slowly.
- **Expecting the semiclassical theory to give $A$.** Treating the atom quantum mechanically and the light classically gives absorption and stimulated emission but no spontaneous decay.

## Connections

The page builds on the [fine structure](../one-electron-atoms/fine-structure.md) levels, whose labels $n\ell_j$ name the states between which transitions occur. Lyman-α is in fact a doublet, $2p_{3/2}\to1s_{1/2}$ and $2p_{1/2}\to1s_{1/2}$, at $121.5668$ and $121.5674\unit{nm}$. Angular factors come from [Clebsch–Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md). In the *helium atom*, the rule that E1 keeps the spin unchanged separates the singlet and triplet spectra. Later pages build on the results here. *Selection rules* collects the conditions for $\vec d_{ba}\neq0$. *Spectral linewidths* starts from $\tau = 1/\sum A$: the natural width of Lyman-α is $A/2\pi = 100\unit{MHz}$. *Rabi oscillations* treats the strong-field regime where first-order theory fails.
