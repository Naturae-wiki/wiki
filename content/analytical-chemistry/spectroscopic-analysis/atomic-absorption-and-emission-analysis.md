---
id: analytical-chemistry/spectroscopic-analysis/atomic-absorption-and-emission-analysis
title: "Atomic absorption and emission analysis"
summary: "Measuring traces of elements by the light their free atoms absorb or emit in flames, furnaces and inductively coupled plasmas."
prerequisites: [analytical-chemistry/spectroscopic-analysis/beer-lambert-law, analytical-chemistry/quantitative-analysis/calibration-and-standards]
tags: [atomic-absorption, atomic-emission, icp-oes, trace-analysis, spectroscopy, metals]
aliases: ["Spettroscopia di assorbimento atomico", "Spettroscopia di emissione atomica", "Plasma accoppiato induttivamente"]
references:
  - title: "Atomic absorption spectroscopy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Atomic_absorption_spectroscopy"
    license: "CC-BY-SA-4.0"
    note: "Flame temperatures, 5% nebulisation, furnace stages and volumes, line widths, lamps, background correction, detection ranges, Walsh and L'vov."
  - title: "Challenges in the quality assurance of elemental and isotopic analyses in the nuclear domain benefitting from high resolution ICP-OES and sector field ICP-MS"
    author: "Michael Krachler, Rafael Alvarez-Sarandes, Stefaan Van Winckel"
    url: "https://doi.org/10.1007/s10967-015-3952-5"
    license: "CC-BY-4.0"
    note: "Resolution of 10 to 20 pm of usual ICP-OES, detection limits, spectral overlaps, use of two lines, argon hydride at mass 39 in ICP-MS."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A pinch of table salt turns a gas flame yellow. The heat has broken the salt into free atoms, and the sodium atoms emit light of a colour that belongs to sodium. The element can be recognised by the colour and, with more care, its amount can be measured by the brightness. Different sodium compounds give the same yellow, because in the flame the compounds no longer exist.

This is the common principle of the methods on this page. The sample is reduced to a gas of free atoms, and the light the atoms absorb or emit is measured at a wavelength characteristic of one element. The result is the *total* amount of the element, whatever compound it came from. The great advantage is selectivity: a molecule in solution absorbs over a band tens of nanometres wide, a free atom over a few *picometres*.

## Two ways to measure the same atoms

An atom has a ground state of energy $E_0$ and an excited state of energy $E^*$. Light with $hc/\lambda = E^*-E_0$ connects them, where $h$ is the Planck constant, $c$ the speed of light and $\lambda$ the wavelength of the line.

- **Atomic absorption (AAS).** Light of this wavelength from a lamp passes through the atomic vapour. Atoms in the ground state absorb it, and the [Beer-Lambert law](beer-lambert-law.md) gives an absorbance proportional to their number.
- **Atomic emission (AES or OES, for "optical").** The heat itself excites some atoms, which then emit. There is no lamp, and the intensity is proportional to the number of *excited* atoms.

How many atoms are in each state? In thermal equilibrium at temperature $T$ the Boltzmann law gives the ratio

$$
\frac{N^*}{N_0} = \frac{g^*}{g_0}\,e^{-hc/(\lambda k_\mathrm{B}T)}
$$

Here $k_\mathrm{B}$ is the Boltzmann constant, and $g^*$ and $g_0$ are the statistical weights, the numbers of quantum states that share each energy.

**Example: sodium in a flame.** For the line at $589.0\unit{nm}$, $g^*/g_0 = 2$. The exponent at $2600\unit{K}$ is $hc/(\lambda k_\mathrm{B}T) = 24427\unit{K}/2600\unit{K} = 9.40$, so $N^*/N_0 = 2e^{-9.40} = 1.7\times10^{-4}$. Fewer than two atoms in ten thousand are excited. For zinc at $213.9\unit{nm}$ ($g^*/g_0 = 3$) the ratio is $1.7\times10^{-11}$.

![Left: the line from the lamp, about 1 picometre wide, lies inside the wider absorption line of the atoms in the flame; the monochromator passes everything in the panel and far beyond. Right: fraction of atoms excited against temperature, on a logarithmic scale, for caesium (852 nm), sodium (589 nm), calcium (423 nm) and zinc (214 nm). In a flame it is tiny, and least for the shortest wavelength; in a plasma it is much larger for all four.](../../../figures/analytical-chemistry/spectroscopic-analysis/narrow-lines-and-excited-fraction.svg)

Two conclusions follow.

1. In a flame, emission works well for elements with lines of long wavelength, such as the alkali metals, and poorly for zinc. Absorption uses the ground state, which holds nearly all the atoms, and works for both.
2. Emission is sensitive to temperature. From $2500$ to $2510\unit{K}$, $N^*/N_0$ rises by $4.0\,\%$ for sodium and by $11\,\%$ for zinc, while $N_0$ hardly changes. Absorption still depends on temperature through the number of free atoms formed and the width of the line, but less steeply.

## Why the lamp must emit a narrow line

Atomic lines have a small natural width, but the atoms move. Those approaching the detector absorb at a slightly shifted wavelength, those receding at the opposite shift. For atoms of molar mass $M$ this Doppler effect gives a line of full width at half height

$$
\Delta\lambda = \lambda\sqrt{\frac{8\ln2\,RT}{Mc^2}}
$$

with $R$ the gas constant. For copper ($324.8\unit{nm}$, $M = 63.55\unit{g/mol}$) at $2600\unit{K}$ this is $1.5\unit{pm}$, and collisions with the gas widen it further, to a few picometres in all.

Now suppose one used a continuous lamp and an ordinary monochromator that passes $0.5\unit{nm}$. If the atoms absorb over $3\unit{pm}$, and even remove $90\,\%$ of the light at the centre of the line, a calculation gives a loss of $0.76\,\%$ of the total: a measured absorbance of $0.0033$ instead of $1$. This is the failure of the Beer-Lambert law for light that is not monochromatic, in an extreme form.

The solution, introduced in analysis by Alan Walsh and his group in the 1950s, is to use a lamp that itself emits narrow lines, usually a **hollow-cathode lamp**. Its cathode is made of the element to be measured. A discharge in a noble gas at low pressure knocks atoms out of the cathode and excites them, and they emit exactly the lines that atoms of the same element will absorb. The gas in the lamp is cooler and thinner than the flame, so its lines are narrower than the absorption line, as in the left panel. The monochromator then has only to remove the *other* lines of the lamp. The price is a lamp for each element, or for a few. A more recent alternative is an intense continuous lamp with a spectrometer that resolves picometres.

## Making free atoms

**Flame.** The solution is sprayed into fine droplets and mixed with the gases of a long, narrow burner. Air with ethyne reaches about $2300^\circ\mathrm{C}$. Dinitrogen oxide with ethyne reaches about $2700^\circ\mathrm{C}$ and is preferred for elements such as aluminium that hold on to oxygen. In the flame a droplet loses its solvent, the solid particle melts and vaporises, and the molecules split into atoms. Only about $5\,\%$ of the solution arrives there, and each atom crosses the beam in a small fraction of a second.

**Graphite furnace.** A few tens of microlitres are placed in a small graphite tube heated by an electric current in steps: drying, pyrolysis to remove the matrix, a sudden rise that produces the atoms, and cleaning. All the sample is used and the atoms stay longer in the beam. The detection limits are two to three orders of magnitude lower than in a flame, down to the low $\mathrm{\mu g/L}$ range or below. The signal is a brief peak, and its *area* is proportional to the mass of the element.

**Inductively coupled plasma (ICP).** Argon flows through a coil that carries a radio-frequency current. The changing magnetic field drives electrons in circles, their collisions ionise more argon, and a plasma at several thousand kelvin sustains itself without electrodes. The sample enters as a mist in its centre. At $7000\unit{K}$ the formula above gives $N^*/N_0 = 2\times10^{-4}$ for zinc, some ten million times more than in a flame. Few molecules survive, and many atoms are ionised, so lines of *ions* are often used as well.

Since the plasma excites all elements together, a grating and an array detector can read dozens of elements in one run. The calibration is linear over several powers of ten, against about two for absorption. The ions can also be drawn into a mass spectrometer, a combination called ICP-MS, which is usually more sensitive still.

## Interferences and their remedies

- **Spectral overlap.** It is rare in absorption, where few lines are present. In a plasma each element emits many lines, and usual instruments resolve only $10$ to $20\unit{pm}$. The remedy is a second line of the same element: if both give the same concentration, overlap is unlikely.
- **Background.** Molecules and smoke particles absorb or scatter over a broad range. The total absorbance is measured with the narrow lamp, the background with a deuterium lamp, whose continuous light the atoms barely weaken, or by shifting the atomic line with a magnetic field (**Zeeman correction**). The difference is due to the atoms.
- **Chemical interference.** Phosphate binds calcium in a compound that the flame hardly breaks, and the signal falls. A hotter flame helps, or an excess of lanthanum, which captures the phosphate.
- **Ionisation.** In a hot flame potassium loses electrons, $\mathrm{K \rightleftharpoons K^+ + e^-}$, and the ions do not absorb at the atomic wavelength. An excess of caesium, which ionises more easily, fills the flame with electrons and pushes the equilibrium back.
- **Matrix effects.** A viscous or salty sample is sprayed less efficiently than the standards. The answer is [standard addition or an internal standard](../quantitative-analysis/calibration-and-standards.md).

## Worked example: copper in a brine

Portions of $20.0\unit{mL}$ of a salty water receive $0$, $1.00$, $2.00$ and $3.00\unit{mL}$ of a standard with $5.00\unit{mg/L}$ of copper, and each is brought to $25.0\unit{mL}$. After background correction the absorbances are $0.182$, $0.291$, $0.402$ and $0.511$ (illustrative data).

The added concentrations are $0$, $0.200$, $0.400$ and $0.600\unit{mg/L}$. A least-squares line has slope $0.549\unit{L/mg}$ and intercept $0.1818$. The copper from the sample is therefore $0.1818/0.549 = 0.331\unit{mg/L}$ in the flask, and in the water

$$
c = 0.331\unit{mg/L}\times\frac{25.0}{20.0} = 0.414\unit{mg/L}
$$

Standards in pure water had given a slope of $0.620\unit{L/mg}$. Using that line, one would have found $0.367\unit{mg/L}$, $11\,\%$ too low: the salt lowers the response by the ratio $0.549/0.620 = 0.89$.

## Common mistakes and limits

- **Thinking that absorption needs a cool flame and emission a hot one because of the excited atoms alone.** In both cases the first task of the heat is to make free atoms.
- **Expecting to learn the chemical form.** The method gives total chromium, not chromium(III) or chromium(VI). To know the form, separate them beforehand.
- **Raising the temperature without limit.** More atoms are freed, but more are ionised too.
- **Trusting high absorbances.** The calibration bends above roughly $0.5$ to $1$, partly because the lamp line has a finite width. Dilute instead.
- **Forgetting contamination.** At $1\unit{\mu g/L}$, dust, glassware and reagents matter as much as the instrument. A blank through the whole procedure is essential.

Most non-metals have their main lines below $200\unit{nm}$, where air absorbs, and are difficult in a flame.

## Connections

The page applies the [Beer-Lambert law](beer-lambert-law.md) to a gas of atoms and relies on [calibration](../quantitative-analysis/calibration-and-standards.md) for every number. *Detection limits and method validation* gives a precise meaning to "low". *Mass spectrometry* sorts the ions made by a plasma, and in *complexometric titrations* calcium and magnesium are determined at much higher concentrations with a burette alone.
