---
id: extragalactic-astronomy/groups-and-clusters/cool-cores-and-cooling-flows
title: Cool cores and the cooling-flow problem
summary: Why the dense gas in many cluster cores should cool and rain onto the central galaxy within a billion years or so, why it mostly does not, and the evidence that jets from the central black hole replace the lost heat.
prerequisites: [extragalactic-astronomy/groups-and-clusters/intracluster-medium, extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/agn-feedback]
tags: [extragalactic-astronomy, galaxy-clusters, x-ray-astronomy, agn-feedback, radiative-cooling]
aliases: [flussi di raffreddamento, nuclei freddi degli ammassi]
references:
  - title: "Feedback from Active Galactic Nuclei in Galaxy Groups"
    author: Eckert, Gaspari, Gastaldello, Le Brun, O'Sullivan
    url: https://arxiv.org/abs/2106.13259
    license: CC-BY-4.0
    note: Checked the lack of gas below a third of the virial temperature, cavities, buoyancy, 4PV, equation 5, star formation, the cooling to free-fall ratio and the X-ray survey bias.
  - title: "Cosmic ray feedback in galaxies and galaxy clusters"
    author: Ruszkowski, Pfrommer
    url: https://arxiv.org/abs/2306.03141
    license: CC-BY-4.0
    note: Checked the inflow of 100 to 1000 solar masses per year without heating (section 3.5.1), the candidate heating channels, conduction and the low gas velocities measured in cool cores.
  - title: "Intracluster medium"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Intracluster_medium
    license: CC-BY-SA-4.0
    note: Checked the central temperature drop to a half or a third of the outer value and the outline of the cooling-flow picture.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Gas that shines loses energy. In most of a galaxy cluster this hardly matters, because the gas is so thin that it would need longer than the age of the universe to cool. In the central hundred kiloparsecs of many clusters it matters a great deal. There the gas is dense, bright and cooler than its surroundings, and at its present brightness it would radiate away its heat in about a billion years. It ought to be sinking onto the central galaxy and turning into stars at hundreds of solar masses per year. X-ray spectra and measured star formation rates show that almost none of this happens. That mismatch is the **cooling-flow problem**, and its likely answer is one of the clearest cases of a black hole regulating a system far larger than itself.

## Cool cores

In a **cool-core cluster** the gas density rises steeply towards the centre, while the temperature falls there to a half or a third of its value further out. The two go together. The weight of the overlying gas fixes the central pressure, $P\approx1.92\,n_ek_BT$ for ionized hydrogen and helium, so cooler gas must be denser. Clusters without this structure, called non-cool-core clusters, have a broad core of low density. They are the commoner kind among massive clusters.

The **cooling time** is the thermal energy per unit volume divided by the power radiated per unit volume, for which we take [thermal bremsstrahlung](../../astrophysics/radiative-processes/thermal-bremsstrahlung.md):

$$
t_\text{cool} = \frac{\tfrac32\times1.92\,n_ek_BT}{\varepsilon},\qquad \varepsilon\propto n_e^2\sqrt T\quad\Rightarrow\quad t_\text{cool}\approx2.2\unit{Gyr}\left(\frac{10^4\unit{m^{-3}}}{n_e}\right)\left(\frac{k_BT}{1\unit{keV}}\right)^{1/2}.
$$

Panel (a) applies this to two illustrative clusters. One is the model of the page on the [intracluster medium](intracluster-medium.md), with $4\times10^3$ electrons per cubic metre in the centre and $7\unit{keV}$ throughout. Its cooling time is $15$ billion years at best. The other has a cool core, with $n_e = 6\times10^4\,[1+(r/25\unit{kpc})^2]^{-3/4}\unit{m^{-3}}$ and a temperature rising from $3\unit{keV}$ in the centre to $7\unit{keV}$ outside. In its centre $t_\text{cool} = 0.6$ billion years. The radius where the cooling time equals $7.7$ billion years, a common convention, is called the **cooling radius**. Here it is $105\unit{kpc}$.

![(a) Cooling time against radius, computed for the two model clusters of the text. Only the dense cool core falls below the 7.7 billion year line, inside about 105 kpc. (b) Section through the cool core with the two bubbles of the worked example, drawn to scale: jets from the central black hole inflate them, they show up as dark cavities in X-rays, and they rise like bubbles in water.](../../../figures/extragalactic-astronomy/groups-and-clusters/cooling-time-and-cavities.svg)

## What a cooling flow would look like

Suppose nothing replaces the lost energy. The gas does not cool in place at fixed density. As it loses heat, the surrounding gas squeezes it to keep the pressure up, so it flows slowly inwards. This steady inflow is a **cooling flow**.

**Its rate.** At constant pressure, each particle gives up its enthalpy as it cools to nearly zero: thermal energy $\tfrac32k_BT$ plus $k_BT$ of work done on it by the compression, in all $\tfrac52k_BT$. A mass flow $\dot M$ carries $\dot M/\mu m_p$ particles per second, with $\mu\approx0.6$ the mean particle mass in proton masses. If the flow supplies the luminosity $L_\text{cool}$ emitted inside the cooling radius,

$$
L_\text{cool} = \frac52\,\frac{\dot M}{\mu m_p}\,k_BT\quad\Rightarrow\quad\dot M = \frac{2\mu m_pL_\text{cool}}{5k_BT}.
$$

Energy released by sinking in the gravitational field is neglected; it would lower $\dot M$ somewhat.

**Its spectrum.** The same argument applies to each step of the cooling. Gas passing from $T+\dd T$ to $T$ emits

$$
\dd L = \frac52\,\frac{\dot M}{\mu m_p}\,k_B\,\dd T ,
$$

the same amount for each equal interval of temperature. A cooling flow must therefore contain gas at *all* temperatures from that of the cluster down to very low values. Gas below about $1\unit{keV}$ emits strongly in spectral lines, so it should be easy to see.

## What is observed

Spectrometers on the X-ray observatories XMM-Newton and Chandra, working since around 2000, looked for those lines. They found the gas cooling from the outer temperature to about a third of it, and little evidence of anything cooler. The gas seems to stop just where it should cool fastest.

The missing gas does not turn up as stars either. Predicted inflow rates are hundreds of solar masses per year, up to about a thousand. In the central galaxies of groups, for example, stars form at a tenth to a hundredth of the rate that unhindered cooling would supply.

The suppression is strong but not total. Many cool cores contain filaments of gas glowing at $10^4\unit K$ and, inside them, cold molecular gas. This cooled material appears where the cooling time is shortest compared with the *free-fall time* $t_\text{ff} = \sqrt{2r/g}$, the time a parcel would need to drop to the centre under the local gravity $g$. Systems with such gas typically have a minimum $t_\text{cool}/t_\text{ff}$ of about 10 to 30.

## The heater: bubbles blown by jets

Something must supply an average power close to $L_\text{cool}$. Most brightest galaxies of cool-core clusters host a radio source, powered by jets from the black hole. Chandra images show what the jets do: the radio lobes coincide with holes in the X-ray glow, **cavities** where the jets have pushed the hot gas aside.

A cavity is a calorimeter. To inflate a volume $V$ against pressure $P$ the jet does work $PV$, and it must also fill the bubble with internal energy. For a gas of adiabatic index $\gamma$ the internal energy is $PV/(\gamma-1)$. Relativistic particles have $\gamma = 4/3$, so

$$
E_\text{cav} = PV+3PV = 4PV .
$$

The age comes from buoyancy. A bubble holds almost no mass, so it is pushed up with the force $\rho gV$ and soon reaches the speed at which drag balances it. With cross-section $S$ and drag coefficient $C\approx0.75$, $\tfrac12C\rho Sv^2 = \rho gV$ gives $v = \sqrt{2gV/SC}$. For a sphere of radius $a$, $V/S = 4a/3$. The time to reach distance $R$ is about $R/v$, and the mean power is $P_\text{cav} = E_\text{cav}v/R$. It counts only the visible bubbles, so it is a lower limit to the power of the jets.

## Worked example: does the budget balance?

**Demand.** Integrating $\varepsilon$ over the model cool core out to $105\unit{kpc}$ gives $L_\text{cool} = 3.3\times10^{37}\unit W$. Gas enters there at $5.5\unit{keV} = 8.9\times10^{-16}\unit J$, so

$$
\dot M = \frac{2\times0.6\times1.67\times10^{-27}\times3.3\times10^{37}}{5\times8.9\times10^{-16}} = 1.5\times10^{25}\unit{kg/s}\approx240\,M_\odot\ \text{per year}.
$$

As a check, the model holds $1.6\times10^{12}\,M_\odot$ of gas inside the cooling radius. Dividing by $7.7$ billion years gives $200\,M_\odot$ per year, close enough for two such different estimates.

**Supply.** Let there be two bubbles of radius $a = 10\unit{kpc} = 3.1\times10^{20}\unit m$ centred $R = 20\unit{kpc}$ from the nucleus, sizes chosen for illustration. The model has $n_e = 4.1\times10^4\unit{m^{-3}}$ and $k_BT = 3.2\unit{keV}$ there.

- Pressure: $P = 1.92\,n_ek_BT = 4.1\times10^{-11}\unit{Pa}$.
- Energy: $V = \tfrac43\pi a^3 = 1.2\times10^{62}\unit{m^3}$, so two cavities need $8PV = 4.1\times10^{52}\unit J$.
- Gravity: take an isothermal mass distribution with velocity dispersion $300\unit{km/s}$, for which $g = 2\sigma^2/R = 2.9\times10^{-10}\unit{m/s^2}$.
- Speed: $v = \sqrt{8ga/3C} = 570\unit{km/s}$, below the sound speed of about $930\unit{km/s}$.
- Age: $R/v = 1.1\times10^{15}\unit s$, or 35 million years.

The power is $4.1\times10^{52}/1.1\times10^{15} = 3.7\times10^{37}\unit W$, enough to replace the losses.

**Comparison with real systems.** A fit to many ellipticals, groups and clusters gives $\log_{10}P_\text{cav} = 0.41+0.70\log_{10}L_\text{cool}$, with both powers in units of $10^{36}\unit W$ and a scatter of a factor of about 3. For $L_\text{cool} = 33$ units it predicts $P_\text{cav} = 30$ units, or $3.0\times10^{37}\unit W$.

**Fuel.** If a tenth of the rest energy of accreted matter goes into the jets, the black hole needs only $L_\text{cool}/(0.1c^2) = 0.06\,M_\odot$ per year. A trickle feeds the engine that holds back a flow four thousand times greater.

## Why the balance holds

An arbitrary heater would not do. Too weak, and the core collapses. Too strong, and it blows the core apart. Heating by the black hole can regulate itself: more cooling brings more fuel to the centre, jets grow stronger, the gas warms and expands, the fuel supply drops, and the jets fade. Balance holds on average over many outbursts, not at each moment, which is one reason for the scatter in the relation above.

Other sources have been considered. Mergers and the sloshing they cause stir the core, and heat conduction can carry energy in from the hot outskirts, but neither responds to what the core needs, so they are now seen as helpers at most.

One step is still debated: how the energy of a few bubbles spreads through the entire core. Candidates are weak shocks and sound waves, turbulence, mixing of bubble contents with the gas, and cosmic rays leaking from the bubbles. Gas velocities measured in cool cores are low, which limits how much turbulence can do.

## Common misconceptions

**"Cool" gas is not cold.** At $3\unit{keV}$ it is at $3.5\times10^7\unit K$.

**The gas is not failing to radiate.** The X-rays are observed. The puzzle is that the energy is lost without the gas getting colder.

**A short cooling time does not prove inflow.** It gives the time the gas *would* take if nothing heated it.

**Cavities are not empty.** They are dark in X-rays because their contents are too thin to emit much, yet they match the pressure around them.

## Connections

This page applies [AGN feedback](../supermassive-black-holes-and-active-galaxies/agn-feedback.md) to the place where it can be measured best. The lobes that blow the cavities are those of [radio galaxies](../supermassive-black-holes-and-active-galaxies/radio-galaxies.md). The same process helps to explain why the largest galaxies stopped forming stars, a theme of *galaxy evolution and quenching*. Cool cores also matter for cluster surveys: their bright centres make them easy to find in X-rays, while the [Sunyaev-Zeldovich effect](sunyaev-zeldovich-effect.md), proportional to density and not to its square, favours them less.
