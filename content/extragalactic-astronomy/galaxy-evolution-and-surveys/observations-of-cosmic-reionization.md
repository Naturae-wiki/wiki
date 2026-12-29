---
id: extragalactic-astronomy/galaxy-evolution-and-surveys/observations-of-cosmic-reionization
title: Observations of cosmic reionization
summary: Gunn-Peterson troughs, CMB polarization and 21 cm experiments as probes of when the first sources ionized the universe.
prerequisites: [extragalactic-astronomy/galaxy-evolution-and-surveys/lyman-alpha-forest-and-intergalactic-medium, extragalactic-astronomy/galaxy-evolution-and-surveys/high-redshift-galaxies]
tags: [extragalactic-astronomy, reionization, intergalactic-medium, 21-cm-line]
aliases: [reionizzazione cosmica, epoca della reionizzazione]
references:
  - title: "Measuring the photo-ionization rate, neutral fraction and mean free path of HI ionizing photons at 4.9 ≤ z ≤ 6.0 from a large sample of XShooter and ESI spectra"
    author: P. Gaikwad, M. G. Haehnelt, F. B. Davies et al.
    url: https://arxiv.org/abs/2304.02038
    license: CC-BY-4.0
    note: Neutral fractions at z = 5 to 6 (table 3), scatter of the opacity as a sign of patchiness, end of reionization near z = 5.2, saturation at a neutral fraction of 0.0001.
  - title: "Probing the Cosmic Reionization History with JWST: Gunn-Peterson and Lyα Damping Wing Absorption at 4.5 < z < 13"
    author: H. Umeda, M. Ouchi, Y. Kageura et al.
    url: https://arxiv.org/abs/2504.04683
    license: CC-BY-4.0
    note: 581 galaxies, neutral fractions at z = 5 to 10.4 (table 3), confusion with hydrogen inside the galaxies.
  - title: "Inference of the optical depth to reionization τ from Planck CMB maps with convolutional neural networks"
    author: K. Wolz, N. Krachmalnicoff and L. Pagano
    url: https://arxiv.org/abs/2301.09634
    license: CC-BY-4.0
    note: Definition of the optical depth, damping and large-scale polarization, WMAP value and its dust bias, first troughs in SDSS quasars above z = 5.8.
  - title: "The Impact of Population III.1 Flash Reionization for CMB Polarization and Thomson Scattering Optical Depth"
    author: J. C. Tan and E. Komatsu
    url: https://arxiv.org/abs/2510.19647
    license: CC-BY-4.0
    note: Planck 2018 value 0.054 ± 0.007, later reanalyses, and recent arguments for a value near 0.09.
  - title: "First Results from HERA Phase II"
    author: The HERA Collaboration
    url: https://arxiv.org/abs/2511.21289
    license: CC-BY-4.0
    note: Upper limits on 21 cm fluctuations, foregrounds up to ten thousand times brighter, cold reionization ruled out, EDGES claim and SARAS non-detection.
  - title: "Witnessing the onset of reionization through Lyman-α emission at redshift 13"
    author: J. Witstok, P. Jakobsen, R. Maiolino et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11946913/
    license: CC-BY-4.0
    note: Lyman-alpha line at redshift 13, 330 million years after the Big Bang, and the ionized bubble it suggests.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

About 380,000 years after the Big Bang, electrons and protons joined into atoms and the universe became neutral. Today the gas between galaxies is ionized again. Some time in between, the first stars and black holes produced enough ultraviolet light to take the atoms apart. This second great change of the hydrogen in the universe is called **reionization**. Nobody has seen it as a single event. It is reconstructed from three kinds of evidence, each sensitive to something different: absorption by neutral atoms in the light of distant sources, scattering of the cosmic microwave background by the freed electrons, and radio emission or absorption by the neutral atoms themselves.

The change was patchy. Each group of galaxies ionized the gas around it, as a hot star creates an [H II region](../../astrophysics/interstellar-medium-and-star-formation/hii-regions.md), and the bubbles grew until they merged. At a given moment most places were either almost fully ionized or almost fully neutral. The **neutral fraction** $x_\text{HI}$ quoted for the whole universe is an average over both.

## The dark trough

For smoothly expanding gas the [Lyman-alpha optical depth](lyman-alpha-forest-and-intergalactic-medium.md) is $\tau_\text{GP}x_\text{HI}$, with

$$
\tau_\text{GP} = \frac{e^2f}{4\varepsilon_0m_ec}\,\frac{\lambda_\alpha n_\text{H}(z)}{H(z)} .
$$

Here $n_\text{H}$ is the density of hydrogen nuclei, $H$ the Hubble rate, $\lambda_\alpha = 121.567\unit{nm}$ and $f=0.416$. The average gas has $n_\text{H} = 0.188\,(1+z)^3\unit{m^{-3}}$, so $\tau_\text{GP} = 3.8\times10^5$ at $z=6$ and $4.7\times10^5$ at $z=7$. A completely black stretch in the spectrum of a source, the **Gunn-Peterson trough**, is expected wherever the gas is neutral. Such stretches were first found in quasars beyond redshift $5.8$ discovered by the Sloan Digital Sky Survey.

A trough is weaker evidence than it seems. At $z=6$ a neutral fraction of $10^{-4}$ already gives $\tau = 38$, as black as fully neutral gas. What the last transparent gaps do reveal is variation. Near $z = 5.5$ some lines of sight are dark over long distances while others still transmit, more than density differences alone can explain. Models in which neutral islands survive and the ultraviolet light is uneven reproduce this. One such analysis finds $x_\text{HI} = 3\times10^{-5}$ at $z=5.2$, $5\times10^{-4}$ at $z=5.3$ and $0.17$ at $z=6.0$, with an uncertainty of about $0.1$ on the last value. Reionization was thus complete by $z\approx5.2$, some $1.1\unit{Gyr}$ after the Big Bang.

## The damping wing

To measure a large neutral fraction one needs light that is absorbed only weakly. The natural width of the line provides it. An atom absorbs slightly even at a frequency $\nu$ away from the resonance $\nu_\alpha$. Far from the centre, the Lorentzian profile of the line gives

$$
\sigma(\nu) = \frac{e^2f}{4\varepsilon_0m_ec}\,\frac{A}{4\pi^2(\nu-\nu_\alpha)^2},
$$

where $A = 6.27\times10^8\unit{s^{-1}}$ is the decay rate of the upper level. Take a photon emitted slightly redward of the line. It starts at a distance $\delta$ in frequency below $\nu_\alpha$ and moves further away as it is stretched. Repeating the integral of the trough, from $\delta$ to effectively infinity instead of across the line, replaces $\int\sigma\,\dd\nu$ by

$$
\frac{e^2f}{4\varepsilon_0m_ec}\,\frac{A}{4\pi^2}\int_\delta^\infty\frac{\dd s}{s^2}
= \frac{e^2f}{4\varepsilon_0m_ec}\,\frac{A}{4\pi^2\delta} .
$$

Write the offset as a velocity, $\delta = \nu_\alpha v/c = v/\lambda_\alpha$. Then

$$
\tau_\text{wing} = x_\text{HI}\,\tau_\text{GP}\,\frac{A\lambda_\alpha}{4\pi^2v} .
$$

At $z = 7$ the factor $\tau_\text{GP}A\lambda_\alpha/4\pi^2$ is $907\unit{km/s}$. Neutral gas therefore dims the spectrum visibly to a couple of thousand $\mathrm{km/s}$ on the *red* side of the line, where a trace of neutral gas does nothing.

![Computed transmission near the Lyman-alpha line of a source at redshift 7. Shaded: the trough, black in all three cases. On the red side, gas with a neutral fraction of 0.001 leaves a sharp edge (dotted), while fully neutral gas gives a smooth damping wing (solid), weakened if the source sits in an ionized bubble of radius 1 Mpc (dashed).](../../../figures/extragalactic-astronomy/galaxy-evolution-and-surveys/gunn-peterson-trough-and-damping-wing.svg)

**A worked case.** A galaxy at $z=7$ has its line at $8\times121.567 = 972.5\unit{nm}$. At $v = 2000\unit{km/s}$, fully neutral surroundings transmit $e^{-907/2000} = 0.64$ of the light, and gas with $x_\text{HI} = 10^{-3}$ transmits $0.9995$. Now let the source have ionized a sphere of radius $1\unit{Mpc}$ (its size at that time, before further expansion). The Hubble rate is $851\unit{km\,s^{-1}\,Mpc^{-1}}$, so light has gained another $851\unit{km/s}$ when it reaches the wall, and transmission rises to $e^{-907/2851} = 0.73$. Close to the line the difference is dramatic: at $300\unit{km/s}$ it goes from $0.05$ to $0.45$.

Bubble size and neutral fraction thus have to be disentangled with many objects. A further complication is dense hydrogen inside the galaxy itself, which makes a similar wing. A study that stacked the spectra of 581 galaxies observed with the James Webb Space Telescope found neutral fractions of about $0.25$, $0.65$ and $1.0$ at redshifts $5.8$, $7.0$ and $8.6$, with errors of $0.1$ to $0.35$.

The same effect hides the Lyman-alpha *emission* of early galaxies. Seeing it is a sign of a bubble. A galaxy at $z=13$, only 330 million years after the Big Bang, shows a bright Lyman-alpha line, which suggests that ionization had begun locally by then.

## Scattering of the microwave background

Freed electrons scatter the photons of the [cosmic microwave background](../../cosmology/thermal-history/cosmic-microwave-background.md). With $\sigma_\text{T} = 6.65\times10^{-29}\unit{m^2}$ the Thomson cross-section and $n_e$ the density of free electrons, the optical depth back to the start of reionization is $\tau_e = \int n_e\sigma_\text{T}c\,\dd t$.

Suppose everything was ionized suddenly at $z_\text{re}$. Then $n_e = n_{e0}(1+z)^3$, with $n_{e0} = 0.203\unit{m^{-3}}$ if each helium atom gives one electron. Using $\dd t = \dd z/[(1+z)H]$ in magnitude, and $H = H_0\sqrt{\Omega_m(1+z)^3+\Omega_\Lambda}$,

$$
\tau_e = \frac{c\,\sigma_\text{T}n_{e0}}{H_0}\int_0^{z_\text{re}}\frac{(1+z)^2\,\dd z}{\sqrt{\Omega_m(1+z)^3+\Omega_\Lambda}}
= \frac{2c\,\sigma_\text{T}n_{e0}}{3H_0\Omega_m}\left[\sqrt{\Omega_m(1+z_\text{re})^3+\Omega_\Lambda}-1\right],
$$

because the numerator is, up to the factor $3\Omega_m$, the derivative of the expression under the root. For $H_0 = 67.4\unit{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_m = 0.31$ and $\Omega_\Lambda = 0.69$ the prefactor is $0.0040$.

Scattering has two effects on the sky. It washes out the small-scale temperature pattern, lowering its power by $e^{-2\tau_e}$, which is hard to separate from a lower initial amplitude. And it creates [polarization](../../cosmology/large-scale-structure/cmb-anisotropies.md) on angular scales above some ten degrees, because each electron sees an uneven sky. This large-scale signal, proportional to $\tau_e^2$ in power, breaks the ambiguity. It is minute, and dust in our Galaxy imitates it: the WMAP value, $0.089\pm0.014$, turned out to be too high for this reason. The Planck satellite obtained $\tau_e = 0.054\pm0.007$ in 2018, so about one photon in nineteen was scattered.

Solving the formula, $0.054$ corresponds to $z_\text{re} = 7.8$, and the error bar to the range $7.1$ to $8.5$. This is a mean date and says little about duration.

![Left: neutral fraction from the quasar forest (dots) and from galaxy damping wings (squares), with a straight line between redshifts 5.3 and 10 for comparison (dashed). Right: scattering optical depth if reionization were sudden, against its redshift. The band is the Planck result, and dotted lines mark the redshifts that it allows.](../../../figures/extragalactic-astronomy/galaxy-evolution-and-surveys/reionization-history-and-optical-depth.svg)

**Do the probes agree?** Take a neutral fraction that rises in a straight line from $0$ at $z=5.3$ to $1$ at $z=10$. Integrating numerically gives $\tau_e = 0.053$, well within the error of the Planck value. Late, extended reionization and the microwave background are compatible. The matter is not closed: some recent analyses that leave out the large-scale polarization prefer $\tau_e\approx0.09$, which would need many free electrons at $z>10$.

## The 21 cm line

Neutral hydrogen can also be observed directly, through the radio line of its ground state at $1420.4\unit{MHz}$ ($21.1\unit{cm}$). Redshift turns frequency into time: gas at $z = 8$ appears at $1420.4/9 = 158\unit{MHz}$. Against the microwave background of temperature $T_\gamma$, gas at mean density changes the sky brightness temperature by

$$
\delta T_b\approx25\unit{mK}\;x_\text{HI}\left(1-\frac{T_\gamma}{T_\text{s}}\right)\sqrt{\frac{1+z}{9}},
$$

which follows from the same expansion argument applied to this line. $T_\text{s}$, the *spin temperature*, describes how the two levels are populated. Warm gas shines faintly. Gas colder than the background absorbs, and can do so much more strongly, since $T_\gamma/T_\text{s}$ may greatly exceed $1$.

The obstacle is foreground radio emission, up to ten thousand times brighter. It varies smoothly with frequency while the signal does not, which allows a separation in principle. As of late 2025 interferometers had published only upper limits on the fluctuations. The deepest at $z=7.9$, from the HERA array in South Africa, is $457\unit{mK^2}$, or $21\unit{mK}$ in amplitude. This excludes models in which the neutral gas stayed cold until it was ionized. A claimed detection of absorption in the average sky by the EDGES experiment was not confirmed by a later one, SARAS 3.

## Common misconceptions

- **"A dark trough means neutral gas."** One part in ten thousand is enough. To tell a half-neutral universe from a neutral one takes evidence that does not saturate, such as damping wings, scattering or the 21 cm line.
- **"Reionization made the universe opaque again."** The electrons were by then so diluted that only about $5\%$ of the background photons were scattered.
- **"It has a date."** It took several hundred million years. A redshift from $\tau_e$ is that of an imaginary instant event.

## Connections

The page begins where [recombination](../../cosmology/thermal-history/recombination.md) ends and extends the physics of the forest to its breakdown. The sources responsible are sought among [high-redshift galaxies](high-redshift-galaxies.md), and their output is part of the [cosmic star formation history](cosmic-star-formation-history.md).
