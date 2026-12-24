---
id: analytical-chemistry/spectroscopic-analysis/mass-spectrometry
title: "Mass spectrometry"
summary: "Ionising molecules and sorting ions by mass-to-charge ratio, isotope patterns, exact mass, fragmentation and the main types of analyser."
prerequisites: [general-chemistry/atoms-and-amounts/relative-atomic-mass, general-chemistry/atoms-and-amounts/empirical-and-molecular-formulas]
tags: [mass-spectrometry, isotope-pattern, exact-mass, fragmentation, ionisation, structure-determination]
aliases: ["Spettrometria di massa", "Rapporto massa/carica", "Picco molecolare"]
references:
  - title: "Mass spectrometry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Mass_spectrometry"
    license: "CC-BY-SA-4.0"
    note: "Ion sources (70 eV electrons, electrospray, MALDI), analysers and their typical resolution, tandem MS, isomers that are hard to tell apart."
  - title: "Chemistry 2e, Atomic Structure and Symbolism"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68692/index.cnxml"
    license: "CC-BY-4.0"
    note: "Principle of the instrument: vaporisation, electron impact, deflection by mass and charge, detection."
  - title: "periodictable (Python package), module mass.py"
    author: "Paul Kienzle"
    url: "https://github.com/python-periodictable/periodictable"
    license: "public-domain"
    note: "Isotopic masses and abundances used for the exact masses and the isotope patterns."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
No balance can weigh one molecule by placing it on a pan. But a molecule that carries an electric charge can be pushed by a field, and how it responds depends on its mass: a light ion is easily accelerated or turned aside, a heavy one less so. A mass spectrometer uses this to sort ions and count them. Because it sees single molecules and not an average over a sample, it reveals things a balance hides, such as which isotopes each molecule contains.

Every instrument has three parts. An **ion source** turns molecules into gaseous ions, an **analyser** separates them, and a **detector** counts them. The path is kept in a high vacuum, so that ions do not collide with air on the way.

## What the spectrum shows

The **mass spectrum** is a graph of the number of ions against their **mass-to-charge ratio**, $m/z$. Here $m$ is the mass of the ion in unified atomic mass units and $z$ its number of elementary charges, so $m/z$ is used as a pure number. An ion of mass $m$ with two charges appears at half its mass.

The tallest line, the **base peak**, is set to $100\,\%$. The ion formed from the whole molecule by losing one electron is the **molecular ion**, $\mathrm{M^{+\bullet}}$; the dot marks its unpaired electron. It gives the molecular mass, and lines at lower $m/z$ are usually **fragments**.

## Making ions: hard and soft methods

- **Electron ionisation (EI).** Electrons of $70\unit{eV}$ strike the vapour of the sample. Organic molecules need only about $8$ to $15\unit{eV}$ to lose an electron, so the ion is left with excess energy and often breaks. The fragments are reproducible, and large libraries of such spectra serve to identify compounds. The substance must be volatile.
- **Electrospray (ESI).** A solution leaves a fine needle held at a few kilovolts. The charged droplets evaporate and release ions such as $[\mathrm{M+H}]^+$, or, for a large molecule, $[\mathrm{M}+n\mathrm{H}]^{n+}$ with many protons. Little breaks, so proteins survive.
- **MALDI.** The sample is embedded in a solid that absorbs ultraviolet light. A laser pulse vaporises both, and mostly singly charged ions form.

The last two are *soft* methods: they tell the mass, while EI tells more about the structure.

## Sorting ions: time of flight

The simplest analyser makes the principle clear. An ion of mass $m$ and charge $ze$, initially at rest, crosses a voltage $U$ and gains the kinetic energy

$$
zeU = \tfrac12 mv^2 \quad\Rightarrow\quad v = \sqrt{\frac{2zeU}{m}}
$$

It then drifts at constant speed through a tube of length $L$ without fields. The time needed is

$$
t = \frac Lv = L\sqrt{\frac{m}{2zeU}}
$$

so $t$ grows as $\sqrt{m/z}$. For $L = 1.00\unit{m}$, $U = 20.0\unit{kV}$ and $m/z = 100$, the speed is $1.96\times10^5\unit{m/s}$ and the flight lasts $5.090\unit{\mu s}$. At $m/z = 101$ it lasts $5.116\unit{\mu s}$, a delay of $25\unit{ns}$. Between $1000$ and $1001$ the delay is only $8\unit{ns}$, which shows why heavier ions are harder to separate. *Units:* $\mathrm{kg/(C\,V)} = \mathrm{kg/J} = \mathrm{s^2/m^2}$, whose root times a length is a time.

![Top: ions of m/z 50, 100 and 200 leave the source together. When the lightest reaches the detector the others have covered 71 and 50 per cent of the distance. Bottom: computed isotope patterns. Naphthalene shows a tall line and a small one at M+1. Chlorobenzene has a line at M+2 one third as high, bromobenzene two lines almost equal, and dichlorobenzene lines at M, M+2 and M+4 in the ratio 100 to 64 to 10.](../../../figures/analytical-chemistry/spectroscopic-analysis/time-of-flight-and-isotope-patterns.svg)

## Other analysers

- **Magnetic sector.** In a field $B$ perpendicular to its velocity an ion follows a circle, with $zevB = mv^2/r$, so $r = mv/(zeB)$. Inserting $v$ from above gives $m/(ze) = B^2r^2/(2U)$. Scanning $B$ brings one $m/z$ after another onto a slit at fixed $r$.
- **Quadrupole.** Four parallel rods carry a constant and a rapidly alternating voltage. Only ions in a narrow window of $m/z$ have a stable path between them. The others swing out and are lost. It is cheap, compact and widely used, but usually separates only about one unit of mass.
- **Ion traps** hold ions in similar oscillating fields and eject them in order of $m/z$.
- **Orbitrap and ion cyclotron resonance.** Trapped ions circulate or oscillate, and the current they induce in nearby electrodes is recorded. A Fourier transform turns it into frequencies, which depend on $m/z$. Frequencies can be measured very precisely, so these instruments have the highest resolution.

The **resolving power** is $R = m/\Delta m$, where $\Delta m$ is the smallest difference that can be told apart at mass $m$, often taken as the width of a peak at half its height.

In **tandem mass spectrometry** (MS/MS) a first analyser selects one ion, collisions with a gas break it, and a second analyser sorts the pieces. A mixture can thus be studied one component at a time.

## Isotope patterns

A molecule with ten carbon atoms has ten chances to contain a $\mathrm{^{13}C}$. With an abundance $x = 1.06\,\%$ for this isotope, the probability of exactly $k$ of them among $n$ atoms is

$$
P(k) = \binom nk x^k(1-x)^{n-k}, \qquad \frac{P(1)}{P(0)} = \frac{nx}{1-x} = 0.0107\,n
$$

The line at M+1 therefore has about $1.07\,\%$ of the height of M for each carbon atom, a way to estimate their number: $10.7\,\%$ for naphthalene, $\mathrm{C_{10}H_8}$, and $10.8\,\%$ including the small share of deuterium.

Chlorine and bromine are unmistakable, because their second isotope is common and *two* units heavier (figure). The abundances of $\mathrm{^{35}Cl}$ and $\mathrm{^{37}Cl}$ are $0.758$ and $0.242$, so one chlorine atom gives a line at M+2 with $0.242/0.758 = 32\,\%$. For bromine the ratio is $0.4935/0.5065 = 97\,\%$ (in the figure bromobenzene shows $98$, because molecules with two $\mathrm{^{13}C}$ add a little). Two chlorine atoms give the terms of $(0.758+0.242)^2$:

$$
0.575 : 0.367 : 0.059 = 100 : 64 : 10
$$

For the same reason, the mass read on the M line is that of the molecule made of the lightest isotopes, which are the commonest for these elements. Chlorobenzene appears at $112$ and $114$, never at the average $112.56$ that one uses for weighing.

## Exact mass and formula

The mass of a nuclide is not a whole number, except for $\mathrm{^{12}C}$. As a result, molecules with the same nominal mass differ in the decimals: $\mathrm{CO}$ has $27.9949\unit{u}$, $\mathrm{N_2}$ $28.0061$ and $\mathrm{C_2H_4}$ $28.0313$.

**Example.** A liquid containing C, H and possibly O and N gives a molecular ion at $m/z = 100.0521$ with $z = 1$. Candidates, with the mass of one electron ($0.00055\unit{u}$) subtracted, are:

| Formula | Mass of the ion | Deviation of the measured value |
|---|---|---|
| $\mathrm{C_5H_8O_2}$ | $100.0519$ | $+2$ ppm |
| $\mathrm{C_4H_8N_2O}$ | $100.0631$ | $-110$ ppm |
| $\mathrm{C_6H_{12}O}$ | $100.0883$ | $-361$ ppm |
| $\mathrm{C_7H_{16}}$ | $100.1247$ | $-725$ ppm |

With an accuracy of a few parts per million only the first fits. If two of these compounds were present together, separating $\mathrm{C_5H_8O_2}$ from $\mathrm{C_4H_8N_2O}$ would need $R \approx 100.06/0.0112 = 8.9\times10^3$. The exact mass replaces the elemental analysis and the molar mass used for [molecular formulas](../../general-chemistry/atoms-and-amounts/empirical-and-molecular-formulas.md), with a tiny sample. It cannot distinguish isomers.

## Reading fragments

An ion with excess energy breaks preferentially where the pieces are relatively stable. Only the charged piece is seen; the other is inferred from the difference. For butan-2-one, $\mathrm{CH_3COCH_2CH_3}$, with M at $72$, a bond next to the C=O group breaks:

$$
\mathrm{[CH_3COC_2H_5]^{+\bullet} \rightarrow CH_3CO^+ + C_2H_5^{\bullet}} \qquad (m/z = 43)
$$

$$
\mathrm{[CH_3COC_2H_5]^{+\bullet} \rightarrow C_2H_5CO^+ + CH_3^{\bullet}} \qquad (m/z = 57)
$$

The acylium ions $\mathrm{RCO^+}$ are favoured because the oxygen shares the positive charge. The line at $43$ is stronger, since the ethyl radical is lost more easily than the methyl. Losses of $15$ (methyl), $18$ (water), $28$ (CO or ethene) and $29$ (ethyl or CHO) are frequent clues.

## Finding the charge of a large ion

A protein in electrospray gives a series of lines, each with one more proton than the next. Let two neighbours lie at $p_1 > p_2$ with charges $z$ and $z+1$, and let $m_\mathrm{p} = 1.0073$ be the mass of a proton. Then $p_1-m_\mathrm{p} = M/z$ and $p_2-m_\mathrm{p} = M/(z+1)$. Dividing one by the other and solving,

$$
z = \frac{p_2-m_\mathrm{p}}{p_1-p_2}
$$

For lines at $1431.007$ and $1301.007$, $z = 1300.000/130.000 = 10$ and $M = 10\times1430.000 = 14300\unit{u}$. When isotope lines are resolved their spacing $1/z$ gives the charge directly.

## Common mistakes and limits

- **Taking the highest line for the molecular ion.** In EI, M may be weak or absent. Conversely, M+1 and M+2 lie above it.
- **Using average atomic masses** to compute a line. Use the masses of the isotopes.
- **Reading $m/z$ as a mass** without checking the charge.
- **Forgetting the added ion.** In electrospray the line is often $[\mathrm{M+H}]^+$ or $[\mathrm{M+Na}]^+$, not $\mathrm{M}$.
- **Comparing heights as amounts.** Compounds are ionised with very different efficiency, so quantities need calibration, best with an isotopically labelled internal standard.
- **Expecting to tell isomers apart.** *Ortho*, *meta* and *para* isomers often give nearly the same spectrum.

## Connections

The page uses [relative atomic mass](../../general-chemistry/atoms-and-amounts/relative-atomic-mass.md) in reverse, from the pattern to the element. A spectrometer is often placed after a column, as in *gas chromatography* and *liquid chromatography*, so that each substance enters alone. *Structure determination from combined spectra* starts from the formula found here and adds infrared and NMR data, and *protein sequencing* reads the fragments of peptides.
