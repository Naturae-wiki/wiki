---
id: nuclear-physics/nuclear-astrophysics/nucleosynthesis
title: Nucleosynthesis
summary: Formation of the chemical elements in the Big Bang, stars and explosive events.
prerequisites:
  - nuclear-physics/nuclear-reactions/nuclear-fusion
tags: [nuclear-physics, nucleosynthesis, big-bang, stellar-evolution, abundances]
aliases: [nucleosintesi]
references:
  - title: "Origin of the Heaviest Elements: the Rapid Neutron-Capture Process"
    author: J. J. Cowan et al.
    url: https://arxiv.org/abs/1901.01410
    license: CC-BY-4.0
    note: "Checked in the introduction which elements come from the Big Bang, stars, spallation and neutron capture, the 1957 papers, Merrill's technetium and the half-life of beryllium-8."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Hydrogen is as old as the universe. The carbon in our cells, the oxygen we breathe and the iron in our blood are not: they were made from hydrogen and helium inside stars. **Nucleosynthesis** is the set of nuclear processes that built the chemical elements. This page gives the overall map: what the Big Bang made and why it stopped there, how stars continue the work up to iron, and why the heavier elements need a different mechanism.

## The idea in words

Two facts of nuclear physics shape the whole story. The first is that nuclei repel each other electrically. The heavier they are, the hotter the gas must be before they [fuse](../nuclear-reactions/nuclear-fusion.md). The second is that the [binding energy per nucleon](../nuclear-properties/nuclear-binding-energy.md) has a maximum near iron. Fusion pays up to that point and costs energy beyond it.

The early universe was hot, but it cooled within minutes, so it had time only for the first step, from hydrogen to helium. Stars do the opposite. Gravity compresses their cores and keeps them hot for millions or billions of years, and each time one fuel runs out the core can contract, heat up and light the next. Elements beyond iron form mostly by adding neutrons, which feel no electric repulsion. Stellar winds, supernovae and mergers of neutron stars then spread the products into the gas from which new stars and planets form.

## Precise statement

Abundances are often given as **mass fractions**, the mass of an element divided by the total mass of ordinary matter. The symbols are $X$ for hydrogen, $Y$ for helium and $Z$ for everything else, with $X+Y+Z=1$. The Big Bang left $X\approx0.75$, $Y\approx0.25$ and only traces of deuterium, helium-3 and lithium-7. In the Sun $Z$ is between one and two per cent.

| Site or process | Main products |
|---|---|
| Big Bang, first minutes | $^1\mathrm H$, $^2\mathrm H$, $^3\mathrm{He}$, $^4\mathrm{He}$, a little $^7\mathrm{Li}$ |
| Fusion in stars | He, C, O and on to Si and S |
| Explosive burning in supernovae | Si to the iron region |
| Slow neutron capture in evolved stars | about half of the nuclei heavier than iron |
| Rapid neutron capture in explosive sites | the other half, including gold and uranium |
| Cosmic rays breaking up C, N and O | most Be and B, part of Li |

The last row is called *spallation*. Lithium, beryllium and boron are fragile, and stars destroy them more easily than they make them.

## The Big Bang: deriving the helium fraction

**Equilibrium.** During the first second, weak reactions such as $n+\nu_e\leftrightarrow p+e^-$ converted neutrons into protons and back. In thermal equilibrium at temperature $T$ the ratio of their numbers follows the Boltzmann factor

$$
\frac np=e^{-\Delta m\,c^2/k_\text{B}T},\qquad \Delta m\,c^2=(m_n-m_p)c^2=1.293\unit{MeV},
$$

where $k_\text{B}$ is the Boltzmann constant. Neutrons are heavier, so they become rarer as the universe cools.

**Freeze-out.** The weak rates fall roughly as $T^5$, while the expansion rate of the universe falls only as $T^2$. Below $k_\text{B}T\approx0.7\unit{MeV}$, about $1.5\unit{s}$ after the start, a neutron no longer reacts within the age of the universe, and the ratio stops following equilibrium. The change is gradual. Integrating the rates numerically gives $n/p\approx1/5$ after ten seconds, when equilibrium would already require $1/100$.

**The deuterium bottleneck.** Helium is built from deuterium, whose binding energy is $2.22\unit{MeV}$. One might expect deuterium to survive as soon as $k_\text{B}T$ drops below that value. But there were more than a billion photons for each nucleon, and the rare energetic ones were enough to break it up. It survives only below about $0.075\unit{MeV}$, or $9\times10^8\unit{K}$, reached after nearly four minutes. In the meantime free neutrons decay, with a mean life of $880\unit{s}$. The integration gives $n/p\approx1/7$ at this moment.

**Counting.** From here nearly all neutrons end up in helium-4. Each nucleus takes two neutrons and two protons. If there are $n$ neutrons and $p$ protons, the mass in helium is that of $2n$ nucleons out of $n+p$, so

$$
Y=\frac{2n}{n+p}=\frac{2\,(n/p)}{1+n/p}=\frac{2/7}{8/7}=0.25 .
$$

Helium measured in gas that stars have hardly polluted gives $Y\approx0.245$. The agreement is one of the main pieces of evidence for the hot Big Bang.

**Why it stopped.** No nucleus with mass number $5$ or $8$ is stable. A helium nucleus that captures a proton or a neutron, or meets another helium nucleus, forms something that falls apart at once. By the time helium was plentiful the gas was too thin and too cold to jump over the gaps.

![Left: neutron-to-proton ratio in the early universe against time; the actual ratio leaves the falling equilibrium curve after about one second and reaches 1/7 when helium forms at about 230 s. Right: energy released per nucleon in building nuclei from hydrogen; helium accounts for 6.68 MeV and all later stages up to iron-56 for 1.69 MeV](../../../figures/nuclear-physics/nuclear-astrophysics/neutron-freeze-out-and-burning-energy.svg)

## Stars: from helium to iron

**Hydrogen burning** produces helium, in the sequences described in the next page of this section. A star spends most of its life in this stage.

**Helium burning** crosses the gap at mass $8$, at temperatures above $10^8\unit{K}$. Two helium nuclei form beryllium-8, which is unstable by only $0.092\unit{MeV}$ and lives about $10^{-16}\unit{s}$. In a dense core a tiny equilibrium amount is always present, and some of it captures a third helium nucleus:

$$
3\,{}^4\mathrm{He}\to{}^{12}\mathrm C+\gamma,\qquad Q=7.27\unit{MeV}.
$$

This *triple-alpha* process would be far too slow without a resonance. Fred Hoyle argued from the existence of carbon that carbon-12 must have an excited state just above the energy of three helium nuclei. It was found at $7.65\unit{MeV}$, which is $0.38\unit{MeV}$ above that threshold. Part of the carbon then captures another helium nucleus, ${}^{12}\mathrm C+{}^4\mathrm{He}\to{}^{16}\mathrm O+\gamma$, with $Q=7.16\unit{MeV}$. The ratio of carbon to oxygen in the universe depends on this competition.

**Later stages** need higher temperatures, because the charges are larger, and occur only in stars born with more than about eight solar masses. Carbon burns near $10^9\unit{K}$, then neon and oxygen, and finally silicon near $3\times10^9\unit{K}$. Silicon nuclei do not fuse directly. Energetic photons knock helium nuclei, protons and neutrons out of some of them, and the others capture these fragments. The result approaches a statistical equilibrium that favours the most tightly bound nuclei, those around iron.

**The end of the line.** With an iron core the star has no more nuclear fuel. The core collapses, and in many cases the outer layers are expelled in a supernova. The shock wave heats silicon and oxygen again and makes nickel-56, with equal numbers of protons and neutrons, which then decays:

$$
{}^{56}\mathrm{Ni}\xrightarrow{6.1\,\mathrm d}{}^{56}\mathrm{Co}\xrightarrow{77\,\mathrm d}{}^{56}\mathrm{Fe}.
$$

The times are half-lives. These decays power much of the light of a supernova in the following weeks and months. Exploding white dwarfs, the supernovae of type Ia, produce even more nickel-56, and with it a large part of the iron in the Galaxy.

## Worked example: where the energy is

The energy released per nucleon in turning hydrogen into a nuclide of atomic mass $M$ and mass number $A$ is $(M_\mathrm H-M/A)c^2$, with $1\unit{u}\,c^2=931.494\unit{MeV}$. For helium-4,

$$
(1.007825-4.002603/4)\times931.494\unit{MeV}=6.68\unit{MeV}.
$$

For iron-56, with $M=55.934936\unit{u}$, it is $8.37\unit{MeV}$. Hydrogen burning therefore supplies $80\%$ of all the energy that fusion can give, and everything from helium to iron the remaining $1.69\unit{MeV}$. Advanced stages must also balance large losses of energy by neutrinos, which leave the core directly. Together these facts explain why they are short: a massive star burns hydrogen for millions of years and silicon for days.

## Beyond iron

Fusing charged nuclei past iron fails twice. It costs energy, and at the temperatures required photons break nuclei up as fast as they form. Neutrons avoid the electric barrier. A nucleus captures neutrons until it becomes unstable, and beta decay then turns a neutron into a proton, producing the next element. If captures are slow compared with beta decay the path is the *s process*; if they are fast it is the *r process*.

Direct evidence that this happens in stars came in 1952, when Paul Merrill found technetium in the spectra of certain red giants. Its isotopes live at most a few million years, less than the age of such stars, so it must have been made there. In 1957 Margaret and Geoffrey Burbidge, William Fowler and Hoyle, and independently Alastair Cameron, set out the processes in a scheme that is still in use.

## Checks

- **Limits of the helium formula.** With no neutrons $Y=0$, and with $n=p$ it is $1$.
- **Sensitivity.** If neutrons did not decay while waiting for deuterium, $n/p$ would stay near $1/5$ to $1/6$ and $Y$ would be about $0.3$.
- **Balance.** $6.68+1.69=8.37\unit{MeV}$, as computed directly.

## Common mistakes and limits

- **Saying that all elements come from supernovae.** Much of the carbon and about half of the heavy nuclei come from smaller stars that never explode.
- **Saying that the Big Bang made all the light elements.** Beryllium and boron come from cosmic rays.
- **Taking iron-56 as the most tightly bound nucleus.** Nickel-62 is slightly ahead per nucleon. Iron-56 is common because nickel-56 decays into it.
- **Trusting every number.** The predicted lithium-7 is about three times what old stars show, a disagreement still not explained. The relative weight of the sites of the r process is also open.

## Connections

This page rests on [nuclear fusion](../nuclear-reactions/nuclear-fusion.md) and the [binding energy curve](../nuclear-properties/nuclear-binding-energy.md). The expansion that sets the clock of the first minutes is treated in [early universe thermodynamics](../../cosmology/thermal-history/early-universe-thermodynamics.md), and the balance that heats stellar cores in [stellar structure](../../astrophysics/stars/stellar-structure.md). *The pp chain and CNO cycle* follows hydrogen burning step by step, and *The r and s processes* follows neutron capture. Stars that stop after helium burning leave [white dwarfs](../../astrophysics/compact-objects/white-dwarfs.md) made of carbon and oxygen.
