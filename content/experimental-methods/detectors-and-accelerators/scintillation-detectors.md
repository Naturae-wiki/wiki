---
id: experimental-methods/detectors-and-accelerators/scintillation-detectors
title: "Scintillation detectors"
summary: "Detectors that convert radiation into light in a scintillator, read out by photodetectors."
prerequisites: []
tags: [experimental-methods, radiation-detectors, scintillator, photomultiplier, gamma-spectroscopy, energy-resolution]
aliases: [rivelatori a scintillazione, contatore a scintillazione, scintillatori]
references:
  - title: "Scintillator"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Scintillator"
    license: "CC-BY-SA-4.0"
    note: "Crookes 1903, Curran and Baker 1944; NaI(Tl) light yield 38-40 photons/keV, decay 230 ns, density 3.67 g/cm3; plastic about 10 photons/keV and 2-4 ns; saturation of plastics (Birks)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Some transparent materials give off a faint flash of light when a fast charged particle crosses them. The flash is called a **scintillation**, and the material a **scintillator**. In the early days of nuclear physics people counted these flashes by eye, sitting in the dark with a microscope. In 1944 Samuel Curran and W. R. Baker replaced the eye with the **photomultiplier**, a tube that turns even a single photon into a measurable pulse of current, and the scintillation counter became one of the most widely used radiation detectors.

The idea is a chain of conversions, each roughly proportional to the previous one: energy deposited by the radiation, number of light photons, number of electrons released by a photodetector, charge at the output. The size of the final pulse therefore measures the energy deposited, and its start marks the time of arrival. Because most scintillators are solids or liquids, a few centimetres can absorb gamma rays that would cross a gas detector unnoticed.

## Why some materials scintillate

A charged particle excites the electrons of the material along its track, as described by the [Bethe-Bloch formula](../../nuclear-physics/radiation-matter-interaction/energy-loss-bethe-bloch.md). A gamma ray first gives its energy to an electron, or to an electron and a positron, by the processes of [photon attenuation](../../nuclear-physics/radiation-matter-interaction/photon-attenuation.md), and those particles then do the exciting. To be useful the material must turn a good part of the excitation into light, and must not reabsorb that light.

**Inorganic crystals.** In an insulating crystal the electrons fill a band of allowed energies, separated by a gap from the empty band above. Radiation lifts electrons across the gap and leaves holes behind. In a pure crystal a photon emitted when an electron and a hole recombine across the gap could be absorbed again. The usual remedy is a small amount of an impurity, the **activator**, which has energy levels inside the gap. Electrons and holes migrate to the activator atoms and recombine there, emitting photons with less energy than the gap, to which the rest of the crystal is transparent. The classic example is sodium iodide doped with thallium, NaI(Tl), introduced by Robert Hofstadter in 1948.

**Organic scintillators.** In plastics and liquids containing aromatic molecules the light comes from excited states of single molecules. A molecule emits from the lowest vibrational level of its excited state and lands in a vibrating level of the ground state, so the emitted photon has too little energy to be absorbed efficiently by other molecules. The emission takes only a few nanoseconds.

Typical values show the trade-off:

| | NaI(Tl) | plastic |
|---|---|---|
| light yield $Y$ (photons per MeV, fast electrons) | about $38\,000$ | about $10\,000$ |
| peak wavelength | $415\unit{nm}$ | $420\unit{nm}$ |
| decay time $\tau$ | about $230\unit{ns}$ | $2$–$4\unit{ns}$ |
| density | $3.67\unit{g/cm^3}$ | $1.03\unit{g/cm^3}$ |

In NaI(Tl) the light carries $38\,000\times2.99\unit{eV} \approx 0.11\unit{MeV}$ per MeV deposited: about $11\%$ of the energy becomes light, and most of the rest ends up as heat.

## From light to charge: the photomultiplier

Light reaching the **photocathode**, a thin layer inside an evacuated tube, ejects electrons by the *photoelectric effect*. Its **quantum efficiency**, the probability that a photon yields an electron, is typically $20$ to $30\%$. Each photoelectron is accelerated through about a hundred volts onto an electrode called a **dynode**, where it knocks out several slower electrons. These are accelerated onto the next dynode, and so on. If every stage multiplies by $\delta$ on average, $k$ stages give the gain

$$
G = \delta^k .
$$

If the scintillator receives an energy $E$, and $\eta$ is the overall probability that a scintillation photon ends as a photoelectron (light collection times quantum efficiency), the mean number of photoelectrons and the charge at the anode are

$$
N_\text{pe} = \eta\, Y E, \qquad Q = N_\text{pe}\,G\,e,
$$

with $e$ the [elementary charge](../../electromagnetism/electrostatics-in-vacuum/electric-charge.md).

**Example.** A gamma ray of $662\unit{keV}$ from caesium-137 leaves all its energy in NaI(Tl). It makes $0.662\times38\,000 \approx 25\,000$ photons. With $\eta = 0.2$, $N_\text{pe} \approx 5000$. Ten dynodes with $\delta = 4$ give $G = 4^{10} \approx 1.05\times10^6$, so $Q \approx 5000\times1.05\times10^6\times1.6\times10^{-19}\unit{C} \approx 0.84\unit{nC}$. Since the light fades as $e^{-t/\tau}$, the peak current is about $Q/\tau = 0.84\unit{nC}/230\unit{ns} \approx 3.7\unit{mA}$, or $0.18\unit{V}$ across $50\unit{\Omega}$, easy to record without further amplification.

Semiconductor light sensors are now common alternatives. A silicon photomultiplier is an array of tiny photodiodes, each working like a Geiger counter for single photons. It is compact, and unlike the vacuum tube it works in a magnetic field.

## How sharp is the measured energy?

The pulse height fluctuates because the number of photoelectrons does. If each photon has a small and independent chance of becoming a photoelectron, $N_\text{pe}$ follows a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md), with relative variance $1/N_\text{pe}$.

The dynodes add their own fluctuation. Suppose each electron hitting a dynode releases a Poisson number of electrons with mean $\delta$. After the first dynode there are about $N_\text{pe}\delta$ electrons, which adds a relative variance $1/(N_\text{pe}\delta)$; the second adds $1/(N_\text{pe}\delta^2)$; and so on. For independent stages the relative variances add up to a geometric series,

$$
\left(\frac{\sigma_Q}{Q}\right)^2 = \frac{1}{N_\text{pe}}\left(1 + \frac1\delta + \frac1{\delta^2} + \dots\right) \approx \frac{1}{N_\text{pe}}\,\frac{\delta}{\delta - 1}.
$$

The smallest number in the chain, the photoelectrons, controls the result. The **energy resolution** is the full width at half maximum (FWHM) of the peak divided by the energy, $2.355\,\sigma_Q/Q$ for a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md) peak, so

$$
R = 2.355\sqrt{\frac{\delta}{(\delta-1)\,\eta Y E}} \;\propto\; \frac{1}{\sqrt E}.
$$

For the example this gives $2.355\sqrt{1.33/5031} = 3.8\%$. Real NaI(Tl) detectors reach only about $6$ to $7\%$ at $662\unit{keV}$. The excess comes mainly from the crystal: its light yield is not exactly proportional to energy, so a gamma ray that shares its energy among several electrons in different ways gives slightly different amounts of light.

## Reading a gamma spectrum

![Top: signal chain of a scintillation counter. A gamma ray frees a fast electron, the scintillator emits light in all directions, the photocathode turns some of it into electrons and the dynodes multiply them. Bottom: computed spectra of the energy deposited by 662 keV gamma rays. In the crystal (solid) a peak at the full energy stands above the Compton continuum, which ends near 478 keV; in plastic (dashed) only the continuum remains. The share of events in the peak, 40 per cent, is illustrative.](../../../figures/experimental-methods/detectors-and-accelerators/scintillator-photomultiplier-spectrum.svg)

A monochromatic gamma source does not give a single line. If the photon is absorbed by the photoelectric effect, at once or after scattering inside the crystal, all its energy stays there and the event falls in the **full-energy peak**. If it scatters once off an electron and the scattered photon escapes, only the electron's energy is recorded. In Compton scattering through an angle $\theta$ a photon of energy $E$ keeps the energy $E' = E/[1 + (E/m_ec^2)(1-\cos\theta)]$, where $m_ec^2 = 511\unit{keV}$. The electron takes the most for $\theta = 180°$:

$$
T_\text{max} = E - \frac{E}{1 + 2E/m_ec^2} = E\,\frac{2E/m_ec^2}{1 + 2E/m_ec^2}.
$$

For $E = 662\unit{keV}$, $2E/m_ec^2 = 2.59$ and $T_\text{max} = 478\unit{keV}$. This is the **Compton edge**, where the continuum from single scattering ends. (In a real crystal a few photons scatter twice or more before escaping, and partly fill the gap between the edge and the peak.) The photoelectric cross section grows steeply with atomic number, so crystals containing iodine ($Z = 53$) or bismuth ($Z = 83$) show a strong full-energy peak. Plastic, made of carbon and hydrogen, shows practically none, and is used for timing and counting rather than for identifying gamma lines.

## Timing and quenching

**Timing.** If $N_\text{pe}$ photoelectrons are spread over a decay time $\tau$, they arrive at first at a rate $N_\text{pe}/\tau$, so the first one comes on average $\tau/N_\text{pe}$ after the event. A muon losing about $2\unit{MeV}$ in $1\unit{cm}$ of plastic makes $20\,000$ photons; with $\eta = 0.05$ and $\tau = 2.4\unit{ns}$ that gives $1000$ photoelectrons and an average wait of only $2.4\unit{ps}$. The real precision, often around $100\unit{ps}$, is then set by the travel time of the light and by the photodetector.

**Quenching.** Where the ionization is very dense, excited molecules interact with each other and lose energy without emitting light. Suppose the density of such damaged or crowded sites is proportional to the energy loss, $B\,\dd E/\dd x$, and let $k$ be the probability of quenching at such a site relative to that of emission elsewhere. The light per unit length is then given by **Birks' law**,

$$
\frac{\dd L}{\dd x} = \frac{S\,\dd E/\dd x}{1 + kB\,\dd E/\dd x},
$$

where $S$ is the light yield without quenching and only the product $kB$ is measured. In plastics it is of order $0.01\unit{cm/MeV}$. For a fast electron, with $\dd E/\dd x \approx 2\unit{MeV/cm}$, the correction is about $2\%$. For an alpha particle of a few MeV, with $\dd E/\dd x$ near $1000\unit{MeV/cm}$, the light falls to about a tenth.

## Checks

- **Dimensions.** $\eta Y E$ is (photons per MeV) times MeV, a pure number; $kB\,\dd E/\dd x$ is $(\mathrm{cm/MeV})(\mathrm{MeV/cm})$, also a pure number.
- **Large dynode gain.** For $\delta\to\infty$ the resolution tends to $2.355/\sqrt{N_\text{pe}}$: only the photoelectron statistics remain.
- **Low-energy photons.** For $E \ll m_ec^2$, $T_\text{max} \approx 2E^2/m_ec^2 \ll E$: a soft photon bounces off without giving up much energy.
- **Weak ionization.** For small $\dd E/\dd x$ Birks' law returns $\dd L/\dd x = S\,\dd E/\dd x$.

## Common mistakes

- **Taking the continuum for a separate radiation.** Most of the events may lie below the peak, yet they come from the same $662\unit{keV}$ gamma rays.
- **Improving resolution by raising the gain.** The gain enlarges signal and fluctuations together. Only more photoelectrons help.
- **Using the electron calibration for heavy particles.** Quenching makes a $5\unit{MeV}$ alpha particle look like an electron of far lower energy.
- **Ignoring the high voltage.** $G=\delta^k$ amplifies small changes: with $k = 10$, a $1\%$ rise in $\delta$ raises the gain by about $10\%$.

## Connections

The scintillator trades the direct charge collection of *gaseous detectors* for density and speed. *Semiconductor detectors* collect charge directly in a solid, with far more carriers per keV and much sharper peaks. Large blocks or layers of scintillator are the active part of many *calorimeters*. In medicine, scintillators convert X-rays to light in [X-ray imaging and CT](../../medical-physics/medical-physics/x-ray-imaging-and-ct.md) detectors and register the pairs of $511\unit{keV}$ photons used in positron emission tomography.
