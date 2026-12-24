---
id: quantum-mechanics/origins/photoelectric-effect
title: Photoelectric effect
summary: Emission of electrons from a metal under light, with energy set by frequency rather than intensity, showing light comes in quanta.
prerequisites:
  - statistical-mechanics/quantum-statistics/blackbody-radiation
tags: [quantum-mechanics, photon, work-function, history-of-physics]
aliases: [effetto fotoelettrico]
references:
  - title: Photoelectric effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Photoelectric_effect
    license: CC-BY-SA-4.0
    note: "Checked the dates (Hertz, Lenard, Einstein, Millikan), the two Nobel prizes, the stopping-potential relation and the bound on the emission delay."
  - title: Work function
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Work_function
    license: CC-BY-SA-4.0
    note: Checked the work functions of caesium, potassium and tungsten and the role of the collector's work function in a retarding field.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Light of high enough frequency knocks electrons out of a metal. This is the photoelectric effect, and the electrons it releases are called photoelectrons. The surprise lies in what controls their energy. Brighter light releases more electrons, but not faster ones; only a higher frequency makes them faster, and below a certain frequency none come out at all. A classical wave that hands over its energy continuously cannot produce this pattern. Light that hands over energy in indivisible lumps of size $hf$ produces it at once.

## The idea in words

Planck's treatment of [black-body radiation](../../statistical-mechanics/quantum-statistics/blackbody-radiation.md) introduced the energy quantum $hf$, where $f$ is the frequency and $h$ is the Planck constant. In 1905 Einstein proposed that light itself behaves, when it is absorbed, as if it consisted of separate quanta of this energy. We now call them **photons**.

Picture the metal as a pool of electrons whose surface lies some depth below the rim. One photon gives all its energy to one electron. The electron spends part of it climbing out over the rim and keeps the rest as kinetic energy. Making the light brighter sends more photons per second, so more electrons get a kick, but each kick has the same size. Raising the frequency makes each kick larger. If a single kick is too small to reach the rim, no electron escapes, however many photons arrive.

## What is observed

In the standard experiment, light falls on a metal plate (the emitter) in an evacuated tube. A second electrode (the collector) picks up the electrons, and a variable voltage $V$ is applied between the two. A positive $V$ pulls electrons towards the collector, and a negative $V$ pushes them back. The magnitude of the negative voltage that just reduces the current to zero is the **stopping potential** $V_\text{s}$. At that voltage even the most energetic electrons are turned back, so their kinetic energy has been spent against the field:
$$
K_\text{max} = eV_\text{s}
$$
where $e$ is the elementary charge. Four facts emerge.

1. At fixed frequency, the maximum (saturation) current is proportional to the light intensity.
2. The stopping potential does not depend on the intensity.
3. The stopping potential grows linearly with frequency, and there is a **threshold frequency** $f_0$, characteristic of the metal, below which there is no emission.
4. Emission starts without a noticeable delay, less than $10^{-9}\unit{s}$ after the light arrives.

![Left: schematic current against voltage for potassium. At 400 nm the full and half intensities give different saturation currents but the same stopping potential, 0.81 V; at 500 nm it is only 0.19 V. Right: stopping potential against frequency for caesium, potassium and tungsten, three parallel lines of slope h/e that start at different thresholds](../../../figures/quantum-mechanics/origins/photoelectric-effect.svg)

## Einstein's equation

Let $\phi$ be the **work function** of the metal: the minimum energy, in joules or electronvolts, needed to take an electron from inside the metal to a point just outside its surface. Typical values are a few electronvolts, with $1\unit{eV} = 1.602\times10^{-19}\unit{J}$. The derivation is energy conservation applied to one absorption.

- Before: a photon of energy $hf$ and an electron in the metal.
- After: no photon, and an electron outside with kinetic energy $K$.

The electron needs an energy $W$ to get out, so $K = hf - W$. Electrons that start deeper, or that lose energy in collisions on the way, have a larger $W$. The smallest possible value is $W = \phi$, by definition of the work function. The largest kinetic energy is therefore
$$
K_\text{max} = hf - \phi
$$
Using $K_\text{max} = eV_\text{s}$ and dividing by $e$,
$$
V_\text{s} = \frac{h}{e}\,f - \frac{\phi}{e}
$$
This is a straight line in $f$. Its slope $h/e = 4.136\times10^{-15}\unit{V\,s}$ is the same for every metal; only the intercept depends on the material. (A voltage caused by the contact between different metals is ignored here; see the limits below.) Setting $K_\text{max}=0$ gives the threshold
$$
f_0 = \frac{\phi}{h},\qquad \lambda_0 = \frac{c}{f_0} = \frac{hc}{\phi}
$$
with $c$ the speed of light and $\lambda_0$ the longest wavelength that still causes emission. The intensity has dropped out: it fixes how many photons arrive per second, not what each one can do.

The equation describes a metal at low temperature. At temperature $T$ a few electrons have a thermal energy of order $k_\text{B}T$ above the rest ($0.025\unit{eV}$ at room temperature, with $k_\text{B}$ the Boltzmann constant), so the threshold is slightly blurred.

## Worked example: potassium

Take potassium, with $\phi = 2.29\unit{eV}$. It is convenient to remember $hc = 1239.8\unit{eV\,nm}$. The threshold is $f_0 = 2.29/(4.136\times10^{-15}) = 5.54\times10^{14}\unit{Hz}$, that is $\lambda_0 = 1239.8/2.29 = 541\unit{nm}$, green light.

- **Violet, $400\unit{nm}$.** The photon energy is $3.10\unit{eV}$, so $K_\text{max} = 0.81\unit{eV}$ and $V_\text{s} = 0.81\unit{V}$. The fastest electrons move at $\sqrt{2K_\text{max}/m_\text{e}} = 5.3\times10^5\unit{m/s}$, where $m_\text{e} = 9.109\times10^{-31}\unit{kg}$ is the electron mass. This is far below $c$, so the classical formula is adequate.
- **Blue-green, $500\unit{nm}$.** The photon energy is $2.48\unit{eV}$ and $V_\text{s} = 0.19\unit{V}$.
- **Orange, $600\unit{nm}$.** The photon energy is $2.07\unit{eV}$, below $\phi$: no emission.

**Recovering $h$.** From the first two results alone, with frequencies $7.495\times10^{14}\unit{Hz}$ and $5.996\times10^{14}\unit{Hz}$, the slope is $(0.8096-0.1897)/(1.499\times10^{14}) = 4.136\times10^{-15}\unit{V\,s}$. Multiplying by $e$ gives $h = 6.63\times10^{-34}\unit{J\,s}$, without knowing $\phi$. This is the logic of the precise measurements that Millikan published between 1914 and 1916.

**The current.** A beam of $1.0\unit{mW}$ at $400\unit{nm}$ carries $10^{-3}/(4.97\times10^{-19}) = 2.0\times10^{15}$ photons per second. Suppose one photon in a thousand releases an electron that is collected. The saturation current is then $2.0\times10^{12}\times1.602\times10^{-19} = 0.32\unit{\mu A}$. Doubling the power doubles it.

## Why a classical wave fails

In classical electromagnetism the energy of a wave is spread over its front and grows with the square of its amplitude. A stronger wave should shake electrons harder and release faster ones, and any frequency should work if one waits long enough.

The waiting time can be estimated. Let very weak light of intensity $10^{-6}\unit{W/m^2}$ fall on potassium, and let one electron collect everything that lands on a disc of atomic size, radius $0.2\unit{nm}$. It receives $1.26\times10^{-25}\unit{W}$ and needs $\phi = 3.67\times10^{-19}\unit{J}$, which takes $2.9\times10^6\unit{s}$, about a month. In the photon picture the average power is the same, but it arrives in whole lumps at random places: a square centimetre receives about $2\times10^8$ violet photons per second, and any one of them can release an electron immediately.

## Checks

**Dimensions.** $hf$ has units $\mathrm{J\,s\cdot s^{-1}} = \mathrm{J}$, like $\phi$ and $K_\text{max}$. The slope $h/e$ has units $\mathrm{J\,s/C} = \mathrm{V\,s}$.

**Limits.** As $f\to f_0$ from above, $K_\text{max}\to0$ continuously. For $hf\gg\phi$ the work function is negligible and $K_\text{max}\approx hf$. If $h$ were zero, no single quantum could free an electron at any frequency, so the effect is quantum in origin.

**Why a metal is needed.** A free electron cannot absorb a photon. A photon of energy $hf$ carries momentum $hf/c$. If an electron at rest absorbed it, its energy would be $E = m_\text{e}c^2 + hf$ and its momentum $p = hf/c$, giving $E^2 - p^2c^2 = m_\text{e}^2c^4 + 2m_\text{e}c^2hf$. Special relativity requires exactly $m_\text{e}^2c^4$. The two agree only for $f=0$, so another body, here the crystal, must take up momentum.

## Common mistakes and limits

- **"Brighter light gives faster electrons."** Intensity changes the number of electrons, not $K_\text{max}$.
- **Giving every electron the energy $hf-\phi$.** That is the maximum; the emitted electrons have a spread of energies from zero upwards.
- **Forgetting the collector.** Connecting two different metals creates a contact potential between them. An electron must reach the collector's own rim, so the voltmeter reading at zero current obeys $eV = hf - \phi_\text{collector}$. The slope is still $h/e$, but the intercept gives the emitter's $\phi$ only after correcting for the contact potential.
- **Treating $\phi$ as a constant of the element.** It depends on the crystal face and on the cleanliness of the surface, so tables give ranges.
- **Overstating the proof.** A model with a classical light wave and quantized electrons also yields the threshold and the linear law. The effect made light quanta persuasive, but the momentum measured in *Compton scattering* and later photon-counting experiments are stronger evidence. With very intense lasers, an electron can also absorb several photons at once, and the simple threshold no longer holds.

## Connections

Heinrich Hertz noticed the effect in 1887, and Philipp Lenard found in 1902 that the electron energy does not depend on intensity. Einstein's 1921 Nobel Prize cited his law of the photoelectric effect. The page builds on [black-body radiation](../../statistical-mechanics/quantum-statistics/blackbody-radiation.md), where quanta first appear. The next step is Compton scattering, in which the photon shows its momentum as well as its energy. The electrons inside the metal are described by the [free Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md), where the work function is measured from the highest occupied level.
