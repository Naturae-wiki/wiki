---
id: atomic-molecular-optical-physics/many-electron-atoms/x-ray-spectra-and-moseleys-law
title: X-ray spectra and Moseley's law
summary: Characteristic X-ray lines from inner-shell transitions, with frequency scaling with the square of the atomic number.
prerequisites: [atomic-molecular-optical-physics/many-electron-atoms/central-field-approximation]
tags: [x-rays, characteristic-lines, moseleys-law, screening, inner-shells]
aliases: [spettri di raggi X e legge di Moseley, legge di Moseley, raggi X caratteristici]
references:
  - title: "XrayDB: X-ray Reference Data in SQLite"
    author: "M. Newville and contributors"
    url: "https://github.com/xraypy/XrayDB"
    license: "public-domain"
    note: "All edge energies, line energies and relative line strengths on this page, read with the Python package xraydb (Elam tables)."
  - title: "Moseley's law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Moseley%27s_law"
    license: "CC-BY-SA-4.0"
    note: "Checked the 1913-1914 dates, Kossel's 1914 explanation, van den Broek's proposal, the cobalt-nickel case and the smaller screening constant of silver."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Shoot fast electrons at a piece of copper and it emits X-rays. Part of the spectrum is continuous, with a shape that depends little on the material. On top of it stand a few sharp, intense lines, whose energies are a signature of copper. Another element gives the same pattern of lines at other energies. These **characteristic lines** come from the innermost electrons of the atom. Their energies follow a rule so simple that in 1913 it allowed Henry Moseley to read the atomic number of an element from a spectrum.

## The idea in words

A fast electron, or a photon of high enough energy, can knock an electron out of the innermost shell and leave a vacancy. The atom is then in a very excited state. An electron from a higher shell drops into the vacancy, and the energy difference can leave as a photon.

The inner electrons sit close to the nucleus, where they see almost its full charge. For them the atom looks like hydrogen with a large nuclear charge. In hydrogen-like atoms the energies grow with the square of the charge, so the photon energy grows roughly as $Z^2$. The outer electrons, which make chemistry periodic, hardly matter. X-ray lines change smoothly from one element to the next.

The continuous part, called **bremsstrahlung**, is emitted when the incoming electrons are deflected in the electric field of the nuclei. If they were accelerated through a voltage $U$, no photon can have more than the energy $eU$ of one electron.

## Precise statement

Shells are named by letters: K for $n=1$, L for $n=2$, M for $n=3$. Because of the spin-orbit energy the L shell has three subshells, L$_1$ ($2s_{1/2}$), L$_2$ ($2p_{1/2}$) and L$_3$ ($2p_{3/2}$), and the M shell has five. In $2p_{3/2}$ the index $\tfrac32$ is the total angular momentum $j$ of the electron.

Let $E_\text{K}$ be the energy needed to remove a K electron from the atom, and $E_{\text{L}_3}$ and so on for the others. These are the **absorption edges**. An atom with a vacancy in K has energy $E_\text{K}$ above the neutral atom, and one with a vacancy in L$_3$ has $E_{\text{L}_3}$. When the vacancy moves from K to L$_3$, energy conservation gives a photon with

$$
h\nu = E_\text{K}-E_{\text{L}_3} .
$$

This is the K$\alpha_1$ line. Here $\nu$ is the frequency in hertz and $h$ is Planck's constant. The strongest lines are K$\alpha_1$ (K to L$_3$), K$\alpha_2$ (K to L$_2$), K$\beta$ (mainly K to M$_{2,3}$) and L$\alpha$ (L$_3$ to M$_{4,5}$). They obey the electric dipole rules $\Delta\ell = \pm1$ and $\Delta j = 0,\pm1$. The line from K to L$_1$, where $\ell = 0$ on both sides, is practically absent.

**Moseley's law** states that the frequency of a given line satisfies

$$
\sqrt\nu = a\,(Z-\sigma),
$$

with constants $a$ (in $\mathrm{Hz^{1/2}}$) and $\sigma$ (a pure number, the **screening constant**) that depend on the line but, approximately, not on the element. For K$\alpha$

$$
h\nu\approx\frac34\,hcR_\infty\,(Z-1)^2 = 10.20\unit{eV}\,(Z-1)^2,
$$

where $hcR_\infty = 13.606\unit{eV}$ is the Rydberg energy.

![Left: energy of a copper atom with a vacancy in the K, L or M shell, on a logarithmic scale, and the lines emitted when the vacancy moves outwards. Right: square root of the photon energy against atomic number. K alpha points (red circles) follow the solid line for screening constant 1 and rise above it for heavy elements; L alpha points (blue squares) follow the dashed line for screening constant 7.35.](../../../figures/atomic-molecular-optical-physics/many-electron-atoms/moseley-plot.svg)

## Where the law comes from

**One electron near the nucleus.** Use the potential energy of the [central field approximation](central-field-approximation.md). For an electron at small $r$, the charge farther out gives a constant, and the charge farther in reduces that of the nucleus. If the average number of electrons farther in is $s_n$, the potential energy is approximately

$$
V(r)\approx-\frac{(Z-s_n)e^2}{4\pi\varepsilon_0r}+C_n ,
$$

with $C_n>0$ the energy due to the outer charge. The levels are those of a hydrogen-like atom, shifted:

$$
E_n^\text{edge}\approx hcR_\infty\frac{(Z-s_n)^2}{n^2}-C_n .
$$

**Two electrons compared.** The outer shells are large compared with both the $n=1$ and the $n=2$ orbitals, so their contribution to $C_1$ and to $C_2$ is nearly equal and cancels in the difference. What is left depends on the innermost electrons. After a K electron is removed, one $1s$ electron remains. An L electron that is about to fall sees the nucleus screened by about one unit. Taking the same charge $Z-1$ for the initial and final orbital gives

$$
h\nu\approx hcR_\infty(Z-1)^2\left(\frac1{1^2}-\frac1{2^2}\right) = \frac34\,hcR_\infty(Z-1)^2 .
$$

Taking the square root gives Moseley's law with $a = \sqrt{3cR_\infty/4}$. This argument explains the slope well. It explains the value $\sigma\approx1$ only roughly, because it ignores the mutual screening of the L electrons and the rearrangement of the other electrons. In practice $\sigma$ is fitted.

**The outer electrons do matter for one edge alone.** For copper $E_\text{K} = 8979\unit{eV}$. Written as $hcR_\infty(Z-s)^2$, this gives $s = 3.3$. In the same way $E_{\text{L}_3} = 932.7\unit{eV}$ gives $s = 12.4$. These large numbers contain the shift $C_n$. In the difference it mostly drops out.

## Worked example: reading an atomic number

**Copper.** For $Z = 29$ the law predicts $10.204\times28^2 = 8000\unit{eV}$. The measured K$\alpha_1$ energy is $8979.0-932.7 = 8046\unit{eV}$, only $0.6\,\%$ higher. The wavelength is $hc/8046\unit{eV} = 0.1541\unit{nm}$, comparable to the distance between atoms in a crystal.

**An unknown sample.** A line is found at $6.40\unit{keV}$ and is assumed to be K$\alpha$. Then $Z = 1+\sqrt{6400/10.204} = 26.04$: the element is iron.

**Cobalt and nickel.** The atomic weight of cobalt ($58.93$) is larger than that of nickel ($58.69$), which would put nickel first. The K$\alpha_1$ energies are $6931\unit{eV}$ for cobalt and $7480\unit{eV}$ for nickel. The law gives $6898$ and $7439\unit{eV}$ for $Z = 27$ and $28$. Cobalt comes first. Moseley's measurements of 1913 and 1914 supported the idea, proposed by Antonius van den Broek, that the place of an element is fixed by an integer, the charge of its nucleus, and not by its weight.

**How constant is $\sigma$?** Solve $h\nu = \tfrac34hcR_\infty(Z-\sigma)^2$ for $\sigma$ with measured K$\alpha_1$ energies:

| Element | $Z$ | K$\alpha_1$ (eV) | $\tfrac34hcR_\infty(Z-1)^2$ (eV) | $\sigma$ |
|---|---|---|---|---|
| Al | 13 | 1486.5 | 1469 | 0.93 |
| Fe | 26 | 6405 | 6378 | 0.95 |
| Cu | 29 | 8046 | 8000 | 0.92 |
| Ag | 47 | 22163 | 21592 | 0.40 |
| Pb | 82 | 74970 | 66950 | $-3.7$ |

Up to about $Z = 30$ the value is close to $1$. For lead it is negative, which cannot mean screening. The reason is relativity.

## Checks

- **Relativistic correction.** To first order, [fine structure](../one-electron-atoms/fine-structure.md) with nuclear charge $Z' = Z-1$ changes $\tfrac34$ into $\tfrac34+\tfrac{15}{64}\alpha^2Z'^2$ for K$\alpha_1$, where $\alpha\approx1/137$ is the fine-structure constant. For lead this raises $66950$ to $74260\unit{eV}$, within $1\,\%$ of the measurement. The agreement is partly luck: the exact relativistic formula with the same $Z'$ gives $75996\unit{eV}$, $1.4\,\%$ too high.
- **The K$\alpha$ doublet.** The formula for the $2p$ splitting, $\tfrac1{16}\alpha^2hcR_\infty Z'^4$, equals the $19.6\unit{eV}$ between L$_2$ and L$_3$ of copper for $Z' = 25.6$, a plausible effective charge for a $2p$ electron. In lead the splitting is $2165\unit{eV}$.
- **Intensities.** L$_3$ holds four electrons and L$_2$ two, so K$\alpha_1$ should be about twice as strong as K$\alpha_2$. The tabulated ratio for copper is $1.96$.
- **L lines.** For L$\alpha$ the factor is $\tfrac14-\tfrac19 = \tfrac5{36}$. A straight-line fit of $\sqrt{h\nu}$ from silver to gold has a slope within $0.01\,\%$ of $\sqrt{5hcR_\infty/36}$, and gives $\sigma = 7.35$. The closeness of the slope is partly accidental, since relativity is left out. The screening is stronger than for K$\alpha$ because the K electrons and the other L electrons are inside or near the orbitals involved.
- **Dimensions.** $cR_\infty$ is a frequency, so $a$ has units $\mathrm{Hz^{1/2}}$.

## Common mistakes and limits

- **Exciting with the energy of the line.** To produce K$\alpha$ of copper one must first make a K vacancy. This takes $8979\unit{eV}$, more than the $8046\unit{eV}$ of the photon.
- **Expecting K$\alpha$ in absorption.** In a normal atom the L shell is full, so a $1s$ electron cannot go there. Absorption starts at the edge, or slightly below it with transitions to empty outer orbitals.
- **Taking $\sigma$ as a count of electrons.** It is a fitted number that contains screening, rearrangement and relativity.
- **Assuming that each vacancy gives an X-ray.** In copper only $44\,\%$ of the K vacancies do. The others decay by ejecting an electron, the *Auger effect*, which dominates in light elements.
- **Using the law for outer electrons.** Optical spectra depend on the last few electrons and do not follow it. For very light elements the L shell itself is the outer shell, and K$\alpha$ shifts slightly with the chemical bond.

## Connections

The page applies the [central field approximation](central-field-approximation.md) to the region where the effective charge is close to $Z$. The non-radiative decay of the same vacancies is the *Auger effect*. The integer $Z$ measured here orders the *periodic table*. The dipole rules used above are derived in *electric dipole transitions* and *selection rules*.
