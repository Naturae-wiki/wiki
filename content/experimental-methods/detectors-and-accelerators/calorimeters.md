---
id: experimental-methods/detectors-and-accelerators/calorimeters
title: "Calorimeters"
summary: "Detectors that measure particle energy by total absorption in showering material."
prerequisites: []
tags: [experimental-methods, particle-detectors, electromagnetic-shower, hadronic-shower, radiation-length, energy-resolution]
aliases: [calorimetri (fisica delle particelle), calorimetro elettromagnetico, calorimetro adronico]
references:
  - title: "Particle shower"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Particle_shower"
    license: "CC-BY-SA-4.0"
    note: "Radiation length as 1/e energy loss and 7/9 of the pair-production mean free path, meaning of critical energy, logarithmic depth, one third neutral pions, 95% lateral containment."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
How do you measure the energy of a single electron that carries $100\unit{GeV}$? In particle physics the answer is to stop it completely in a block of dense matter and record what it leaves behind. The electron does not stop quietly: it radiates photons, the photons turn into electrons and positrons, these radiate again, and within a few centimetres one particle has become thousands. This cascade is called a **shower**. When its members have become too slow to multiply, they give up their remaining energy by ionizing the material. The total ionization, turned into light or charge, is proportional to the energy of the first particle.

A detector that works this way is a **calorimeter**. The name is borrowed from the [calorimetry](../../thermodynamics/temperature-and-heat/calorimetry.md) of thermal physics, where energy is measured by absorbing it, but the signal is not a rise in temperature: $100\unit{GeV}$ is only $1.6\times10^{-8}\unit{J}$. Calorimeters respond to neutral particles as well as charged ones, and, as this page shows, they become more precise as the energy rises.

## The two lengths of an electromagnetic shower

Two processes drive a shower started by an electron or a photon. An electron passing a nucleus is deflected and radiates a photon (*bremsstrahlung*). A photon of high enough energy converts near a nucleus into an electron and a positron, the *pair production* described in [photon attenuation](../../nuclear-physics/radiation-matter-interaction/photon-attenuation.md). Two properties of the material set the scale.

- The **radiation length** $X_0$ is the mean distance over which a high-energy electron loses all but $1/e$ of its energy by bremsstrahlung. A high-energy photon travels on average $\tfrac97X_0$ before making a pair, so one length describes both steps.
- The **critical energy** $E_c$ is the energy at which an electron loses as much by ionization as by radiation. Above it, showers multiply; below it, electrons mostly ionize and stop. A second definition, which gives nearly the same value and is the one used below, takes $E_c$ as the energy at which the ionization loss in one radiation length equals the electron's energy.

The shower's width is set by the scattering of its slower electrons. About $90\%$ of the energy lies within a cylinder whose radius is the **Molière radius**, $R_M \approx (21.2\unit{MeV}/E_c)\,X_0$, and about $95\%$ within twice that radius.

| Material | $X_0$ | $E_c$ | $R_M$ |
|---|---|---|---|
| lead | $0.56\unit{cm}$ | $7.4\unit{MeV}$ | $1.6\unit{cm}$ |
| iron | $1.76\unit{cm}$ | $21.7\unit{MeV}$ | $1.7\unit{cm}$ |
| lead tungstate, $\mathrm{PbWO_4}$ | $0.89\unit{cm}$ | $9.6\unit{MeV}$ | $2.0\unit{cm}$ |

## Heitler's model: why the depth grows so slowly

Walter Heitler's simple model captures the main features. Assume that every particle, electron or photon, splits into two of equal energy after a fixed distance $d$, and that multiplication stops abruptly when the energy per particle has fallen to $E_c$. Choose $d = X_0\ln2$, the distance in which an electron radiates half its energy, since $e^{-d/X_0} = \tfrac12$.

After a depth $x$ there have been $x/d$ splittings, so the number of particles and the energy of each are

$$
N(x) = 2^{x/d} = e^{x/X_0}, \qquad E(x) = \frac{E_0}{N(x)} = E_0\,e^{-x/X_0},
$$

where $E_0$ is the energy of the first particle. Multiplication ends when $E(x_\text{max}) = E_c$, which gives

$$
x_\text{max} = X_0\ln\frac{E_0}{E_c}, \qquad N_\text{max} = \frac{E_0}{E_c}.
$$

The number of particles is proportional to the energy, while the depth of the maximum grows only with its **logarithm**. Multiplying the energy by ten moves the maximum deeper by just $\ln10 = 2.3$ radiation lengths. That is why a detector a few tens of centimetres deep can handle energies from below one GeV to a TeV.

The model is crude. In a real shower particles share energy unequally and are absorbed gradually, so the number at the maximum is smaller and a long tail follows. Detailed simulations keep the logarithm and add a constant: $x_\text{max}/X_0 \approx \ln(E_0/E_c) - 0.5$ for electrons and $+0.5$ for photons.

**Example.** An electron of $10\unit{GeV}$ enters lead tungstate. Then $E_0/E_c = 10^4/9.64 = 1037$ and $\ln1037 = 6.9$, so the maximum lies at about $6.4\,X_0 = 5.7\unit{cm}$. At $100\unit{GeV}$ it moves to $8.7\,X_0 = 7.8\unit{cm}$. The crystals of the CMS experiment at CERN are $23\unit{cm}$ long, or $25.8\,X_0$. With the profile plotted in the figure, only about $0.6\%$ of a $100\unit{GeV}$ shower leaks out of the back on average.

![Left: share of the energy deposited in each radiation length of lead tungstate by electrons of 1 GeV (dotted), 10 GeV (dashed), 100 GeV (solid) and 1 TeV (dash-dotted); each factor of ten in energy shifts the maximum by 2.3 radiation lengths. The vertical line marks the depth of the CMS crystals. Right: relative energy resolution against energy for typical crystal (solid), sampling electromagnetic (dashed) and hadronic (dotted) calorimeters; it improves with energy until the constant term dominates.](../../../figures/experimental-methods/detectors-and-accelerators/shower-profile-and-calorimeter-resolution.svg)

## Why the signal is proportional to the energy

In the end nearly all the energy is spent by charged particles in ionization. Take the rate of ionization loss as constant and equal to $E_c/X_0$. If $T$ is the total length of all charged tracks in the shower added together, the energy balance is $T\,E_c/X_0 = E_0$, so

$$
T = X_0\,\frac{E_0}{E_c}.
$$

For $10\unit{GeV}$ in lead tungstate, $T \approx 9\unit{m}$ of track folded into a few crystals. The signal, whether scintillation light or ionization charge, is proportional to $T$ and so to $E_0$.

Two designs exploit this. In a **homogeneous** calorimeter the absorber is itself the detector, for instance a scintillating crystal or a block of lead glass. In a **sampling** calorimeter, plates of dense absorber alternate with thin active layers of scintillator, liquid argon or silicon, which see only a fixed small fraction of the energy. Sampling is cheaper and more compact, but less precise.

## Energy resolution

In a sampling calorimeter each crossing of an active layer by a track counts as one unit of signal. If the layers are spaced by a distance $s$, the number of crossings is about

$$
n = \frac Ts = \frac{E_0}{E_c}\,\frac{X_0}{s}.
$$

If the crossings are roughly independent, $n$ fluctuates by $\sqrt n$, as in a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md), and the relative error is

$$
\frac{\sigma}{E} = \frac{1}{\sqrt n} = \sqrt{\frac{E_c\,s}{X_0E_0}} \;\propto\; \frac{1}{\sqrt{E_0}}.
$$

For lead plates $2\unit{mm}$ thick with thin, light active layers between them, $s = 2\unit{mm}$, $s/X_0 = 0.36$ and $n \approx 380$ for each GeV, so $\sigma/E \approx 5\%/\sqrt{E}$ with $E$ in GeV. This is a lower limit. The slow electrons cross at an angle or stop inside the lead, crossings by the same track are correlated, and real devices of this kind reach about $10\%/\sqrt E$.

Two further contributions complete the usual formula. The electronic noise is a fixed energy, so its relative weight falls as $1/E$. Non-uniformities, calibration errors and leakage give an error proportional to $E$. Independent errors add in quadrature:

$$
\left(\frac{\sigma}{E}\right)^2 = \left(\frac{S}{\sqrt E}\right)^2 + \left(\frac{N_e}{E}\right)^2 + C^2 .
$$

**Example.** Beam tests of the CMS crystals gave about $S = 2.8\%$, $N_e = 0.12\unit{GeV}$ and $C = 0.3\%$, with $E$ in GeV. At $50\unit{GeV}$ the three terms are $0.40\%$, $0.24\%$ and $0.30\%$, and together $0.55\%$, or $0.28\unit{GeV}$. The stochastic and constant terms are equal at $E = (S/C)^2 = 87\unit{GeV}$; above that, careful calibration matters more than collecting more light.

## Hadronic showers

Protons, neutrons and charged pions lose energy in a dense block mainly through nuclear collisions, which produce more hadrons. The scale is the **nuclear interaction length** $\lambda_I$, the mean free path between inelastic nuclear collisions, $16.8\unit{cm}$ in iron. It is almost ten times iron's radiation length, so hadronic calorimeters are thicker, typically several interaction lengths, and are placed behind the electromagnetic one. A high-energy hadron has a probability $e^{-L/\lambda_I}$ of crossing a thickness $L$ without interacting: for $L = \lambda_I$ that is still $37\%$.

Their resolution is worse, for a physical reason. On average about a third of the pions produced are neutral, and these decay at once into photons that start electromagnetic showers. The rest of the energy goes partly into breaking up nuclei and into neutrons and neutrinos, and part of it is never seen. The visible signal per GeV therefore differs between the two parts, and the share of each varies strongly from one shower to the next. Typical resolutions are $50$ to $100\%/\sqrt E$. A calorimeter designed so that both parts give equal signals is called **compensating**.

## Checks

- **Dimensions.** In $T = X_0E_0/E_c$ the energies cancel and a length remains; $n$ is a pure number.
- **Low energy.** For $E_0 \to E_c$ the model gives $x_\text{max} \to 0$ and $N_\text{max} \to 1$: no shower develops.
- **High energy.** For $E\to\infty$, $\sigma/E \to C$. A magnetic spectrometer behaves in the opposite way: the faster the particle, the less its track bends, so its relative error grows with momentum.

## Common mistakes

- **Expecting heat.** The energy does end as heat, but the signal is light or charge.
- **Using $X_0$ for every particle.** Bremsstrahlung falls as the inverse square of the mass. A muon, $207$ times heavier than an electron, hardly radiates below hundreds of GeV and crosses the whole calorimeter, losing energy by [ionization](../../nuclear-physics/radiation-matter-interaction/energy-loss-bethe-bloch.md). This is how muons are recognized.
- **Quoting $\sigma/E$ without the energy.** "$10\%/\sqrt E$" means $10\%$ at $1\unit{GeV}$ and $1\%$ at $100\unit{GeV}$.
- **Reading the average profile as each event.** Single showers fluctuate, above all hadronic ones and in the depth of their first interaction.

## Connections

The active layers are the *gaseous*, *scintillation* and *semiconductor detectors* of this section, used here to count tracks in bulk. The energy sums of a calorimeter are available within microseconds, which makes them a basis for deciding which collisions to keep (*trigger and data acquisition*). The atmosphere is a calorimeter too: cosmic rays start *air showers* in it, sampled by detectors on the ground.
