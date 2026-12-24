---
id: particle-physics/overview/cross-sections
title: Cross sections
summary: Effective area measuring the probability of a scattering process, related to rate and luminosity.
prerequisites: []
tags: [scattering, cross-section, luminosity, collider-physics]
aliases: [sezione d'urto]
references:
  - title: "Cross section (physics)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cross_section_(physics)"
    license: "CC-BY-SA-4.0"
    note: "Definition as an effective area, the barn (1e-28 m^2 = 100 fm^2), differential cross section, exponential attenuation, hard spheres."
  - title: "Luminosity (scattering theory)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Luminosity_(scattering_theory)"
    license: "CC-BY-SA-4.0"
    note: "Luminosity units (cm^-2 s^-1), integrated luminosity, peak values such as 2.1e34 cm^-2 s^-1 for LHC proton collisions."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

When two particles meet, whether anything happens is a matter of chance. A **cross section** turns that chance into an area. Picture the beam particles as points flying blindly at the target, and replace each target particle by a small disc perpendicular to the beam: a beam particle that passes through the disc undergoes the process, one that misses it does not. The area of the disc that reproduces the observed rate is the cross section $\sigma$ of the process. It need not be the geometrical size of anything: the same proton presents about forty millibarns to another proton for any interaction at all, and many orders of magnitude less for the production of a Higgs boson. What makes the idea useful is that it separates the physics of one collision, contained in $\sigma$, from the details of the experiment, the intensity and size of the beams and the density of the target, which are lumped into a single number called the **luminosity**.

## Definition

Let a beam with flux $\Phi$ (particles per unit area per unit time, in $\mathrm{m^{-2}\,s^{-1}}$) fall on a single target particle. The rate $R$ (in $\mathrm{s^{-1}}$) at which a given process occurs is proportional to the flux, and the constant of proportionality is the cross section:

$$
R=\sigma\,\Phi .
$$

So $\sigma$ has the dimensions of an area, $[L]^2$. In nuclear and particle physics it is quoted in **barns**, $1\unit{b}=10^{-28}\unit{m^2}=100\unit{fm^2}$, roughly the geometrical area of a heavy nucleus, with the subunits mb, μb, nb, pb and fb, each a thousand times smaller than the one before.

If the products are counted only in a small solid angle $\dd\Omega$ around a direction $(\theta,\varphi)$, the rate into that cone defines the **differential cross section** $\dd\sigma/\dd\Omega$, in area per steradian, and the total cross section is its integral, $\sigma=\int(\dd\sigma/\dd\Omega)\,\dd\Omega$. For a classical central force the differential cross section follows from the impact parameter, as worked out for [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md). Since a scattering event either happens or not, the expected number of events in a run is the mean of a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md), and its statistical uncertainty is the square root of the count.

## Rate, luminosity and attenuation

**Fixed target.** A beam of $\dot N_\text{b}$ particles per second crosses a slab of thickness $\dd z$ containing $n$ target particles per unit volume. Over an area $A$ of the beam there are $nA\,\dd z$ targets, each blocking an area $\sigma$; if the slab is thin enough that the discs do not hide one another, the blocked fraction of the area is $nA\,\dd z\,\sigma/A=n\sigma\,\dd z$. That is the probability that one beam particle interacts, so the event rate is

$$
R=\dot N_\text{b}\,n\,\ell\,\sigma=\mathcal L\,\sigma,\qquad \mathcal L=\dot N_\text{b}\,n\,\ell ,
$$

for a target of thickness $\ell$, where $\mathcal L$ is the **luminosity**, in $\mathrm{m^{-2}\,s^{-1}}$ (in practice $\mathrm{cm^{-2}\,s^{-1}}$). For a thick target, the beam is depleted on its way: the number of beam particles still unscattered after a depth $z$ obeys $\dd N=-N\,n\sigma\,\dd z$, so

$$
N(z)=N_0\,e^{-n\sigma z}=N_0\,e^{-z/\lambda},\qquad \lambda=\frac{1}{n\sigma},
$$

which defines the mean free path $\lambda$, the same quantity as in the [kinetic theory of gases](../../thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md). The thin-target formula is the first term of this exponential, $1-e^{-z/\lambda}\approx z/\lambda$, valid while $\ell\ll\lambda$, as panel (a) of the figure shows.

**Colliding beams.** In a collider two bunches of $N_1$ and $N_2$ particles pass through each other $f$ times per second. With transverse densities $\rho_1(x,y)$ and $\rho_2(x,y)$, each normalized to one, a particle of bunch 1 at $(x,y)$ sees a column of $N_2\rho_2(x,y)$ targets per unit area, and the interaction probability is $\sigma N_2\rho_2$. Summing over bunch 1,

$$
\mathcal L=f\,N_1N_2\int\rho_1\rho_2\,\dd x\,\dd y .
$$

For identical Gaussian profiles of widths $\sigma_x$ and $\sigma_y$, $\rho=e^{-x^2/2\sigma_x^2-y^2/2\sigma_y^2}/(2\pi\sigma_x\sigma_y)$, the product is a Gaussian of widths $\sigma_x/\sqrt2$ and $\sigma_y/\sqrt2$ times $1/(2\pi\sigma_x\sigma_y)^2$, and the integral gives $\pi\sigma_x\sigma_y/(2\pi\sigma_x\sigma_y)^2=1/(4\pi\sigma_x\sigma_y)$, so $\mathcal L=fN_1N_2/(4\pi\sigma_x\sigma_y)$: small, dense, frequent bunches. Integrated over the running time, the **integrated luminosity** $\int\mathcal L\,\dd t$ is quoted in inverse barns, and the expected number of events is simply $\sigma\int\mathcal L\,\dd t$.

## Worked examples

**A thin hydrogen target.** Liquid hydrogen has a density of $0.0708\unit{g/cm^3}$, so $n=0.0708\times6.022\times10^{23}/1.008\approx4.23\times10^{22}$ protons per $\mathrm{cm^3}$. Take a total proton-proton cross section of about $40\unit{mb}=4\times10^{-26}\unit{cm^2}$, typical for beams of tens of GeV. Then $\lambda=1/(n\sigma)\approx590\unit{cm}$, and a target $1\unit{cm}$ thick makes $1/590\approx0.17\%$ of the beam interact. A beam of $10^{12}$ protons per second gives $\mathcal L=10^{12}\times4.23\times10^{22}\times1\approx4\times10^{34}\unit{cm^{-2}\,s^{-1}}$.

**Muon pairs at an electron-positron collider.** To lowest order in quantum electrodynamics, with masses neglected, the cross section for $e^+e^-\to\mu^+\mu^-$ at centre-of-mass energy $\sqrt s$ is $\sigma=4\pi\alpha^2/(3s)$ in [natural units](natural-units.md), with $\alpha\approx1/137$ the fine-structure constant. Converting with $(\hbar c)^2=0.3894\unit{mb\,GeV^2}$ gives $\sigma\approx86.9\unit{nb}/(s/\mathrm{GeV^2})$, so $0.869\unit{nb}=8.69\times10^{-34}\unit{cm^2}$ at $\sqrt s=10\unit{GeV}$ (panel b). At a luminosity of $10^{32}\unit{cm^{-2}\,s^{-1}}$, the peak of the LEP collider, the rate is $10^{32}\times8.69\times10^{-34}\approx0.087$ events per second, about 310 per hour.

**Higgs bosons at the LHC.** The LHC reaches $2.1\times10^{34}\unit{cm^{-2}\,s^{-1}}$ in proton collisions. The Higgs production cross section at its energy is of order $50\unit{pb}=5\times10^{-35}\unit{cm^2}$, so about one Higgs boson is made per second, among some $10^9$ proton-proton interactions per second at an inelastic cross section near $80\unit{mb}$.

![(a) The unscattered fraction of a beam in a target falls as $e^{-n\sigma z}$; the thin-target approximation $1-n\sigma z$ holds while $z\ll\lambda$. (b) The lowest-order QED cross section for $e^+e^-\to\mu^+\mu^-$, falling as $1/s$](../../../figures/particle-physics/overview/attenuation-and-qed-cross-section.svg)

## Checks

- **Dimensions.** $\mathcal L\sigma$ is $\mathrm{cm^{-2}\,s^{-1}\times cm^2}=\mathrm{s^{-1}}$, a rate. For a fixed target, $\dot N_\text{b}n\ell$ is $\mathrm{s^{-1}\,cm^{-3}\,cm}=\mathrm{cm^{-2}\,s^{-1}}$, a luminosity. In the QED formula $\alpha$ is dimensionless and $1/s$ is $\mathrm{GeV^{-2}}$, which $(\hbar c)^2$ turns into an area.
- **Hard spheres.** For two hard spheres of radii $r_1$ and $r_2$, a collision happens when the centres pass within $r_1+r_2$, so $\sigma=\pi(r_1+r_2)^2$, a genuine geometrical area. For two protons treated as spheres of radius about $0.85\unit{fm}$ this gives $\pi(1.7\unit{fm})^2\approx9\unit{fm^2}=90\unit{mb}$, the same order as the measured value: the geometrical picture is a fair guide for the strong interaction, and a poor one for weak or electromagnetic processes.
- **Thin-target limit.** For $z\ll\lambda$ the exponential and the linear formula agree to order $(z/\lambda)^2$: for the $1\unit{cm}$ hydrogen target the difference is about one part in a thousand of the interaction probability.

## Common mistakes

- **Taking $\sigma$ as the size of the particle.** A cross section depends on the process and the energy: the electron has no measured size, yet scatters low-energy light with the Thomson cross section of about $0.665\unit{b}$.
- **Infinite total cross sections.** For the Coulomb force the total cross section diverges, because arbitrarily distant passes still deflect slightly; only cross sections above some minimum angle are finite.
- **Forgetting overlaps.** $R=\dot N_\text{b}n\ell\sigma$ assumes the target discs do not shadow one another; for thick targets use the exponential.
- **Unit slips.** A barn is $10^{-24}\unit{cm^2}$, not $10^{-28}\unit{cm^2}$; and an inverse femtobarn is a *larger* integrated luminosity than an inverse picobarn, by a factor of a thousand.
- **Ignoring efficiency.** The number of events *recorded* is $\sigma\int\mathcal L\,\dd t$ times the detector acceptance and efficiency, which must be divided out to quote a cross section.

## Connections

The cross section is the bridge between theory and experiment in [particle physics](particles-and-interactions.md): theory computes $\dd\sigma/\dd\Omega$ from the interaction, experiments measure rates and divide by luminosity. The classical calculation is on the [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md) page; the quantum one goes through the scattering amplitude, whose square gives $\dd\sigma/\dd\Omega$. The $e^+e^-\to\mu^+\mu^-$ result above is the reference process of *phenomenological QED*, against which the production of hadrons and of new particles is measured.
