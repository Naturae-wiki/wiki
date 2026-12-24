---
id: atomic-molecular-optical-physics/many-electron-atoms/auger-effect
title: Auger effect
summary: Non-radiative decay of an inner-shell vacancy in which the released energy ejects another electron.
prerequisites: [atomic-molecular-optical-physics/many-electron-atoms/x-ray-spectra-and-moseleys-law]
tags: [auger-effect, inner-shells, fluorescence-yield, autoionization, electron-spectroscopy]
aliases: [effetto Auger]
references:
  - title: "XrayDB: X-ray Reference Data in SQLite"
    author: "M. Newville and contributors"
    url: "https://github.com/xraypy/XrayDB"
    license: "public-domain"
    note: "Edge energies, fluorescence yields, vacancy widths and Coster-Kronig probabilities, read with the Python package xraydb."
  - title: "NIST Atomic Spectra Database, Ne I, Ne II, Ne III, Na I and Na II"
    author: "A. Kramida, Yu. Ralchenko, J. Reader and NIST ASD Team"
    url: "https://physics.nist.gov/PhysRefData/ASD/levels_form.html"
    license: "public-domain"
    note: "Ionization energies of Ne, Ne⁺ and Na, and levels of Ne²⁺ and Na⁺, read from the copies shipped with the Python packages mendeleev and PyNeb."
  - title: "Auger effect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Auger_effect"
    license: "CC-BY-SA-4.0"
    note: "Checked the observations by Meitner (1922) and Auger (1923), and that Auger decay prevails in light atoms and photon emission in heavy ones."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An atom that has lost a $1s$ electron holds a large excess of energy. One way to release it is an X-ray photon. In light atoms this is the rare way. In neon, $98$ of $100$ such atoms emit an electron instead. This process is the Auger effect. It was observed by Lise Meitner in 1922 and independently by Pierre Auger in 1923, who saw the electron tracks in a cloud chamber.

## The idea in words

An electron of a higher shell falls into the inner vacancy. The energy set free does not have to become light. The electrons repel each other, and through this repulsion the falling electron can hand its energy to another electron of the same atom. If the energy exceeds what binds the second electron, that electron leaves.

The atom starts with one vacancy and ends with two, in higher shells. The ejected **Auger electron** has a definite energy, fixed by the levels of the atom. It does not remember how the first vacancy was made.

It is tempting to imagine that the atom first emits a photon and then absorbs it again. No photon is needed. The process is a single step caused by the electrostatic repulsion, and it also occurs between states for which an electric dipole photon is forbidden.

![Left: an L electron fills the K vacancy of neon and the energy leaves as a photon, or is passed to a second L electron that leaves the atom. Right: percentage of K vacancies that decay by X-ray (blue circles, solid curve) and by Auger electron (red squares, dashed curve) against atomic number; the two are equal near 31.](../../../figures/atomic-molecular-optical-physics/many-electron-atoms/auger-yield.svg)

## Precise statement

An Auger transition is named by three shells: the initial vacancy, the shell of the electron that fills it, and the shell of the ejected electron. In K-L$_1$-L$_{2,3}$ a K vacancy ends as one vacancy in L$_1$ and one in L$_2$ or L$_3$. The family K-L-L is written KLL. The last two labels can be exchanged, because the electrons are identical and only the pair of final vacancies has a meaning.

Let $E_\text{K}$ be the energy of the ion with a K vacancy and $E_{XY}$ that of the ion with two vacancies in $X$ and $Y$, both measured from the neutral atom. For an isolated atom the kinetic energy of the electron, neglecting the tiny recoil of the ion, is

$$
E_\text{kin} = E_\text{K}-E_{XY} .
$$

The transition is possible if this is positive. The energy $E_{XY}$ is larger than the sum $E_X+E_Y$ of two single edges, because the second electron is removed from an ion. A simple estimate takes one of the two edges from the next element, whose nuclear charge is larger by one:

$$
E_\text{kin}\approx E_\text{K}(Z)-E_X(Z)-E_Y(Z+1).
$$

The vacancy decays at a total rate $\Gamma/\hbar = 1/\tau$, where $\tau$ is its mean life and $\Gamma$, an energy, is the width of the level. Both channels contribute: $\Gamma = \Gamma_\text{X}+\Gamma_\text{A}$, for X-ray photons and Auger electrons. The **fluorescence yield** is the fraction of vacancies that emit a photon,

$$
\omega = \frac{\Gamma_\text{X}}{\Gamma_\text{X}+\Gamma_\text{A}} .
$$

## Why light atoms prefer the electron

Compare how the two rates grow with $Z$, treating the inner orbitals as hydrogen-like. Lengths then scale as $a_0/Z$ and energies as $Z^2E_h$, with $a_0$ the Bohr radius and $E_h = e^2/4\pi\varepsilon_0a_0 = 27.2\unit{eV}$.

**Photon.** The rate of an electric dipole transition is proportional to $\nu^3|d|^2$, where $\nu$ is the frequency and $d$ the matrix element of the dipole. With $\nu\propto Z^2$ and $d\propto 1/Z$,

$$
\Gamma_\text{X}\propto (Z^2)^3\,(Z^{-1})^2 = Z^4 .
$$

**Electron.** By Fermi's golden rule, $\Gamma_\text{A}$ is $2\pi|M|^2$ summed over the final states, where $M$ is the matrix element of the repulsion between the pair of bound electrons and the pair formed by the filled $1s$ orbital and the outgoing wave:

$$
M = \iint\varphi_{1s}^*(\vec r_1)\,\varphi_E^*(\vec r_2)\,\frac{e^2}{4\pi\varepsilon_0r_{12}}\,\varphi_{2p}(\vec r_1)\,\varphi_{2p'}(\vec r_2)\,\dd^3r_1\,\dd^3r_2 ,
$$

minus or plus the term with $1s$ and $E$ exchanged, depending on the spins. The outgoing wave is normalized per unit energy, $\int\varphi_E^*\varphi_{E'}\,\dd^3r = \delta(E-E')$. Set $\vec r = a_0\vec\rho/Z$.

- Each bound orbital is $(Z/a_0)^{3/2}$ times a function of $\vec\rho$.
- The outgoing wave is $(Z/a_0)^{3/2}(Z^2E_h)^{-1/2}$ times such a function. The second factor comes from the delta function of energy.
- The volume elements give $(a_0/Z)^6$, and the repulsion gives $ZE_h/\rho_{12}$.

All the lengths cancel, and

$$
M\propto ZE_h\,(Z^2E_h)^{-1/2} = E_h^{1/2},\qquad \Gamma_\text{A}\propto E_h\,Z^0 .
$$

In this model the Auger width does not depend on $Z$. A strong attraction makes the repulsion between the inner electrons larger, but also makes the outgoing electron faster, and the two effects compensate.

**The yield.** Writing $\Gamma_\text{A}/\Gamma_\text{X} = (Z_0/Z)^4$, with a constant $Z_0$,

$$
\omega = \frac{Z^4}{Z^4+Z_0^4} .
$$

A fit to the tabulated K-shell yields from $Z=10$ to $60$ gives $Z_0 = 31.3$ and follows the data within $0.04$. The two channels are equally likely near gallium, $Z = 31$.

## Worked example: neon

**Energies.** The K edge of neon is $870.2\unit{eV}$. Removing two outer electrons costs $21.565+40.963 = 62.53\unit{eV}$ and leaves Ne$^{2+}$ in the lowest level of $2s^2\,2p^4$, which is $^3P_2$. (In the notation $^{2S+1}L_J$ of *LS coupling*, the letters S, P, D give the total orbital quantum number $L = 0,1,2$, $S$ is the total spin and $J$ the total angular momentum.) The other terms are known from optical spectra: $^1D$ is $3.20\unit{eV}$ higher and $^1S$ $6.91\unit{eV}$ higher. The K-L$_{2,3}$-L$_{2,3}$ electrons therefore have

$$
E_\text{kin}(^1D) = 870.2-62.53-3.20 = 804.5\unit{eV},\qquad E_\text{kin}(^1S) = 800.8\unit{eV}.
$$

For the final configuration $2s\,2p^5$ the terms $^3P$ and $^1P$ lie $25.3$ and $35.9\unit{eV}$ above the lowest level, which gives $782.3$ and $771.8\unit{eV}$.

**A missing line.** The term $^3P$ of $2p^4$ would give $807.7\unit{eV}$, but it is forbidden as long as spin-orbit effects are negligible. The ion with a $1s$ vacancy is $^2S$, with $L=0$ and even parity. The repulsion conserves $L$ and parity. The configuration $2p^4$ is even, so the outgoing electron must have even $\ell$. To combine with $L=1$ into a total $L=0$ it would need $\ell=1$, which is odd.

**The estimate.** The rule with the next element, using the tabulated edges $21.7\unit{eV}$ for neon and $30.5\unit{eV}$ for sodium, gives $818\unit{eV}$. This is about $14\unit{eV}$ above the $^1D$ line. Roughly half of the excess comes from the sodium edge, which refers to the metal, where the electrons around the vacancy screen it. Removing a $2p$ electron from a free sodium atom costs $38.0\unit{eV}$, and with this value the estimate is $811\unit{eV}$. The rest shows the limits of the rule, which also ignores the splitting into terms.

**Rates.** The table splits the tabulated total width of the K level into $\omega\Gamma$ and $(1-\omega)\Gamma$.

| Element | $Z$ | $\omega$ | $\Gamma$ (eV) | $\Gamma_\text{X}$ (eV) | $\Gamma_\text{A}$ (eV) |
|---|---|---|---|---|---|
| Ne | 10 | 0.016 | 0.24 | 0.0038 | 0.24 |
| Ar | 18 | 0.109 | 0.68 | 0.074 | 0.61 |
| Cu | 29 | 0.441 | 1.55 | 0.68 | 0.87 |
| Ag | 47 | 0.822 | 6.75 | 5.5 | 1.2 |

From neon to silver $\Gamma_\text{X}$ grows by a factor of about $1440$ and $\Gamma_\text{A}$ by $5$. The Auger width is not strictly constant, because the L electrons of light atoms are far from hydrogen-like, but the contrast is as predicted. In neon the vacancy lives $\tau = \hbar/\Gamma = 2.7\unit{fs}$.

## Checks

- **Size of the photon width.** In hydrogen the $2p\to1s$ rate is $6.27\times10^8\unit{s^{-1}}$. In a full $2p$ subshell three electrons have the right spin to fill the vacancy, so $\Gamma_\text{X}\approx3\hbar\,(6.27\times10^8\unit{s^{-1}})(Z-1)^4 = 1.24\times10^{-6}\unit{eV}\,(Z-1)^4$. For copper this is $0.76\unit{eV}$, against $0.68\unit{eV}$ in the table.
- **Dimensions.** $M^2$ has the units of energy, since $\varphi_E$ carries an extra $E^{-1/2}$. So $2\pi|M|^2$ is a width.
- **Limits.** The formula for $\omega$ tends to $0$ for small $Z$ and to $1$ for large $Z$.
- **Too few electrons.** An isolated ion with one electron left cannot undergo the Auger effect. At least two electrons above the vacancy are needed.

## Common mistakes and limits

- **Taking the energy from the exciting beam.** If the energy of the incoming photon or electron is raised, the Auger line stays where it is. A photoelectron line moves. This is how the two are told apart in a spectrum.
- **Using $E_\text{K}-E_X-E_Y$ with neutral-atom edges.** It ignores the repulsion between the two final vacancies and overestimates the kinetic energy.
- **Applying the K-shell yields to other shells.** For an L$_3$ vacancy the yield is $0.011$ in copper and $0.36$ in lead.
- **Forgetting transitions inside a shell.** An L$_1$ vacancy can be filled from L$_2$ or L$_3$, with ejection of an outer electron. These **Coster-Kronig** transitions are very fast. In copper their total probability is $0.84$, and the L$_1$ width is $3.1\unit{eV}$, against $0.56\unit{eV}$ for L$_3$.
- **Stopping at two vacancies.** The new vacancies can decay in turn. A cascade in a heavy atom leaves a highly charged ion.

## Connections

The page completes the account of [X-ray spectra](x-ray-spectra-and-moseleys-law.md), since the same vacancy feeds both channels. The driving interaction is the residual repulsion of the [central field approximation](central-field-approximation.md). In nuclear physics, *internal conversion* and electron capture leave inner vacancies, which then emit X-rays and Auger electrons. The width $\Gamma$ is an example of the lifetime broadening treated in *spectral linewidths*. Since the energies depend on the element, Auger electrons are used to identify the atoms at the surface of a solid.
