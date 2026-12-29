---
id: climate-science/climate-system-and-forcing/greenhouse-gases-and-absorption-bands
title: "Greenhouse gases and their absorption bands"
summary: "Why carbon dioxide, water vapour, methane and nitrous oxide absorb infrared, their vibrational bands and band saturation."
prerequisites: [geophysics/climate-and-energy/earths-radiative-balance, analytical-chemistry/spectroscopic-analysis/infrared-spectroscopy]
tags: [greenhouse-gases, infrared, molecular-vibrations, carbon-dioxide, radiation]
aliases: ["Gas serra", "Bande di assorbimento dei gas serra"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Greenhouse gas"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Greenhouse_gas"
    license: "CC-BY-SA-4.0"
    note: "Infrared-active molecules, inactive N2, O2 and Ar, concentrations and forcings for 1750 and 2019 (AR6 column), share of water vapour 41-67%."
  - title: "Atmospheric methane"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Atmospheric_methane"
    license: "CC-BY-SA-4.0"
    note: "Methane concentration of 722 ppb in 1750."
  - title: "Carbon dioxide in the atmosphere of Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon_dioxide_in_the_atmosphere_of_Earth"
    license: "CC-BY-SA-4.0"
    note: "Active modes at 2347 and 667 per cm, dip in outgoing radiation near 667 per cm, non-saturated parts of the bands."
  - title: "Infrared window"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Infrared_window"
    license: "CC-BY-SA-4.0"
    note: "Window between 8 and 14 micrometres, its limits set by water vapour and carbon dioxide, ozone band at 9.6 micrometres, water continuum."
  - title: "Radiative forcing"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Radiative_forcing"
    license: "CC-BY-SA-4.0"
    note: "Logarithmic expression 5.35 ln(C/C0), 3.71 W/m2 for a doubling, validity range and absence of full saturation."
  - title: "Electromagnetic absorption by water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Electromagnetic_absorption_by_water"
    license: "CC-BY-SA-4.0"
    note: "Fundamental modes of water vapour at 1595, 3657 and 3756 per cm, and rotational absorption in the far infrared."
---

Nitrogen and oxygen make up about $99\,\%$ of dry air, yet they let the Earth's infrared radiation pass almost untouched. Water vapour, usually between a trace and a few per cent of the air, and gases that together amount to less than one part in a thousand stop much of it. The difference lies in the symmetry of the molecules and in the way they vibrate, not in their number.

A **greenhouse gas** is a gas that absorbs and emits radiation at the wavelengths at which the Earth emits, roughly from $4$ to $100$ micrometres. The larger consequences are described in [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md). This page asks which molecules absorb, at which wavelengths, and what happens when there is already enough gas to make the air opaque.

## Which molecules can absorb

Light acts on a molecule through its electric field, which pulls positive and negative charge in opposite directions. To take energy from a wave whose field oscillates at frequency $f$, the molecule needs an electric dipole moment that oscillates at $f$ too. As shown in [infrared spectroscopy](../../analytical-chemistry/spectroscopic-analysis/infrared-spectroscopy.md), a vibration absorbs strongly if it *changes* the dipole moment. A rotation absorbs if the molecule has a permanent one.

- $\mathrm{N_2}$ and $\mathrm{O_2}$ consist of two equal atoms. Stretching them leaves the charge symmetric, the dipole stays zero, and there is no strong absorption. Collisions distort the molecules briefly and cause a very weak one.
- Argon is a single atom and has no vibrations at all.
- $\mathrm{CO_2}$ is linear and symmetric, O=C=O, with no permanent dipole. Some of its vibrations break the symmetry, and these absorb.
- $\mathrm{H_2O}$ is bent and has a permanent dipole. It absorbs through both rotation and vibration.

A molecule of $N$ atoms has $3N-6$ independent vibrations, or $3N-5$ if it is linear. For $\mathrm{CO_2}$ this gives four. In the symmetric stretch the two oxygen atoms move outwards together: the dipole stays zero, and the mode is inactive. In the antisymmetric stretch the carbon atom moves against the oxygens, at $2347\unit{cm^{-1}}$, a wavelength of $4.26$ micrometres. The bending mode, at $667\unit{cm^{-1}}$ or $15.0$ micrometres, counts twice because the molecule can bend in two perpendicular planes.

## Where the bands lie

An active mode does not absorb at one sharp frequency. The molecule also changes its rotation, so the vibration becomes a **band** of many narrow lines. Collisions broaden each line, more so at high pressure. The table lists the bands discussed on this page, with rounded band centres; the gases have others, for instance near 3 micrometres, where the Earth emits little.

| Gas | Wavenumber ($\mathrm{cm^{-1}}$) | Wavelength (micrometres) | Motion |
|---|---|---|---|
| $\mathrm{H_2O}$ | below about 200, with weaker lines above | above about 50 | rotation |
| $\mathrm{H_2O}$ | 1595 | 6.3 | bending |
| $\mathrm{CO_2}$ | 667 | 15.0 | bending |
| $\mathrm{CO_2}$ | 2347 | 4.26 | antisymmetric stretch |
| $\mathrm{O_3}$ | about 1040 | 9.6 | antisymmetric stretch |
| $\mathrm{CH_4}$ | 1306 | 7.7 | bending |
| $\mathrm{N_2O}$ | 589 and 1285 | 17.0 and 7.8 | bending, stretch |

Position decides how much a band matters. Let $\pi B_{\tilde\nu}(T)$ be the flux emitted by a black body per unit wavenumber. At $288\unit{K}$ the Planck law gives $0.41\unit{W\,m^{-2}}$ per $\mathrm{cm^{-1}}$ at $667\unit{cm^{-1}}$, but only $0.0039$ at $2347\unit{cm^{-1}}$. The two bands of $\mathrm{CO_2}$ are both strong, but the bending band meets about a hundred times more terrestrial radiation.

Neighbours matter too. Between about $8$ and $14$ micrometres water vapour absorbs little, and in dry, cloudless air the surface can radiate straight to space. This is the **atmospheric window**. A black body at $288\unit{K}$ emits $143$ of its $390\unit{W/m^2}$ in this interval. Carbon dioxide closes the window on the long-wave side. Ozone partly blocks its middle. Methane and nitrous oxide act near its short-wave edge, where they overlap with water and with each other.

## Saturation: why more gas still matters

In a uniform layer, the fraction of light transmitted at wavenumber $\tilde\nu$ is $e^{-\tau}$. The **optical depth** is $\tau=ku$, with $k$ the absorption coefficient in $\mathrm{m^2/kg}$ and $u$ the mass of absorber per unit area, in $\mathrm{kg/m^2}$. When $\tau\ll1$ the absorbed fraction is $1-e^{-\tau}\approx\tau$, proportional to the amount of gas. When $\tau\gg1$ almost everything is absorbed, and adding gas changes nothing at that wavenumber. The centre of the $15$-micrometre band is in this second state. It does not follow that the whole band is.

Away from its centre the band weakens. Averaged over the individual lines, the absorption of $\mathrm{CO_2}$ near $\tilde\nu_0=667\unit{cm^{-1}}$ falls roughly as an exponential:

$$
\tau(\tilde\nu)=\tau_0\,e^{-|\tilde\nu-\tilde\nu_0|/l},\qquad \tau_0=k_0u .
$$

The total absorption is measured by the **equivalent width** $W$, the width of a completely black band that would absorb as much:

$$
W=\int\left(1-e^{-\tau}\right)\dd\tilde\nu=2l\int_0^{\tau_0}\frac{1-e^{-\tau}}{\tau}\,\dd\tau .
$$

The second form uses $\tau$ as variable on each of the two sides, with $\dd\tilde\nu=-l\,\dd\tau/\tau$. For $\tau_0\ll1$ the integrand is close to 1, and $W\approx2l\tau_0$: the absorption is proportional to the gas. For $\tau_0\gg1$ the integrand is close to $1/\tau$ over most of the range, and the integral tends to $\ln\tau_0+\gamma$, with $\gamma\approx0.577$ Euler's constant. Hence

$$
W\approx2l\left(\ln\tau_0+0.577\right).
$$

Every doubling of $u$ adds the same width, $2l\ln2$, however opaque the centre is. The black part grows at its edges.

![Fraction of radiation absorbed by a layer in the exponential band model of the text, with a decay length of 10 per centimetre and an illustrative optical depth of 10 000 at the centre. Doubling the gas twice leaves the centre unchanged and moves the two edges outwards by equal steps.](../../../figures/climate-science/climate-system-and-forcing/band-saturation-model.svg)

**Worked example.** Take $l=10\unit{cm^{-1}}$, the value that reproduces the known forcing of $\mathrm{CO_2}$ (see [radiative forcing](radiative-forcing.md)), and an illustrative $\tau_0=10^4$. The point where $\tau=1$ lies $l\ln\tau_0=92\unit{cm^{-1}}$ from the centre, so the band is opaque from about $575$ to $759\unit{cm^{-1}}$. The equivalent width is $196\unit{cm^{-1}}$, and a doubling adds $13.9\unit{cm^{-1}}$, or $7\,\%$. In the added strip the emission of the warm surface, $0.41\unit{W\,m^{-2}}$ per $\mathrm{cm^{-1}}$, gives way to that of cold air at $220\unit{K}$, $0.14$. The outgoing flux falls by $13.9\times0.27\approx3.7\unit{W/m^2}$.

**Check.** The expression fitted to detailed calculations is $5.35\ln(C/C_0)\unit{W/m^2}$, which gives $3.71\unit{W/m^2}$ for a doubling. The agreement in size is built in through $l$. What the model explains is the logarithm. The fitted expression holds up to several times the present concentration and becomes inaccurate beyond.

## Comparing the gases

Concentrations and the resulting forcings, relative to 1750, were assessed for 2019 as follows.

| Gas | 1750 | 2019 | Forcing ($\mathrm{W/m^2}$) |
|---|---|---|---|
| $\mathrm{CO_2}$ | 278 ppm | 410 ppm | 2.16 |
| $\mathrm{CH_4}$ | 722 ppb | 1866 ppb | 0.54 |
| $\mathrm{N_2O}$ | 270 ppb | 332 ppb | 0.21 |

Dividing forcing by increase gives an average of $0.016\unit{W/m^2}$ per ppm for $\mathrm{CO_2}$, $0.47$ for $\mathrm{CH_4}$ and $3.4$ for $\mathrm{N_2O}$. Per added molecule, methane was about 29 times and nitrous oxide about 200 times as effective. Much of the reason is saturation: the rarer gases are far from it over much of their bands, while carbon dioxide works at the edges of a band already black. For the same reason a molecule of methane added to an atmosphere rich in methane would do less. Comparison by mass over a chosen time, with the lifetime of each gas included, leads to the [global warming potential](global-warming-potential.md).

**Water vapour** contributes most to the present greenhouse effect, between $41$ and $67\,\%$ in published estimates: the lower figure counts clouds as a separate contributor, the higher one is for clear sky, and the way overlaps are assigned matters too. Its amount is set mainly by temperature, because vapour condenses and stays in the air about nine days. It is therefore treated as a [feedback](../feedbacks-and-sensitivity/water-vapour-feedback.md) rather than as a forcing.

## Common mistakes

- **"Carbon dioxide is saturated, so more has no effect."** True near the band centre, false for the band. In addition, a higher concentration raises the level from which radiation escapes, even where the air is opaque.
- **"Only polar molecules are greenhouse gases."** Carbon dioxide and methane have no permanent dipole. A dipole that appears during the vibration is enough.
- **Judging a gas by its concentration.** Band position, strength and saturation count as well.
- **Forgetting emission.** A gas that absorbs at a wavelength also emits there, according to its own temperature.

## Where it leads

That last point is the key to the next step. [Emission height and the greenhouse effect](emission-height-and-the-greenhouse-effect.md) shows how absorption, emission and the fall of temperature with height combine to reduce the radiation that reaches space.
