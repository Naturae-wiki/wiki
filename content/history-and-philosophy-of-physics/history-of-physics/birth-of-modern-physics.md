---
id: history-and-philosophy-of-physics/history-of-physics/birth-of-modern-physics
title: "Birth of modern physics"
summary: "Relativity, quantum theory and atomic structure emerging between 1895 and 1930."
prerequisites: [history-and-philosophy-of-physics/history-of-physics/nineteenth-century-classical-physics]
tags: [history-of-physics, quantum-theory, relativity, planck, atomic-structure]
aliases: [nascita della fisica moderna, crisi della fisica classica]
references:
  - title: "Lord Kelvin's Second Cloud"
    author: "Gilles Montambaux"
    url: "https://arxiv.org/abs/2603.16902"
    license: "CC0-1.0"
    note: "Checked the events of 1900, Planck's motives and dates, Einstein's papers of 1905 and 1907, the Solvay meeting of 1911 and the phrase ultraviolet catastrophe."
  - title: "Einstein and the problem of confirmation by previously known evidence"
    author: "Galina Weinstein"
    url: "https://arxiv.org/abs/2201.00807"
    license: "CC-BY-4.0"
    note: "Checked the date of Einstein's paper on the perihelion of Mercury, 18 November 1915, and its result of 43 seconds of arc per century."
  - title: "Physics, sections on the structure of the atom and on electric charge"
    author: "Paul Peter Urone and Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Checked Thomson's electron (1897) and model of the atom (1904), and Bohr's hydrogen theory (1913)."
  - title: "Timeline of quantum mechanics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Timeline_of_quantum_mechanics"
    license: "CC-BY-SA-4.0"
    note: "Checked the years given for radioactivity, the electron, the nucleus, Bohr's atom, matrix mechanics, wave mechanics and the uncertainty principle."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Between the last years of the nineteenth century and about 1930 physics changed its idea of space and time, of matter, and of what a physical law can predict. The page on [nineteenth-century classical physics](nineteenth-century-classical-physics.md) ended with two clouds, the missing ether wind and the wrong heat capacities. Here we follow what they turned into. The picture to keep in mind is of three separate investigations, of atoms, of radiation and of motion, that kept running into the same few new constants. The best example is Planck's. From two measurements on the glow of a hot cavity he extracted the size of the quantum, the number of atoms in a mole and the charge of the electron. We shall repeat his calculation.

## The idea in words

Three lines of work ran in parallel.

- **Atoms have parts.** Radioactivity and cathode rays showed that atoms are neither indivisible nor permanent.
- **Exchange of energy is granular.** Radiation, heat capacities and spectra could be explained only if energy at frequency $\nu$ comes in portions $h\nu$, where $h$ is a constant of nature.
- **Space and time depend on the observer.** The equations of electromagnetism and the failure to detect an ether were reconciled by giving up a universal time.

![Timeline from 1895 to 1930 in three lanes. Atoms: Becquerel rays 1896, electron 1897, radium and polonium 1898, transmutation 1902, nucleus 1911, Bohr atom 1913. Quanta: Planck 1900, light quanta 1905, heat capacity 1907, Compton 1923, de Broglie 1924, matrix mechanics 1925, uncertainty 1927. Relativity: 1905, 1915 and the eclipse of 1919](../../../figures/history-and-philosophy-of-physics/history-of-physics/modern-physics-timeline.svg)

## The main steps

**Atoms.** In 1896 Henri Becquerel found that uranium emits penetrating rays. In 1897 J. J. Thomson concluded that cathode rays are streams of negative particles much lighter than any atom, the electrons. Marie and Pierre Curie announced two new radioactive elements, polonium and radium, in 1898. In 1902 Ernest Rutherford and Frederick Soddy proposed that radioactive atoms change into atoms of other elements. In May 1911 Rutherford argued from the large deflections of alpha particles that the charge and mass of an atom are concentrated in a tiny nucleus. Such an atom should collapse, because orbiting electrons radiate. In 1913 Niels Bohr answered by postulating *stationary states* that do not radiate, and light emitted only in jumps between them. His theory reproduced the spectrum of hydrogen.

**Quanta.** Max Planck presented a new formula for thermal radiation on 19 October 1900 and a derivation using energy elements $h\nu$ on 14 December. In 1905 Albert Einstein proposed that light itself behaves as if made of quanta, and in 1907 he applied the idea to the vibrations of solids, which began to dispel Kelvin's second cloud. Arthur Compton's scattering experiments, published in 1923, won more support for the light quantum. Louis de Broglie associated a wave with every moving particle, in notes of 1923 and a thesis of 1924. A complete mechanics followed quickly: the matrix form of Werner Heisenberg, Max Born and Pascual Jordan in 1925, the wave form of Erwin Schrödinger in 1926, and Heisenberg's analysis of uncertainty in 1927.

**Relativity.** In 1905 Einstein rebuilt mechanics on the principle of relativity and the constancy of the speed of light, the content of the page on the [postulates of special relativity](../../relativity/special-relativity/postulates-of-special-relativity.md). Hendrik Lorentz and Henri Poincaré had reached much of the mathematics. In November 1915 Einstein completed the general theory, in which gravitation is a property of spacetime, starting from the [equivalence principle](../../relativity/foundations-of-general-relativity/equivalence-principle.md). On 18 November 1915 he showed that it accounts for an unexplained 43 seconds of arc per century in the motion of Mercury. British expeditions observed the eclipse of 29 May 1919 and reported the predicted bending of starlight.

## The argument: what a glowing cavity contains

[Thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md) in a closed cavity has a spectrum that depends only on the absolute temperature $T$. Let $u(\nu,T)\,\dd\nu$ be the energy per unit volume with frequency between $\nu$ and $\nu+\dd\nu$. Planck's formula is

$$
u(\nu,T) = \frac{8\pi h\nu^3}{c^3}\,\frac{1}{e^{h\nu/(k_\text{B}T)}-1}
$$

where $c$ is the speed of light, $h$ is Planck's constant (in $\mathrm{J\,s}$) and $k_\text{B}$ is Boltzmann's constant (in $\mathrm{J/K}$). The two constants are unknown for the moment. We look for two measurable quantities that depend on them.

**Step 1: the total energy.** Put $x = h\nu/(k_\text{B}T)$, so $\nu = k_\text{B}Tx/h$. The total energy per unit volume is

$$
\int_0^\infty u\,\dd\nu = \frac{8\pi k_\text{B}^4T^4}{h^3c^3}\int_0^\infty\frac{x^3}{e^x-1}\,\dd x
$$

Expand $1/(e^x-1) = e^{-x}+e^{-2x}+e^{-3x}+\dots$ and use $\int_0^\infty x^3e^{-nx}\,\dd x = 6/n^4$. The integral is $6\alpha$, with $\alpha = 1+\tfrac1{2^4}+\tfrac1{3^4}+\dots = 1.0823$. The energy density is therefore $a T^4$ with

$$
a = \frac{48\pi\alpha\,k_\text{B}^4}{c^3h^3}
$$

This contains the combination $k_\text{B}^4/h^3$.

**Step 2: the position of the maximum.** Written per unit wavelength $\lambda = c/\nu$, the spectrum is proportional to $\lambda^{-5}/(e^{x}-1)$ with $x = hc/(\lambda k_\text{B}T)$, that is, to $x^5/(e^x-1)$ at fixed $T$. Setting the derivative to zero gives $5(e^x-1) = xe^x$, or $x = 5(1-e^{-x})$. Iterating from $x=5$ gives $x_\text{m} = 4.9651$. Hence

$$
\lambda_\text{m}T = \frac{hc}{x_\text{m}k_\text{B}}
$$

This contains the combination $h/k_\text{B}$. Two measurements, of $a$ and of $\lambda_\text{m}T$, fix both constants.

## Worked example: Planck's numbers of 1900

Planck used Ferdinand Kurlbaum's measurement of the total radiation, equivalent to $a = 7.061\times10^{-16}\unit{J/(m^3K^4)}$, and the value $\lambda_\text{m}T = 2.94\times10^{-3}\unit{m\,K}$ of Otto Lummer and Ernst Pringsheim. From Step 2,

$$
\frac{h}{k_\text{B}} = \frac{4.9651\times2.94\times10^{-3}}{2.998\times10^8} = 4.869\times10^{-11}\unit{K\,s}
$$

From Step 1,

$$
\frac{k_\text{B}^4}{h^3} = \frac{ac^3}{48\pi\alpha} = 1.166\times10^8\unit{J\,K^{-4}s^{-3}}
$$

Multiplying the second result by the cube of the first leaves $k_\text{B}$ alone:

$$
k_\text{B} = 1.166\times10^8\times(4.869\times10^{-11})^3 = 1.346\times10^{-23}\unit{J/K}
$$

and $h = 4.869\times10^{-11}\,k_\text{B} = 6.55\times10^{-34}\unit{J\,s}$. These are the values Planck published. Today's are $1.381\times10^{-23}$ and $6.626\times10^{-34}$, so he was 2.5% and 1.1% low.

He then went further. The gas constant $R = 8.314\unit{J/(mol\,K)}$ refers to a mole and $k_\text{B}$ to one molecule, so the number of molecules in a mole is

$$
N_\text{A} = \frac{R}{k_\text{B}} = \frac{8.314}{1.346\times10^{-23}} = 6.18\times10^{23}\unit{mol^{-1}}
$$

Electrolysis gives the charge carried by a mole of singly charged ions, $96\,485\unit{C/mol}$. Dividing,

$$
e = \frac{96\,485}{6.18\times10^{23}} = 1.56\times10^{-19}\unit{C}
$$

The modern value is $1.602\times10^{-19}\unit{C}$. The colour and brightness of a furnace had given the charge of the electron to 2.5%.

![Energy density of cavity radiation against frequency in units of kT/h. The solid Planck curve peaks near 2.8 at height 1.42. The dotted Rayleigh curve touches it only near zero and then shoots upward; the dashed Wien curve lies below it at low frequency and merges with it above about 5](../../../figures/history-and-philosophy-of-physics/history-of-physics/planck-wien-rayleigh.svg)

## Checks and limits

**Dimensions.** $k_\text{B}^4T^4/(h^3c^3)$ has units $\mathrm{J^4/(J^3s^3\,m^3s^{-3})} = \mathrm{J/m^3}$, an energy density.

**Low frequency.** For $h\nu\ll k_\text{B}T$ we have $e^x-1\approx x$, and Planck's formula becomes $8\pi\nu^2k_\text{B}T/c^3$. The constant $h$ has cancelled. This is the classical result of Rayleigh, in which every mode of vibration holds $k_\text{B}T$. Taken for all frequencies it gives an infinite total.

**High frequency.** For $h\nu\gg k_\text{B}T$ the $1$ can be dropped, which gives the exponential law proposed by Wilhelm Wien in 1896.

**Limits.** The calculation shows that the formula fits and what its constants are. It does not show that light itself is quantized, which Planck did not claim. The old quantum theory that followed worked for hydrogen and failed for more complicated atoms. The timeline also shows named individuals and single years, whereas most entries took several people and several papers.

## Common mistakes

- **"Planck wanted to cure the ultraviolet catastrophe."** He was fitting new measurements at *low* frequency, where Wien's law failed. The phrase itself dates from 1911, from Paul Ehrenfest.
- **"Planck introduced photons."** His quanta concerned the exchange of energy between matter and radiation. Light quanta are Einstein's proposal of 1905, and Planck himself long resisted them.
- **"Rutherford's atom explained spectra."** It said nothing about them and was unstable. The spectra came with Bohr's postulates.
- **"The Michelson-Morley result by itself produced relativity."** Lorentz had an ether theory that accommodated it. Einstein's theory gave a different account of space and time.
- **"Classical physics was shown to be false."** It is recovered as a limit: small $h\nu/(k_\text{B}T)$ here, speeds much smaller than $c$ in relativity.

## Connections

The page builds on [nineteenth-century classical physics](nineteenth-century-classical-physics.md). What the new mechanics means is still debated, as the page on the [philosophy of quantum mechanics](../philosophy-of-physics/philosophy-of-quantum-mechanics.md) explains, and the [philosophy of spacetime](../philosophy-of-physics/philosophy-of-spacetime.md) takes up the questions raised by relativity. The [Dirac notation](../../quantum-mechanics/postulates-and-formalism/dirac-notation.md) is the modern language of the theory completed in these years. The story goes on in *Twentieth-century physics*.
