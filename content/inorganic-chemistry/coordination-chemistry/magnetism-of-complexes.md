---
id: inorganic-chemistry/coordination-chemistry/magnetism-of-complexes
title: "Magnetism of complexes"
summary: "Spin-only magnetic moments, counting unpaired electrons from measured susceptibilities, orbital contributions and spin crossover."
prerequisites: [inorganic-chemistry/coordination-chemistry/crystal-field-theory]
tags: [inorganic-chemistry, coordination-compounds, magnetic-moment, paramagnetism, unpaired-electrons, spin-crossover]
aliases: ["Proprietà magnetiche dei complessi", "Momento magnetico di solo spin", "Transizione di spin"]
references:
  - title: "Magnetochemistry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Magnetochemistry"
    license: "CC-BY-SA-4.0"
    note: "Ranges of measured moments and spin-only values of eight ions, quenching of the orbital moment, diamagnetic corrections, iron(III) dithiocarbamates."
  - title: "Spin crossover"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Spin_crossover"
    license: "CC-BY-SA-4.0"
    note: "First observation in 1931, definition of the transition temperature, share of spin entropy, effects of pressure and light, cooperativity and hysteresis."
  - title: "Chemistry 2e, Spectroscopic and Magnetic Properties of Coordination Compounds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68844/index.cnxml"
    license: "CC-BY-4.0"
    note: "Paramagnetic hexaaquairon(II) with four unpaired electrons and diamagnetic hexacyanidoferrate(II)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Hang a small tube of a powdered complex between the poles of a magnet and weigh it. With the field on, some samples become slightly heavier, pulled into the field; others slightly lighter, pushed out. This simple measurement reveals how many unpaired electrons each metal ion has, and so whether a complex is high spin or low spin.

An unpaired electron behaves as a tiny magnet. The field tends to line these magnets up, thermal motion shakes them out of line, and the balance leaves a small net magnetisation. In a pair of electrons the two spins cancel. Substances with unpaired electrons are **paramagnetic** and are drawn into a field. Substances with all electrons paired are **diamagnetic** and are weakly repelled, an effect of the motion of all electrons that is present in every substance.

## What is measured

The **molar susceptibility** $\chi_m$ is the magnetic moment that one mole of substance acquires per unit of applied field strength $H$. Its SI unit is $\mathrm{m^3/mol}$. It is positive for a paramagnet and negative for a diamagnet. Many tables still use the older unit $\mathrm{cm^3/mol}$ of the CGS system, where

$$
\chi_m(\mathrm{SI}) = 4\pi\times10^{-6}\,\chi_m(\mathrm{CGS}) .
$$

The paramagnetic part is found by removing the diamagnetism of all the atoms, which is estimated from tables: $\chi_\mathrm{para} = \chi_m - \chi_\mathrm{dia}$. As $\chi_\mathrm{dia}<0$, the correction always raises the value.

## From spin to susceptibility

Consider an ion with $n$ unpaired electrons, all parallel. Its total spin quantum number is $S = n/2$, and the component of the spin along the field can take the values $m = -S, -S+1, \dots, S$. The magnetic moment of level $m$ along the field is $-g\mu_\mathrm B m$. Here $\mu_\mathrm B = 9.274\times10^{-24}\unit{J/T}$ is the **Bohr magneton** and $g\approx2.00$ a number characteristic of the electron spin.

1. In a field $B$ the level has the energy $E_m = g\mu_\mathrm B B m$.
2. At temperature $T$ its population is proportional to $e^{-E_m/k_\mathrm BT}$, with $k_\mathrm B$ the Boltzmann constant. For $B=1\unit{T}$ and $T=298\unit{K}$ the ratio $\mu_\mathrm BB/k_\mathrm BT$ is only $0.0023$, so the exponential can be replaced by $1 - E_m/k_\mathrm BT$.
3. The mean moment along the field is then

$$
\langle\mu\rangle = \frac{\sum_m(-g\mu_\mathrm Bm)\left(1-\dfrac{g\mu_\mathrm BBm}{k_\mathrm BT}\right)}{\sum_m 1}
= \frac{g^2\mu_\mathrm B^2B}{k_\mathrm BT}\,\frac{\sum_m m^2}{2S+1},
$$

because $\sum_m m = 0$.

4. The sum of squares is $\sum_m m^2 = \tfrac13S(S+1)(2S+1)$.

For a mole of ions, with $B\approx\mu_0H$ and $\mu_0$ the magnetic constant,

$$
\chi_\mathrm{para} = \frac{N_\mathrm A\mu_0\,\mu_\mathrm B^2}{3k_\mathrm BT}\;g^2S(S+1) .
$$

The susceptibility falls as $1/T$. This is the **Curie law**. The factor $g^2S(S+1)$ is the square of a characteristic number, the **effective magnetic moment** in units of $\mu_\mathrm B$. With $g=2$ and $S=n/2$ it becomes the **spin-only formula**

$$
\frac{\mu_\text{eff}}{\mu_\mathrm B} = 2\sqrt{S(S+1)} = \sqrt{n(n+2)} .
$$

For $n=1$ to $5$ this gives $1.73$, $2.83$, $3.87$, $4.90$ and $5.92$. An experiment is read the other way round. Inserting the constants,

$$
\frac{\mu_\text{eff}}{\mu_\mathrm B} = 797.7\,\sqrt{\frac{\chi_\mathrm{para}\,T}{\mathrm{m^3\,K/mol}}},
$$

with $2.828$ in place of $797.7$ if $\chi$ is in $\mathrm{cm^3/mol}$ (CGS). The effective moment is a convenient way to state $\chi_\mathrm{para}T$. It is not the largest component of the moment along a field, which is $gS\mu_\mathrm B = n\mu_\mathrm B$.

## Worked example: how many unpaired electrons?

An octahedral iron(II) complex has molar mass $0.400\unit{kg/mol}$. At $298\unit{K}$ its susceptibility per kilogram is $3.50\times10^{-7}\unit{m^3/kg}$ (invented but realistic data), and the tabulated diamagnetism of its atoms sums to $-2.5\times10^{-9}\unit{m^3/mol}$.

$$
\chi_m = 3.50\times10^{-7}\times0.400 = 1.400\times10^{-7}\unit{m^3/mol}
$$

$$
\chi_\mathrm{para} = 1.400\times10^{-7}+0.025\times10^{-7} = 1.425\times10^{-7}\unit{m^3/mol}
$$

$$
\mu_\text{eff} = 797.7\sqrt{1.425\times10^{-7}\times298}\;\mu_\mathrm B = 5.20\,\mu_\mathrm B
$$

Solving $n(n+2) = 5.20^2$ gives $n = -1+\sqrt{1+27.0} = 4.3$. The number of electrons is a whole number, so $n=4$. Iron(II) is $\mathrm{d^6}$, for which [crystal field theory](crystal-field-theory.md) allows $t_{2g}^4e_g^2$ with four unpaired electrons or $t_{2g}^6$ with none. The complex is high spin. The excess over $4.90$ is not an error of measurement, as the next section shows.

## Orbital contributions

![Left: ranges of measured effective moments of eight ions against the number of unpaired electrons, with the spin-only curve dashed. Most ions lie on the curve or a little above; cobalt(II) and iron(II) lie clearly above it. Right: calculated effective moment of an iron(II) complex with spin crossover; it rises from zero at low temperature to the high-spin value of 4.90, passing at 200 K through the point where half of the ions are high spin.](../../../figures/inorganic-chemistry/coordination-chemistry/magnetic-moments-and-spin-crossover.svg)

A free ion has a second source of magnetism, the motion of electrons around the nucleus, described by the total orbital quantum number $L$. If it were fully active and independent of the spin, the moment would be $\sqrt{4S(S+1)+L(L+1)}\,\mu_\mathrm B$. For cobalt(II), with $S=\tfrac32$ and $L=3$, this gives $5.20$ instead of $3.87$. Measured moments of complexes are lower than such free-ion values, and often close to the spin-only one, because the ligands hinder the orbital motion. One says that the orbital moment is, partly or fully, **quenched**.

A picture helps to see when quenching is incomplete. An electron can circulate about an axis if a rotation about it turns its orbital into another one of *equal energy* that has room for it.

- In an octahedron, rotating $d_{xz}$ by $90^\circ$ about $z$ gives $d_{yz}$, of the same $t_{2g}$ set. If the set is unevenly occupied, circulation is possible.
- The two $e_g$ orbitals have different shapes, and no rotation turns one into the other. They contribute nothing by themselves.
- If $t_{2g}$ is half filled with parallel spins ($t_{2g}^3$) or full ($t_{2g}^6$), there is no room for circulation.

So quenching is essentially complete for $\mathrm{d^3}$, for high-spin $\mathrm{d^5}$, for low-spin $\mathrm{d^6}$, and, to a first approximation, for $\mathrm{d^8}$ and $\mathrm{d^9}$. High-spin $\mathrm{d^6}$ ($t_{2g}^4e_g^2$) and $\mathrm{d^7}$ ($t_{2g}^5e_g^2$) keep part of the orbital moment. The measured ranges agree: chromium(III) $3.70$–$3.90$ and manganese(II) $5.65$–$6.10$, near $3.87$ and $5.92$; iron(II) $5.1$–$5.7$ and cobalt(II) $4.3$–$5.0$, above $4.90$ and $3.87$. The smaller excess of nickel(II), $2.8$–$3.5$, comes from spin-orbit coupling, which mixes in some character of excited states.

The rule is not perfect. Titanium(III), $t_{2g}^1$, should show an orbital part, yet the value quoted for it is just the spin-only $1.73$. Distortion of the octahedron and spin-orbit coupling can hide the effect.

## Spin crossover

When $\Delta_o$ and the pairing energy $P$ are nearly equal, the high-spin (HS) and low-spin (LS) states have similar energies, and temperature can tip the balance. This is **spin crossover**, first observed in 1931 in iron(III) compounds. The low-spin state has the lower enthalpy, with electrons in $t_{2g}$ and short, strong bonds. The high-spin state has the higher entropy: more spin orientations, and longer, softer bonds whose vibrations have more accessible levels.

Treat the two states as an equilibrium $\mathrm{LS\rightleftharpoons HS}$ with enthalpy $\Delta H$ and entropy $\Delta S$, both positive. If $x$ is the high-spin fraction,

$$
\frac{x}{1-x} = \exp\!\left(-\frac{\Delta H}{RT}+\frac{\Delta S}{R}\right), \qquad T_{1/2} = \frac{\Delta H}{\Delta S},
$$

where $T_{1/2}$ is the temperature at which $x=\tfrac12$. Susceptibilities of a mixture add in proportion to the fractions, so the *squares* of the moments average. For iron(II), where low spin contributes nothing, $\mu_\text{eff} = \sqrt{24\,x}\,\mu_\mathrm B$.

**Example.** Take $\Delta H=12\unit{kJ/mol}$ and $\Delta S = 60\unit{J/(mol\,K)}$, values of typical size. Then $T_{1/2}=200\unit{K}$. At $150\unit{K}$ the fraction is $x=0.08$ and the moment $1.4\,\mu_\mathrm B$; at $300\unit{K}$ it is $0.92$ and $4.7\,\mu_\mathrm B$. The spin part of the entropy is $R\ln5 = 13.4\unit{J/(mol\,K)}$, since the high-spin state has $2S+1=5$ orientations and the low-spin state one. This is only about a fifth of the total; most of the rest comes from the vibrations.

The high-spin ion is larger, so pressure favours low spin. In solids the change can be much sharper than in the model, and can differ between heating and cooling (hysteresis), because each ion that expands pushes on its neighbours.

## Checks

- **No unpaired electrons.** For $n=0$ the formula gives zero, and only diamagnetism is left, as in $\mathrm{[Fe(CN)_6]^{4-}}$.
- **Dimensions.** $N_\mathrm A\mu_0\mu_\mathrm B^2/k_\mathrm B$ has units $\mathrm{mol^{-1}\,(T\,m/A)\,(J/T)^2\,(K/J)}$. With $1\unit{J}=1\unit{A\,m^2\,T}$ this is $\mathrm{m^3\,K/mol}$, and dividing by $T$ leaves $\mathrm{m^3/mol}$.

## Common mistakes and limits

- **Adding moments of single electrons.** Five unpaired electrons give $5.92\,\mu_\mathrm B$, not $5\times1.73=8.66\,\mu_\mathrm B$.
- **Reading a moment that varies with temperature as an odd number of electrons.** A value between two spin-only values may indicate a mixture of states. Measure at several temperatures.
- **Ignoring neighbours.** The Curie law assumes independent ions. When metal ions are joined by bridging ligands their spins interact, and the moment per ion can be much lower than expected at room temperature.
- **Using the formula for lanthanides.** Their 4f electrons are shielded from the ligands, and the orbital moment survives. Gadolinium(III) has $L=0$ and does follow the formula.
- **Low temperature or strong field.** When $\mu_\mathrm BB$ is comparable with $k_\mathrm BT$ the linear step of the derivation fails and the magnetisation saturates.

## Connections

This page tests the high-spin and low-spin configurations of [crystal field theory](crystal-field-theory.md) by experiment. *Colour and electronic spectra of complexes* gives the independent measurement of $\Delta_o$. The Curie law is derived in full, with saturation, in *Paramagnetism* in condensed matter physics, and coupled spins lead to *ferromagnetism*. In *Metals in biology* the same change of spin state accompanies the binding of oxygen to the iron of haemoglobin.
