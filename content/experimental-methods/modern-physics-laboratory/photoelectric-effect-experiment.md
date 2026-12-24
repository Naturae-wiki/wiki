---
id: experimental-methods/modern-physics-laboratory/photoelectric-effect-experiment
title: Photoelectric effect experiment
summary: Measurement of stopping potential versus light frequency to determine Planck's constant.
prerequisites: []
tags: [modern-physics-laboratory, photoelectric-effect, plancks-constant, photon, work-function]
aliases: [esperimento sull'effetto fotoelettrico, misura della costante di Planck con l'effetto fotoelettrico]
references:
  - title: Photoelectric effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Photoelectric_effect
    license: CC-BY-SA-4.0
    note: Checked the retarding-voltage method, what depends on intensity and what on frequency, the delay below 1e-9 s, and the history (Hertz 1887, Lenard 1902, Einstein 1905, Millikan 1914-1916).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Shine light on a clean metal surface in a vacuum and electrons may come out. That is not surprising, since light carries energy. The surprise is in the details. Making the light brighter gives more electrons but not faster ones. Changing its colour from violet to green makes them slower, and with red light there may be none at all, however strong the lamp. Heinrich Hertz met the effect in 1887, and Philipp Lenard found in 1902 that the electron energy does not depend on the intensity. In 1905 Albert Einstein explained it by supposing that light delivers its energy in packets of size $hf$, one packet to one electron.

This page is about the experiment that tests the idea and turns it into a measurement of Planck's constant $h$. The plan is to stop the fastest electrons with an opposing voltage, read that voltage for several colours, and plot it against the frequency. The slope of the line gives $h/e$.

## Apparatus and what is measured

An evacuated tube has a light-sensitive **cathode** and a **collector**. A mercury lamp with filters, or a grating, supplies light of one wavelength $\lambda$ at a time, with frequency $f = c/\lambda$ in $\mathrm{Hz}$. The light falls on the cathode, electrons cross to the collector, and a sensitive ammeter records the current.

With the collector positive, all emitted electrons are gathered and the current saturates at a value proportional to the light intensity. With the collector at $-V$ with respect to the cathode, an electron must climb a potential energy step $eV$. As $V$ grows, fewer electrons succeed. The voltage $V_0$ at which the current just vanishes is the **stopping voltage** (or stopping potential). It measures the kinetic energy of the fastest electrons:

$$
eV_0 = K_\text{max}.
$$

![Left: schematic photocurrent curves. Doubling the intensity at 436 nm doubles the current but leaves the stopping voltage at 1.26 V, while 365 nm light, though weaker, needs 1.81 V. Right: the stopping voltages of the example against frequency, with the fitted line. The slope gives h/e, and the dashed extension gives the intercept](../../../figures/experimental-methods/modern-physics-laboratory/stopping-voltage-fit.svg)

## Einstein's equation

Inside a metal the most energetic electrons sit at a level called the *Fermi level*. Taking one of them out of the surface costs the **work function** $\phi$, an energy of a few electronvolts that depends on the material. An electron that absorbs one quantum $hf$ and loses nothing else therefore leaves with

$$
K_\text{max} = hf-\phi .
$$

Electrons from deeper levels, or those that collide on the way out, emerge with less, which is why the energies form a continuous spread up to a sharp maximum. If $hf<\phi$ no electron can leave. The **threshold frequency** is $f_0 = \phi/h$.

Combining with the definition of the stopping voltage, and leaving aside for the moment any difference between the two electrodes,

$$
V_0 = \frac hef-\frac{\phi}{e}.
$$

This is a straight line in $f$. Its slope $h/e$ is the same for every metal, and only the intercept changes.

## Whose work function? The contact potential

There is a trap here. Cathode and collector are usually different materials with work functions $\phi_\text{C}$ and $\phi_\text{A}$. The voltmeter measures the difference between their *Fermi levels*, not between the points in the vacuum just outside their surfaces.

Measure all energies from the Fermi level of the cathode. After absorbing a quantum, an electron has at most the energy $hf$ on this scale. When the collector is at $-V$, its Fermi level is higher by $eV$, and a point just outside its surface is higher by a further $\phi_\text{A}$. The electron reaches the collector only if

$$
hf\ge eV+\phi_\text{A}.
$$

The current stops when equality holds:

$$
\boxed{\,V_0 = \frac hef-\frac{\phi_\text{A}}{e}\,}
$$

The work function of the *cathode* has dropped out. A high barrier at the cathode slows the electrons, but the contact potential $(\phi_\text{C}-\phi_\text{A})/e$ between the surfaces speeds them up by the same amount. (The cathode still decides whether anything comes out: $hf>\phi_\text{C}$ is required.) So the slope yields $h/e$ whatever the electrodes, while the intercept gives the work function of the collector.

## Worked example

Five mercury lines give the following stopping voltages (illustrative data), each read to $\pm0.02\unit{V}$.

| $\lambda$ (nm) | 365.0 | 404.7 | 435.8 | 546.1 | 577.0 |
|---|---|---|---|---|---|
| $f$ ($10^{14}\unit{Hz}$) | 8.213 | 7.408 | 6.879 | 5.490 | 5.196 |
| $V_0$ (V) | 1.81 | 1.44 | 1.26 | 0.67 | 0.56 |

A straight line fitted by *least squares* has slope $4.12\times10^{-15}\unit{V\,s}$ and intercept $-1.59\unit{V}$. Multiplying the slope by $e = 1.602\times10^{-19}\unit{C}$,

$$
h = 1.602\times10^{-19}\unit{C}\times4.121\times10^{-15}\unit{V\,s} = 6.60\times10^{-34}\unit{J\,s}.
$$

The reading errors give an uncertainty of $0.13\times10^{-34}\unit{J\,s}$, or $2\,\%$. The exact SI value, $6.62607015\times10^{-34}\unit{J\,s}$, lies well inside. The intercept says that the collector has an effective work function of $1.59\pm0.05\unit{eV}$.

**A check from two points.** The first and the last line alone give a slope of $(1.81-0.56)/(3.018\times10^{14})\unit{V\,s} = 4.14\times10^{-15}\unit{V\,s}$, consistent with the fit.

**Electron speed.** Electrons stopped by $1.81\unit{V}$ after leaving the surface with that energy have $v = \sqrt{2eV_0/m} = 8.0\times10^5\unit{m/s}$, well below the speed of light.

## What a classical wave would do

In the wave picture an electron absorbs energy continuously from the light that falls on it. Brighter light should then give faster electrons, any colour should work after a long enough wait, and dim light should cause a delay. Estimate the delay for light of intensity $0.01\unit{W/m^2}$ and an electron that collects the energy falling on the area of one atom, about $(0.3\unit{nm})^2$. To gather $2\unit{eV}$ it needs

$$
t = \frac{2\times1.602\times10^{-19}\unit{J}}{0.01\unit{W/m^2}\times\left(3\times10^{-10}\unit{m}\right)^2} = 3.6\times10^2\unit{s},
$$

about six minutes. The observed delay is less than $10^{-9}\unit{s}$. In the quantum picture there is nothing to wait for: brighter light has more quanta, hence more electrons, each with the same maximum energy.

## Checks

- **Dimensions.** $h/e$ has units $\mathrm{J\,s/C} = \mathrm{V\,s}$, a voltage divided by a frequency, as a slope of $V_0$ against $f$ must have.
- **At threshold.** With equal electrodes, $V_0\to0$ as $f\to f_0$. Below it there is no current for any voltage.
- **Changing the intensity.** Moving the lamp away or inserting a grey filter must change the saturation current and leave $V_0$ in place. This is worth testing before taking the data.

## Sources of error and common mistakes

- **Reverse current.** Stray light on the collector releases electrons there too, so the total current does not approach zero gently from above but crosses it and becomes slightly negative. The crossing point is then not the true stopping voltage. Shield the collector and look for the point where the curve leaves its flat negative tail.
- **A soft foot.** At room temperature a few electrons lie above the Fermi level, and the current ends in a smooth foot. Use the same criterion for all colours; a common shift affects only the intercept.
- **Impure light.** A trace of shorter wavelength decides the stopping voltage, because the fastest electrons are the last to be stopped. Filters that pass ultraviolet light raise the points of the long wavelengths and flatten the line.
- **Plotting against wavelength.** $V_0$ is linear in $f$ and curved in $\lambda$.
- **Reading the cathode's threshold from the graph.** The line crosses zero at $\phi_\text{A}/h$, which belongs to the collector.
- **"More intense light cannot matter at all."** It does not change $V_0$ in ordinary light. In the extreme intensity of pulsed lasers an electron can absorb several quanta at once, and the simple rule fails.

Robert Millikan published precise measurements of this kind between 1914 and 1916. He confirmed the straight line and obtained $h$ from its slope, at a time when Einstein's light quanta still met strong resistance.

## Connections

The experiment combines the potential energy of a charge in an *electric field* with Einstein's quantum of light. The *Franck-Hertz experiment* shows the complementary fact that atoms, too, take up energy in definite amounts. The conversion $hc = 1239.8\unit{eV\,nm}$ used in *spectroscopy experiments* is the same constant $h$ seen in emitted light, and the *photon* and *Compton scattering* carry the idea further, to momentum.
