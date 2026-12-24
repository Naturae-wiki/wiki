---
id: nuclear-physics/nuclear-properties/semi-empirical-mass-formula
title: Semi-empirical mass formula
summary: Weizsacker formula for nuclear binding energy with volume, surface, Coulomb, asymmetry and pairing terms.
prerequisites:
  - nuclear-physics/nuclear-properties/nuclear-binding-energy
tags: [nuclear-physics, binding-energy, liquid-drop, beta-stability, asymmetry-energy]
aliases: [formula semiempirica di massa, formula di Weizsäcker, formula di Bethe-Weizsäcker]
references:
  - title: Semi-empirical mass formula
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Semi-empirical_mass_formula
    license: CC-BY-SA-4.0
    note: Checked the five terms, the coefficient set 15.8, 18.3, 0.714, 23.2, 12 MeV, the two pairing exponents, the Fermi-gas estimate being half the fitted value, and the history.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The binding energies of thousands of nuclei follow, to within about one per cent except for light nuclei, a formula with only five constants. The form of its terms comes from simple physics: a drop of nuclear matter, electric repulsion, and the exclusion principle. The values of the constants come from a fit to measured masses. That is why the formula is called *semi-empirical*. It tells which nuclei are stable, how much energy fission releases and roughly how far the chart of nuclei extends. What it gets wrong is as instructive as what it gets right, because the errors reveal the shells.

## The idea in words

Think of a nucleus as a small drop of an incompressible liquid. Three effects shape its energy.

- Every nucleon is bound to its nearest neighbours, which gives an energy proportional to the number of nucleons.
- Nucleons at the surface lack some neighbours, so a drop loses binding energy in proportion to its surface.
- The protons repel each other.

A liquid drop alone would prefer to consist of neutrons only, since these do not repel. Real nuclei do not, for two quantum reasons. Protons and neutrons fill separate sets of levels, so a large excess of one kind has to occupy high levels. And nucleons of the same kind gain energy by forming pairs.

## Precise statement

For a nucleus with $Z$ protons, $N$ neutrons and mass number $A = Z+N$, the [binding energy](nuclear-binding-energy.md) is approximately

$$
B(Z,A) = a_vA-a_sA^{2/3}-a_c\frac{Z(Z-1)}{A^{1/3}}-a_a\frac{(A-2Z)^2}A+\delta(Z,A),
$$

where $A-2Z = N-Z$ is the neutron excess and the **pairing term** is

$$
\delta = \begin{cases}+a_pA^{-1/2} & Z\text{ and }N\text{ both even}\\ 0 & A\text{ odd}\\ -a_pA^{-1/2} & Z\text{ and }N\text{ both odd.}\end{cases}
$$

The five terms are called volume, surface, Coulomb, asymmetry and pairing. This page uses a published least-squares set, in MeV:

| $a_v$ | $a_s$ | $a_c$ | $a_a$ | $a_p$ |
|---|---|---|---|---|
| $15.8$ | $18.3$ | $0.714$ | $23.2$ | $12$ |

Other sets differ by several per cent, because the terms partly compensate each other and because authors choose different nuclei. A direct fit made for this page, to the 269 naturally occurring nuclides with $A\ge20$, gives $15.77$, $18.18$, $0.717$, $22.6$ and $12.9$. This is the fit that the binding energy page quotes as $a_v\approx15.8$ and $a_s\approx18\unit{MeV}$. Coefficients must always be used as a set.

## Where the terms come from

**Volume, surface and Coulomb.** These were derived on the page on [binding energy](nuclear-binding-energy.md). In short, the radius $R = r_0A^{1/3}$ makes the volume proportional to $A$ and the surface to $A^{2/3}$. A sphere of charge $Ze$ has the energy $\tfrac35Z^2e^2/(4\pi\varepsilon_0R)$. That expression includes the repulsion of each proton with its own smeared charge. A single proton does not repel itself, so $Z^2$ is replaced by $Z(Z-1)$, twice the number of proton pairs. The fitted $a_c = 0.714\unit{MeV}$ corresponds to $r_0 = \tfrac35\times1.440/0.714 = 1.21\unit{fm}$, in agreement with the $1.2\unit{fm}$ from the sizes of nuclei, which gives $0.72\unit{MeV}$.

**Asymmetry.** Treat protons and neutrons as two gases of independent fermions in the same volume $\propto A$. At most two protons, with opposite spins, can share one state of motion, so the protons fill the lowest levels up to a maximum, the **Fermi energy**. The same holds for neutrons. The mean kinetic energy in such a gas is $\tfrac35$ of the Fermi energy, and the latter grows as the density to the power $\tfrac23$. Let $E_F$ be the Fermi energy when $N = Z = A/2$, and $x = (N-Z)/A$. Then $N = \tfrac A2(1+x)$, $Z = \tfrac A2(1-x)$, and the total kinetic energy is

$$
E_\text{kin} = \frac35E_F\cdot\frac A2\left[(1+x)^{5/3}+(1-x)^{5/3}\right].
$$

For small $x$, $(1\pm x)^{5/3}\approx1\pm\tfrac53x+\tfrac59x^2$. The linear terms cancel and

$$
E_\text{kin}\approx\frac35E_FA+\frac{E_F}3\,\frac{(N-Z)^2}A .
$$

The first part is absorbed in the volume term. The second has exactly the asymmetry form, with $a_a = E_F/3$. For $r_0 = 1.2\unit{fm}$ the Fermi energy is $33\unit{MeV}$, so $a_a\approx11\unit{MeV}$, about half the fitted value. The other half comes from the forces: the attraction between a proton and a neutron is stronger on average than between two like nucleons, which also favours $N = Z$.

**Pairing.** Two like nucleons in the same orbit with opposite spins overlap strongly and gain extra energy from the short-range attraction. If $N$ or $Z$ is odd, one nucleon has no partner. The dependence $A^{-1/2}$ is empirical. Older fits used $A^{-3/4}$, with a different coefficient.

![Left: binding energy per nucleon as the terms are added one after another, along the line of most stable nuclei; dots are measured values. Right: measured minus calculated binding energy for 269 natural nuclides. The differences are a few MeV and peak near the neutron numbers marked by dashed lines: 28, 50, 82 and 126](../../../figures/nuclear-physics/nuclear-properties/mass-formula-terms-and-residuals.svg)

## Worked example: from oxygen to uranium

All energies are in MeV. The measured values are computed from atomic masses.

| Nucleus | Volume | Surface | Coulomb | Asymmetry | Pairing | Sum | Measured |
|---|---|---|---|---|---|---|---|
| $^{16}\mathrm O$ | $252.8$ | $-116.2$ | $-15.9$ | $0$ | $+3.0$ | $123.7$ | $127.6$ |
| $^{56}\mathrm{Fe}$ | $884.8$ | $-267.9$ | $-121.3$ | $-6.6$ | $+1.6$ | $490.6$ | $492.3$ |
| $^{208}\mathrm{Pb}$ | $3286.4$ | $-642.4$ | $-800.4$ | $-215.9$ | $+0.8$ | $1628.5$ | $1636.4$ |
| $^{238}\mathrm U$ | $3760.4$ | $-702.8$ | $-964.6$ | $-284.2$ | $+0.8$ | $1809.5$ | $1801.7$ |

For iron the Coulomb term is $0.714\times26\times25/56^{1/3} = 0.714\times650/3.826 = 121.3$, and the asymmetry term is $23.2\times4^2/56 = 6.6$. The error is $0.3\%$. For the 269 nuclides of the figure the root-mean-square difference is $2.3\unit{MeV}$.

## The line of stability

Among nuclei with the same $A$, beta decay always goes towards smaller atomic mass, so the most stable is the one with the smallest. The mass is $Mc^2 = Z\,M(^1\mathrm H)c^2+(A-Z)\,m_nc^2-B$, where $M(^1\mathrm H)$ and $m_n$ are the masses of the hydrogen atom and of the neutron. Let $\Delta = [m_n-M(^1\mathrm H)]c^2 = 0.782\unit{MeV}$. For fixed odd $A$, the derivative with respect to $Z$ vanishes when

$$
-\Delta+a_c\frac{2Z-1}{A^{1/3}}-\frac{4a_a(A-2Z)}A = 0 ,
$$

and solving for $Z$,

$$
Z_\text{st} = \frac{4a_a+a_cA^{-1/3}+\Delta}{8a_a/A+2a_cA^{-1/3}}\approx\frac A2\,\frac1{1+\dfrac{a_c}{4a_a}A^{2/3}} .
$$

The approximation drops the two small terms in the numerator. Light nuclei prefer $Z\approx A/2$. As $A$ grows the Coulomb term pushes $Z$ below one half. For $A = 101$ the full formula gives $43.7$, and the stable nuclide is ruthenium-101 with $Z = 44$. For $A = 208$ it gives $82.7$; lead has $82$.

For even $A$ the pairing term splits the masses into two parabolas, one for even-even nuclei and a higher one for odd-odd nuclei, separated by $2a_pA^{-1/2}$. An odd-odd nucleus usually has an even-even neighbour with less mass, so very few odd-odd nuclei are stable. For the same reason one value of $A$ can have two or even three even-even nuclides that are stable, or that decay only by the extremely slow *double beta decay*.

## Why uranium-235 and not uranium-238

When a nucleus captures a slow neutron, the new nucleus is excited by the separation energy of that neutron. The formula gives $B(^{236}\mathrm U)-B(^{235}\mathrm U) = 6.9\unit{MeV}$ and $B(^{239}\mathrm U)-B(^{238}\mathrm U) = 5.0\unit{MeV}$. Measured values are $6.5$ and $4.8\unit{MeV}$. Most of the difference is pairing: in the first case the neutron completes a pair, in the second it does not. The extra energy is what allows slow neutrons to split uranium-235 easily, while uranium-238 needs fast ones.

## Checks

**Dimensions.** $A$, $Z$ and $N$ are pure numbers, so every coefficient is an energy.

**The maximum of $B/A$.** Among even-even nuclei the formula puts it at iron-58, with $8.78\unit{MeV}$ per nucleon. The measured maximum is nickel-62, with $8.79\unit{MeV}$. The curve is so flat there that errors of $0.01\unit{MeV}$ move the peak.

**Small $A$.** For helium-4 the formula gives $22.2\unit{MeV}$ against the measured $28.3$. Four nucleons are not a drop with an interior and a surface, and the approximation fails.

## Common mistakes and limits

- **Mixing coefficient sets**, or combining a set fitted with $Z(Z-1)$ or $A^{-1/2}$ with another form of the term.
- **Getting the sign of pairing wrong.** Even-even nuclei are *more* bound.
- **Taking the asymmetry term for a Coulomb effect.** It would exist without electric charge. The Coulomb force is what makes $N>Z$ in heavy nuclei; the asymmetry term limits the excess.
- **Expecting precision for small differences.** An error of $2\unit{MeV}$ is small compared with $B$, but not compared with decay energies.
- **Looking for magic numbers in the formula.** All its terms but pairing are smooth. In the figure lead-208, with $Z = 82$ and $N = 126$, is bound by $8\unit{MeV}$ more than calculated, a sign of closed shells. Deformation of nuclei far from closed shells is also left out.

## Connections

George Gamow proposed treating the nucleus as a drop around 1930, and Carl Friedrich von Weizsäcker wrote the mass formula in 1935. The page completes the argument begun with [nuclear binding energy](nuclear-binding-energy.md), and depends on the [size](nuclear-size.md) and [mass](nuclear-mass.md) of nuclei. The *Liquid drop model* lets the drop change shape, which leads to *Nuclear fission*. The *Nuclear shell model* and *Magic numbers* explain the residuals. With the gravitational energy added, the same terms give a first estimate of the structure of *neutron stars*.
