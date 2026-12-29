---
id: solar-physics/solar-atmosphere/solar-chemical-abundances
title: Solar chemical abundances and the solar abundance problem
summary: How the Sun's composition is derived from spectra and meteorites, and the conflict between revised abundances and helioseismology.
prerequisites: [solar-physics/solar-atmosphere/solar-spectrum-and-fraunhofer-lines, solar-physics/solar-interior/p-modes-and-helioseismic-inversion]
tags: [solar-physics, chemical-abundances, helioseismology, spectroscopy]
aliases: [abbondanze chimiche solari, composizione chimica del Sole, problema delle abbondanze solari]
references:
  - title: "The Chemical Composition of the Sun"
    author: M. Bergemann, K. Lodders, H. Palme
    url: https://arxiv.org/abs/2503.05402
    license: CC-BY-4.0
    note: Checked the scales, Table 1 (data of the first figure and the examples), mass fractions, 3D and non-LTE effects, CI chondrites, settling, neutrinos and the comparison of compilations.
  - title: "Helioseismic inference of the solar radiative opacity"
    author: G. Buldgen, J.-C. Pain, P. Cossé and others
    url: https://arxiv.org/abs/2504.06891
    license: CC-BY-4.0
    note: Checked the helioseismic base of the convection zone and helium, Z/X of three mixtures, the seismic opacity 10 percent above theory, and the iron opacity experiments.
  - title: "Investigating the impact of Solar Fusion III reaction rates on helioseismic constraints and solar neutrino fluxes"
    author: T. Sandron, G. Buldgen, A. Noels, M. A. Dupret, R. Scuflaire
    url: https://arxiv.org/abs/2605.20366
    license: CC-BY-4.0
    note: Table 1 gives the radius of the convection zone base and the helium of the four models in the second figure.
  - title: "Heavy Elements Abundances Inferred from the First Adiabatic Exponent in the Solar Envelope"
    author: V. A. Baturin, A. V. Oreshina, G. Buldgen and others
    url: https://arxiv.org/abs/2409.18693
    license: CC-BY-4.0
    note: Checked how ionisation lowers the adiabatic exponent, and the helioseismic result Z = 0.0148 and oxygen 8.70.
  - title: "Helioseismic determination of the solar metal mass fraction"
    author: G. Buldgen, A. Noels, V. A. Baturin and others
    url: https://arxiv.org/abs/2308.13368
    license: CC0-1.0
    note: Checked Z/X of 0.0231 (1998), 0.0181 (2009), 0.0187 (2021) and 0.0225 (2022), and that this inversion favours the low value.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Sun is the yardstick of cosmic chemistry. When astronomers say that a star is poor in iron, or that a planet is rich in carbon, they mean compared with the Sun. Two very different samples tell us what the Sun is made of: its light, which carries the fingerprints of the atoms in the photosphere, and a rare kind of meteorite that has preserved the solid part of the material from which the Sun formed. For most elements that both can measure, they agree remarkably well. Yet the most abundant heavy elements, above all oxygen, escape from meteorites, and for them the analyses of sunlight disagree by some 20 percent. The difference changes how opaque the solar interior is, and sound waves crossing the Sun are sensitive to it.

## Two scales for one composition

Astronomers count atoms relative to hydrogen, on a logarithmic scale on which hydrogen is 12:

$$
A(\mathrm{E}) = 12+\log_{10}\frac{N_\mathrm{E}}{N_\mathrm{H}} .
$$

A step of one unit, called a *dex*, is a factor of ten, and an error of $0.05$ dex is about 12 percent. For models of the interior, mass matters. The mass fractions of hydrogen, helium and everything else are $X$, $Y$ and $Z$, with $X+Y+Z = 1$. The elements in $Z$ are all called *metals*, oxygen and neon included. If $m_\mathrm{E}$ is the atomic mass, summing over the metals gives

$$
\frac ZX = \sum_\mathrm{E}\frac{m_\mathrm{E}}{m_\mathrm{H}}\,10^{A(\mathrm{E})-12} .
$$

A spectrum fixes this ratio, not $Z$ alone, because helium shows no usable line in the photosphere. A recent compilation has $X = 0.739$, $Y = 0.245$ and $Z = 0.016$.

## From a line to an abundance

An absorption line is deeper and wider when more atoms absorb. For a weak line the energy removed is proportional to the number of absorbing atoms along the line of sight and to the probability of the transition, which must come from the laboratory or from theory. But the absorbers are only those atoms that are in the right ionisation stage and energy level. To pass from them to all the atoms of the element, one needs a model of the temperature and pressure in the photosphere. Abundances are therefore inferred, not read off: one computes a synthetic spectrum and changes the abundance until it matches the [observed lines](solar-spectrum-and-fraunhofer-lines.md).

Older analyses used a plane, static atmosphere in which the populations of the levels follow from the local temperature alone (*local thermodynamic equilibrium*, LTE). Two improvements changed the results. Three-dimensional simulations include [granulation](granulation-and-supergranulation.md), with its hot upflows and cool lanes. In cool gas more molecules form, so a smaller abundance is enough to explain the molecular lines. Non-LTE calculations let the radiation, which comes from deeper and hotter layers, alter the populations. For the oxygen lines near $777\unit{nm}$, assuming LTE overestimates the abundance by $0.2$ to $0.3$ dex. Oxygen has few suitable lines, each with its own difficulties, and this is why the results of different groups differ.

The noble gases have no usable photospheric lines at all. Helium is measured through sound waves, and neon and the others indirectly, mostly from the corona and the solar wind, with corrections.

## The meteorites

CI chondrites were never melted, and among the known groups of meteorites their composition is the closest to that of the photosphere. In the laboratory they can be measured to a few percent. Meteorites contain almost no hydrogen, so their natural reference is silicon, with $N(\mathrm{Si}) = 10^6$. The two scales are joined with elements that are well measured in both. The compilation used here finds

$$
A(\mathrm{E}) = \log_{10}N(\mathrm{E})+1.551 .
$$

For example, $872\,800$ iron atoms per million of silicon give $A = 5.941+1.551 = 7.49$. The photosphere gives $7.51\pm0.05$.

![Abundances in the photosphere against those in CI chondrites, for 27 elements. The 23 circles lie within 0.12 dex of the dashed line of equality, over seven powers of ten. The squares deviate: carbon, nitrogen and oxygen formed volatile compounds that the meteorites did not keep in full, and lithium has been destroyed in the Sun. A few elements that are poorly measured in sunlight, not shown, deviate by more than the circles.](../../../figures/solar-physics/solar-atmosphere/solar-abundances-sun-and-meteorites.svg)

The exceptions have reasons. Lithium nuclei are destroyed by protons at a temperature reached not far below the convection zone, and the Sun has lost all but about $1/180$ of its lithium. Neither sample is exactly the original nebula, however. Over 4.57 billion years heavy elements have slowly sunk out of the convection zone, so that the photosphere has some 10 to 20 percent less of them, relative to hydrogen, than the young Sun had.

## Worked example: how much oxygen matters

Take the photospheric values of the same compilation for the eight main metals.

| element | $A$ | atomic mass | contribution to $Z/X$ |
|---|---|---|---|
| O | 8.76 | 16.00 | 0.00913 |
| C | 8.51 | 12.01 | 0.00386 |
| Ne | 8.15 | 20.18 | 0.00283 |
| Fe | 7.51 | 55.85 | 0.00179 |
| N | 7.94 | 14.01 | 0.00121 |
| Si | 7.56 | 28.09 | 0.00101 |
| Mg | 7.58 | 24.31 | 0.00092 |
| S | 7.16 | 32.06 | 0.00046 |

For oxygen, $10^{8.76-12} = 5.75\times10^{-4}$, and multiplying by $16.00/1.008$ gives $0.00913$. The sum is $0.0212$; all the other elements raise it to $0.0216$. Oxygen alone is 42 percent of the metals by mass. If $A(\mathrm{O})$ were $8.69$, a value found by another group, oxygen would fall by the factor $10^{-0.07} = 0.85$, and $Z/X$ by $0.0014$, or 6 percent, with nothing else changed.

## The solar abundance problem

In the 1990s the accepted mixtures had $Z/X$ between $0.023$ and $0.0245$, and standard solar models agreed very well with helioseismology. Then the new atmospheres lowered carbon, nitrogen and oxygen. The ratio became $0.0181$ in 2009 and $0.0187$ in a 2021 revision by the same group. The spectra were fitted better, and the solar models got worse.

The link is opacity. Hydrogen and helium are fully ionised in the radiative interior, while metals keep some bound electrons and absorb strongly. Fewer metals mean a more transparent gas. Radiation needs the temperature gradient

$$
\nabla_\text{rad} = \frac{\mathrm d\ln T}{\mathrm d\ln P} = \frac{3\kappa LP}{16\pi acGMT^4},
$$

where $\kappa$ is the opacity, $L$ the luminosity, $M$ the mass inside, $P$ the pressure and $a$ the radiation constant. [Convection](../solar-interior/solar-convection-zone.md) begins where this exceeds the adiabatic value $0.4$. With a lower $\kappa$, that happens further out.

We can estimate how far. In the convection zone $P\propto T^{5/2}$ and $\rho\propto T^{3/2}$. With the approximate law $\kappa\propto\rho T^{-7/2}\propto T^{-2}$ we get $\nabla_\text{rad}\propto\kappa P/T^4\propto T^{-7/2}$. If the opacity is lower by a small fraction $\delta$ everywhere, the base moves to a temperature lower by the fraction $\delta/3.5$. The convection zone holds little mass, so hydrostatic equilibrium gives there $T\propto1/r-1/R$, and hence $\Delta T/T = -(\Delta r/r)/(1-r/R)$. At $r/R = 0.713$,

$$
\frac{\Delta r}{r} = (1-0.713)\,\frac{\delta}{3.5} = 0.082\,\delta .
$$

Helioseismology places the base at $0.713\pm0.001$ solar radii. A standard model with the 2021 abundances has it at $0.7219$. The difference, $\Delta r/r = 0.0125$, corresponds to $\delta = 0.15$. An opacity some 15 percent too low would explain it. The model also has too little helium at the surface, and its sound speed is wrong below the convection zone.

![Radius of the base of the convection zone and surface helium in four solar models, against the helioseismic measurement (cross, with the shaded area for its uncertainty). Filled symbols are standard models with the low abundances of 2021 and the high ones of 2022. Open symbols add the mixing below the convection zone needed to explain the lost lithium. None of the four lies in the shaded area.](../../../figures/solar-physics/solar-atmosphere/solar-abundance-problem.svg)

## Possible ways out

**The abundances rise again.** In 2022 another group, with its own atmospheres and atomic data, found $Z/X = 0.0225$, and its authors regard the problem as solved. Standard models with this mixture are much closer to the seismic values. The neutrinos of the CNO cycle, whose rate depends on carbon and nitrogen in the core, also favour high values.

**The opacity is wrong.** Opacities at two million kelvin are computed, and experiments are very difficult. One measurement on iron, in conditions near those at the base of the convection zone, found more absorption than calculated, although newer experiments exclude the largest excesses. An opacity deduced from helioseismology is about 10 percent above some of the tables in use, at around two million kelvin.

**The models lack physics.** Standard models have no rotation and no mixing below the convection zone, and cannot explain the lithium. Adding mixing improves helium in the low model but moves the base the wrong way, as the figure shows.

An independent test measures metals without opacity. Where an element is partly ionised, compression spends energy on ionisation, and the adiabatic exponent $\Gamma_1$ of the gas falls slightly below $5/3$. Sound waves record this. Two studies of this kind gave values below that of 2022: the first favours $Z/X = 0.0187$, the second gives $Z = 0.0148$, though it also found more nitrogen and neon than the 2021 analysis. As of 2026 the question is open.

## Common misconceptions

**"The spectrum shows the composition of the whole Sun."** It shows the photosphere, which represents the well-mixed convection zone. The core has turned much hydrogen into helium.

**"Strong lines mean abundant elements."** The strength depends mostly on how many atoms are in the absorbing level. Calcium has some of the strongest lines in sunlight, but there are about 250 oxygen atoms for each one of calcium. In 1925 Cecilia Payne showed, by taking ionisation into account, that hydrogen and helium dominate.

**"Metals are 2 percent of the mass, so the problem is minor."** They supply much of the opacity, and all stellar metallicities are quoted relative to the Sun.

## Connections

The page combines the formation of [Fraunhofer lines](solar-spectrum-and-fraunhofer-lines.md) with [helioseismic inversion](../solar-interior/p-modes-and-helioseismic-inversion.md), and it is the main open test of the [standard solar model](../solar-interior/standard-solar-model.md). The CNO flux belongs to [solar neutrinos](../solar-interior/solar-neutrinos.md). In the [corona](solar-corona.md) and the solar wind, easily ionised elements appear enriched, so their composition cannot simply replace that of the photosphere.
