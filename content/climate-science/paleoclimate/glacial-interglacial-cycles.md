---
id: climate-science/paleoclimate/glacial-interglacial-cycles
title: "Glacial-interglacial cycles"
summary: "The ice ages of the last million years, orbital pacing, the role of carbon dioxide feedback and the 100,000 year problem."
prerequisites: [climate-science/paleoclimate/milankovitch-cycles, climate-science/paleoclimate/ice-cores]
tags: [paleoclimate, ice-ages, carbon-dioxide, orbital-forcing]
aliases: [cicli glaciali-interglaciali, glaciazioni, problema dei 100 000 anni]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "100,000-year problem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/100,000-year_problem"
    license: "CC-BY-SA-4.0"
    note: "The 41,000 to 100,000 year transition, the missing 400,000 year cycle, the proposed explanations and the 2013 ice sheet modelling result."
  - title: "Marine isotope stages"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Marine_isotope_stages"
    license: "CC-BY-SA-4.0"
    note: "LR04 start dates of the isotope stages, from which the intervals between terminations were computed."
  - title: "Carbon dioxide in the atmosphere of Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon_dioxide_in_the_atmosphere_of_Earth"
    license: "CC-BY-SA-4.0"
    note: "Ice core record of 800,000 years: 180-210 ppm in ice ages, 280-300 ppm in warmer interglacials."
  - title: "Radiative forcing"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Radiative_forcing"
    license: "CC-BY-SA-4.0"
    note: "Simplified logarithmic expression for the forcing of carbon dioxide, coefficient 5.35 W/m2."
  - title: "Climate sensitivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_sensitivity"
    license: "CC-BY-SA-4.0"
    note: "IPCC AR6 range 2.5-4 degrees per doubling, best estimate 3; dependence of the sensitivity on the climate state."
  - title: "Last Glacial Maximum"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Last_Glacial_Maximum"
    license: "CC-BY-SA-4.0"
    note: "Global mean about 6 degrees colder and sea level about 125 m lower 21,000 years ago."
  - title: "Mid-Pleistocene Transition"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Mid-Pleistocene_Transition"
    license: "CC-BY-SA-4.0"
    note: "Transition from about 1.25 to 0.7 million years ago, from weaker 41,000-year cycles to strong asymmetric ones."
---

For roughly the last million years the Earth has swung between two kinds of climate. In **glacials**, thick ice sheets lay over northern North America and northern Europe and the sea stood as much as 125 m lower than now; in **interglacials**, such as the present one, large ice sheets remained mainly in Greenland and Antarctica. The swing takes about 100,000 years and is lopsided: ice builds up slowly and unevenly over most of the cycle, then disappears within some ten thousand years. The rhythm is tied to slow changes in the Earth's orbit, but those changes hardly alter the total sunlight the planet receives. The size of the climate swings must therefore come from feedbacks inside the climate system, above all ice, which reflects sunlight, and carbon dioxide, which weakens or strengthens the greenhouse effect.

## The record

Two archives carry most of the evidence. Benthic shells in [marine sediment cores](marine-sediment-cores.md) follow global ice volume and deep-water temperature for millions of years. [Ice cores](ice-cores.md) from Antarctica give local temperature and actual samples of old air for the last 800,000 years.

The rapid ends of glacials are called **terminations**. In the LR04 marine chronology the interglacial stages that follow them (stages 1, 5, 7, 9, 11, 13 and 15) start at 14, 130, 243, 337, 424, 524 and 621 thousand years ago. The intervals are therefore

$$
116,\ 113,\ 94,\ 87,\ 100,\ 97\ \text{thousand years},
$$

with a mean of about 101. "100,000 years" is an average of unequal cycles, not a steady period. Before about a million years ago the picture was different: cycles were smaller and followed the 41,000-year rhythm of the tilt of the axis. The change was gradual, from about 1.25 million to 700,000 years ago, and is called the **Mid-Pleistocene Transition**.

## Orbital pacing

Ice sheets grow where some winter snow survives the summer. Milanković therefore looked at summer sunlight in high northern latitudes, where there is land to carry the ice. As computed in [Milankovitch cycles](milankovitch-cycles.md), midsummer insolation at $65^\circ$ N can vary by tens of watts per square metre through tilt and precession. Weak northern summers favour ice growth, strong ones favour melting.

That the orbit sets the timing is well established: its periods appear in the marine record, and terminations fall, broadly, at times of rising northern summer sunlight, although the exact timing of the one before last, about 130,000 years ago, has been disputed. It does not explain the amplitude. Changes in eccentricity alter the annual global mean by less than $1\unit{W/m^2}$, and tilt and precession only redistribute sunlight. A global cooling of about $6\,^\circ\mathrm{C}$, as estimated for the last glacial maximum, needs a global change in the energy balance, and this comes from the response of the Earth itself.

## Carbon dioxide as a feedback

Ice cores show carbon dioxide at 180 to 210 ppm in glacials and 280 to 300 ppm in the warmer interglacials, closely in step with Antarctic temperature. Its [radiative forcing](../climate-system-and-forcing/radiative-forcing.md) relative to a concentration $C_0$ is approximately

$$
\Delta F = 5.35\,\ln\frac{C}{C_0}\ \ \mathrm{W/m^2}.
$$

**Worked example.** With $C_0=280$ ppm, a fall to 180 ppm gives $\Delta F=5.35\ln(0.643)=-2.4\unit{W/m^2}$, and a fall to 210 ppm gives $-1.5\unit{W/m^2}$. A doubling gives $+3.7\unit{W/m^2}$, for which the assessed equilibrium warming (IPCC, 2021) is $3\,^\circ\mathrm{C}$, with a likely range of 2.5 to $4\,^\circ\mathrm{C}$. If the response is proportional to the forcing, the lower glacial value corresponds to a cooling of

$$
\frac{2.36}{3.71}\times 3\,^\circ\mathrm{C}\approx1.9\,^\circ\mathrm{C}
\qquad(1.6\text{ to }2.5\,^\circ\mathrm{C}).
$$

Compared with a total of about $6\,^\circ\mathrm{C}$, carbon dioxide accounts for something like a third. The rest has to come mainly from the reflectivity of the ice sheets and exposed land, with smaller parts from methane, nitrous oxide, dust and vegetation. This is an estimate, not a measurement: the sensitivity of a glacial climate need not equal that of the present one.

Carbon dioxide acts here as a **feedback**. Orbital changes start the warming or cooling; the ocean then releases or takes up carbon, and the resulting greenhouse change enlarges the response and spreads it to both hemispheres. The leading explanation places the missing glacial carbon in the deep ocean, held there by a more stratified and productive Southern Ocean. How much each process contributed is still under study. Nothing in this sequence prevents carbon dioxide from acting as an initial cause when it is added from outside the ocean-atmosphere system: the radiation physics is the same.

## The 100,000-year problem

Eccentricity has periods near 95,000 and 124,000 years, but its own effect on sunlight is far too small to drive the largest cycle directly. The seasonal forcing does contain eccentricity in another form: precession has an amplitude proportional to $e$, so its strength rises and falls every 100,000 years or so. Can the climate pick out this envelope?

**A linear response cannot.** Let $x(t)$ be summer sunlight in scaled units and $V$ the ice volume, relaxing towards $-x$ with a time constant $\tau$:

$$
\frac{\dd V}{\dd t}=\frac{-x-V}{\tau}.
$$

For $x=A\sin\omega t$ the steady solution has amplitude $A/\sqrt{1+\omega^2\tau^2}$ at the *same* frequency. A sum of sine waves yields the same sine waves, each damped. The product $e(t)\sin\omega t$ contains only frequencies close to $\omega$, so the output has nothing at 100,000 years.

**A nonlinear response can.** Suppose ice melts faster than it grows: use $\tau_m$ when $V$ is falling and a larger $\tau_g$ when it is rising. If both are long compared with one precession cycle, $V$ stays near a constant $-sA$, and over a cycle gains and losses must cancel. With $p=\langle\max(\sin\theta-s,0)\rangle$, the mean of the melting part, the growing part has mean $p+s$, since the two differ by the mean of $s-\sin\theta$. Balance requires

$$
\frac{p}{\tau_m}=\frac{p+s}{\tau_g}
\quad\Longrightarrow\quad
s=p\left(\frac{\tau_g}{\tau_m}-1\right),
\qquad p=\frac{\sqrt{1-s^2}-s\arccos s}{\pi}.
$$

Equal times give $s=0$. For $\tau_g/\tau_m=8$ the solution is $s\approx0.58$. The mean ice volume is then $-0.58A$ and follows the slowly varying amplitude $A\propto e$: the cycle of eccentricity appears in the ice, although it was absent from the forcing. The figure shows a numerical solution.

![Schematic model with a synthetic forcing: a 21,000-year cycle modulated by an invented eccentricity curve. (a) Forcing and modelled ice volume when melting is eight times faster than growth. (b) Amplitude of the ice response at four periods: equal time constants respond near 21,000 years, unequal ones also at the periods of eccentricity.](../../../figures/climate-science/paleoclimate/two-time-constant-ice-model.svg)

The model also fails instructively: it gives its strongest response at 405,000 years, while the record of the last 1.2 million years shows no clear cycle of that length. It is an illustration, not the solution. Other proposals, which may work together, include:

- ice sheets that grow through four or five precession cycles, or two or three tilt cycles, until they are large enough to collapse;
- sinking of the crust under the ice, which lowers an old ice sheet's surface into warmer air and makes it vulnerable; in a 2013 modelling study this reproduced the 100,000-year cycles from the known orbit and carbon dioxide;
- an internal oscillation of the climate system, locked in phase by the orbit.

For the Mid-Pleistocene Transition itself, simulations succeed with a slow decline of carbon dioxide and the removal of soft soil by repeated glaciation. None of these is regarded as proved.

## Common mistakes

- **"Eccentricity causes the ice ages because the Earth moves away from the Sun."** The annual mean changes by about 0.2% at most.
- **"Carbon dioxide only follows temperature, so it has no effect."** A feedback is both a response and a cause; without its forcing the calculated cooling falls well short.
- **Inferring a law from few cycles.** At most about ten cycles belong to the 100,000-year world, too few for spectral analysis to separate the components of eccentricity securely.

The most recent swing, which is by far the best dated, is described in [Last Glacial Maximum and deglaciation](last-glacial-maximum-and-deglaciation.md); the reflectivity mechanism is treated in [ice-albedo feedback](../feedbacks-and-sensitivity/ice-albedo-feedback.md).
