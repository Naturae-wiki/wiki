---
id: solar-physics/solar-interior/solar-neutrinos
title: Solar neutrinos and the solar neutrino problem
summary: Detecting neutrinos from the solar core, the decades-long deficit problem and its resolution by neutrino oscillations.
prerequisites: [solar-physics/solar-interior/solar-core-and-energy-generation, particle-physics/neutrinos/neutrino-oscillations]
tags: [solar-physics, neutrinos, solar-core, msw-effect, neutrino-detectors]
aliases: [neutrini solari, problema dei neutrini solari]
references:
  - title: The Future of Solar Neutrinos
    author: Gabriel D. Orebi Gann, Kai Zuber, Daniel Bemmerer, Aldo Serenelli
    url: https://arxiv.org/abs/2107.08613
    license: CC-BY-4.0
    note: Source of the flux table, the detection thresholds and deficits, the roles of SNO, Super-Kamiokande, KamLAND and Borexino, the matter effect and the day-night effect.
  - title: Neutrino Physics
    author: P. Hernandez
    url: https://arxiv.org/abs/1708.01046
    license: CC-BY-4.0
    note: Checked the matter Hamiltonian, the adiabatic conversion, the reactions and thresholds in SNO, the 2001 and 2002 results and the KamLAND distance.
  - title: "Astronomy 2e, The Solar Interior: Observations"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59888/index.cnxml
    license: CC-BY-4.0
    note: Checked the chlorine tank, its depth and expected rate, the heavy water detector, the one-third result and the Nobel Prizes.
  - title: "Astronomy 2e, The Solar Interior: Theory"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59887/index.cnxml
    license: CC-BY-4.0
    note: Source of the central density, nearly 150 times that of water.
  - title: "NuFit 7.0: global analysis of three-flavor neutrino oscillations: robustness or fragility of the mass ordering determination"
    author: Ivan Esteban, M. C. Gonzalez-Garcia, Michele Maltoni, Ivan Martinez-Soler, João Paulo Pinheiro, Thomas Schwetz
    url: https://arxiv.org/abs/2612.27390
    license: CC-BY-4.0
    note: Source of the solar mixing angle and mass-squared difference used in the calculation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Sunlight comes from the surface of the Sun and says nothing direct about the centre, where its energy was released long before. Neutrinos do. Those made in the core cross the whole Sun almost without a collision and reach the Earth about eight minutes later. To count them is to look at the nuclear reactions while they run.

The first count, begun around 1970, found only about a third of the expected number. Either the model of the Sun was wrong, or the experiment was, or neutrinos did something unforeseen on the way. This was the **solar neutrino problem**, and it stayed open for some thirty years. The answer was the third one: all the neutrinos arrive, but many have changed flavour, and the early detectors were blind, or nearly blind, to the new flavours.

## What the Sun emits

Every helium nucleus made in the [solar core](solar-core-and-energy-generation.md) comes with two electron neutrinos, $\nu_e$. The total number is therefore fixed by the luminosity, as the page on [the pp chain](../../nuclear-physics/nuclear-astrophysics/pp-chain-and-cno-cycle.md) shows. How it is shared among the reactions depends on the temperature. The table gives the fluxes at the Earth, before any change of flavour, from a [standard solar model](standard-solar-model.md) and from a global fit to the experiments that allows for flavour change and assumes that nuclear reactions supply the solar luminosity.

| Source | Energy (MeV) | Model flux ($\mathrm{cm^{-2}\,s^{-1}}$) | Measured flux ($\mathrm{cm^{-2}\,s^{-1}}$) |
|---|---|---|---|
| $p+p$ | up to $0.42$ | $5.98\times10^{10}$ | $5.97\times10^{10}$ |
| beryllium-7 | mostly $0.86$ | $4.93\times10^{9}$ | $4.80\times10^{9}$ |
| boron-8 | up to about $15$ | $5.46\times10^{6}$ | $5.16\times10^{6}$ |

The boron-8 neutrinos are about one in ten thousand, but they have by far the highest energies in the table, and energy makes a neutrino easier to catch. They are also the most sensitive to the central temperature, so their predicted flux is the least certain of the three, by about 12 percent. A model with fewer heavy elements gives $4.50\times10^6$.

## Three ways to catch them

**Radiochemical detectors.** A neutrino can turn a nucleus into a radioactive one, which is later extracted and counted. Raymond Davis used chlorine, $\nu_e+{}^{37}\mathrm{Cl}\to{}^{37}\mathrm{Ar}+e^-$, in a tank of nearly $400\,000$ litres of cleaning fluid, $\mathrm{C_2Cl_4}$, placed $1.5\unit{km}$ underground in the Homestake mine to shield it from cosmic rays. The reaction needs $0.814\unit{MeV}$, so it misses the $p+p$ neutrinos. Gallium, which turns into germanium-71 above $0.233\unit{MeV}$, sees them; the experiments SAGE, GALLEX and GNO used it.

**Water detectors.** In Kamiokande and its successor Super-Kamiokande a neutrino strikes an electron, which emits a cone of Cherenkov light. The electron keeps roughly the direction of the neutrino, and the tracks point away from the Sun. This proved where the neutrinos come from. The threshold is several MeV, so practically only boron-8 is seen.

**Heavy water.** The Sudbury Neutrino Observatory (SNO) used $1000$ tonnes of heavy water, whose hydrogen is deuterium, $d$. Three reactions take place in it:

$$
\begin{aligned}
\text{CC:}\quad&\nu_e+d\to p+p+e^- &&\text{electron neutrinos alone}\\
\text{NC:}\quad&\nu_x+d\to p+n+\nu_x &&\text{all three flavours equally}\\
\text{ES:}\quad&\nu_x+e^-\to\nu_x+e^- &&\text{all, but mostly }\nu_e
\end{aligned}
$$

The names stand for charged current, neutral current and elastic scattering. A solar $\nu_\mu$ or $\nu_\tau$ has too little energy to make a muon or a tau, so the CC reaction is closed to it. The ratio CC/NC gives the fraction of $\nu_e$ without any solar model.

## Why the Sun could not be blamed

Homestake found about one third of the expected rate, the water detectors about one half, and gallium a deficit as well. An obvious idea was a slightly cooler core, which would strongly reduce the boron-8 flux. But that fails on the pattern. Chlorine records boron-8 and beryllium-7 neutrinos, water only boron-8. If cooling were the cause, boron-8 should suffer most and water should show the larger deficit. The opposite was observed. Boron-8 is made from beryllium-7, so a Sun that emits half the boron neutrinos cannot have lost nearly all the beryllium ones. Something had to act on the neutrinos themselves, and differently at different energies.

## What matter does to a neutrino

[Oscillations](../../particle-physics/neutrinos/neutrino-oscillations.md) in vacuum already mix the flavours. In the Sun a second effect matters. Electrons scatter $\nu_e$ forwards through the charged current, which does not act on $\nu_\mu$ and $\nu_\tau$. The result is an extra potential energy for $\nu_e$ alone, $V=\sqrt2\,G_\text Fn_e$ in units $\hbar=c=1$, where $G_\text F$ is the Fermi constant and $n_e$ the number of electrons per unit volume.

Take two flavours, $\nu_e$ and a mixture $\nu_a$ of $\nu_\mu$ and $\nu_\tau$, with mixing angle $\theta$ and mass-squared difference $\Delta m^2$. Apart from a multiple of the identity, which has no effect on flavour, the energy matrix is

$$
\mathcal H=\frac{\Delta m^2}{4E}
\begin{pmatrix}-(\cos2\theta-\beta)&\sin2\theta\\ \sin2\theta&\cos2\theta-\beta\end{pmatrix},
\qquad \beta=\frac{2EV}{\Delta m^2}.
$$

With $\beta=0$ it is the vacuum case. In matter it has the same form with a new angle $\theta_\text m$, for which

$$
\cos2\theta_\text m=\frac{\cos2\theta-\beta}{\sqrt{(\cos2\theta-\beta)^2+\sin^22\theta}} .
$$

A $\nu_e$ born in the core has probability $\cos^2\theta_\text m$ of being in the lower state and $\sin^2\theta_\text m$ of being in the upper one. On the way out the density falls so slowly, compared with the oscillation length, that each state changes smoothly into the vacuum state of the same rank, $\nu_1$ or $\nu_2$. This is **adiabatic** conversion. The two states arrive with phases that average out, and they contain $\nu_e$ in the proportions $\cos^2\theta$ and $\sin^2\theta$. Hence

$$
P_{ee}=\cos^2\theta_\text m\cos^2\theta+\sin^2\theta_\text m\sin^2\theta=\tfrac12+\tfrac12\cos2\theta_\text m\cos2\theta .
$$

This is the **MSW effect**, after Mikheyev, Smirnov and Wolfenstein. For $\beta\ll1$ it returns the vacuum average, $1-\frac12\sin^22\theta$. For $\beta\gg1$, $\cos2\theta_\text m\to-1$ and $P_{ee}\to\sin^2\theta$: the neutrino is born as the upper state and leaves as $\nu_2$.

![Left: computed probability that a neutrino made at the centre of the Sun arrives as an electron neutrino. It falls from the vacuum value at low energy to the dense-matter value at high energy; arrows below show the energies open to each kind of detector. Right: apparent boron-8 flux in the three reactions of heavy water, computed for 10 MeV neutrinos and a true flux of 5.16 million; only the neutral current counts them all.](../../../figures/solar-physics/solar-interior/solar-neutrino-survival.svg)

## Worked example: the missing two thirds

At the centre the density is close to $150\unit{g/cm^3}$; we assume a hydrogen mass fraction $X=0.35$, the rest helium. Hydrogen has one electron per nucleon and helium half of one, so there are $(1+X)/2=0.675$ electrons per nucleon and

$$
n_e=\frac{150\times0.675}{1.66\times10^{-24}}=6.1\times10^{25}\unit{cm^{-3}} .
$$

With $G_\text F=1.166\times10^{-23}\unit{eV^{-2}}$ and $\hbar c=1.973\times10^{-5}\unit{eV\,cm}$,

$$
V=\sqrt2\,G_\text F\,n_e(\hbar c)^3=7.7\times10^{-12}\unit{eV} .
$$

This is minute, but so is $\Delta m^2/2E$. For $\theta=33.5°$ and $\Delta m^2=7.45\times10^{-5}\unit{eV^2}$ we have $\cos2\theta=0.391$ and $\sin2\theta=0.921$.

- **Boron-8, $E=10\unit{MeV}$.** $\beta=2\times10^7\times7.7\times10^{-12}/7.45\times10^{-5}=2.07$. Then $\cos2\theta_\text m=-1.68/\sqrt{1.68^2+0.921^2}=-0.877$ and $P_{ee}=0.5-0.171=0.33$.
- **Beryllium-7, $E=0.862\unit{MeV}$.** $\beta=0.18$, $\cos2\theta_\text m=0.224$ and $P_{ee}=0.54$.

Now take the measured boron flux, $5.16$ in units of $10^6\unit{cm^{-2}\,s^{-1}}$, and use $0.33$ for all of it. The CC reaction should report $0.33\times5.16=1.70$ and the NC reaction $5.16$. In elastic scattering at these energies $\nu_\mu$ and $\nu_\tau$ count about $0.16$ as much as $\nu_e$ (the ratio of the cross-sections in the electroweak theory), which gives $(0.33+0.67\times0.16)\times5.16=2.3$. That is between $0.41$ and $0.50$ of the two model predictions above: the "half" of the water detectors. One set of numbers explains the one third of SNO, the one half of Super-Kamiokande and the milder loss at low energy.

**How rare is a capture?** The tank held about $400\,000\times1.62=6.5\times10^5\unit{kg}$ of $\mathrm{C_2Cl_4}$ (molar mass $165.8\unit{g/mol}$, four chlorine atoms, 24 percent of them chlorine-37), hence $2.3\times10^{30}$ target nuclei. The expected rate was about one argon atom a day, so each nucleus would wait on average $2.3\times10^{30}$ days, or $6\times10^{27}$ years.

## How the problem was solved

In 2001 SNO's CC rate was compared with the elastic scattering rate of Super-Kamiokande. They disagreed at about three standard deviations, so some non-electron neutrinos had to be present. The NC measurement that followed settled the matter: about one third of the boron-8 neutrinos arrive as $\nu_e$, and the total agrees with the solar model. In 2002 KamLAND, about $175\unit{km}$ on average from its reactors, saw reactor antineutrinos disappear with a compatible $\Delta m^2$. That confirmed that oscillation parameters, and not some property peculiar to the Sun, lay behind the flavour change. Davis shared the 2002 Nobel Prize in Physics with Masatoshi Koshiba of Kamiokande; Arthur McDonald of SNO shared that of 2015 with Takaaki Kajita.

The Borexino detector then measured the low-energy branches one by one, and in 2020 it announced neutrinos from the CNO cycle. The measurements can now be turned round. Adding up the energy that belongs to each measured flux gives a nuclear power of $1.04^{+0.07}_{-0.08}$ times the luminosity of the Sun. The light we receive left the core long ago and the neutrinos eight minutes ago, so within this accuracy the Sun is in a steady state.

## Checks and common mistakes

- **Dimensions.** $G_\text Fn_e(\hbar c)^3$ is $\mathrm{eV^{-2}\,cm^{-3}\,eV^3\,cm^3}=\mathrm{eV}$, and $\beta$ is a pure number.
- **No mixing.** With $\theta=0$, both cosines have modulus 1. For $\beta<1$, $P_{ee}=1$. For $\beta>1$ the formula gives $0$, but the adiabatic assumption fails there: without mixing nothing can convert, and $P_{ee}=1$ again.
- **"The neutrinos are lost."** They are all there. Only the reactions that need $\nu_e$ see fewer.
- **"They oscillate on the way to the Earth."** The high-energy ones leave the Sun almost entirely as $\nu_2$, a single mass state, and that does not oscillate in vacuum. Their flavour is settled inside the Sun.
- **"The solar model was wrong."** Its boron-8 flux was right within its uncertainty.
- **Limits of the calculation.** The third flavour lowers $P_{ee}$ by about $0.01$ to $0.03$. Neutrinos made away from the centre meet fewer electrons, which raises it slightly at high energy. At night the Earth's matter should give back some $\nu_e$, an effect of 1 to 3 percent that is not yet firmly established.

## Connections

Neutrinos test the core of the [standard solar model](standard-solar-model.md), and [helioseismology](helioseismology.md) tests the layers around it. Both bear on the composition of the Sun, discussed under *solar chemical abundances*. The full three-flavour mixing belongs to [the PMNS matrix](../../particle-physics/neutrinos/pmns-matrix.md), and neutrinos from more distant sources to [astrophysical neutrinos](../../astrophysics/high-energy-astrophysics/astrophysical-neutrinos.md).
