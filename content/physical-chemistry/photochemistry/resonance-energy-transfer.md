---
id: physical-chemistry/photochemistry/resonance-energy-transfer
title: "Resonance energy transfer"
summary: "Transfer of excitation between a donor and an acceptor without a photon, Förster's inverse sixth-power law, and its use as a molecular ruler."
prerequisites: [physical-chemistry/photochemistry/fluorescence-and-phosphorescence]
tags: [photochemistry, energy-transfer, fret, fluorescence, molecular-ruler]
aliases: ["Trasferimento di energia per risonanza", "FRET", "Trasferimento di energia di Förster"]
references:
  - title: "Förster resonance energy transfer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/F%C3%B6rster_resonance_energy_transfer"
    license: "CC-BY-SA-4.0"
    note: "Inverse sixth power, meaning of R0, quantities it depends on, orientation factor 2/3 and its range 0 to 4, 1 to 10 nm, ways to measure E, 1948 paper; formulas derived here."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Shine violet light on a protein carrying two dyes, one that normally glows blue and one that normally glows yellow, and the light that comes out may be mostly yellow, although violet light hardly excites the yellow dye. The blue dye has absorbed the energy and passed it to its neighbour. No photon travelled between them, and they did not touch: they may be several nanometres apart, many times the length of a chemical bond.

This is **resonance energy transfer**, often called FRET, for *Förster resonance energy transfer*, after Theodor Förster, who published its theory in 1948. The picture to keep in mind is that of two tuning forks of the same pitch: strike one, and the other starts to sound. Here the forks are oscillating electrons, and they are coupled by the electric field, which weakens very steeply with distance. Because of this steepness the transfer works as an on-off switch at a distance of a few nanometres, exactly the size of proteins. It has become a ruler for molecules.

## What happens

Call D the **donor**, the molecule that is excited first, and A the **acceptor**:

$$
\mathrm{D^* + A \rightarrow D + A^*}
$$

For the donor this is one more exit from $\mathrm{S_1}$, added to [fluorescence, internal conversion and intersystem crossing](fluorescence-and-phosphorescence.md). Let $\tau_\text{D}$ be the lifetime of the donor alone, so that $1/\tau_\text{D}$ is the sum of all its other rate constants, and $k_\text{T}$ the rate constant of transfer, in $\mathrm{s^{-1}}$. Förster's result is

$$
k_\text{T} = \frac{1}{\tau_\text{D}}\left(\frac{R_0}{r}\right)^6
$$

where $r$ is the distance between the centres of the two molecules and $R_0$, the **Förster distance**, is a length characteristic of the pair, usually a few nanometres.

The **transfer efficiency** $E$ is the fraction of excited donors that give their energy to A, the quantum yield of the transfer:

$$
E = \frac{k_\text{T}}{k_\text{T}+1/\tau_\text{D}} = \frac{(R_0/r)^6}{(R_0/r)^6+1} = \frac{1}{1+(r/R_0)^6}
$$

At $r = R_0$ the two terms in the denominator are equal and $E = 0.5$. That is the simplest meaning of $R_0$: the distance at which half of the excitations are transferred.

![Left: transfer efficiency against distance in units of the Förster distance; it falls from 0.89 to 0.12 across the shaded band, from 0.7 to 1.4. Right: model spectra of a donor's emission (solid) and an acceptor's absorption (dashed); only the shaded region, where both are present, contributes to the transfer.](../../../figures/physical-chemistry/photochemistry/transfer-efficiency-and-spectral-overlap.svg)

## Where the sixth power comes from

A molecule with an allowed transition behaves like a small oscillating electric dipole of amplitude $p$ and angular frequency $\omega$. Four steps, using two results of electromagnetism, lead to the law.

**1. The field at the acceptor.** Much closer than one wavelength, the field of a dipole in a medium of refractive index $n$ is the same as that of a static dipole. Its component along the direction in which the acceptor can absorb is

$$
\mathcal E = \frac{\kappa\,p}{4\pi\varepsilon_0n^2r^3}
$$

Here $\varepsilon_0$ is the vacuum permittivity and $\kappa$ a number that depends on the angles.

**2. The power absorbed by A.** Absorption is proportional to the intensity, which is proportional to $\mathcal E^2$. Let $\sigma$ be the absorption cross-section of A (the area of light it catches), averaged over orientations. For a field along the best direction it is $3\sigma$, so

$$
P_\text{A} = 3\sigma\cdot\tfrac12\,n\,c\,\varepsilon_0\,\mathcal E^2 = \frac{3\sigma c\,\kappa^2p^2}{32\pi^2\varepsilon_0n^3r^6}
$$

The sixth power is already here: the field falls as $1/r^3$ and the absorbed power goes with its square.

**3. The power radiated by D.** An oscillating dipole radiates $P_\text{rad} = n\,p^2\omega^4/(12\pi\varepsilon_0c^3)$. This is the ordinary emission of the donor.

**4. The ratio.** The unknown amplitude $p$ cancels, and with $\omega = 2\pi c/\lambda$

$$
\frac{P_\text{A}}{P_\text{rad}} = \frac{9\,\kappa^2c^4\sigma}{8\pi\,n^4\omega^4r^6} = \frac{9\,\kappa^2\,\sigma\,\lambda^4}{128\,\pi^5\,n^4\,r^6}
$$

This is also the ratio $k_\text{T}/k_\text{F}$, where $k_\text{F} = \Phi_\text{D}/\tau_\text{D}$ is the fluorescence constant of the donor and $\Phi_\text{D}$ its quantum yield without acceptor. The donor emits over a band, so $\sigma\lambda^4$ must be averaged over its emission spectrum; the cross-section is related to the molar absorption coefficient $\varepsilon_\text{A}$ by $\sigma = \ln(10)\,\varepsilon_\text{A}/N_\text{A}$. Comparing with $k_\text{T} = (1/\tau_\text{D})(R_0/r)^6$ gives

$$
R_0^6 = \frac{9\ln(10)\,\kappa^2\,\Phi_\text{D}}{128\,\pi^5N_\text{A}\,n^4}\,J,
\qquad
J = \int f_\text{D}(\lambda)\,\varepsilon_\text{A}(\lambda)\,\lambda^4\,\dd\lambda
$$

where $f_\text{D}$ is the emission spectrum of the donor with unit area. This simple classical argument gives the same formula as quantum theory.

*Dimensions:* $\varepsilon_\text{A}/N_\text{A}$ is an area and $\lambda^4$ a length to the fourth, so $R_0^6$ is a length to the sixth, as required.

## What the Förster distance contains

- **Overlap $J$.** The acceptor must be able to absorb at the wavelengths at which the donor could emit. This is the condition of resonance: D and A exchange equal energies.
- **Donor quantum yield $\Phi_\text{D}$.** The transfer constant is proportional to the emission constant $k_\text{F}=\Phi_\text{D}/\tau_\text{D}$, so a donor that loses most of its energy as heat must be closer to A for the transfer to win the race. At equal $\Phi_\text{D}$ a weak donor transition does not shorten $R_0$: emission and transfer are slowed by the same factor.
- **Refractive index.** The medium reduces the coupling; $n$ is about $1.33$ in water and a little higher in proteins.
- **Orientation factor $\kappa^2$.** It lies between $0$ (dipoles at right angles in certain positions) and $4$ (both along the line that joins them). If both molecules tumble quickly in all directions during $\tau_\text{D}$, the average is $\kappa^2 = 2/3$.

With $J$ in the usual unit $\mathrm{L\,mol^{-1}\,cm^{-1}\,nm^4}$, inserting the constants gives

$$
R_0 = 0.02108\unit{nm}\times\left(\kappa^2\,\Phi_\text{D}\,n^{-4}J\right)^{1/6}
$$

For $\kappa^2 = 2/3$, $\Phi_\text{D} = 0.60$, $n = 1.33$ and $J = 1.5\times10^{15}$ (plausible values, chosen for illustration) this is $5.06\unit{nm}$. The sixth root makes $R_0$ tolerant: doubling $J$ raises it by only $12\%$.

## Worked example: measuring a distance

The donor of this pair has $\tau_\text{D} = 4.0\unit{ns}$ alone. When the acceptor is attached to the same protein its lifetime is $\tau_\text{DA} = 1.0\unit{ns}$. Since $1/\tau_\text{DA} = 1/\tau_\text{D}+k_\text{T}$,

$$
k_\text{T} = \frac1{1.0\unit{ns}}-\frac1{4.0\unit{ns}} = 7.5\times10^{8}\unit{s^{-1}},
\qquad
E = 1-\frac{\tau_\text{DA}}{\tau_\text{D}} = 0.75
$$

Solving the efficiency for the distance,

$$
r = R_0\left(\frac1E-1\right)^{1/6} = 5.06\unit{nm}\times(0.333)^{1/6} = 4.2\unit{nm}
$$

*Sensitivity.* If the efficiency were uncertain between $0.70$ and $0.80$, the distance would lie between $4.4$ and $4.0\unit{nm}$. A poor measurement of $E$ gives a good distance, provided that $r$ is near $R_0$. Outside the range from about $0.5$ to $1.5\,R_0$ the method is nearly blind: there $E$ is $0.98$ or $0.08$, almost indistinguishable from $1$ or $0$.

The efficiency can be found in other ways too: from the loss of donor brightness, $E = 1-F_\text{DA}/F_\text{D}$; from the light of the acceptor; or from the brightness that the donor regains when the acceptor is destroyed by strong light. Many experiments need no exact distance. Two proteins labelled with D and A show transfer when they bind to each other, and a chain that carries both dyes loses it when an enzyme cuts it.

## Common mistakes and limits

- **"The donor emits a photon and the acceptor absorbs it."** That process, reabsorption, also exists, but it does not shorten the donor's lifetime and depends on the size of the sample. Resonance transfer does shorten it.
- **Reading $R_0$ as a maximum range.** At $r = 1.2\,R_0$ the efficiency is still $0.25$.
- **Treating $\kappa^2 = 2/3$ as certain.** For dyes held rigidly it may be anything from $0$ to $4$. An error from $2/3$ to $4$ multiplies $R_0$ by $1.35$; a value near zero does more damage.
- **Averaging distances.** If half of the molecules have $r = 0.8\,R_0$ and half $1.6\,R_0$, the mean efficiency is $0.42$, which corresponds to $1.05\,R_0$ and not to the mean distance $1.2\,R_0$. Close pairs dominate.
- **Using the law at contact.** The dipole picture needs $r$ larger than the molecules themselves. Below about $1\unit{nm}$ the electron clouds overlap, and energy can also pass by an exchange of electrons (*Dexter transfer*), which falls exponentially with distance and can work for triplets, where Förster transfer is very weak.

The law also assumes weak coupling. When identical pigments are packed very closely, the excitation can spread over several of them, and "donor" and "acceptor" lose their meaning.

## Connections

Transfer is a further exit from the excited state described in [fluorescence and phosphorescence](fluorescence-and-phosphorescence.md), and its efficiency is a [quantum yield](photochemical-laws-and-quantum-yield.md). It is related to *excited-state quenching*, in which the partners must meet. Light-harvesting pigments in *photosynthesis* pass excitation along by transfer of this family, over many steps, before it reaches the place where chemistry begins.
