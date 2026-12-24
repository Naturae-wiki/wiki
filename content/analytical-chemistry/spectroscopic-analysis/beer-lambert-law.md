---
id: analytical-chemistry/spectroscopic-analysis/beer-lambert-law
title: "Beer-Lambert law"
summary: "The exponential decrease of light in an absorbing medium, absorbance and molar absorption coefficient, and the deviations at high concentration."
prerequisites: [general-chemistry/chemical-reactions/concentration-and-dilution]
tags: [spectroscopy, absorbance, beer-lambert-law, molar-absorption-coefficient, quantitative-analysis]
aliases: ["Legge di Lambert-Beer", "Assorbanza", "Coefficiente di assorbimento molare"]
references:
  - title: "Beer–Lambert law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Beer%E2%80%93Lambert_law"
    license: "CC-BY-SA-4.0"
    note: "Bouguer 1729, Lambert 1760, Beer 1852; conditions of validity; classes of deviation; additivity; relation of decadic coefficient and cross section."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Hold a glass of weak tea against a lamp, then a glass of strong tea. The stronger one looks darker, and a deeper glass of the weak one looks darker too. What the light meets on its way is what counts: twice the concentration, or twice the depth, puts twice as many absorbing molecules in its path. The Beer-Lambert law turns this into a way of measuring concentrations with a lamp and a light detector.

The central idea is that a thin layer removes a fixed *fraction* of the light that reaches it, not a fixed amount. If one layer passes $60\,\%$, the next identical layer passes $60\,\%$ of what is left, and so on. The light decays exponentially, and a logarithm brings back a quantity that simply adds up from layer to layer. That quantity is the absorbance.

## Transmittance and absorbance

A parallel beam of one wavelength enters a sample with intensity $I_0$ (power per area, in $\mathrm{W/m^2}$) and leaves with intensity $I$. The **transmittance** is

$$
T = \frac{I}{I_0}
$$

a number between 0 and 1, and the **absorbance** is

$$
A = -\log_{10}T = \log_{10}\frac{I_0}{I}
$$

which has no unit. The **Beer-Lambert law** states that, for an absorbing species at molar concentration $c$ and a path of length $\ell$ through the sample,

$$
A = \varepsilon\,\ell\,c
$$

The factor $\varepsilon$ is the **molar absorption coefficient** (older texts: *molar extinction coefficient* or *molar absorptivity*). With $c$ in $\mathrm{mol/L}$ and $\ell$ in $\mathrm{cm}$, as is customary, its unit is $\mathrm{L\,mol^{-1}\,cm^{-1}}$. It is a property of the species at a given wavelength, solvent and temperature. Plotted against wavelength, it is the absorption spectrum of the species.

Absorbance 1 means that a tenth of the light gets through, absorbance 2 a hundredth, absorbance 3 a thousandth.

## Derivation from single molecules

Give each molecule an effective target area $\sigma$, its **absorption cross section**, in $\mathrm{m^2}$: a photon that falls on the target is absorbed. The sample contains $N$ absorbing molecules per cubic metre.

**One thin layer.** A layer of thickness $\dd x$ and face area $S$ contains $NS\,\dd x$ molecules. Their targets cover the area $\sigma NS\,\dd x$, which is the fraction $\sigma N\,\dd x$ of the face. If the layer is thin enough, no target hides behind another, so this is the fraction of light removed:

$$
\frac{\dd I}{I} = -\sigma N\,\dd x
$$

**All the layers.** Integrate from the entrance, $x = 0$ with $I = I_0$, to the exit, $x = \ell$. If $\sigma$ and $N$ are the same everywhere,

$$
\int_{I_0}^{I}\frac{\dd I'}{I'} = -\sigma N\int_0^\ell\dd x
\quad\Rightarrow\quad
\ln\frac{I}{I_0} = -\sigma N\ell
\quad\Rightarrow\quad
I = I_0\,e^{-\sigma N\ell}
$$

The same exponential describes the [attenuation of X-rays and gamma rays](../../nuclear-physics/radiation-matter-interaction/photon-attenuation.md) in matter.

**Change of variables.** Since $\ln y = \ln10\cdot\log_{10}y$, the absorbance is $A = \sigma N\ell/\ln10$. The number density is $N = N_\mathrm{A}c$, where $N_\mathrm{A}$ is the Avogadro constant. Therefore

$$
A = \frac{N_\mathrm{A}\sigma}{\ln10}\,\ell c, \qquad \varepsilon = \frac{N_\mathrm{A}\,\sigma}{\ln10}
$$

*Units:* $N_\mathrm{A}\sigma$ is in $\mathrm{m^2/mol}$, and $1\unit{L\,mol^{-1}\,cm^{-1}} = 10^{-3}\unit{m^3}/(10^{-2}\unit{m}\cdot\mathrm{mol}) = 0.1\unit{m^2/mol}$. The product $\varepsilon\ell c$ has no unit, as it must.

*Example.* A dye with $\varepsilon = 1.25\times10^4\unit{L\,mol^{-1}\,cm^{-1}}$ has $\sigma = 2.303\times1250/(6.022\times10^{23}) = 4.8\times10^{-21}\unit{m^2}$, or $0.0048\unit{nm^2}$. That is far less than the area of the molecule itself, which is a few tenths of a square nanometre or more. The cross section is a probability written as an area, not the outline of the molecule.

**Mixtures.** If several species absorb independently, their target areas add, and so do the absorbances:

$$
A = \ell\,(\varepsilon_1c_1+\varepsilon_2c_2+\dots)
$$

Transmittances, on the other hand, multiply: $T = T_1T_2\cdots$

## Two worked examples

**A concentration.** In a cell of $1.00\unit{cm}$ a solution of the dye above transmits $24.0\,\%$ of the light. Then

$$
A = -\log_{10}0.240 = 0.620, \qquad c = \frac{A}{\varepsilon\ell} = \frac{0.620}{1.25\times10^4\times1.00} = 4.96\times10^{-5}\unit{mol/L}
$$

**Another path.** The same solution in a cell of $2.00\unit{cm}$ has $A = 1.240$ and transmits $0.240^2 = 5.8\,\%$, not $12\,\%$. In a cell of $0.200\unit{cm}$ it has $A = 0.124$ and transmits $75\,\%$.

In real instruments the walls of the cell reflect some light and the solvent may absorb a little. These losses are removed by measuring $I_0$ through an identical cell filled with everything except the analyte, the **blank**. Then $A = \log_{10}(I_\text{blank}/I_\text{sample})$. In practice $\varepsilon$ is rarely taken from a table: several standards are measured and the slope of $A$ against $c$ is used, as described in *calibration and standards*.

## Which absorbances are measured well

The detector reads $T$, so an error $\Delta T$ propagates to the concentration. From $c = -\ln T/(\varepsilon\ell\ln10)$,

$$
\frac{\Delta c}{c} = \frac{\Delta T}{T\,|\ln T|}
$$

If $\Delta T$ is the same at every reading, the best case is where $T|\ln T|$ is largest. Setting its derivative to zero, $-\ln T-1 = 0$, gives $T = 1/e = 0.368$ and $A = 0.434$. With $\Delta T = 0.002$ the relative error of $c$ is

| $A$ | 0.05 | 0.10 | 0.434 | 1.0 | 2.0 | 3.0 |
|---|---|---|---|---|---|---|
| $\Delta c/c$ | 1.9% | 1.1% | 0.54% | 0.87% | 4.3% | 29% |

At low absorbance one looks for a small difference between two large signals. At high absorbance almost no light is left to measure. Modern detectors have a noise that falls with the light level, which moves the optimum to a somewhat higher $A$, but the lesson stands: dilute the sample, or change the path, to stay roughly between 0.1 and 1.

## Why the straight line bends

![Left: each identical slab passes 60 per cent of the light it receives, so the transmitted fraction falls exponentially: 1, 0.6, 0.36, 0.216, 0.13. Right: measured against true absorbance. The ideal line is dotted. With 1 per cent of stray light (solid) the reading levels off near 2. With light of two wavelengths that are absorbed differently (dashed) the curve falls below the line much earlier.](../../../figures/analytical-chemistry/spectroscopic-analysis/beer-lambert-decay-and-deviations.svg)

The derivation used several assumptions. Each one, when it fails, gives a characteristic deviation.

**Independent molecules.** At high concentration, often above about $0.01\unit{mol/L}$, absorbers are close enough to alter each other's electron clouds, and dissolved ions change the surroundings of a molecule in the same way. The refractive index of the solution also changes. Both effects make $\varepsilon$ itself depend on $c$. This is the *real* limitation of the law, valid strictly for dilute solutions.

**A constant fraction of the absorbing species.** Often the analyte takes part in an equilibrium. Suppose only the undissociated form of a weak acid with $K_\mathrm{a} = 1.0\times10^{-5}$ absorbs. In water it makes up $90\,\%$ of the total at $10^{-3}\unit{mol/L}$, but $73\,\%$ at $10^{-4}$ and $38\,\%$ at $10^{-5}$. Plotted against *total* concentration, the absorbance is curved, although the law holds for each species. A buffer, which fixes the fraction, restores the straight line.

**One wavelength.** Real light has a finite bandwidth. With two components of equal power, absorbances $A_1$ and $A_2$, the detector sees the mean transmittance:

$$
A_\text{meas} = -\log_{10}\frac{10^{-A_1}+10^{-A_2}}{2} \le \frac{A_1+A_2}{2}
$$

The equality holds only if $A_1 = A_2$. Deeper in the sample the light is richer in the weakly absorbed component, so the curve bends down (dashed in the figure). This is why one measures at a flat maximum of the spectrum, where $\varepsilon$ hardly varies across the band.

**No other light.** If stray light, not absorbed by the sample, amounts to a fraction $s$ of $I_0$,

$$
A_\text{meas} = -\log_{10}\frac{T+s}{1+s}
$$

For $s = 0.01$ a true absorbance of $1$ is read as $0.96$, a true $2$ as $1.70$, and no concentration can give more than $\log_{10}(1.01/0.01) = 2.0$.

**Absorption alone.** A turbid sample also scatters light out of the beam, which the instrument counts as absorbance. A sample that fluoresces sends some light back into the detector. **Weak light:** an intense laser can partly empty the ground state, and the absorbance then falls.

## Common mistakes

- **Working with per cent transmittance as if it were linear.** Doubling $c$ squares $T$. Only $A$ is proportional to $c$.
- **Mixing the two logarithms.** Physics texts often use $\ln(I_0/I)$, which is $2.303\,A$.
- **Quoting $\varepsilon$ without the wavelength.** The number has no meaning without it, nor without the species: "$\varepsilon$ of an indicator" is different for its two forms.
- **Trusting a reading above 2.** It may be a property of the instrument. Dilute and measure again: the absorbance should fall by the dilution factor.
- **Extrapolating a calibration line** beyond the highest standard, where the bend may begin.

## Origin and connections

Pierre Bouguer described the exponential loss of starlight in the atmosphere in 1729, and Johann Lambert gave it mathematical form in 1760. August Beer extended it to coloured solutions in 1852. The law rests on the [molar concentration](../../general-chemistry/chemical-reactions/concentration-and-dilution.md) and turns it into an optical measurement. *UV-visible spectroscopy* explains why molecules absorb where they do and uses the additivity of absorbances to analyse mixtures. *Atomic absorption* applies the same law to free atoms in a flame, *fluorescence spectroscopy* starts from the fraction $1-10^{-A}$ of light absorbed, and the *rate of a reaction* can be followed by recording $A$ with time.
