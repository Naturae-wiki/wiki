---
id: biophysics/biophysics/ion-channels
title: "Ion channels"
summary: "Membrane proteins that selectively conduct ions and gate in response to voltage or ligands."
prerequisites: [biophysics/biophysics/biological-membranes]
tags: [biophysics, ion-channels, gating, selectivity, nernst-potential, patch-clamp]
aliases: [canali ionici, canale ionico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Ion channel"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ion_channel"
    license: "CC-BY-SA-4.0"
    note: "Conduction rate, kinds of gating, selectivity by carbonyl oxygens, patch clamp and noise analysis, toxins and local anaesthetics, channelopathies."
  - title: "Regulation of Ion Permeation of the KcsA Channel by Applied Midinfrared Field"
    author: "Y. Wang, H. Wang, W. Ding, X. Zhao, Y. Li, C. Liu"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC9820211/"
    license: "CC-BY-4.0"
    note: "Introduction: rate near the diffusion limit of 10^8 per second, ionic radii, binding sites S1-S4, soft and direct knock-on mechanisms still debated."
  - title: "Atomistic Insights of Calmodulin Gating of Complete Ion Channels"
    author: "E. Núñez, A. Muguruza-Montero, A. Villarroel"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC7072864/"
    license: "CC-BY-4.0"
    note: "GYG signature sequence with backbone oxygens lining the filter, voltage sensor S1-S4, outward movement of S4 by about 10 angstrom, S4/S5 linker, gating by calmodulin."
---

A lipid membrane is an almost perfect insulator for ions. An **ion channel** is a protein that makes a hole in that insulator, but a hole with two remarkable properties: it lets one kind of ion through and turns away another that is *smaller*, and it opens and closes on command. The picture to keep in mind is a turnstile with a guard, not a pipe. Millions of ions pass each second while the gate is open and none when it is shut, and a cell controls its voltage by deciding which gates are open. This page derives how strongly ions are driven, how fast a pore can pass them, and why gating by voltage is so sharp.

## The driving force

Take an ion of charge $ze$, with concentrations $c_\text{out}$ and $c_\text{in}$ on the two sides of a membrane, and let $V$ be the potential inside minus outside. In equilibrium the Boltzmann factor fixes the ratio of concentrations:

$$
\frac{c_\text{in}}{c_\text{out}} = e^{-zeV/k_\text{B}T}.
$$

Solving for the voltage gives the **Nernst potential**, at which there is no net flow:

$$
E = \frac{k_\text{B}T}{ze}\ln\frac{c_\text{out}}{c_\text{in}} .
$$

At $37\unit{^\circ C}$, $k_\text{B}T/e = 26.7\unit{mV}$. Round values for a mammalian cell, $4\unit{mmol/L}$ of potassium outside and $140$ inside, $145$ of sodium outside and $12$ inside, give $E_\text{K} = -95\unit{mV}$ and $E_\text{Na} = +67\unit{mV}$. *Checks:* equal concentrations give $E = 0$, and reversing the sign of the charge reverses $E$.

Away from $E$ the ions flow. For small departures the current through one open channel is proportional to the distance from equilibrium,

$$
i = \gamma\,(V - E),
$$

where $\gamma$ is the **single-channel conductance**, in siemens, and $i$ is positive for positive charge leaving the cell. The current reverses at $E$, not at zero voltage, and measuring that reversal shows which ion a channel carries.

## How fast can a pore be?

An ion must first find the mouth of the pore. Suppose that every ion arriving within a distance $a$ of the mouth is captured, and that far away the concentration is $n$ ions per unit volume. In the steady state the same number $\Phi$ crosses every hemisphere of radius $r$ per second. By Fick's law

$$
\Phi = 2\pi r^2 D\,\frac{\dd n}{\dd r}
\quad\Longrightarrow\quad
\int_0^{n}\dd n' = \frac{\Phi}{2\pi D}\int_a^\infty\frac{\dd r}{r^2} = \frac{\Phi}{2\pi D a},
$$

so $\Phi = 2\pi D a n$. *Dimensions:* $(\mathrm{m^2/s})(\mathrm{m})(\mathrm{m^{-3}}) = \mathrm{s^{-1}}$. With $D \approx 2\times10^{-9}\unit{m^2/s}$ for a small ion in water, a capture radius $a = 0.3\unit{nm}$ and $150\unit{mmol/L} = 9.0\times10^{25}\unit{m^{-3}}$, this gives $3\times10^8$ ions per second. Potassium channels do approach this limit, with rates put at up to about $10^8$ per second; typical channels pass a million or more. Since $1\unit{pA}$ is $6.2\times10^6$ elementary charges per second, the resulting currents are picoamperes, and the **patch clamp**, which seals a glass pipette to a tiny patch of membrane, can record them from a single molecule.

## Selectivity: letting the larger ion through

A potassium ion has a radius of $0.133\unit{nm}$ and a sodium ion $0.095\unit{nm}$, yet potassium channels admit the first and exclude the second. Size alone would do the opposite. The explanation lies in water. Both ions are surrounded by water molecules whose oxygen atoms point at them, and leaving that shell costs a great deal of energy.

The narrowest part of the pore, the **selectivity filter**, is only about $1.2\unit{nm}$ long. The backbone of a short sequence, glycine–tyrosine–glycine in most potassium channels, lines it with carbonyl oxygen atoms. They sit where the oxygens of a potassium ion's water shell would be, so potassium exchanges water for protein at almost no net cost. Sodium is too small to touch all the oxygens at once. It would lose its water and gain too little in return. This picture of an exact fit is a simplification: simulations show that the filter fluctuates by more than the difference between the two radii, and that the electrical character of the carbonyl groups themselves favours potassium.

A modest energy difference is enough. If sodium pays $\Delta\Delta G$ more than potassium, its chance of entering is lower by $e^{-\Delta\Delta G/k_\text{B}T}$, and a discrimination of $1000$ to $1$ requires

$$
\Delta\Delta G = k_\text{B}T\ln 1000 = 6.9\,k_\text{B}T \approx 17\unit{kJ/mol} \quad (298\unit{K}),
$$

a small energy on the molecular scale.

Binding potassium well should make it stick. It does not, because the filter holds several ions in single file. Their mutual repulsion pushes one out as another enters. Whether water molecules travel between the ions ("soft knock-on") or the ions touch directly ("direct knock-on") is still debated.

## Gating by voltage

Channels open in response to several signals: a change of voltage; a **ligand** such as acetylcholine or glutamate, binding from outside; messengers such as cyclic nucleotides, or calcium through the protein calmodulin, from inside; stretch; heat or cold. In each case the signal changes the relative free energy of the closed and open shapes.

In voltage-gated channels the sensor is a helix called S4, which carries positive charges and moves outwards by roughly $1\unit{nm}$ when the inside becomes less negative. The movement is passed to the gate through a short linker.

Let the closed and open states differ by a free energy $\Delta G(V)$. If opening carries an effective charge $z_ge$ outwards across the whole membrane voltage, the field contributes $-z_geV$, and

$$
\Delta G(V) = \Delta G_0 - z_ge V = -z_ge\,(V - V_{1/2}), \qquad V_{1/2} = \frac{\Delta G_0}{z_ge}.
$$

The two Boltzmann weights then give the open probability

$$
P_\text{o}(V) = \frac{e^{-\Delta G/k_\text{B}T}}{1 + e^{-\Delta G/k_\text{B}T}} = \frac{1}{1 + e^{-z_ge(V - V_{1/2})/k_\text{B}T}} .
$$

At $V = V_{1/2}$ half the channels are open. Far below it, $P_\text{o} \approx e^{z_ge(V-V_{1/2})/k_\text{B}T}$: the open probability grows $e$-fold for every $k_\text{B}T/(z_ge)$ of voltage. The curve rises from $10\,\%$ to $90\,\%$ over

$$
\Delta V = \frac{2\ln 9\;k_\text{B}T}{z_ge} = \frac{113\unit{mV}}{z_g} \quad (298\unit{K}).
$$

A single elementary charge would need about the whole physiological range. Measurements on the Shaker potassium channel found $z_g \approx 13$. At very negative voltages this means $e$-fold growth in only $2.0\unit{mV}$, a tenfold rise in $4.6\unit{mV}$. Moving 13 charges through $100\unit{mV}$ releases $1.3\unit{eV}$, about $51\,k_\text{B}T$, which is why a small voltage can switch a large protein.

![Left, a voltage-gated potassium channel closed and open: when the inside is negative the charged helix sits low and the gate at the inner end is shut; when the inside becomes less negative the helix moves outwards, the gate opens and potassium ions pass in single file through the narrow filter near the outer end. Right, computed two-state open probability against voltage relative to the midpoint for gating charges 1, 4 and 13: the larger the charge, the steeper the switch](../../../figures/biophysics/biophysics/channel-gating.svg)

## One channel is random, many are smooth

A single channel jumps between shut and open at unpredictable moments. Suppose a membrane has $N$ identical, independent channels, each open with probability $p$ and then carrying a current $i$. The number open follows the [binomial distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md), with mean $Np$ and variance $Np(1-p)$. The total current $I$ therefore has

$$
\langle I\rangle = Nip, \qquad \sigma_I^2 = i^2Np(1-p) = i\langle I\rangle - \frac{\langle I\rangle^2}{N}.
$$

The last form follows on substituting $p = \langle I\rangle/(Ni)$. It is useful because it contains only measurable quantities: plotting the variance against the mean yields the current $i$ of one channel from its initial slope, without ever resolving a single opening. *Limits:* the variance vanishes when all channels are shut ($p=0$) or all open ($p=1$). The relative noise is $\sqrt{(1-p)/(Np)}$; for $p = 0.5$ it is $100\,\%$ with one channel but $1\,\%$ with $10^4$.

## Worked example: a few ions change the voltage

A potassium channel with an illustrative conductance $\gamma = 20\unit{pS}$ opens in a cell held at $0\unit{mV}$:

$$
i = (20\times10^{-12}\unit{S})(0.095\unit{V}) = 1.9\unit{pA} \approx 1.2\times10^7\ \text{ions per second}.
$$

How many ions must leave to change the voltage by $100\unit{mV}$? A spherical cell of radius $9\unit{\mu m}$ has an area of about $1.0\times10^{-9}\unit{m^2}$, and at $0.01\unit{F/m^2}$ a capacitance of $10\unit{pF}$. The charge is $(10\unit{pF})(0.1\unit{V}) = 1.0\unit{pC}$, or $6.4\times10^6$ ions. At a constant $1.9\unit{pA}$ one channel would move that in half a second, and a thousand channels in half a millisecond. The cell contains $2.6\times10^{11}$ potassium ions, so only about 1 in 40 000 has left. *Voltages change quickly while concentrations hardly change at all*: electrical signalling is cheap because it moves so few ions.

## Channels in medicine

Tetrodotoxin, from puffer fish, blocks sodium channels and so silences nerves. The local anaesthetic lidocaine also blocks them. Inherited faults of channels, the **channelopathies**, include several forms of long QT syndrome, a disorder of the heart rhythm most often due to potassium channels, some epilepsies, and cystic fibrosis, in which the chloride channel CFTR fails.

## Common mistakes and limits

- **"Channels pump ions."** A channel only lets ions run down their electrochemical gradient. Pumps, which split ATP, build it.
- **"Opening a channel sets the current's direction."** The sign of $V - E$ does.
- **"The filter is a sieve."** It selects by energy of binding, not by keeping out what is too large.
- **Two states are a simplification.** The four sensors of a potassium channel move separately before the gate opens, so real curves are less steep near the midpoint than the two-state formula with $z_g = 13$ predicts. The limiting slope at very low $P_\text{o}$ is what measures the full charge.
- **Inactivation is missing.** Many channels shut again although the signal persists, which needs at least a third state.
- **Ohm's law for a pore is approximate.** With unequal concentrations the current–voltage curve bends, and some channels rectify strongly.

## Where this leads

The *Hodgkin-Huxley model* combines voltage-gated sodium and potassium conductances into the nerve impulse. *Resting membrane potential* asks what voltage results when several channel types are open together, and *Cardiac pacemaking and conduction* how channels make the heart beat by itself.
