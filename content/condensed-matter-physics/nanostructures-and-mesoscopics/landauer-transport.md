---
id: condensed-matter-physics/nanostructures-and-mesoscopics/landauer-transport
title: Landauer transport
summary: Conductance of a coherent conductor as a sum of transmission probabilities of its channels, in units of e squared over h.
prerequisites:
  - condensed-matter-physics/semiconductors/two-dimensional-electron-gas
tags: [condensed-matter, mesoscopics, landauer-formula, conductance-quantum, quantum-point-contact]
aliases: [formula di Landauer, trasporto alla Landauer]
references:
  - title: Landauer formula
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Landauer_formula
    license: CC-BY-SA-4.0
    note: Checked the 1957 date, the two-terminal formula and its assumptions, the coherence length in metals and Büttiker's extension to several terminals.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The conductance of a wire is usually computed from the collisions inside it. If the wire becomes shorter than the distance between collisions, this method has nothing left to work with. Does the resistance then vanish? It does not. Rolf Landauer proposed in 1957 to look at the problem in another way: a small conductor is an obstacle, and its conductance measures how easily an electron passes from one side to the other. In this view conduction is transmission.

## The idea in words

Connect a small conductor to two large pieces of metal or semiconductor, the **reservoirs**. Each reservoir sends electrons towards the conductor, with energies up to its own chemical potential, and absorbs all those that arrive. An electron inside the conductor is a wave guided by its walls, like light in a fibre. Only a limited number of transverse patterns, called **modes** or **channels**, fit at a given energy.

A voltage raises the chemical potential of one reservoir. In a small window of energy, electrons then come from one side and not from the other. Each channel carries a current that depends on this window and on the probability of getting through. The shape of the channel and the mass of the electron matter only through this probability and the number of open channels.

![Left: subbands of a narrow channel. States moving right, thick solid, are filled up to the chemical potential of the source, and states moving left, thick dashed, up to that of the drain. Right: calculated conductance of a constriction against Fermi energy: steps of 2e²/h at zero temperature, solid, are smoothed at higher temperature, dashed, and almost lost, dotted](../../../figures/condensed-matter-physics/nanostructures-and-mesoscopics/channels-and-conductance-steps.svg)

## Precise statement

Let the conductor be **phase-coherent**: electrons cross it without exchanging energy with vibrations or with one another. Let $T_n(E)$ be the probability that an electron of energy $E$ that enters in channel $n$ leaves on the other side, in any channel. The current between source $S$ and drain $D$ is

$$
I = \frac{2e}h\int\sum_nT_n(E)\,\big[f_S(E)-f_D(E)\big]\,\dd E .
$$

Here $h$ is Planck's constant, the factor $2$ counts the spin, and $f_{S,D} = 1/(e^{(E-\mu_{S,D})/k_\text{B}T}+1)$ are the Fermi functions of the reservoirs, with chemical potentials $\mu_S$ and $\mu_D$ and temperature $T$. In absolute value $\mu_S-\mu_D = eV$, where $V$ is the applied voltage. For small $V$ and low temperature the **Landauer formula** follows:

$$
G = \frac IV = \frac{2e^2}h\sum_nT_n(E_F) .
$$

The quantity $G_0 = 2e^2/h = 7.748\times10^{-5}\unit{\Omega^{-1}}$ is the **conductance quantum**. Its inverse is $12.906\unit{k\Omega}$.

## Derivation

**Channels.** Take a straight channel cut from a [two-dimensional electron gas](../semiconductors/two-dimensional-electron-gas.md), with length along $x$. Confinement across the width gives discrete energies $\epsilon_n$, and

$$
E_n(k) = \epsilon_n+\frac{\hbar^2k^2}{2m},\qquad v_n(k) = \frac1\hbar\frac{\dd E_n}{\dd k} .
$$

A channel is open at energy $E$ if $\epsilon_n<E$.

**Current of one channel.** In a length $\mathcal L$ of the channel the allowed $k$ are $2\pi/\mathcal L$ apart. The states with $k>0$ come from the source and are occupied with probability $f_S$. Each electron in such a state contributes $v_n/\mathcal L$ arrivals per unit time. With spin, the flow of electrons to the right is

$$
2\int_0^\infty\frac{\dd k}{2\pi}\,v_n(k)\,f_S(E_n) = 2\int\frac{\dd k}{2\pi}\,\frac1\hbar\frac{\dd E_n}{\dd k}\,f_S = \frac2h\int_{\epsilon_n}^\infty f_S(E)\,\dd E .
$$

The velocity has cancelled. A fast channel has fewer states per unit energy, by exactly the factor by which its electrons are faster. This holds for any shape of $E_n(k)$.

**Transmission.** Only the fraction $T_n(E)$ passes. The flow from the drain is the same expression with $f_D$. Summed over the channels it has the same total transmission, because the scattering of waves conserves particles: at equal chemical potentials the net current must vanish at each energy. The difference, multiplied by $e$, is the stated current.

**Small voltage.** Expand in $\mu_S-\mu_D = eV$. To first order $f_S-f_D = (-\partial f/\partial E)\,eV$, so

$$
G = \frac{2e^2}h\int\sum_nT_n(E)\left(-\frac{\partial f}{\partial E}\right)\dd E .
$$

At low temperature $-\partial f/\partial E$ is a narrow peak of unit area at $E_F$, and the integral becomes $\sum_nT_n(E_F)$.

## Where the resistance of a perfect channel comes from

With $N$ open channels and no reflection, $G = NG_0$. This is finite although nothing scatters inside. The resistance arises at the ends. A wide reservoir has very many modes, the channel only $N$, and most electrons that approach the opening are turned back. The energy $eV$ of each transmitted electron becomes heat in the reservoirs, not in the channel.

Write the resistance of one channel as the sum of two parts:

$$
\frac h{2e^2}\,\frac1T = \frac h{2e^2}+\frac h{2e^2}\,\frac{1-T}T .
$$

The first is the **contact resistance**, and the second belongs to the obstacle. To see that the second part behaves like an ordinary resistance, put two obstacles in series and add the probabilities of all paths, ignoring interference. With $R_i = 1-T_i$,

$$
T_{12} = T_1T_2\,(1+R_1R_2+R_1^2R_2^2+\dots) = \frac{T_1T_2}{1-R_1R_2}\quad\Rightarrow\quad\frac{1-T_{12}}{T_{12}} = \frac{1-T_1}{T_1}+\frac{1-T_2}{T_2} .
$$

The quantity $(1-T)/T$ adds. For many obstacles it grows in proportion to the length $L$, so $T = L_0/(L+L_0)$, where $L_0$ is a length of the order of the mean free path.

## Worked example: a quantum point contact

A **quantum point contact** is a short constriction in a two-dimensional electron gas, made with a pair of gates. The more negative the gates, the narrower the opening.

**How many channels.** For hard walls a distance $W$ apart, a mode fits for every half wavelength, so $N$ is the integer part of $2W/\lambda_F = k_FW/\pi$. With $n = 3.0\times10^{15}\unit{m^{-2}}$, $\lambda_F = 46\unit{nm}$. An opening of $250\unit{nm}$ has $2W/\lambda_F = 10.9$, hence $10$ channels and a resistance of $1.29\unit{k\Omega}$. Closing it to $50\unit{nm}$ leaves $2$ channels and $6.45\unit{k\Omega}$. In 1988 groups in Delft and Eindhoven and in Cambridge observed this sequence of steps, near integer multiples of $G_0$.

**The shape of the steps.** Near its narrowest point the potential resembles a saddle: a parabola of frequency $\omega_y$ across, and an inverted one of frequency $\omega_x$ along the current. The transmission is then known exactly:

$$
T_n(E) = \frac1{1+e^{-2\pi(E-\epsilon_n)/\hbar\omega_x}},\qquad\epsilon_n = V_0+\left(n+\tfrac12\right)\hbar\omega_y,\quad n = 0,1,\dots
$$

where $V_0$ is the energy of the saddle point. For $\omega_x = \omega_y/3$, as in the figure, a channel is transmitted with probability $0.9999$ half a spacing above its threshold.

**Temperature.** Take $\hbar\omega_y = 3\unit{meV}$. The dashed curve, $k_\text{B}T = 0.1\,\hbar\omega_y$, corresponds to $3.5\unit K$. At $10\unit K$, the dotted curve, the plateaus have almost disappeared.

**The current.** With one open channel and $V = 1\unit{mV}$, $I = 77\unit{nA}$.

## Check: back to Ohm's law

A wide strip must obey the usual law. Take a strip of width $W$ and length $L$ much longer than the mean free path $\ell$, so that all channels have the same average transmission $T\approx L_0/L$. Then

$$
G = \frac{2e^2}h\,\frac{k_FW}\pi\,\frac{L_0}L .
$$

The page on the electron gas gave $\sigma = (e^2/h)\,k_F\ell$, hence $G = \sigma W/L = (e^2/h)\,k_F\ell\,W/L$. The two agree if $L_0 = \pi\ell/2$. For $W = 1\unit{\mu m}$, $L = 100\unit{\mu m}$ and $\ell = 9.0\unit{\mu m}$, the strip has $2.08\unit{k\Omega}$ from Ohm's law. The contacts add $h/2e^2$ divided by $k_FW/\pi\approx44$, another $0.30\unit{k\Omega}$.

**Dimensions.** $e^2/h$ has units $\mathrm{C^2/(J\,s)} = \mathrm{A/V}$.

## Common mistakes and limits

- **Expecting zero resistance without collisions.** A two-terminal measurement includes the contacts. Four contacts that do not disturb the electrons can show zero voltage along a perfect channel.
- **Calling $2e^2/h$ a property of the material.** It contains only constants. The number of channels depends on the sample.
- **Expecting high accuracy.** Steps in point contacts are reproduced to about one per cent, because some reflection and some series resistance remain. The quantum Hall effect is far more precise.
- **Adding conductances of coherent obstacles in series.** The series rule above ignores interference. In a coherent conductor the phases matter, and two barriers can become transparent at certain energies.
- **Using it where electrons interact strongly.** The formula describes independent electrons, or interactions that can be included in an average potential. On a small island with weak contacts the repulsion of single electrons decides, as in *Coulomb blockade*.
- **Using it for long hot wires.** The size must be below the coherence length. In metals below $1\unit K$ this is of the order of a micrometre.

Markus Büttiker extended the formula to several contacts, each with its own voltage. This version describes the measurements with separate current and voltage contacts.

## Connections

The page uses the subbands of [quantum wells](../semiconductors/quantum-wells.md), now with confinement in a second direction, and the [two-dimensional electron gas](../semiconductors/two-dimensional-electron-gas.md). In the *integer quantum Hall effect* the channels run along the edges, and reflection is suppressed because opposite directions lie on opposite edges. The *Coulomb blockade* starts where the transmission of the contacts is much smaller than one.
