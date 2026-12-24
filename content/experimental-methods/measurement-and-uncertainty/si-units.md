---
id: experimental-methods/measurement-and-uncertainty/si-units
title: "SI units"
summary: "The International System of Units and the seven base units, defined by fixed physical constants."
prerequisites: []
tags: [measurement, units, si, metrology, physical-constants]
aliases: [Sistema Internazionale di unità di misura, unità SI]
references:
  - title: "International System of Units"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/International_System_of_Units"
    license: "CC-BY-SA-4.0"
    note: "The seven defining constants and their exact values, base units, 2019 revision dates, 22 named derived units, prefixes added in 2022, prefix rules."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A measurement compares a quantity with an agreed amount of the same kind. Saying that a table is $1.2\unit{m}$ long means it is $1.2$ times as long as one metre, so the number on its own means nothing until the unit is fixed. The International System of Units, called SI from its French name *Système international d'unités*, is the agreed set of units that science, engineering and trade use worldwide. Its purpose is simple: a result measured in one laboratory must mean exactly the same thing in any other laboratory, today and a century from now.

The picture to keep in mind is a small foundation holding up a large building. Seven **base units** form the foundation. Every other unit, from the newton to the volt, is a **derived unit** built from them by multiplication and division. And since 2019 the base units themselves rest on something deeper still: seven constants of nature whose numerical values have been fixed by definition.

## The seven base units

The SI chooses seven quantities as independent and gives each a base unit:

| Quantity | Unit | Symbol |
|---|---|---|
| time | second | $\mathrm{s}$ |
| length | metre | $\mathrm{m}$ |
| mass | kilogram | $\mathrm{kg}$ |
| electric current | ampere | $\mathrm{A}$ |
| thermodynamic temperature | kelvin | $\mathrm{K}$ |
| amount of substance | mole | $\mathrm{mol}$ |
| luminous intensity | candela | $\mathrm{cd}$ |

The choice of seven is a convention, not a law of nature. Physics could be written with fewer (some theorists set the speed of light and Planck's constant to one and need only one unit), but seven keeps the units close to the quantities people actually measure.

## Defining the units by constants

Until 2019 the kilogram was the mass of a particular platinum–iridium cylinder kept near Paris. Any change in that object, a scratch or a few atoms of contamination, would silently have changed every mass in the world. The revision of the SI that took effect on 20 May 2019 removed the last such artefact. Now the units are fixed by giving seven **defining constants** exact numerical values:

| Constant | Exact value |
|---|---|
| caesium-133 hyperfine frequency, $\Delta\nu_\text{Cs}$ | $9\,192\,631\,770\unit{Hz}$ |
| speed of light in vacuum, $c$ | $299\,792\,458\unit{m/s}$ |
| Planck constant, $h$ | $6.626\,070\,15\times10^{-34}\unit{J\,s}$ |
| elementary charge, $e$ | $1.602\,176\,634\times10^{-19}\unit{C}$ |
| Boltzmann constant, $k$ | $1.380\,649\times10^{-23}\unit{J/K}$ |
| Avogadro constant, $N_\text{A}$ | $6.022\,140\,76\times10^{23}\unit{mol^{-1}}$ |
| luminous efficacy of $540\times10^{12}\unit{Hz}$ light, $K_\text{cd}$ | $683\unit{lm/W}$ |

![The seven defining constants of the SI (left) and the base units they fix (right). A thick line joins each unit to the constant that mainly defines it; dashed lines show the other constants it depends on through the second, metre and kilogram.](../../../figures/experimental-methods/measurement-and-uncertainty/si-defining-constants.svg)

## How a constant fixes a unit

The logic runs backwards from what one might expect. We do not measure $c$ any more; we declare its value, and the declaration defines the metre. Here is the chain, step by step.

**The second.** Caesium-133 atoms have a transition whose radiation has frequency $\Delta\nu_\text{Cs}$. Declaring $\Delta\nu_\text{Cs} = 9\,192\,631\,770\unit{Hz}$, with $1\unit{Hz} = 1\unit{s^{-1}}$, means

$$
1\unit{s} = \frac{9\,192\,631\,770}{\Delta\nu_\text{Cs}}
$$

so one second is the duration of $9\,192\,631\,770$ periods of that radiation.

**The metre.** Declaring $c = 299\,792\,458\unit{m/s}$ and solving for the metre gives

$$
1\unit{m} = \frac{c}{299\,792\,458}\times1\unit{s}
$$

the distance light travels in vacuum in $1/299\,792\,458$ of a second. The metre depends on both $c$ and $\Delta\nu_\text{Cs}$.

**The kilogram.** The unit of $h$ is $\mathrm{J\,s} = \mathrm{kg\,m^2\,s^{-1}}$. Declaring the value of $h$ and solving for the kilogram gives

$$
1\unit{kg} = \frac{h}{6.626\,070\,15\times10^{-34}}\ \mathrm{m^{-2}\,s}
$$

With the metre and second already fixed, this pins the kilogram to $h$, $c$ and $\Delta\nu_\text{Cs}$. In practice a Kibble balance, which compares mechanical and electrical power, turns this definition into a real mass.

**The others** follow the same pattern. The ampere is fixed by $e$: one ampere is the current that carries $1/(1.602\,176\,634\times10^{-19})$ elementary charges per second. The kelvin is fixed by $k$, which links temperature to energy. The mole is simply $6.022\,140\,76\times10^{23}$ specified entities, with no other unit involved. The candela is fixed by $K_\text{cd}$. The figure shows each of these links.

## Derived units and prefixes

Every other SI unit is a product of powers of base units. Twenty-two derived units have their own names, for example

$$
1\unit{N} = 1\unit{kg\,m\,s^{-2}},\qquad 1\unit{J} = 1\unit{N\,m},\qquad 1\unit{W} = 1\unit{J/s},\qquad 1\unit{Pa} = 1\unit{N/m^2}
$$

The SI is **coherent**: these definitions contain no numerical factors. That is why Newton's second law reads $F = ma$ with no constant in it when $F$ is in newtons, $m$ in kilograms and $a$ in metres per second squared.

Prefixes scale a unit by powers of ten: kilo ($10^3$), mega ($10^6$), milli ($10^{-3}$), micro ($10^{-6}$), nano ($10^{-9}$) and so on. The newest, adopted in 2022, run from quecto ($10^{-30}$) to quetta ($10^{30}$). Two rules matter. Prefixes are never stacked: a millionth of a metre is a micrometre, not a millimillimetre. And because the kilogram already carries a prefix, mass prefixes attach to the gram: $10^{-6}\unit{kg}$ is a milligram.

## Worked examples

**A joule in base units.** Lifting $1\unit{kg}$ through $1\unit{m}$ against a force of $1\unit{N}$ takes one joule. Writing out the units,

$$
1\unit{J} = 1\unit{N}\times1\unit{m} = 1\unit{kg\,m\,s^{-2}}\times1\unit{m} = 1\unit{kg\,m^2\,s^{-2}}
$$

This matches the unit of kinetic energy, $\tfrac12 mv^2$: $\mathrm{kg}\times(\mathrm{m/s})^2 = \mathrm{kg\,m^2\,s^{-2}}$.

**A speed limit.** A road sign shows $100\unit{km/h}$. Converting to the coherent SI unit,

$$
100\unit{km/h} = 100\times\frac{1000\unit{m}}{3600\unit{s}} = 27.8\unit{m/s}
$$

Each conversion factor ($1000\unit{m}$ per kilometre, $3600\unit{s}$ per hour) equals one, so multiplying by it changes the numbers but not the quantity.

**Counting with the mole.** A glass holds $0.25\unit{kg}$ of water, whose molar mass is about $18.0\unit{g/mol}$. The amount of substance is $250\unit{g}/18.0\unit{g/mol} = 13.9\unit{mol}$, which is $13.9\times6.022\times10^{23} \approx 8.4\times10^{24}$ molecules.

## Checks

A unit check is the quickest test of any formula: both sides of an equation must reduce to the same product of base units. In the joule example, the work $Fd$ and the kinetic energy $\tfrac12 mv^2$ both reduced to $\mathrm{kg\,m^2\,s^{-2}}$; if they had not, at least one formula would have been wrong. The same idea, applied to dimensions rather than units, is the subject of *dimensional analysis*.

The new definitions also pass a continuity check. The values of the seven constants were chosen from the best measurements made before 2019, so that a kilogram or a kelvin after the change is the same size as before, within the uncertainties of those measurements. Nothing in everyday life moved; what changed is that the units can now be realised anywhere, by anyone with the right apparatus, without reference to a single object.

## Common mistakes

- **Mixing unit systems inside a calculation.** In 1999 NASA's Mars Climate Orbiter was lost because one piece of software gave impulse in pound-force seconds while another expected newton seconds. Convert everything to SI before calculating.
- **Writing symbols wrongly.** Symbols are case-sensitive and take no plural or full stop: $5\unit{kg}$, not 5 Kg or 5 kgs. $\mathrm{mK}$ is a millikelvin, while $\mathrm{Mk}$ means nothing. Unit names are lower case, even when named after people (newton, kelvin), but their symbols are capitalised ($\mathrm{N}$, $\mathrm{K}$).
- **Forgetting the space.** A number and its unit are separated by a space: $9.81\unit{m/s^2}$. The only common exceptions are the degree, minute and second of angle.
- **Calling the kelvin a degree.** Temperatures in kelvin are written $300\unit{K}$, not 300 °K.
- **Thinking constants are now "less measured".** Their values are exact only because units are defined by them. Measurements still matter: they are now measurements of how well an instrument realises the unit.

## Connections

This page needs no prerequisites. *Dimensional analysis* builds on it by tracking the dimensions $[L]$, $[M]$, $[T]$ and so on that sit behind the units, and *significant figures* deals with how many digits of a measured value in these units are meaningful. The defining constants reappear across the wiki: the elementary charge on the page about [electric charge](../../electromagnetism/electrostatics-in-vacuum/electric-charge.md), the Boltzmann constant in thermodynamics, and the speed of light throughout relativity.
