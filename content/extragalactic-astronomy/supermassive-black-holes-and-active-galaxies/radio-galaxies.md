---
id: extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/radio-galaxies
title: Radio galaxies
summary: Lobes, jets and hotspots of radio galaxies, the Fanaroff-Riley classes and the energetics of synchrotron emission.
prerequisites: [extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/quasars, astrophysics/radiative-processes/astrophysical-synchrotron-emission]
tags: [extragalactic-astronomy, active-galaxies, radio-astronomy, jets, synchrotron]
aliases: [radiogalassie, radiogalassia, lobi radio]
references:
  - title: "The nature of compact radio sources: the case of FR0 radio galaxies"
    author: Ranieri D. Baldi
    url: https://arxiv.org/abs/2307.08379
    license: CC-BY-4.0
    note: Checked the radio-loud fraction, FR I, II and 0 definitions, the 178 MHz dividing power, spectral index convention, host galaxies, jet deceleration and the jet power relation (eq. 3).
  - title: "Radio galaxy"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Radio_galaxy
    license: CC-BY-SA-4.0
    note: Checked the minimum energy of powerful lobes, the size of giant radio galaxies, growth times and the lower limit on FR II jet speeds.
  - title: "Cygnus A"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cygnus_A
    license: CC-BY-SA-4.0
    note: Checked the discovery in 1939, the double structure found in 1953, the distance and the black hole mass.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In visible light the galaxy Cygnus A is a faint smudge, $232\unit{Mpc}$ away. To a radio telescope it is one of the brightest things in the sky. Grote Reber noticed the source in 1939, and in 1953 Roger Jennison and M. K. Das Gupta found that its radio waves come mostly from two separate patches, one on each side of the galaxy. A **radio galaxy** is a galaxy whose active nucleus feeds a pair of opposite jets that carry energy far outside the stars and store it in great clouds of magnetized plasma. The clouds glow by synchrotron emission. The picture to keep in mind is a pipeline: the black hole is the pump, the jets are the pipes, and the lobes are the reservoir. Because the reservoir empties slowly, it keeps a record of what the black hole did over millions of years.

## The parts of a radio galaxy

The **core** is a compact source at the nucleus, the inner part of the jet. The **jets** are narrow streams of plasma that start close to the black hole at nearly the speed of light. In powerful sources each jet ends in a **hotspot**, a small bright region where the flow runs into the surrounding gas and is stopped by a shock. The shocked plasma spreads sideways and back, and inflates a **lobe**. Sources that reach about $0.7\unit{Mpc}$ or more are called giant radio galaxies, and some exceed a megaparsec, many times the size of the galaxy's own stellar body.

The radio spectrum tells these parts apart. Writing the flux density as $S_\nu\propto\nu^{-s}$, the lobes are transparent and have steep spectra, $s > 0.5$. Cores have flat ones, $s < 0.5$, because dense plasma absorbs its own low-frequency radiation.

Only some 10 to 20 percent of active nuclei are radio-loud, that is, launch such powerful relativistic jets. Their hosts are typically massive elliptical galaxies with very massive black holes (about $2.5\times10^9\,M_\odot$ in Cygnus A), although a few spirals are known among them. Radio galaxies are the radio-loud objects seen from the side. If a jet points nearly at us, the same kind of object looks like a *blazar*.

## Two classes of shape

In 1974 Bernard Fanaroff and Julia Riley sorted radio galaxies by a simple question: is the brightest emission near the centre or near the ends?

![Schematic views of the two Fanaroff-Riley classes, with the brightness along the axis below each. In an FR II source the narrow jets reach the ends and the hotspots there are brightest. In an FR I source the jets are brightest near the galaxy, widen, and fade into plumes. The outline of the host galaxy is not to scale.](../../../figures/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/fanaroff-riley-classes.svg)

**FR I** sources are edge-darkened: bright jets close to the galaxy that widen and fade into plumes. **FR II** sources are edge-brightened: thin jets, bright hotspots, lobes. The two scientists found that shape goes with power. FR II sources are generally those above about $2\times10^{25}\unit{W/Hz}$ at $178\unit{MHz}$. The division is not sharp, and deeper surveys have found many weak sources with FR II shapes. They have also shown that numerous nearby radio galaxies are compact, with little or no emission on kiloparsec scales. These are now called FR 0.

**Why two shapes?** The leading explanation is that FR I jets are braked inside their galaxy while FR II jets are not. A relativistic jet of power $Q_1$ carries momentum at the rate $Q_1/c$, its thrust. Suppose it sweeps up gas at the rate $\dot M$ until its own mass flow is negligible and it moves at a speed $v$ well below $c$. If outside pressure does not push it along, the thrust is unchanged, so

$$
\dot Mv = \frac{Q_1}{c},\qquad \dot M = \frac{Q_1}{vc}.
$$

A weak jet with $Q_1 = 5\times10^{36}\unit W$ is slowed to $0.3c$ by $1.9\times10^{20}\unit{kg/s}$, only $0.003\,M_\odot$ per year, which the winds of stars along the way could plausibly supply. A jet a hundred times stronger needs a hundred times more. So weak jets, and jets in dense surroundings, become slow turbulent plumes, and strong ones punch through. FR II jets keep speeds of at least $0.5c$ out to the ends of the lobes.

## The least energy a lobe can hold

How much energy is stored? Synchrotron brightness alone cannot say, since few electrons in a strong field shine like many electrons in a weak one. But both extremes are expensive, and there is a cheapest mixture.

Let the electrons follow $N(\gamma)\propto\gamma^{-p}$ with $p = 2.5$, which gives $s = (p-1)/2 = 0.75$, typical of lobes. Each has energy $\gamma m_ec^2$ and radiates $\tfrac43\sigma_Tc\gamma^2U_B$, where $U_B = B^2/2\mu_0$. The ratio of total electron energy $W_e$ to total luminosity $L$ is therefore

$$
\frac{W_e}{L} = \frac{3m_ec}{4\sigma_TU_B}\,\frac{\int\gamma^{-1.5}\,\dd\gamma}{\int\gamma^{-0.5}\,\dd\gamma}
= \frac{3m_ec}{4\sigma_TU_B}\,\frac{\gamma_1^{-1/2}-\gamma_2^{-1/2}}{\gamma_2^{1/2}-\gamma_1^{1/2}}
= \frac{3m_ec}{4\sigma_TU_B}\,\frac{1}{\sqrt{\gamma_1\gamma_2}} .
$$

The limits are fixed by the band observed, from $\nu_1$ to $\nu_2$. An electron radiates near $\nu = \gamma^2eB/2\pi m_e$, so $\sqrt{\gamma_1\gamma_2} = (\nu_1\nu_2)^{1/4}(2\pi m_e/eB)^{1/2}$ and

$$
W_e = A\,L\,B^{-3/2},\qquad A = \frac{3\mu_0m_ec}{2\sigma_T}\left(\frac{e}{2\pi m_e}\right)^{1/2}(\nu_1\nu_2)^{-1/4}.
$$

For the conventional band from $10\unit{MHz}$ to $100\unit{GHz}$, $A = 40.9$ in SI units. A field filling the volume $V$ adds $W_B = VB^2/2\mu_0$. Setting the derivative of $W_e+W_B$ with respect to $B$ to zero gives $-\tfrac32W_e+2W_B = 0$. At the minimum, then, $W_B = \tfrac34W_e$: field and particles share the energy almost equally, which is why the result is also called **equipartition**. Solving for the field,

$$
B_\text{min} = \left(\frac{3\mu_0AL}{2V}\right)^{2/7},\qquad W_\text{min} = \frac73\,\frac{VB_\text{min}^2}{2\mu_0}\propto L^{4/7}V^{3/7}.
$$

## Worked example: a pair of lobes

Take an invented but realistic source with $L_\nu = 10^{26}\unit{W/Hz}$ at $1.4\unit{GHz}$ and $s = 0.75$. Its lobes are two cylinders, each $100\unit{kpc}$ long and $20\unit{kpc}$ in radius.

- **Luminosity.** $L = \int L_\nu\,\dd\nu = 10^{26}\,(1.4\times10^9)^{0.75}\times4\,(\nu_2^{0.25}-\nu_1^{0.25}) = 1.47\times10^{36}\unit W$.
- **Volume.** $V = 2\pi(20\unit{kpc})^2(100\unit{kpc}) = 7.4\times10^{63}\unit{m^3}$.
- **Field.** $B_\text{min} = 8.1\times10^{-10}\unit T$, or $0.81\unit{nT}$, some 60 000 times weaker than the Earth's field.
- **Energy.** $W_B = 1.9\times10^{51}\unit J$, and $W_\text{min} = 4.5\times10^{51}\unit J$.

![Energy in the lobes of the worked example against the assumed field strength. Electrons (dashed) dominate for weak fields and the field itself (dotted) for strong ones. Their sum (solid) has a minimum near equal shares, so any other field strength needs more energy.](../../../figures/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/radio-lobe-minimum-energy.svg)

This is a floor. Protons, which hardly radiate, would add to it, and so would a field away from the optimum: a factor of three either way multiplies the total by about 3 to 4. For the lobes of the most powerful sources the minimum is near $10^{53}\unit J$, comparable to the rest energy of half a million Suns.

## Power, speed and age

The jet power can be calibrated on sources whose lobes have pushed visible cavities into hot X-ray gas, because the work done there is measurable. One such relation is $Q = 2.8\times10^{37}\,(L_{1.4}/10^{25}\unit{W/Hz})^{0.68}\unit W$, with large scatter. For our source it gives $Q = 1.3\times10^{38}\unit W$ for both jets. The radio light is only about one percent of this. A radio galaxy is a machine for moving energy, not for shining.

The head of an FR II jet advances at a speed $v_\text h$ set by balancing its thrust against the ram pressure of the gas, of density $\rho$, over the area $a$ of the working surface: $Q/2c = \rho v_\text h^2a$. With $\rho = 1.7\times10^{-25}\unit{kg/m^3}$ (a hundred protons per cubic metre, assumed here for thin gas far from the centre) and $a$ a disk of radius $3\unit{kpc}$,

$$
v_\text h = \sqrt{\frac{Q}{2c\rho a}} = 7.0\times10^{6}\unit{m/s} = 0.023\,c .
$$

The plasma in the jet is relativistic, but its head crawls. It covers $100\unit{kpc}$ in about 14 million years, within the usual range of ten to a few hundred million years. In that time the jets deliver $6\times10^{52}\unit J$, more than ten times $W_\text{min}$. **Check:** the energy supplied must exceed the floor, and it does. The rest pays for the work of pushing gas aside and for whatever the minimum leaves out.

A second clock is the ageing of electrons. At $0.81\unit{nT}$ those shining at $10\unit{GHz}$ have $\gamma = 2.1\times10^4$ and lose their energy in $18$ million years, counting synchrotron losses alone; those at $1.4\unit{GHz}$ last 47 million. In FR II lobes the spectrum is therefore usually steepest near the galaxy, where the plasma left the hotspot longest ago.

## Common mistakes and limits

- **"The lobes are gas thrown out by the galaxy's stars."** The energy comes from the nucleus; the glow comes from relativistic electrons and magnetic field.
- **"Equipartition is a measurement."** It is the cheapest assumption. Nature need not choose it, though X-rays made by *inverse Compton scattering* in FR II lobes suggest fields within a factor of a few of it.
- **"One visible jet means one jet."** Two lobes need two jets. The one coming towards us is brightened by its motion, the other dimmed.
- **Reading size as true length.** We see a projection on the sky.
- **Treating FR I and FR II as different engines.** Shape depends on the power of the jet and also on the gas it crosses.

## Connections

This page applies [synchrotron emission](../../astrophysics/radiative-processes/astrophysical-synchrotron-emission.md) to the jets of the nuclei described in [quasars](quasars.md) and [active galactic nuclei](../../astrophysics/galaxies/active-galactic-nuclei.md). *Blazars and superluminal motion* turns the jet towards the observer. *AGN feedback* asks what happens to the gas that the lobes push aside, and *cool cores and cooling flows* where that heat may matter most.
