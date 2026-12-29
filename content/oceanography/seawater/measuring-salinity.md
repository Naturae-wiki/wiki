---
id: oceanography/seawater/measuring-salinity
title: "Measuring salinity"
summary: "From titration of chloride to conductivity, the practical salinity scale and absolute salinity."
prerequisites: [oceanography/seawater/seawater-composition-and-salinity]
tags: [oceanography, salinity, practical-salinity-scale, conductivity, teos-10]
aliases: [misura della salinità, scala pratica di salinità, clorinità]
references:
  - title: "Salinity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Salinity"
    license: "CC-BY-SA-4.0"
    note: "Chlorinity 19.37 against salinity 35.00, practical 35.0 and absolute 35.2 g/kg, conductivity 42.9 mS/cm at 15 °C, PSS-78 without units, TEOS-10 of 2010, standard seawater."
  - title: "Ocean"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean"
    license: "CC-BY-SA-4.0"
    note: "Relation salinity = 1.80655 times chlorinity, both in parts per thousand, and definition of chlorinity through the halides."
  - title: "TEOS-10"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/TEOS-10"
    license: "CC-BY-SA-4.0"
    note: "Reference absolute salinity 35.16504 g/kg, regional correction for composition, practical salinity based on conductivity, temperature and pressure."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Salinity is easy to define and hard to measure. The definition says: weigh the dissolved salts in a kilogram of seawater. The obvious method, drying the water and weighing the residue, fails. Some of the salts hold on to water, and stronger heating drives off carbon dioxide and hydrogen chloride along with it. The result depends on how the drying was done.

Oceanographers need much better than that. Differences in the deep ocean are so small that they work with almost five significant figures. The solution has always been the same: measure *one* property that can be determined very precisely, and use the constant proportions of [seawater composition](seawater-composition-and-salinity.md) to infer the rest. The property was first the chloride content, then the electrical conductivity. Each choice brought its own salinity scale.

## Titration: chlorinity

For much of the twentieth century, before conductivity took over, the main method was titration with silver nitrate. Silver ions remove the halides by a [precipitation reaction](../../general-chemistry/chemical-reactions/precipitation-reactions.md):

$$
\mathrm{Ag^+ + Cl^- \rightarrow AgCl(s)}
$$

Bromide and iodide precipitate as well. The **chlorinity** $\mathrm{Cl}$ counts all of them as if they were chloride, in grams per kilogram of seawater. Constant proportions then give

$$
S = 1.80655\;\mathrm{Cl} .
$$

*Example.* A sample of $10.00\unit{g}$ is titrated with a solution of $0.2000\unit{mol/L}$ of $\mathrm{AgNO_3}$, and the end point is at $27.32\unit{mL}$. The amount of silver, equal to that of halide, is

$$
n = 0.2000\unit{mol/L}\times0.02732\unit{L} = 5.464\unit{mmol} .
$$

With the molar mass of chlorine, $35.45\unit{g/mol}$, the mass is $0.1937\unit{g}$ in $10.00\unit{g}$ of water, so $\mathrm{Cl} = 19.37\unit{g/kg}$ and $S = 34.99\unit{g/kg}$. This matches the reference pair of the source, $19.37$ and $35.00$, within rounding.

An error of $0.02\unit{mL}$ at the [end point](../../general-chemistry/equilibrium-acids-and-bases/acid-base-titrations.md) shifts the salinity by $35\times0.02/27.32 = 0.026$. Careful work on larger samples, compared with a standard seawater, does better, but the method is slow and needs bottles brought back to the ship.

## Conductivity

Seawater conducts because its ions drift in an electric field. Its [conductivity](../../physical-chemistry/electrochemistry/ionic-conductivity.md) $\kappa$ grows with the number of ions, so it can stand for salinity. A cell measures $\kappa$ in a fraction of a second, and it can be lowered on a cable.

Two complications come with the convenience.

**Temperature.** Warmer water is less viscous and its ions move faster. At $15\unit{^\circ C}$ seawater of salinity $35$ has $\kappa = 42.9\unit{mS/cm}$, and one degree more changes $\kappa$ by about $2\%$. Interpreted as a change of salinity, one degree would look like $0.9$ units. To reach $0.001$ in salinity, temperature must be known to about $0.001\unit{K}$. *Conductivity is mostly a thermometer unless temperature is measured in the same water at the same instant.*

**Pressure.** Compression raises the conductivity slightly. The effect is negligible at the surface, but near $4000\unit{m}$ in water at $2\unit{^\circ C}$, ignoring it would make the salinity about $2$ units too high (computed with the full PSS-78 formulas).

This is why the standard instrument is the [CTD](../observing-and-climate/ctd-and-hydrographic-surveys.md), which records conductivity, temperature and pressure (depth) together. When a CTD crosses a sharp thermocline, a thermometer slower than the conductivity cell produces false *salinity spikes*, a well-known artefact that must be filtered.

## The practical salinity scale

The **practical salinity scale** of 1978, PSS-78, removes any reference to chloride. Salinity is *defined* by a ratio of conductivities. The denominator is a solution of potassium chloride, prepared by weight so that at $15\unit{^\circ C}$ and atmospheric pressure it has the same conductivity as a standard seawater of salinity $35$. Let $R$ be the ratio of the conductivity of the sample to that reference, both at $15\unit{^\circ C}$ and atmospheric pressure. Then

$$
S_P = 0.0080 - 0.1692\,R^{1/2} + 25.3851\,R + 14.0941\,R^{3/2} - 7.0261\,R^{2} + 2.7081\,R^{5/2} .
$$

Further polynomials convert measurements made at other temperatures and pressures to this ratio. The form is empirical. Its half-integer powers recall the square-root law for the conductivity of electrolytes, in which interactions between ions reduce their mobility.

*Check.* For $R=1$ the coefficients must add up to $35$:

$$
0.0080 - 0.1692 + 25.3851 + 14.0941 - 7.0261 + 2.7081 = 35.0000 .
$$

*Example.* A sample at $15\unit{^\circ C}$ and atmospheric pressure has $\kappa = 38.00\unit{mS/cm}$. The reference value, with more digits, is $42.914\unit{mS/cm}$, so $R = 0.88549$. The six terms are $0.0080$, $-0.1592$, $22.4783$, $11.7440$, $-5.5091$ and $1.9981$, and $S_P = 30.56$. A simple proportion would give $35R = 30.99$, wrong by $0.4$. The conductivity grows less than in proportion to the salt, so the salinity falls *more* than the conductivity does.

![Practical salinity as a function of the conductivity ratio at 15 °C and atmospheric pressure, from the PSS-78 polynomial, compared with simple proportionality (dashed). The marked points are the reference, R = 1, and the example of the text.](../../../figures/oceanography/seawater/practical-salinity-scale.svg)

Practical salinity is a pure number. The suffix "psu", still common in papers and on maps, is formally incorrect: a scale defined by a ratio has no unit. The scale was designed for seawater, with $S_P$ between $2$ and $42$; outside this range, or for lakes and brines of different composition, it has no guaranteed meaning.

In practice laboratories do not prepare the potassium chloride solution every day. They calibrate with ampoules of **IAPSO Standard Seawater**, certified against it, so that measurements made decades and oceans apart can be compared.

## Absolute salinity

Density depends on the mass of dissolved material, not on conductivity. Substances such as silicic acid are neutral, or nearly so: they add mass but almost no conductivity. In the deep North Pacific, rich in silica and in products of respiration, practical salinity misses a part of the dissolved mass.

The thermodynamic standard of 2010, **TEOS-10**, therefore uses the **absolute salinity** $S_A$, a true mass fraction in $\mathrm{g/kg}$:

$$
S_A = \frac{35.16504\unit{g/kg}}{35}\;S_P + \delta S_A .
$$

The first term is the *reference salinity*, the mass fraction for water with a standard composition. The second is a regional correction, taken from an atlas or from density measurements, for the departure from that composition.

*Example.* For $S_P = 34.50$ and $\delta S_A = 0$, $S_A = 34.66\unit{g/kg}$. The difference of $0.16\unit{g/kg}$ is large compared with the precision of a CTD. Entering $S_P$ where a formula expects $S_A$ changes the density by about $0.16\times7.6\times10^{-4}\times1027 = 0.12\unit{kg/m^3}$, using the haline contraction coefficient of [physical oceanography](../../geophysics/atmosphere-and-ocean/physical-oceanography.md). The [equation of state](equation-of-state-of-seawater.md) must be used with the salinity for which it was written.

Data archives still store $S_P$. It is closely tied to what is measured, and the correction $\delta S_A$ may improve in future; the absolute value can then be recomputed.

## Other methods and common mistakes

Satellites sense the salinity of a thin surface layer from microwave emission, which depends on the conductivity of the water. The NASA Aquarius instrument did this from 2011 to 2015. Coverage is global, but the precision is far below that of a CTD, and measurements at sea are needed for calibration. Autonomous [Argo floats](../observing-and-climate/argo-and-autonomous-platforms.md) carry conductivity cells through the upper ocean; slow fouling of the cell makes them drift, and their data are corrected against ship surveys.

Frequent mistakes are:

- **mixing scales**: $35.0$ (practical) and $35.2\unit{g/kg}$ (absolute) can describe the same water;
- **quoting conductivity without temperature**: the number alone does not determine the salinity;
- **confusing g/kg with g/L**: a litre of seawater weighs about $1.025\unit{kg}$, so $35\unit{g/kg}$ is close to $36\unit{g/L}$.
