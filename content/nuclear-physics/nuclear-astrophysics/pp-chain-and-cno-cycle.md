---
id: nuclear-physics/nuclear-astrophysics/pp-chain-and-cno-cycle
title: The pp chain and CNO cycle
summary: Hydrogen-burning sequences converting protons into helium in stars, dominant at different temperatures.
prerequisites:
  - nuclear-physics/nuclear-astrophysics/nucleosynthesis
tags: [nuclear-physics, pp-chain, cno-cycle, hydrogen-burning, solar-neutrinos]
aliases: [catena protone-protone, ciclo CNO]
references:
  - title: "Solar fusion III: New data and theory for hydrogen-burning stars"
    author: B. Acharya et al.
    url: https://arxiv.org/abs/2405.06470
    license: CC-BY-4.0
    note: "Used the S factors of Table I; checked the branching ratios of Fig. 1, the CNO reactions of Fig. 2, the neutrino energies of Table II and the 99% and 1% shares in the Sun."
  - title: Final results of Borexino on CNO solar neutrinos
    author: Borexino Collaboration
    url: https://arxiv.org/abs/2307.14636
    license: CC-BY-4.0
    note: "Checked the measured flux of CNO neutrinos at the Earth, 6.7 (+1.2, -0.8) x 10^8 per square centimetre and second."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Stars spend most of their lives turning hydrogen into helium. Four protons cannot meet at one point at the same time, so the conversion proceeds through a sequence of reactions between two bodies. Nature uses two. In the **pp chain** protons fuse directly with each other. In the **CNO cycle** carbon, nitrogen and oxygen nuclei act as catalysts: they absorb protons one by one and finally release a helium nucleus. The net result and the energy are the same. What differs is the step that limits the speed, and with it the dependence on temperature. This is why the Sun and a star ten times heavier work in different ways.

## The idea in words

A sequence of reactions runs at the speed of its slowest member, as traffic on a road is set by its narrowest point.

In the pp chain the obstacle is the very first step. Two protons do not form a bound nucleus. For deuterium to form, one of them must turn into a neutron during the brief collision, which needs the weak interaction. This almost never happens. The electric barrier, however, is the lowest possible.

In the CNO cycle the conversion of protons into neutrons happens in beta decays of nitrogen-13 and oxygen-15, which have minutes to occur. The difficulty is now electric: a proton must approach a nucleus of charge seven. The chance of tunnelling is minute in a cool star and grows very fast with temperature. So the pp chain wins at low temperature and the CNO cycle at high temperature.

## Precise statement

Both routes have the net effect

$$
4\,{}^1\mathrm H\to{}^4\mathrm{He}+2e^++2\nu_e,\qquad Q=26.73\unit{MeV}.
$$

This $Q$, from the atomic masses, includes the annihilation of the two positrons with electrons of the gas. The neutrinos leave the star and carry away their part.

**The pp chain** begins with

$$
\begin{aligned}
p+p&\to{}^2\mathrm H+e^++\nu_e && 1.44\unit{MeV}\\
{}^2\mathrm H+p&\to{}^3\mathrm{He}+\gamma && 5.49\unit{MeV}
\end{aligned}
$$

and then divides into three branches. The percentages are those of a standard model of the Sun.

- **ppI** ($85\%$): ${}^3\mathrm{He}+{}^3\mathrm{He}\to{}^4\mathrm{He}+2p$, with $12.86\unit{MeV}$. The first two steps must occur twice.
- **ppII** ($15\%$): ${}^3\mathrm{He}+{}^4\mathrm{He}\to{}^7\mathrm{Be}+\gamma$, then ${}^7\mathrm{Be}+e^-\to{}^7\mathrm{Li}+\nu_e$ and ${}^7\mathrm{Li}+p\to2\,{}^4\mathrm{He}$.
- **ppIII** ($0.02\%$): ${}^7\mathrm{Be}+p\to{}^8\mathrm B+\gamma$, then ${}^8\mathrm B\to{}^8\mathrm{Be}+e^++\nu_e$ and ${}^8\mathrm{Be}\to2\,{}^4\mathrm{He}$.

In one case out of about four hundred the first step is replaced by $p+e^-+p\to{}^2\mathrm H+\nu_e$.

**The CNO cycle**, in its main part called the CN cycle, is

$$
\begin{aligned}
{}^{12}\mathrm C+p&\to{}^{13}\mathrm N+\gamma & \qquad {}^{13}\mathrm N&\to{}^{13}\mathrm C+e^++\nu_e\\
{}^{13}\mathrm C+p&\to{}^{14}\mathrm N+\gamma & \qquad {}^{14}\mathrm N+p&\to{}^{15}\mathrm O+\gamma\\
{}^{15}\mathrm O&\to{}^{15}\mathrm N+e^++\nu_e & \qquad {}^{15}\mathrm N+p&\to{}^{12}\mathrm C+{}^4\mathrm{He}
\end{aligned}
$$

The energies of the steps are in the figure; they add up to $26.73\unit{MeV}$. Carbon-12 reappears at the end. About once in a thousand times or less the last step gives oxygen-16 instead, which starts a side loop through fluorine-17 and oxygen-17 that leads back to nitrogen-14.

![Left: the six steps of the CN cycle from carbon-12 back to carbon-12, with beta decays dashed and the slowest step, proton capture by nitrogen-14, drawn thick. Right: calculated energy generation against temperature for density 100 g/cm³, 70% hydrogen and 1% nitrogen by mass; the steep CNO curve crosses the pp curve at 18.7 million kelvin](../../../figures/nuclear-physics/nuclear-astrophysics/cn-cycle-and-energy-generation.svg)

## Deriving the rates

**From cross section to lifetime.** As explained for [fusion](../nuclear-reactions/nuclear-fusion.md), the thermal average $\langle\sigma v\rangle$ follows from the astrophysical factor $S$ and the tunnelling probability. In a gas with $n_p$ protons per unit volume, a nucleus that reacts with protons survives on average

$$
\tau=\frac1{n_p\langle\sigma v\rangle}.
$$

Take conditions similar to the centre of the Sun: $T=15.5\times10^6\unit{K}$, density $150\unit{g/cm^3}$, hydrogen fraction $0.35$ by mass, hence $n_p=3.1\times10^{25}\unit{cm^{-3}}$. Integrating numerically over the thermal distribution, with measured or calculated $S$ factors, gives

| Reaction | $S$ (MeV b) | $\langle\sigma v\rangle$ ($\mathrm{cm^3/s}$) | Mean life |
|---|---|---|---|
| $p+p$ | $4.09\times10^{-25}$ | $1.4\times10^{-43}$ | $7\times10^9$ years |
| $^2\mathrm H+p$ | $2.03\times10^{-7}$ | $1.6\times10^{-26}$ | $2$ seconds |
| $^{12}\mathrm C+p$ | $1.44\times10^{-3}$ | $8.1\times10^{-40}$ | $1.2\times10^6$ years |
| $^{14}\mathrm N+p$ | $1.68\times10^{-3}$ | $2.1\times10^{-42}$ | $4.9\times10^8$ years |
| $^{15}\mathrm N+p$ | $73$ | $8.2\times10^{-38}$ | $1.2\times10^4$ years |

The first line gives the time scale of the Sun: billions of years. Compared with the second line, the weak interaction costs $18$ orders of magnitude in $S$.

**Deuterium in balance.** Deuterium is produced at the rate $\tfrac12n_p^2\langle\sigma v\rangle_{pp}$, where the factor $\tfrac12$ avoids counting each pair of protons twice, and destroyed at the rate $n_pn_\mathrm D\langle\sigma v\rangle_{p\mathrm D}$. After a few seconds the two are equal, so

$$
\frac{n_\mathrm D}{n_p}=\frac{\langle\sigma v\rangle_{pp}}{2\langle\sigma v\rangle_{p\mathrm D}}\approx4\times10^{-18}.
$$

Stars therefore destroy deuterium. All that we observe in space is left from the Big Bang.

**The cycle in balance.** In a steady cycle every step occurs at the same rate, so the abundance of each nucleus is proportional to its mean life. Nitrogen-14 lives longest by far. The cycle turns almost all of its carbon into nitrogen-14, about $400$ nuclei for each one of carbon-12 under the conditions above. This is how most of the nitrogen in the universe is made. The rate of the whole cycle is then $n_pn_{14}\langle\sigma v\rangle_{p\,14}$, where $n_{14}$ is the density of nitrogen-14.

**Energy generation.** Divide the energy per unit volume and time by the density $\varrho$. If $Q'$ is the energy that stays in the star per helium nucleus,

$$
\epsilon_{pp}=\frac{n_p^2\langle\sigma v\rangle_{pp}}{2\varrho}\,\frac{Q'_{pp}}{2},\qquad
\epsilon_\text{CNO}=\frac{n_pn_{14}\langle\sigma v\rangle_{p\,14}}{\varrho}\,Q'_\text{CNO}.
$$

The extra $\tfrac12$ is there because ppI needs two $p+p$ reactions for each helium nucleus. The neutrino from $p+p$ carries $0.26\unit{MeV}$ on average, and those from nitrogen-13 and oxygen-15 carry $0.71$ and $1.00\unit{MeV}$. Hence $Q'=26.20\unit{MeV}$ for ppI and $25.03\unit{MeV}$ for the CNO cycle.

## Two temperature dependences

The fusion page shows that near a temperature $T$ the reactivity varies as $T^\nu$, with $\nu=E_0/k_\text{B}T-\tfrac23$. Here $k_\text{B}$ is the Boltzmann constant and $E_0=[E_G(k_\text{B}T)^2/4]^{1/3}$ the energy of the Gamow peak. At $15.5\times10^6\unit{K}$, $k_\text{B}T=1.336\unit{keV}$.

- For $p+p$ the Gamow energy is $E_G=493\unit{keV}$, so $E_0=6.0\unit{keV}$ and $\nu=3.9$.
- For $p+{}^{14}\mathrm N$ it is $E_G=45.1\unit{MeV}$, so $E_0=27\unit{keV}$ and $\nu=20$.

Raise the temperature by $10\%$ and the pp rate grows by a factor $1.45$, the CNO rate by a factor of more than $6$. The two curves must cross. For the composition of the figure this happens at $18.7\times10^6\unit{K}$. The value depends only weakly on the assumptions, because the curves cross at a steep angle: with ten times less nitrogen it is $22\times10^6\unit{K}$.

The centre of the Sun lies below the crossing. Stars somewhat heavier than the Sun are hotter and lie above it. Their energy is then released in a very small central region, and the flow of heat becomes so intense that the core is stirred by convection.

## Checking with neutrinos

The neutrinos reach us from the centre of the Sun in about eight minutes. Every helium nucleus means two of them and about $26.2\unit{MeV}$ of light. With the solar luminosity $L=3.83\times10^{26}\unit{W}$ and the distance $d=1.496\times10^{11}\unit{m}$, the total flux at the Earth must be

$$
\Phi=\frac{2L}{4\pi d^2\,(26.2\unit{MeV})}=6.5\times10^{10}\unit{cm^{-2}\,s^{-1}}.
$$

The branches are told apart by energy. Neutrinos from $p+p$ have at most $0.42\unit{MeV}$, those from beryllium-7 mostly $0.86\unit{MeV}$, and the rare ones from boron-8 reach about $15\unit{MeV}$. The Borexino experiment in Italy also detected those of the CNO cycle, with a flux of $6.7\times10^8\unit{cm^{-2}\,s^{-1}}$. The ratio to $\Phi$ is $1.0\%$, in agreement with solar models: the CNO cycle supplies about $1\%$ of the Sun's energy.

## Checks

- **Energy.** For ppI, $2\times(1.44+5.49)+12.86=26.73\unit{MeV}$.
- **Dimensions.** $n^2\langle\sigma v\rangle Q'/\varrho$ has units $\mathrm{cm^{-3}\,s^{-1}\,J/(g\,cm^{-3})}=\mathrm{W/g}$.
- **No catalyst.** If $n_{14}=0$, then $\epsilon_\text{CNO}=0$. The first stars, made of hydrogen and helium only, had to start without the cycle.

## Common mistakes and limits

- **Thinking that carbon is burned.** It is a catalyst: the total number of C, N and O nuclei stays the same, although their proportions change.
- **Using the pp mean life as the time to form one helium nucleus.** Different steps have very different durations, and only the slowest sets the rate.
- **Taking the energies as heat.** The part carried by neutrinos is lost: $2\%$ in ppI, $6\%$ in the CNO cycle.
- **Trusting the last digit.** The curves assume constant $S$ factors and only the ppI branch, and neglect the screening of charges by electrons. Above roughly $10^8\unit{K}$ proton captures become faster than the beta decays, and the cycle changes character.

## Connections

This page completes the hydrogen stage of [nucleosynthesis](nucleosynthesis.md), and its rates are those of [nuclear fusion](../nuclear-reactions/nuclear-fusion.md). The energy generation enters the equations of [stellar structure](../../astrophysics/stars/stellar-structure.md). Nitrogen-14 left by the cycle later becomes neon-22, a source of neutrons for *the r and s processes*.
