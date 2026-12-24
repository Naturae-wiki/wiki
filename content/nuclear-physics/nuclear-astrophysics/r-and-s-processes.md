---
id: nuclear-physics/nuclear-astrophysics/r-and-s-processes
title: The r and s processes
summary: Neutron-capture routes producing heavy elements beyond iron, slow or rapid relative to beta decay.
prerequisites:
  - nuclear-physics/nuclear-astrophysics/nucleosynthesis
  - nuclear-physics/decays/beta-decay
tags: [nuclear-physics, neutron-capture, s-process, r-process, heavy-elements]
aliases: [processo r, processo s, cattura neutronica nelle stelle]
references:
  - title: "Origin of the Heaviest Elements: the Rapid Neutron-Capture Process"
    author: J. J. Cowan et al.
    url: https://arxiv.org/abs/1901.01410
    license: CC-BY-4.0
    note: "Checked the capture equilibrium formula, the r-process path near 2 MeV separation energy, the shifted peaks, neutron densities, candidate sites, technetium and the 2017 merger."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Nearly all nuclei heavier than those of the iron region, from the strontium in fireworks to gold and uranium, were made by adding neutrons to lighter nuclei. Neutrons have no charge, so no electric barrier keeps them out, even at moderate temperatures. A nucleus that has absorbed too many neutrons corrects the excess by [beta decay](../decays/beta-decay.md), which raises its atomic number by one. What the final products are depends on a race between the two processes. If captures are slow compared with beta decay we speak of the **s process**; if they are rapid, of the **r process**. Each accounts for about half of the heavy nuclei in the Solar System.

## The idea in words

Imagine the chart of the nuclides, with neutron number increasing to the right and proton number upwards. The stable nuclides form a narrow valley. A neutron capture is a step to the right. A beta decay is a step up and to the left.

In the s process a nucleus waits years or more between captures. As soon as it steps onto an unstable nuclide it decays, before the next neutron arrives. The path creeps along the valley floor, one nuclide after another.

In the r process so many neutrons are present that dozens are captured before a single beta decay. The path runs far to the right of the valley, among nuclides with a large excess of neutrons. The episode lasts about a second. When the neutrons are used up, everything on the path decays back to the first stable nuclide it meets.

## Precise statement

Let $n_n$ be the number of free neutrons per unit volume, $\sigma$ the capture [cross section](../../particle-physics/overview/cross-sections.md) and $v$ the relative speed. The mean time before a nucleus captures a neutron is

$$
\tau_n=\frac1{n_n\langle\sigma v\rangle},
$$

where the brackets denote a thermal average. Let $\tau_\beta$ be the mean life for beta decay. Then

- $\tau_n\gg\tau_\beta$ for most unstable nuclides near stability defines the s process;
- $\tau_n\ll\tau_\beta$ even far from stability defines the r process.

For numbers, take $\sigma=0.1\unit{b}=10^{-25}\unit{cm^2}$ and neutrons with the thermal energy $k_\text{B}T=30\unit{keV}$, whose typical speed is $\sqrt{2k_\text{B}T/m_n}=2.4\times10^8\unit{cm/s}$. Here $k_\text{B}$ is the Boltzmann constant, $T$ the temperature and $m_n$ the neutron mass.

- With $n_n=10^8\unit{cm^{-3}}$, $\tau_n=4\times10^8\unit{s}$, about $13$ years.
- With $n_n=10^{24}\unit{cm^{-3}}$, $\tau_n=4\times10^{-8}\unit{s}$.

Beta decays next to the valley take minutes to years. Those of very neutron-rich nuclides take milliseconds to a second. The two regimes are far apart, as the right panel of the figure shows.

![Left: stable nuclides from tin to xenon. The s-process path zigzags through them, reaching tellurium-122, 123 and 124, which stable tin and antimony nuclides shield from the r process, and missing tellurium-128 and 130, which r-process beta decays reach. Right: time between captures against neutron density, with shaded ranges for the s process, 10⁶ to 10¹⁰ per cm³, and the r process, above 10²⁴](../../../figures/nuclear-physics/nuclear-astrophysics/s-path-and-capture-times.svg)

## The s process: a steady flow

**Derivation.** Along the path the nuclide of mass number $A$ is made by capture on $A-1$ and destroyed by capture on itself. If beta decays are instantaneous by comparison, its number density $N_A$ obeys

$$
\frac{\dd N_A}{\dd t}=n_nv_T\left(\sigma_{A-1}N_{A-1}-\sigma_AN_A\right),
$$

where $v_T$ is the typical thermal speed and $\sigma_A=\langle\sigma v\rangle/v_T$ an average cross section. The equation regulates itself. If $N_A$ is too small, production wins and it grows; if it is too large, destruction wins. After enough captures the bracket tends to zero, and

$$
\sigma_AN_A\approx\sigma_{A-1}N_{A-1}.
$$

This is the *local approximation*: abundance is inversely proportional to cross section. It holds between magic neutron numbers, where cross sections are large.

**Test with tellurium.** Tellurium-122, 123 and 124 are made almost only by the s process. Tin-122, antimony-123 and tin-124 have the same mass numbers and stop the decays coming from the r process. Such nuclides are called *s-only*. The measured averages at $30\unit{keV}$ are $\sigma=295\unit{mb}$ for tellurium-122 and $155\unit{mb}$ for tellurium-124. Their shares of natural tellurium are $2.55\%$ and $4.74\%$. The products are

$$
295\times2.55=752,\qquad155\times4.74=735 .
$$

The abundances differ by almost a factor of two, the products by $2\%$. For samarium-148 and samarium-150 the same calculation gives $241\times11.24=2709$ and $422\times7.38=3114$. The first is $13\%$ lower. Here some unstable nuclides just before samarium-148 live long enough to capture a neutron, so a part of the flow bypasses it. Such *branchings* measure the neutron density inside the star.

**Peaks.** At the *magic neutron numbers* $50$, $82$ and $126$ an extra neutron is weakly bound, and the cross section is small: only $6\unit{mb}$ for strontium-88, with $N=50$. These nuclides act as bottlenecks where material piles up. The abundances show peaks at strontium-88, barium-138 and lead-208.

**Where.** The main site is the zone between the helium-burning and hydrogen-burning shells of red giants of one to a few solar masses. There the reaction ${}^{13}\mathrm C+{}^4\mathrm{He}\to{}^{16}\mathrm O+n$ supplies $10^6$ to $10^8$ neutrons per $\mathrm{cm^3}$ for about ten thousand years. Short bursts from ${}^{22}\mathrm{Ne}+{}^4\mathrm{He}\to{}^{25}\mathrm{Mg}+n$ reach $10^{10}$. The second reaction also works in massive stars and makes nuclides up to about $A=90$. The seeds are iron nuclei already present, so a star made only of hydrogen and helium has no s process of this kind. Technetium, whose isotopes live at most a few million years, is seen in the spectra of some red giants. It proves that the process is going on now.

**Where it ends.** Bismuth-209 is the last stop. After one more capture, bismuth-210 decays with a half-life of $5.0$ days to polonium-210, which emits an alpha particle and becomes lead-206. The s process cannot reach thorium or uranium.

## The r process: waiting points

**Derivation.** With $n_n\gtrsim10^{24}\unit{cm^{-3}}$ and $T\approx10^9\unit{K}$, captures are so fast that they reach equilibrium with their inverse, the ejection of a neutron by a photon. For the isotopes of one element, statistical mechanics gives the ratio of neighbouring abundances

$$
\frac{N_{A+1}}{N_A}\approx\frac{n_n}{2}\left(\frac{2\pi\hbar^2}{m_nk_\text{B}T}\right)^{3/2}e^{S_n/k_\text{B}T}.
$$

$S_n$ is the energy needed to remove the last neutron from the isotope $A+1$, and $\hbar$ the reduced Planck constant. The factor $2$ counts the spin states of the neutron. The internal states of the two nuclei are assumed to be equally numerous, and the small difference in their masses is ignored. As neutrons are added $S_n$ falls. The abundance is greatest where the ratio is $1$, that is where

$$
S_n^*=k_\text{B}T\,\ln\left[\frac{2}{n_n}\left(\frac{m_nk_\text{B}T}{2\pi\hbar^2}\right)^{3/2}\right].
$$

For $T=10^9\unit{K}$ and $n_n=10^{24}\unit{cm^{-3}}$ this is $2.0\unit{MeV}$, compared with about $8\unit{MeV}$ for stable nuclei. The path therefore follows the line on the chart where $S_n$ is two or three MeV. The formula does not contain the cross section. Material waits at the isotope with $S_n\approx S_n^*$ until it beta decays, then moves on in the next element.

**Peaks.** Just after a magic neutron number $S_n$ drops sharply. The path is held at $N=82$ through several elements and climbs towards the valley, where beta decays are slower. Material accumulates there, at about $A=130$, for example in cadmium-130, with $Z=48$. After the neutrons are gone most of it decays at constant $A$ to tellurium-130. In the s process the same number $82$ is met in the valley, at $Z=56$ and $A=138$. The pairs of peaks at $A\approx80$ and $88$, $130$ and $138$, $195$ and $208$ are therefore signatures of two different paths.

**Where.** The site must supply an enormous number of neutrons. On 17 August 2017 gravitational waves announced the merger of two neutron stars. The light that followed for days had the brightness and the colours expected from freshly made radioactive heavy nuclei, and features in its spectrum were later attributed to strontium. Mergers are thus a confirmed site. Whether rare types of supernova also contribute, and how much, is an open question. At the upper end the path is limited by fission.

## Checks

- **Dimensions.** $n_n\langle\sigma v\rangle$ is $\mathrm{cm^{-3}\,cm^3\,s^{-1}}=\mathrm{s^{-1}}$. In $S_n^*$, $(m_nk_\text{B}T/\hbar^2)^{3/2}$ is an inverse volume, like $n_n$, so the logarithm has a pure number inside.
- **More neutrons.** Raising $n_n$ to $10^{26}\unit{cm^{-3}}$ lowers $S_n^*$ to $1.6\unit{MeV}$: the path moves away from stability, as expected.

## Common mistakes and limits

- **Assigning each element to one process.** Most heavy nuclides receive both contributions. Only some isotopes are pure.
- **Thinking that slow and rapid refer to the speed of the neutrons.** They compare the capture time with the beta-decay time.
- **Forgetting the exceptions.** A few rare proton-rich nuclides, such as tellurium-120, lie on neither path and need other reactions. Intermediate neutron densities also seem to occur in some stars.
- **Trusting the simple models too far.** The equilibrium fails when the neutrons run out. Most nuclides on the r-process path have never been produced in the laboratory, and their masses come from theory.

## Connections

The two processes complete the picture of [nucleosynthesis](nucleosynthesis.md) beyond iron. The mean life $\tau_\beta$ is that of the [radioactive decay law](../decays/radioactive-decay-law.md), and $S_n$ follows from [nuclear binding energies](../nuclear-properties/nuclear-binding-energy.md). The thorium and uranium made by the r process still heat the interior of the Earth through *decay chains*.
