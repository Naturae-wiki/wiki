---
id: astrophysics/radiative-processes/astrophysical-synchrotron-emission
title: Synchrotron emission in astrophysics
summary: Radiation from relativistic electrons spiraling in a magnetic field, with a characteristic power-law spectrum and polarization.
prerequisites:
  - astrophysics/radiative-processes/radiative-transfer
tags: [astrophysics, radiation, synchrotron, magnetic-fields, relativistic-electrons, polarization]
aliases: [radiazione di sincrotrone in astrofisica, emissione di sincrotrone]
references:
  - title: Synchrotron radiation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Synchrotron_radiation
    license: CC-BY-SA-4.0
    note: Checked the history (Alfvén and Herlofson 1950, Shklovsky 1953, Crab Nebula and M87 1956) and the power-law spectrum and polarization as signatures. Its formulas were not used.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some of the brightest objects in the radio sky are not hot. The Crab Nebula, the jets of active galaxies and the thin haze of our own Galaxy shine with spectra that no temperature can explain: they are straight lines on a logarithmic plot, running over many decades of frequency, and the light is strongly polarized. What they share is a magnetic field threaded by electrons moving at almost the speed of light. The field bends the electrons' paths, the bending makes them radiate, and relativity turns that radiation into a searchlight beam. This is **synchrotron emission**, named after the accelerators where physicists see the same light.

Hannes Alfvén and Nicolai Herlofson proposed it for radio sources in 1950, and Iosif Shklovsky applied it to nebulae in 1953. Jan Oort and Theodore Walraven identified it in the Crab Nebula in 1956, and a few months later Geoffrey Burbidge found it in the jet of the galaxy M87.

## Power radiated by one electron

Consider an electron of charge magnitude $e$, mass $m_e$ and speed $v = \beta c$, with Lorentz factor $\gamma = (1-\beta^2)^{-1/2}$ and energy $\gamma m_ec^2$. In a uniform field of strength $B$ (in tesla) the magnetic force $evB\sin\alpha$ is perpendicular to the velocity, where the **pitch angle** $\alpha$ is the angle between $\vec v$ and $\vec B$. The force changes the direction of motion but not the speed, so $\gamma$ is constant and $\gamma m_ea_\perp = evB\sin\alpha$. The path is a helix with angular frequency

$$
\omega_B = \frac{eB}{\gamma m_e}.
$$

A slow charge with acceleration $a$ radiates $e^2a^2/(6\pi\varepsilon_0c^3)$ (Larmor's formula). In the frame moving with the electron the charge is momentarily slow, and an acceleration perpendicular to the motion is larger there by $\gamma^2$, because two powers of time dilation enter a second derivative of a transverse length, which itself is unchanged. The total power is the same in both frames, since energy and time transform alike for radiation with no net momentum in the rest frame. Hence

$$
P = \frac{e^2\gamma^4a_\perp^2}{6\pi\varepsilon_0c^3} = \frac{e^4\gamma^2\beta^2B^2\sin^2\alpha}{6\pi\varepsilon_0m_e^2c}.
$$

A tidier form uses the Thomson cross-section $\sigma_T = \frac{8\pi}{3}\left(\frac{e^2}{4\pi\varepsilon_0m_ec^2}\right)^2 = 6.65\times10^{-29}\unit{m^2}$ and the magnetic energy density $U_B = B^2/2\mu_0$. With $\mu_0\varepsilon_0 = 1/c^2$, substitution gives $P = 2\sigma_Tc\,\beta^2\gamma^2U_B\sin^2\alpha$. If the directions of motion are random, the average of $\sin^2\alpha$ over the sphere is $\tfrac23$, and

$$
P = \tfrac43\,\sigma_Tc\,\beta^2\gamma^2U_B .
$$

**Dimensional check.** $\mathrm{m^2\cdot m\,s^{-1}\cdot J\,m^{-3}} = \mathrm W$. **Limits.** No field or no motion, no power; motion along the field ($\alpha = 0$) gives none either. Since $\sigma_T\propto m^{-2}$, a proton with the same $\gamma$ radiates about $3\times10^6$ times less, which is why we speak of electrons.

## Beaming and the critical frequency

One might expect radiation at the orbital frequency $\omega_B$, which is tiny. Relativity changes this in two ways.

First, radiation that is spread over all directions in the electron's frame is swept forward into a cone of half-angle about $1/\gamma$ around its velocity. A photon emitted at right angles in the electron's frame has, in ours, a forward velocity component $v$; its speed is $c$, so its angle satisfies $\cos\theta = \beta$, $\sin\theta = 1/\gamma$. The observer therefore sees a flash only while the cone points their way. The velocity must turn through an angle of about $2/\gamma$. For $\alpha = 90^\circ$ this takes a time $\Delta t = 2/(\gamma\omega_B)$.

Second, the electron chases its own light. Light from the end of the arc starts $\Delta t$ later but $v\Delta t$ closer, so the flash lasts only

$$
\Delta t_\text{obs} = (1-\beta)\Delta t \approx \frac{1}{2\gamma^2}\cdot\frac{2}{\gamma\omega_B} = \frac{1}{\gamma^3\omega_B},
$$

using $1-\beta = 1/[\gamma^2(1+\beta)]\approx1/2\gamma^2$. A pulse this short contains frequencies up to about $1/\Delta t_\text{obs}$. The exact theory defines the **critical frequency** with a factor $\tfrac32$:

$$
\nu_c = \frac{3}{4\pi}\gamma^3\omega_B\sin\alpha = \frac32\,\gamma^2\,\frac{eB}{2\pi m_e}\sin\alpha .
$$

The spectrum of one electron is $P_\nu\propto F(\nu/\nu_c)$ with $F(x) = x\int_x^\infty K_{5/3}(y)\,\dd y$, where $K_{5/3}$ is a modified [Bessel function](../../differential-equations/special-functions/bessel-functions.md). It rises as $\nu^{1/3}$, peaks at $0.29\,\nu_c$ and dies exponentially above $\nu_c$.

![Left: seen along the field, an electron emits into a narrow forward cone; the observer receives light only from the short thick arc where the cone points their way (the cone angle is exaggerated). Right: spectra of electrons in ten groups of growing energy, with numbers falling as the power 2.5 of energy (thin curves). Each is a broad hump, but their sum (thick) is a power law of slope −0.75 between the lowest and highest humps](../../../figures/astrophysics/radiative-processes/synchrotron-beaming-and-power-law.svg)

## From many electrons to a power law

Shocks and other cosmic accelerators produce electrons with a power-law distribution, $N(\gamma)\,\dd\gamma = K\gamma^{-p}\,\dd\gamma$ per unit volume, with $p$ typically between 2 and 3. Because each spectrum is one hump, approximate it by a single frequency $\nu = \gamma^2\nu_L$, with $\nu_L = eB/2\pi m_e$ (that is $28\unit{GHz}$ per tesla). Electrons between $\gamma$ and $\gamma+\dd\gamma$ then fill the band $\dd\nu = 2\gamma\nu_L\,\dd\gamma$, and the emissivity is

$$
\varepsilon_\nu = P\,N(\gamma)\,\frac{\dd\gamma}{\dd\nu} = \frac{\tfrac43\sigma_TcU_B\gamma^2\,K\gamma^{-p}}{2\gamma\nu_L} = \frac{2\sigma_TcU_BK}{3\nu_L}\left(\frac{\nu}{\nu_L}\right)^{-(p-1)/2}.
$$

So $\varepsilon_\nu\propto K\,B^{(p+1)/2}\,\nu^{-s}$ with **spectral index** $s = (p-1)/2$. The slope of the light reveals the slope of the electrons: $p = 2.5$ gives $s = 0.75$.

**Polarization.** The electric field of the light lies mostly along the acceleration, perpendicular to $\vec B$ projected on the sky. The powers in the two polarizations are proportional to $F\pm G$, with $G(x) = xK_{2/3}(x)$, so one electron has polarization fraction $G/F$. For the power law, at fixed $\nu$ we have $\gamma\propto x^{-1/2}$, and weighting by $\gamma^{-p}\dd\gamma\propto x^{(p-3)/2}\dd x$ gives $\Pi = \int Gx^{q}\dd x\big/\!\int Fx^{q}\dd x$ with $q = (p-3)/2$. Exchanging the order of integration in the denominator, $\int Fx^q\dd x = \frac1{q+2}\int y^{q+2}K_{5/3}(y)\,\dd y$. The standard integral $\int_0^\infty y^\mu K_n\,\dd y = 2^{\mu-1}\Gamma(\tfrac{1+\mu+n}2)\Gamma(\tfrac{1+\mu-n}2)$ then yields

$$
\Pi = \frac{(q+2)\,\Gamma(\tfrac q2+\tfrac43)}{2\,\Gamma(\tfrac q2+\tfrac73)} = \frac{q+2}{q+\tfrac83} = \frac{p+1}{p+\tfrac73}.
$$

For $p = 2.5$ this is 72 percent. Real sources show less, because fields tangled along the line of sight average the direction out.

**Self-absorption.** At low frequency a compact source becomes optically thick. The electrons that radiate at $\nu$ have energy $\gamma m_ec^2\propto\sqrt{\nu/B}$, and this plays the role of $k_BT$ in the Rayleigh–Jeans source function: $S_\nu\propto\nu^2\cdot\nu^{1/2} = \nu^{5/2}$, steeper than any blackbody and independent of $p$.

## Worked examples

**The Galactic radio haze.** Take $B = 0.5\unit{nT}$ (5 microgauss) and observe at $1.4\unit{GHz}$. Then $\nu_L = 14.0\unit{Hz}$, and setting $\nu_c = \tfrac32\gamma^2\nu_L$ gives $\gamma = 8.2\times10^3$: electrons of $4.2\unit{GeV}$. Each radiates $P = 1.8\times10^{-25}\unit W$ and would lose its energy in $\gamma m_ec^2/P = 1.2\times10^8$ years.

**X-rays from a nebula.** In a field of $20\unit{nT}$, X-rays of $5\unit{keV}$ ($1.2\times10^{18}\unit{Hz}$) need $\gamma = 3.8\times10^7$, or $19\unit{TeV}$. These electrons cool in only 16 years, whereas those radiating at $1.4\unit{GHz}$ last $5\times10^5$ years. Since $\gamma/P\propto1/(\gamma B^2)$, energetic electrons die first. A nebula centuries old that shines in synchrotron X-rays must contain an accelerator working today; in the Crab it is the pulsar. The same ageing steepens the spectrum of old radio sources at high frequency.

## Common mistakes and limits

- **Reading a brightness as a temperature.** The electrons are not thermal; the spectrum gives $p$, not $T$.
- **Mixing up the two frequencies.** The orbital frequency $\omega_B$ falls with energy as $1/\gamma$, while the emitted frequency rises as $\gamma^2$.
- **Deducing $B$ from brightness alone.** The emissivity contains the product $KB^{(p+1)/2}$. One needs a second observation or an assumption, such as roughly equal energies in particles and field.
- **Using these formulas at low speed.** For $\gamma\approx1$ the radiation is emitted at the orbital frequency (cyclotron emission), and for $\gamma$ of a few at its harmonics.

## Connections

The coefficients found here enter the equation of [radiative transfer](radiative-transfer.md) with a source function that is not Planck's. *Thermal bremsstrahlung* is the competing process in the radio: it is unpolarized and nearly flat, so slope and polarization tell them apart. *Inverse Compton scattering* uses the same electrons and has the same power formula with the energy density of photons in place of $U_B$. The afterglows of *gamma-ray bursts* and the jets of *active galactic nuclei* are read with this page's formulas.
