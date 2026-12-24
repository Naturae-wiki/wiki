---
id: nuclear-physics/radiation-matter-interaction/photon-attenuation
title: "Photon attenuation"
summary: "Exponential absorption of photons via the photoelectric effect, Compton scattering and pair production."
prerequisites: []
tags: [nuclear-physics, gamma-rays, x-rays, attenuation-coefficient, compton-scattering, pair-production, shielding]
aliases: [attenuazione dei fotoni, coefficiente di attenuazione, legge di attenuazione esponenziale]
references:
  - title: "X-Ray Mass Attenuation Coefficients (NIST Standard Reference Database 126): water, liquid; lead"
    author: "J. H. Hubbell and S. M. Seltzer, NIST"
    url: "https://physics.nist.gov/PhysRefData/XrayMassCoef/ComTab/water.html"
    license: "public-domain"
    note: "Tabulated mu/rho and mu_en/rho, 10 keV to 10 MeV, for water and lead (lead table at ElemTab/z82.html), lead K edge at 88.0 keV."
  - title: "Attenuation coefficient"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Attenuation_coefficient"
    license: "CC-BY-SA-4.0"
    note: "mu = n sigma, attenuation length 1/mu, half-value layer = ln 2 times the penetration depth, narrow-beam versus broad-beam coefficients."
  - title: "Gamma ray"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gamma_ray"
    license: "CC-BY-SA-4.0"
    note: "Energy ranges where photoelectric effect, Compton scattering and pair production dominate; about 1 cm of lead halves typical gamma rays."
  - title: "Pair production"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pair_production"
    license: "CC-BY-SA-4.0"
    note: "Threshold 2 x 511 keV = 1.022 MeV, nucleus needed for momentum conservation, probability roughly proportional to Z squared."
  - title: "Photoelectric effect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Photoelectric_effect"
    license: "CC-BY-SA-4.0"
    note: "Photoabsorption cross section roughly proportional to Z^n with n between 4 and 5; why lead is the usual gamma shield."
  - title: "Klein–Nishina formula"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Klein%E2%80%93Nishina_formula"
    license: "CC-BY-SA-4.0"
    note: "Compton cross section per free electron, derived by Klein and Nishina in 1928; Thomson limit at low energy."
  - title: "Lead"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lead"
    license: "CC-BY-SA-4.0"
    note: "Density 11.34 g/cm^3, atomic number 82."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A beam of X-rays or gamma rays does not slow down as it crosses matter. A charged particle loses its energy a little at a time, in countless small collisions, and stops after a definite range. A photon, by contrast, travels unchanged until a single event removes it from the beam: it is absorbed, it is scattered out of the beam's direction, or it turns into an electron and a positron. Each photon has the same chance of meeting such an event in every millimetre of material, whatever distance it has already covered. So a beam has no range; instead, each equal thickness of material removes the same *fraction* of the photons that reach it, and the intensity falls **exponentially**. This page states the attenuation law, derives it, and explains the three processes that set the attenuation coefficient and how it depends on photon energy and on the material.

## The attenuation law

A narrow, collimated beam of photons of a single energy with intensity $I_0$ falls on a slab of thickness $x$. The intensity of the photons that cross it without interacting is

$$
I(x) = I_0\,e^{-\mu x},
$$

where $\mu$ (unit $\mathrm{cm^{-1}}$) is the **linear attenuation coefficient**. It depends on the photon energy and on the material. Two derived lengths are useful: the **mean free path** $1/\mu$, the average distance a photon travels before it interacts, and the **half-value layer**, the thickness that halves the beam,

$$
x_{1/2} = \frac{\ln 2}{\mu}.
$$

Since $\mu$ is proportional to the density $\rho$, tables give the **mass attenuation coefficient** $\mu/\rho$ in $\mathrm{cm^2/g}$, and the law reads $I = I_0\,e^{-(\mu/\rho)\,\rho x}$, where $\rho x$ (in $\mathrm{g/cm^2}$) is the mass thickness. For a compound or mixture, $\mu/\rho = \sum_i w_i\,(\mu/\rho)_i$, with $w_i$ the fraction by mass of element $i$.

## Derivation

Think of each atom as presenting a target area, the **cross section** $\sigma$, to the incoming photons, the same idea as in [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md). A thin layer of thickness $\dd x$ with $n$ atoms per unit volume contains $n\,\dd x$ atoms per unit area, so the fraction of that area they cover is $n\sigma\,\dd x$. That is the probability that a photon interacts in the layer, and the change in intensity is

$$
\dd I = -n\sigma\, I\,\dd x \quad\Longrightarrow\quad I(x) = I_0\,e^{-n\sigma x}, \qquad \mu = n\sigma .
$$

This is the same reasoning that gives the [mean free path](../../thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md) $1/(n\sigma)$ of gas molecules, and the same mathematics as the [radioactive decay law](../decays/radioactive-decay-law.md), with depth playing the role of time. Because the different processes are independent, their cross sections add:

$$
\sigma = \sigma_\text{pe} + \sigma_\text{C} + \sigma_\text{pair} + \sigma_\text{coh},
$$

where the last term, coherent (Rayleigh) scattering, is a small correction at low energies.

## The three processes

**Photoelectric effect.** The photon is absorbed by a bound electron, which is ejected with the photon's energy minus its binding energy. This dominates at low energies, below a few tens of keV in light materials such as water and up to several hundred keV in lead. Its cross section rises very steeply with atomic number, roughly as $Z^4$ to $Z^5$, and falls steeply with energy, except for sudden jumps, the **absorption edges**, where the photon becomes energetic enough to eject an electron from a deeper shell. Lead's K edge, at $88.0\unit{keV}$, is visible in the figure.

**Compton scattering.** The photon scatters off an electron that is effectively free, losing part of its energy and changing direction. It dominates roughly from $100\unit{keV}$ to $10\unit{MeV}$ in most materials. Since it happens on electrons, its cross section per atom is $Z$ times the Klein–Nishina cross section per electron, and the mass coefficient depends on the material only through $Z/A$, the number of electrons per nucleon, which is close to $1/2$ for most light elements.

**Pair production.** In the field of a nucleus, the photon converts into an electron and a positron. This needs at least the rest energy of the pair, $2m_ec^2 = 1.022\unit{MeV}$, and a nucleus to take up momentum, since a lone photon cannot turn into a massive pair and conserve both energy and momentum. The cross section grows roughly as $Z^2$ and increases with energy, so pair production takes over at high energies, above a few MeV in lead.

![Mass attenuation coefficient of water (blue circles) and lead (red squares) from 10 keV to 10 MeV, NIST tabulated values on log-log axes. Lead shows a jump at its K edge, 88 keV. The dashed ochre curve is the Compton part for water computed from the Klein–Nishina formula; it matches the water data from about 0.1 MeV to a few MeV, above which pair production adds to it. The dotted green line marks the pair-production threshold, 1.022 MeV, above which lead's coefficient rises again.](../../../figures/nuclear-physics/radiation-matter-interaction/mass-attenuation-water-lead.svg)

The figure shows all three regions. At low energy the photoelectric effect makes lead's coefficient tens of times larger than water's per gram, up to about a hundred times near $20\unit{keV}$. Around $1\unit{MeV}$ Compton scattering dominates both materials and their coefficients per gram almost coincide: $0.0707\unit{cm^2/g}$ for water and $0.0710\unit{cm^2/g}$ for lead. Above a few MeV pair production makes lead's curve turn up while water's keeps falling.

## Worked example

Gamma rays of $1\unit{MeV}$ fall on lead, density $11.34\unit{g/cm^3}$. From the NIST tables $\mu/\rho = 0.0710\unit{cm^2/g}$, so

$$
\mu = 0.0710\unit{cm^2/g}\times 11.34\unit{g/cm^3} = 0.805\unit{cm^{-1}}, \qquad x_{1/2} = \frac{0.693}{0.805\unit{cm^{-1}}} = 0.86\unit{cm}.
$$

A $5\unit{cm}$ lead wall transmits $e^{-0.805\times 5} = e^{-4.03} \approx 0.018$, or $1.8\%$ of the unscattered beam. Reducing it to one part in a thousand needs $x = \ln(1000)/\mu = 8.6\unit{cm}$. For water at the same energy, $\mu = 0.0707\unit{cm^{-1}}$, so the half-value layer is $9.8\unit{cm}$: about eleven times thicker, almost exactly the ratio of the densities.

At $100\unit{keV}$, the picture changes. Lead has $\mu/\rho = 5.55\unit{cm^2/g}$, so $\mu = 62.9\unit{cm^{-1}}$ and $x_{1/2} = 0.11\unit{mm}$, while water, with $\mu/\rho = 0.171\unit{cm^2/g}$, has $x_{1/2} = 4.1\unit{cm}$. This is why thin lead sheets stop diagnostic X-rays but thick walls are needed for MeV gamma rays.

## Checks

- **Compton from first principles.** At $1\unit{MeV}$ the Klein–Nishina cross section per electron is $0.211\times10^{-24}\unit{cm^2}$. Water has $N_A\,Z/A = 6.022\times10^{23}\times 10/18.015 = 3.34\times10^{23}$ electrons per gram, which gives $\mu/\rho = 0.0706\unit{cm^2/g}$, within $0.2\%$ of the tabulated $0.0707$: at this energy water's attenuation is almost pure Compton scattering.
- **Dimensions.** $\mu x$ must be a pure number; $(\mathrm{cm^2/g})(\mathrm{g/cm^3})(\mathrm{cm})$ is.
- **Limits.** For $\mu \to 0$ the beam passes untouched; for a thickness of one mean free path it is down to $1/e \approx 37\%$.

## Common mistakes

- **Attenuated is not absorbed.** A Compton-scattered photon leaves the narrow beam but keeps most of its energy. The energy actually deposited is described by the smaller **mass energy-absorption coefficient**; for water at $1\unit{MeV}$ NIST gives $0.0310\unit{cm^2/g}$, less than half of $\mu/\rho$.
- **Using the narrow-beam law for a thick shield.** Behind a real shield, scattered photons also reach the detector, so the measured intensity is higher than $I_0 e^{-\mu x}$. Shielding calculations correct for this with a build-up factor greater than one.
- **One half-value layer for a whole spectrum.** An X-ray tube emits a range of energies; the soft part is removed first, the beam "hardens", and each successive half-value layer is thicker than the one before.
- **Expecting a range.** Unlike alpha or beta particles, photons have no thickness that stops them all; one can only reduce the beam by a chosen factor.
- **"Lead is always best."** Per gram, at around $1\unit{MeV}$, lead and water attenuate almost equally; lead wins mainly by its density and at low energies.

## Connections

The page builds on the idea of a cross section and the exponential law shared with the decay law and the mean free path. The attenuated energy is what [dosimetry](../../medical-physics/medical-physics/radiation-dosimetry.md) follows into kerma and absorbed dose. Later pages use it: [radiation protection](../../medical-physics/medical-physics/radiation-protection.md) relies on half-value layers for shielding, *X-ray imaging and CT* builds images from differences in $\mu$ between tissues, and *Compton scattering* and *pair production* treat each process in detail. Charged particles behave differently, losing energy continuously, as described by *stopping power*.
