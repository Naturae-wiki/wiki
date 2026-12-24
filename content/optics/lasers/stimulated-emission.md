---
id: optics/lasers/stimulated-emission
title: "Stimulated emission"
summary: "Emission of a photon induced by an incoming photon, identical in phase, direction and frequency."
prerequisites: []
tags: [optics, lasers, stimulated-emission, spontaneous-emission, population-inversion, photon]
references:
  - title: "Stimulated emission"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stimulated_emission"
    license: "CC-BY-SA-4.0"
    note: "Einstein 1916-1917, properties of the emitted photon, rate equations, population inversion and gain."
  - title: "Einstein coefficients"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Einstein_coefficients"
    license: "CC-BY-SA-4.0"
    note: "Definitions of A21, B21, B12, degeneracies, and the detailed-balance argument with Planck's law."
  - title: "Laser"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Laser"
    license: "CC-BY-SA-4.0"
    note: "History: Ladenburg 1928, the maser of Townes, Gordon and Zeiger (1953), Maiman's ruby laser at 694 nm (1960)."
aliases: [emissione stimolata]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
An atom in an excited state will sooner or later drop to a lower state and emit a photon on its own, at a random moment, in a random direction. But if a photon of just the right energy passes by first, it can trigger the drop. The atom then emits a second photon that is a copy of the first: same frequency, same direction, same polarization and same phase. Where there was one photon there are now two, marching in step. This is **stimulated emission**, the process that puts the "SE" in *laser*, "light amplification by stimulated emission of radiation". The picture to keep in mind is a chain reaction among identical photons: each copy can stimulate further copies, so a weak beam grows into a strong, highly ordered one, provided enough atoms are waiting in the excited state.

Albert Einstein introduced the idea in 1916–1917, not to build anything, but because without it the thermal radiation inside a hot box would have the wrong spectrum. Rudolf Ladenburg confirmed it experimentally in 1928; Charles Townes, James Gordon and Herbert Zeiger built the first microwave amplifier based on it, the maser, in 1953, and Theodore Maiman made the first laser, with a ruby crystal emitting at $694\unit{nm}$, in 1960.

## Statement

Take atoms with two levels, a lower level 1 of energy $E_1$ and degeneracy $g_1$, and an upper level 2 with $E_2$ and $g_2$, and let $N_1$, $N_2$ be the numbers of atoms per unit volume in each. They interact with radiation of frequency $\nu = (E_2 - E_1)/h$, where $h = 6.626\times10^{-34}\unit{J\,s}$ is Planck's constant. Let $\rho(\nu)$ be the spectral energy density of the radiation, the energy per unit volume per unit frequency interval, in $\mathrm{J\,s/m^3}$. Three processes change the populations:

| process | rate per unit volume | photon |
|---|---|---|
| absorption, $1\to2$ | $B_{12}\,\rho(\nu)\,N_1$ | one removed from the beam |
| spontaneous emission, $2\to1$ | $A_{21}\,N_2$ | one added, in a random mode |
| stimulated emission, $2\to1$ | $B_{21}\,\rho(\nu)\,N_2$ | one added, in the mode of the stimulating photon |

The **Einstein coefficients** $A_{21}$ (in $\mathrm{s^{-1}}$), $B_{12}$ and $B_{21}$ are properties of the atom alone, not of the radiation or the temperature, and they are linked by

$$
g_1B_{12} = g_2B_{21}, \qquad A_{21} = \frac{8\pi h\nu^3}{c^3}\,B_{21}.
$$

The defining property of stimulated emission is in the last column: the new photon goes into the **same mode** of the electromagnetic field as the photon that triggered it, so it has the same frequency, direction of travel, polarization and phase.

## Mechanism

**Classical picture.** An atom driven by a light wave behaves like a small oscillating dipole, and it radiates a wave of its own at the driving frequency, locked in phase to the drive. That radiated wave adds to the incident one. If the dipole lags the field one way, the two interfere destructively in the forward direction and the beam loses energy: absorption. If it lags the other way, they interfere constructively and the beam gains energy: stimulated emission. In both cases the added or removed wave has the shape of the incident one, which is why the emitted light copies the beam. In the semiclassical theory, with the atom treated quantum mechanically and the light as a classical wave, an atom in the lower state responds with the phase that absorbs and an atom in the upper state with the opposite phase.

**Photon picture.** Each mode of the radiation field is a quantum harmonic oscillator, as for the [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md), and a mode holding $n$ photons is its $n$-th level. Emitting a photon into the mode raises it from $n$ to $n+1$, through the matrix element of the raising operator, $\sqrt{n+1}$; absorbing lowers it to $n-1$, with matrix element $\sqrt n$. Rates go as the squares, so for one mode, with equal degeneracies,

$$
\text{emission rate} \propto n + 1, \qquad \text{absorption rate} \propto n ,
$$

with the same constant of proportionality. The "$1$" is spontaneous emission, present even in the vacuum. The "$n$" is stimulated emission, and it is exactly as strong as absorption: the more photons already in a mode, the more likely the atom is to add another one to it. This preference of photons, which are bosons, for crowding into an occupied state is the deep reason behind the copying.

**Einstein's check.** Put the two-level atoms in thermal equilibrium at temperature $T$ with radiation in a mode of frequency $\nu$. The populations then follow the Boltzmann ratio $N_2/N_1 = e^{-h\nu/kT}$ (equal degeneracies), with $k = 1.381\times10^{-23}\unit{J/K}$. In equilibrium, emission into the mode must balance absorption from it: $N_2(n+1) = N_1 n$. Solving for $n$,

$$
\bar n = \frac{1}{e^{h\nu/kT} - 1},
$$

the Planck distribution of [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md). Without the stimulated term the balance would read $N_2 = N_1 n$, giving $\bar n = e^{-h\nu/kT}$, which is Wien's law and fails badly at long wavelengths. Multiplying $\bar n$ by the photon energy $h\nu$ and by the number of modes per unit volume per unit frequency, $8\pi\nu^2/c^3$ (two polarizations), gives $\rho(\nu)$, and comparing the rates with the table shows that the ratio of stimulated to spontaneous emission is

$$
\frac{B_{21}\,\rho(\nu)}{A_{21}} = \bar n ,
$$

the mean number of photons per mode. The relations between $A_{21}$, $B_{12}$ and $B_{21}$ follow from the same argument, worked out on the page on *Einstein coefficients*.

![Top: the three radiative processes between levels 1 and 2. In absorption a photon is used up and the atom is raised; in spontaneous emission the atom drops and emits a photon in any direction and phase; in stimulated emission an incoming photon triggers the drop and leaves together with an identical photon in step with it. Bottom: the ratio of stimulated to spontaneous emission in thermal radiation, the mean photon number per mode, against wavelength for 300 K (solid) and 5800 K (dashed). It equals 1 at 69 µm and 3.6 µm respectively.](../../../figures/optics/lasers/stimulated-emission-processes.svg)

The lower part of the figure plots $\bar n$: in thermal light, stimulated emission dominates at long wavelengths and is negligible at short ones.

## Worked example: when does stimulated emission matter?

Use $hc/k = 1.4388\times10^{-2}\unit{m\,K}$, so that $h\nu/kT = hc/(\lambda kT)$.

**Sunlight.** At the surface of the Sun, $T \approx 5800\unit{K}$, and for green light, $\lambda = 500\unit{nm}$, $h\nu/kT = 1.4388\times10^{-2}/(5\times10^{-7}\times5800) = 4.96$, so $\bar n = 1/(e^{4.96} - 1) = 0.0071$. For each stimulated emission there are about 140 spontaneous ones. Equality, $\bar n = 1$, would need $h\nu/kT = \ln 2$, a temperature of $1.4388\times10^{-2}/(5\times10^{-7}\times0.693) = 41\,500\unit{K}$.

**Microwaves.** At $\nu = 1\unit{GHz}$ and room temperature, $T = 300\unit{K}$, $h\nu/kT = 6.626\times10^{-34}\times10^9/(1.381\times10^{-23}\times300) = 1.60\times10^{-4}$ and $\bar n \approx 1/(1.60\times10^{-4}) = 6250$. Here stimulated emission beats spontaneous emission by thousands to one, which is why the first device was a maser.

**Why thermal matter never amplifies light.** The beam gains photons at a rate proportional to $B_{21}N_2$ and loses them at a rate proportional to $B_{12}N_1$; with $g_1B_{12} = g_2B_{21}$ the net gain is proportional to $N_2 - (g_2/g_1)N_1$. In equilibrium $N_2/N_1 = (g_2/g_1)e^{-h\nu/kT} < g_2/g_1$, so the net is always negative: matter in thermal equilibrium absorbs. For a red transition at $633\unit{nm}$ (photon energy $1.96\unit{eV}$) at $300\unit{K}$, $h\nu/kT = 75.8$ and $N_2/N_1 = e^{-75.8} \approx 10^{-33}$ for equal degeneracies. Amplification needs a **population inversion**, $N_2/g_2 > N_1/g_1$, which must be produced by pumping the atoms out of equilibrium.

**Gain of an inverted medium.** Along a beam the intensity grows as $\dd I/\dd z = \sigma\,\Delta N\,I$, with $\Delta N = N_2 - (g_2/g_1)N_1$ and $\sigma$ the stimulated-emission cross-section, proportional to $B_{21}$. With round illustrative numbers, $\sigma = 1\times10^{-22}\unit{m^2}$ and $\Delta N = 1\times10^{22}\unit{m^{-3}}$, the gain coefficient is $\sigma\Delta N = 1\unit{m^{-1}}$, and a $0.20\unit{m}$ rod amplifies by $e^{0.20} = 1.22$, that is $22\,\%$ per pass. Reverse the populations to $\Delta N = -1\times10^{22}\unit{m^{-3}}$ and the same rod transmits only $e^{-0.20} = 0.82$.

## Checks

- **Dimensions.** $B_{21}\rho$ must be a rate; with $\rho$ in $\mathrm{J\,s/m^3}$, $B_{21}$ is in $\mathrm{m^3/(J\,s^2)}$. Then $A_{21}/B_{21}$ has units $\mathrm{J\,s/m^3}$, and so does $8\pi h\nu^3/c^3$: $\mathrm{J\,s}\cdot\mathrm{s^{-3}}/(\mathrm{m^3\,s^{-3}})$.
- **High temperature.** As $T\to\infty$, $\bar n \approx kT/h\nu \to \infty$, stimulated emission swamps spontaneous emission, and the populations approach $N_2/g_2 = N_1/g_1$, but never cross it.
- **Low temperature.** As $T\to0$, $\bar n\to0$: only spontaneous emission remains, and excited atoms simply decay.

## Common mistakes

- **Thinking the stimulating photon is absorbed.** It is not; it passes on, joined by its copy. The atom loses $h\nu$, the field gains it.
- **Picturing a single photon with a definite phase.** A state with exactly $n$ photons has no definite phase. "Same phase" means that the emitted wave adds coherently to the incident field, which is the meaningful statement for a beam.
- **Believing that heating a medium enough produces lasing.** In equilibrium $N_2/g_2 < N_1/g_1$ at every temperature; inversion is a non-equilibrium state.
- **Treating spontaneous emission as unrelated.** It is the $n=0$ case of the same emission process, and its rate is fixed by $B_{21}$ through $A_{21} = (8\pi h\nu^3/c^3)B_{21}$. The factor $\nu^3$ makes spontaneous decay compete strongly at short wavelengths, one reason X-ray lasers are hard to build.

## Connections

This page needs no prerequisites, but it leans on the photon picture of [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md) and on the quantized oscillator modes met for the [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md). The next page, *Einstein coefficients*, derives the relations between $A_{21}$, $B_{12}$ and $B_{21}$ in full and relates them to the atomic dipole moment. Population inversion, optical pumping with three- and four-level schemes, and optical resonators that feed the stimulated photons back through the medium are the further steps that turn this single process into a *laser*.
