---
id: analytical-chemistry/spectroscopic-analysis/fluorescence-spectroscopy
title: "Fluorescence spectroscopy"
summary: "Excitation and emission spectra, why fluorescence reaches lower concentrations than absorption, and the inner-filter effect."
prerequisites: [physical-chemistry/photochemistry/fluorescence-and-phosphorescence, analytical-chemistry/spectroscopic-analysis/beer-lambert-law]
tags: [spectroscopy, fluorescence, excitation-spectrum, inner-filter-effect, trace-analysis]
aliases: ["Spettroscopia di fluorescenza", "Spettrofluorimetria", "Effetto di filtro interno"]
references:
  - title: "Fluorescence spectroscopy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fluorescence_spectroscopy"
    license: "CC-BY-SA-4.0"
    note: "Emission and excitation spectra, 90 degree geometry, front-face mode, Rayleigh and Raman scatter, correction of spectra, inner filter at high concentration, tryptophan."
  - title: "Inner Filter Effect Correction for Fluorescence Measurements in Microplates Using Variable Vertical Axis Focus"
    author: "Tin Weitner, Tomislav Friganović, Davor Šakić"
    url: "https://doi.org/10.1021/acs.analchem.2c01031"
    license: "CC-BY-4.0"
    note: "Primary and secondary inner-filter effect, correction with half the sum of the absorbances for light from the cell centre, its validity up to about A = 0.7, signal maximum."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Look for a candle in a stadium. In daylight, with the floodlights on, one flame more or less makes no visible difference. At night, with everything dark, a single flame is seen from the far stand. Measuring a trace by absorption is the first situation: the instrument must notice that a bright beam has become very slightly weaker. Measuring it by fluorescence is the second: the detector sits in the dark and sees light only if the substance is there.

Fluorescence spectroscopy excites a sample at one wavelength and records the light it emits at another, longer one. It is among the most sensitive optical methods, and since it uses two wavelengths, it is also more selective than absorption. The price is that only some molecules fluoresce, and that the signal is proportional to concentration only when the solution absorbs very little.

## The instrument

Light from a xenon lamp, a diode or a laser passes a first monochromator, which selects the **excitation wavelength** $\lambda_\text{ex}$, and enters a cell with four transparent faces. A molecule that absorbs it relaxes to the bottom of its lowest excited singlet state and may emit a photon in any direction, as described in [fluorescence and phosphorescence](../../physical-chemistry/photochemistry/fluorescence-and-phosphorescence.md). The detector collects the light that leaves at $90^\circ$ to the beam, through a second monochromator set at the **emission wavelength** $\lambda_\text{em}$.

The right angle matters. In the direction of the beam the detector would be flooded by exciting light that crossed the sample. Sideways it receives, ideally, nothing but the fluorescence.

## Two spectra

- **Emission spectrum.** $\lambda_\text{ex}$ is fixed and $\lambda_\text{em}$ is scanned. It shows how the emitted light is distributed. In most cases its shape does not depend on $\lambda_\text{ex}$, because emission starts from the same level whichever state was reached first.
- **Excitation spectrum.** $\lambda_\text{em}$ is fixed and $\lambda_\text{ex}$ is scanned. It shows which wavelengths are effective in producing the emission. For a dilute solution of one substance it has the shape of the absorption spectrum.

The second statement is a useful test. If the excitation spectrum does *not* agree with the absorption spectrum, then part of the absorption belongs to something that does not emit at $\lambda_\text{em}$: another compound, or another form of the same one. In a mixture, the excitation spectrum picks out the absorption of the fluorescent component alone.

Recording emission spectra for many values of $\lambda_\text{ex}$ gives a map, the **excitation-emission matrix**, in which each fluorescent substance appears as a hill at its own pair of wavelengths.

![Left: excitation spectrum (dashed) and emission spectrum (solid) of a model dye, with maxima at 350 and 450 nanometres. Vertical bars mark scattered light: Rayleigh at 350, Raman of water at 397 nanometres, on the edge of the emission band. Right: fluorescence against absorbance. The dotted line is the law for very dilute solutions. The light absorbed by the whole cell (dashed) levels off, and the signal from the centre of the cell (solid) goes through a maximum near 0.87 and falls.](../../../figures/analytical-chemistry/spectroscopic-analysis/fluorescence-spectra-and-inner-filter.svg)

## From concentration to signal

Let $q_0$ be the flow of photons that enters the cell, in $\mathrm{mol/s}$. By the [Beer-Lambert law](beer-lambert-law.md) the flow absorbed is $q_0(1-10^{-A})$, where $A = \varepsilon\ell c$ is the absorbance at $\lambda_\text{ex}$. A fraction $\Phi_\text{F}$ of the absorbed photons, the quantum yield, is re-emitted. The instrument collects a small fraction of them and turns them into a signal; call $K$ the factor that includes the angle seen by the detector, the part of the spectrum selected and the detector response. If all the light absorbed in the cell contributes equally,

$$
F = K\,\Phi_\text{F}\,q_0\left(1-10^{-A}\right)
$$

For small $A$, expand $10^{-A} = e^{-A\ln10} = 1-A\ln10+\tfrac12(A\ln10)^2-\dots$ and keep the first term:

$$
F \approx 2.303\,K\,\Phi_\text{F}\,q_0\,\varepsilon\,\ell\,c
$$

The signal is proportional to the concentration. The first neglected term shows the relative error, about $\tfrac12A\ln10 = 1.15A$. At $A = 0.01$ the exact value is $1.1\,\%$ below the line, at $A = 0.05$ it is $5.5\,\%$ below, at $A = 0.10$ already $11\,\%$.

*Units:* $q_0$ is in $\mathrm{mol/s}$, $\Phi_\text{F}$ and $A$ are pure numbers, so $K$ is a signal per flow of photons.

## Why it reaches lower concentrations

Compare what must be measured in the two methods when $c$ is very small.

**Absorption.** The absorbance is the logarithm of a ratio of two nearly equal intensities. The smallest absorbance that can be told from zero is set by fluctuations of the lamp and detector, say $2\times10^{-4}$. With a strong absorber, $\varepsilon = 5\times10^4\unit{L\,mol^{-1}\,cm^{-1}}$ and a cell of $1\unit{cm}$, this means

$$
c_\text{min} = \frac{2\times10^{-4}}{5\times10^4\times1} = 4\times10^{-9}\unit{mol/L}
$$

A brighter lamp raises $I$ and $I_0$ together and leaves $A$ unchanged.

**Fluorescence.** The signal is read against a background that is almost zero, and small currents, even single photons, can be measured well. Moreover, $F$ is proportional to $q_0$: a stronger source gives a larger signal from the same solution. For good fluorophores the limit is often one to three powers of ten lower than in absorption.

What sets the limit in the end is the background, mainly:

- **Rayleigh scattering**, light of unchanged wavelength deflected by the solvent, dust and cell walls;
- **Raman scattering** by the solvent, shifted by a fixed *wavenumber*. In water the shift is about $3400\unit{cm^{-1}}$, so excitation at $350\unit{nm}$ gives a weak band at $1/(28571-3400)\unit{cm} = 397\unit{nm}$. Changing $\lambda_\text{ex}$ moves it, while a true fluorescence band stays in place;
- **traces of fluorescent impurities** in solvents and glassware.

A blank measured under the same conditions removes most of this, but not its noise.

## The inner-filter effect

When the solution absorbs appreciably, fluorescence is lost in two ways. In the **primary** effect the exciting light is weakened before it reaches the region the detector looks at. In the **secondary** effect the emitted light is reabsorbed on its way out.

In a common arrangement the detector sees only a strip at the centre of the cell. Take a square cell and call $A_\text{ex}$ and $A_\text{em}$ the absorbances of the whole width at the two wavelengths. The exciting light crosses half a cell before the strip, and arrives reduced by $10^{-A_\text{ex}/2}$. The emitted light crosses half a cell to get out, and is reduced by $10^{-A_\text{em}/2}$. Then

$$
F_\text{obs} = F_\text{ideal}\,10^{-(A_\text{ex}+A_\text{em})/2}
\quad\Rightarrow\quad
F_\text{ideal} = F_\text{obs}\,10^{(A_\text{ex}+A_\text{em})/2}
$$

The correction can be made with a simple absorption measurement. It is approximate, because real optics collect light from a region of finite size; it becomes unreliable above an absorbance of about $0.7$. *Limit:* for $A_\text{ex}, A_\text{em}\to0$ the factor is 1.

The consequence is striking. With $A_\text{em} = 0$ and $A = A_\text{ex}$, the observed signal goes as $A\,10^{-A/2}$. Its derivative vanishes when $1-\tfrac12A\ln10 = 0$, at $A = 2/\ln10 = 0.87$. Beyond this value *more substance gives less light* (right panel): the front of the cell glows, and the centre is dark. The same reading may come from two different concentrations.

**Worked example.** A standard with $0.200\unit{mg/L}$ of a fluorescent compound reads $405$, the blank $3$ (arbitrary units). The sensitivity is $(405-3)/0.200 = 2010\unit{L/mg}$. An extract from a food reads $265$. Taken at face value,

$$
c = \frac{265-3}{2010\unit{L/mg}} = 0.130\unit{mg/L}
$$

But the extract is slightly yellow, with $A_\text{ex} = 0.180$ and $A_\text{em} = 0.040$, while the standard absorbs negligibly. The correction factor is $10^{0.110} = 1.29$, and $262\times1.288/2010 = 0.168\unit{mg/L}$. The first result was $22\,\%$ too low, although the compound itself was dilute: the absorption came from the matrix.

A simple test needs no formula. Dilute the sample by two: if the signal falls by less than two, something was suppressing it. Dilution is also the best cure.

## Quenching is something else

Substances such as dissolved oxygen or heavy ions can reduce $\Phi_\text{F}$ by offering the excited molecule another way to lose its energy. This is *quenching*. It shortens the lifetime of the excited state if it acts by collisions, whereas the primary inner-filter effect does not: it only changes how many molecules are excited. Temperature, pH and solvent also change $\Phi_\text{F}$. Standards and samples must therefore match in all of these, or one uses standard addition in a dilute solution.

## Common mistakes and limits

- **Comparing readings from two instruments.** $K$ and $q_0$ are different, so $F$ has no absolute scale, unlike absorbance. Yields are measured against a reference substance.
- **Taking an uncorrected spectrum as the true one.** Lamp, gratings and detector respond differently at each wavelength.
- **Mistaking a Raman band for a trace of analyte.** Shift $\lambda_\text{ex}$ and see whether it moves.
- **Using a stronger lamp without limit.** Many dyes are destroyed by intense light, and the signal drifts down.
- **Assuming that no fluorescence means no substance.** Most organic molecules emit too weakly to be useful. Some can be joined to a fluorescent label.

In turbid or strongly coloured samples the light is collected from the illuminated front face instead of at $90^\circ$.

## Connections

The page joins the [quantum yield of fluorescence](../../physical-chemistry/photochemistry/fluorescence-and-phosphorescence.md) to the [Beer-Lambert law](beer-lambert-law.md). *Excited-state quenching* treats the lifetimes, and *resonance energy transfer* uses pairs of dyes to measure distances. *Liquid chromatography* often employs fluorescence as a detector. In proteins the amino acid tryptophan absorbs near $280\unit{nm}$ and emits between about $300$ and $350\unit{nm}$, depending on its surroundings, so its emission reports on *protein folding*.
