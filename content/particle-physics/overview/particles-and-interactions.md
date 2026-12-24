---
id: particle-physics/overview/particles-and-interactions
title: "Particles and interactions"
summary: "The known elementary particles and the four fundamental forces, with their mediators."
prerequisites: []
tags: [particle-physics, standard-model, elementary-particles, fundamental-interactions, gauge-bosons]
aliases: [particelle e interazioni fondamentali]
references:
  - title: "Standard Model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Standard_Model"
    license: "CC-BY-SA-4.0"
    note: "Quark and lepton masses and spins, eight gluons and three colours, Higgs mass 125 GeV found in 2012, top quark 1995, gravity not included."
  - title: "Fundamental interaction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fundamental_interaction"
    license: "CC-BY-SA-4.0"
    note: "Table of the four interactions: mediators, dimensionless strengths (strong about 1, 1/137, about 1e-5, about 6e-39) and ranges."
  - title: "W and Z bosons"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/W_and_Z_bosons"
    license: "CC-BY-SA-4.0"
    note: "W mass 80.37 GeV, Z mass 91.19 GeV, discovered at CERN in 1983; their mass limits the range of the weak interaction."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Everything around us, from a grain of sand to a star, is built from a short list of elementary particles held together and changed by a short list of interactions. Particle physics has found that the list of particles is twelve kinds of matter particle, each with its antiparticle, and that the interactions are four: gravity, electromagnetism, the weak interaction and the strong interaction. In the modern picture each interaction, gravity aside, is carried by its own particles, the **mediators**: two particles interact by exchanging them. The theory that describes the three non-gravitational interactions and all known particles is called the **Standard Model**. This page lays out its contents, shows how the mass of a mediator sets the range of a force, and compares the strengths of the forces with real numbers.

## Matter particles: quarks and leptons

The matter particles are **fermions** of spin $\tfrac12$, measured in units of the reduced Planck constant $\hbar$. They come in two kinds. **Leptons** do not feel the strong interaction; **quarks** do. Each kind is arranged in three **generations**, copies of the first with the same charges but larger masses. Electric charges $Q$ are in units of the elementary charge $e$, and masses are given as energies $mc^2$, rounded.

| Generation | Up-type quark ($Q = +\tfrac23$) | Down-type quark ($Q = -\tfrac13$) | Charged lepton ($Q = -1$) | Neutrino ($Q = 0$) |
|---|---|---|---|---|
| 1 | up $u$, $2\unit{MeV}$ | down $d$, $5\unit{MeV}$ | electron $e$, $0.511\unit{MeV}$ | $\nu_e$ |
| 2 | charm $c$, $1.3\unit{GeV}$ | strange $s$, $90\unit{MeV}$ | muon $\mu$, $106\unit{MeV}$ | $\nu_\mu$ |
| 3 | top $t$, $173\unit{GeV}$ | bottom $b$, $4.2\unit{GeV}$ | tau $\tau$, $1.78\unit{GeV}$ | $\nu_\tau$ |

Neutrinos have masses too, but so small that their values are not yet known: each lies below about an electronvolt, and *neutrino oscillations* show that at least one is $0.05\unit{eV}$ or more. Ordinary matter is made entirely of the first generation: up and down quarks form protons and neutrons, and electrons complete the atoms. The heavier quarks and charged leptons appear in cosmic rays and accelerators and decay quickly into lighter particles.

Each quark also carries one of three **colour** charges, the charge of the strong interaction. Quarks are never seen alone: they are confined inside **hadrons**, almost always three quarks (baryons, such as the proton) or a quark and an antiquark (mesons, such as the pion); a few exotic hadrons with four or five quarks and antiquarks are also known. Every particle has an antiparticle with the same mass and opposite charges; for a few neutral particles, such as the photon, the antiparticle is the particle itself.

![Masses of the elementary particles on a logarithmic scale from $0.1\unit{MeV}$ to $1\unit{TeV}$, one row each for charged leptons, up-type quarks, down-type quarks and the massive bosons; marker shape gives the generation. Neutrino masses lie far below the scale, under about $1\unit{eV}$; photon and gluons are massless.](../../../figures/particle-physics/overview/standard-model-masses.svg)

The masses span more than five orders of magnitude within the charged fermions alone, from the electron to the top quark, which is about $340\,000$ times heavier. The Standard Model accommodates these values but does not explain them.

## Interactions and their mediators

| Interaction | Acts on | Mediator (spin, mass) | Strength at low energy | Range |
|---|---|---|---|---|
| strong | colour (quarks, gluons) | 8 gluons $g$ (spin 1, massless) | about $1$ | about $10^{-15}\unit{m}$ |
| electromagnetic | electric charge | photon $\gamma$ (spin 1, massless) | $1/137$ | infinite |
| weak | all quarks and leptons | $W^\pm$ ($80.4\unit{GeV}$), $Z^0$ ($91.2\unit{GeV}$), spin 1 | about $10^{-5}$ | about $10^{-18}\unit{m}$ |
| gravity | mass and energy | graviton (hypothetical, spin 2) | about $6\times10^{-39}$ | infinite |

The strengths are dimensionless coupling constants that compare the interactions for particles at typical nuclear energies; they are a rough guide rather than one precise ranking. The strong interaction binds quarks into protons and neutrons and, as a residual effect, holds nuclei together. Electromagnetism binds electrons to nuclei and atoms into molecules. The weak interaction is the only one that changes one kind of quark or lepton into another, as in beta decay, and the only one that neutrinos feel apart from gravity. Gravity is by far the weakest but adds up over large masses, which is why it dominates astronomy; see [universal gravitation](../../mechanics/gravitation-and-central-forces/universal-gravitation.md). The Standard Model does not include it.

The last piece is the **Higgs boson**, $H$, a spin-0 particle of mass $125\unit{GeV}$ found at CERN in 2012. Its field gives the $W$ and $Z$ their masses and, through its couplings, the quarks and charged leptons theirs.

## Why massive mediators mean short range

Exchanging a mediator of mass $m$ between two particles at rest seems to violate energy conservation by $\Delta E = mc^2$. Quantum mechanics allows such a violation for a time of order $\Delta t \approx \hbar/\Delta E$. In that time the mediator can travel at most about $c\,\Delta t$, so the range of the force is

$$
R \approx c\,\Delta t \approx \frac{\hbar}{mc} = \frac{\hbar c}{mc^2}.
$$

A more careful treatment gives the same length as the scale of a potential that falls off as $e^{-r/R}/r$, the form expected for the weak interaction at low energy. For a massless mediator, $R\to\infty$, and the potential becomes the long-range $1/r$ of Coulomb and Newton.

**Worked example.** With $\hbar c = 197.3\unit{MeV\,fm}$ and $1\unit{fm} = 10^{-15}\unit{m}$:

- for the $W$ boson, $mc^2 = 80\,370\unit{MeV}$, so $R \approx 197.3/80\,370\unit{fm} = 2.5\times10^{-3}\unit{fm} = 2.5\times10^{-18}\unit{m}$, matching the range in the table;
- for the pion, $mc^2 = 139.6\unit{MeV}$, so $R \approx 1.4\unit{fm}$. This is the reasoning by which Yukawa predicted in 1935 a meson of about this mass to carry the force between nucleons, whose range was known to be about the size of a nucleus.

The gluon is massless, yet the strong force is short-ranged. The reason is different: gluons carry colour themselves and attract one another, so the field between two quarks does not spread out but forms a tube whose energy grows with distance. Pulling quarks apart creates new quark–antiquark pairs instead of freeing a quark. This **confinement** limits the strong force to hadronic sizes.

## Worked example: gravity against electromagnetism

Two protons repel electrically and attract gravitationally, both with forces proportional to $1/r^2$. The ratio is therefore independent of the distance:

$$
\frac{F_\text{e}}{F_\text{g}} = \frac{e^2/(4\pi\varepsilon_0)}{G m_p^2}
= \frac{2.307\times10^{-28}\unit{J\,m}}{6.674\times10^{-11}\unit{N\,m^2/kg^2}\times(1.673\times10^{-27}\unit{kg})^2}
\approx 1.2\times10^{36}.
$$

The units cancel, since $\mathrm{J\,m} = \mathrm{N\,m^2}$ and the $\mathrm{kg^2}$ cancel. For two electrons the ratio is larger still, about $4\times10^{42}$, because the electron is lighter. Gravity matters for planets only because matter is electrically neutral on large scales, so the enormous electric forces cancel while the gravitational ones all add.

## Checks

- **Charges of hadrons.** The proton, $uud$, has $Q = \tfrac23 + \tfrac23 - \tfrac13 = +1$; the neutron, $udd$, has $Q = \tfrac23 - \tfrac13 - \tfrac13 = 0$, as observed.
- **Beta decay.** In $n \to p\,e^-\,\bar\nu_e$, a $d$ quark becomes a $u$ quark by emitting a virtual $W^-$, which turns into $e^-\bar\nu_e$. Charge balances ($0 = +1 - 1 + 0$), and so does lepton number, with $+1$ for the electron and $-1$ for the antineutrino.
- **Dimensions.** $\hbar c$ is an energy times a length, so $\hbar c/(mc^2)$ is a length; the massless limit gives infinite range, as for the photon.

## Common mistakes

- **"Gluons are massless, so the strong force has infinite range."** Confinement, not mediator mass, sets its range.
- **"The Higgs gives all matter its mass."** The quark masses supply only about $1\,\%$ of the proton's $938\unit{MeV}$; the rest is the energy of the strong interaction inside it.
- **"Neutrinos are massless."** Oscillations between neutrino types show that at least two of them have mass, though the Standard Model in its original form set them to zero.
- **"The graviton has been observed."** It is a hypothetical particle; there is no tested quantum theory of gravity.
- **Treating the strength column as exact.** Couplings change with energy, and comparing forces of different form needs a chosen scale.

## Connections

This page needs no prerequisites; it borrows Newton's law from [universal gravitation](../../mechanics/gravitation-and-central-forces/universal-gravitation.md) and the idea of a quantum field from the [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md). Later pages build on it: *charge conjugation* and *intrinsic parity of particles* study the symmetries of these particles and which interactions respect them, *isospin of hadrons* treats the near-equality of the $u$ and $d$ quarks, and *dark matter* asks what lies outside this list.
