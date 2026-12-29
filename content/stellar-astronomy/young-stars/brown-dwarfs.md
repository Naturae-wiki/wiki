---
id: stellar-astronomy/young-stars/brown-dwarfs
title: Brown dwarfs
summary: Objects too light to sustain hydrogen fusion. Why electron degeneracy stops their contraction before the core gets hot enough, where the mass limits lie, how they cool through the L, T and Y classes, and how they are found and told apart from stars and planets.
prerequisites: [stellar-astronomy/young-stars/pre-main-sequence-evolution, stellar-astronomy/spectra-and-classification/spectral-types-l-t-and-y]
tags: [astrophysics, stars, brown-dwarfs, star-formation]
aliases: [nane brune, stelle mancate]
references:
  - title: "The Spectra of Stars (and Brown Dwarfs), Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59892/index.cnxml
    license: CC-BY-4.0
    note: Checked the 0.075 solar-mass hydrogen limit, the 13 Jupiter-mass deuterium limit, radii near Jupiter's, cooling through L, T and Y, first discovery in 1988 and WISE 0855-0714.
  - title: "New constraints on the minimum mass for thermonuclear lithium burning in brown dwarfs"
    author: Martín, Lodieu, del Burgo
    url: https://arxiv.org/abs/2110.11982
    license: CC-BY-4.0
    note: Checked the lithium test, a sharp mass boundary below the substellar limit separates brown dwarfs that burn lithium from lighter ones that keep it.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A brown dwarf forms like a star, from a collapsing cloud fragment, and for its first few million years it looks like one: it contracts, heats up inside and shines from the energy that contraction releases. What it never does is reach a steady state in which hydrogen fusion pays for all the light it radiates. The reason is a quantum effect. As a low-mass ball of gas shrinks, its electrons are packed so tightly that their degeneracy pressure takes over from thermal pressure, and contraction stops before the centre is hot enough to fuse hydrogen at the required rate. From then on the object simply cools, getting fainter and redder for ever. Brown dwarfs fill the gap between the lightest stars and the heaviest planets, and their cooling makes them drift through the spectral classes L, T and Y.

## What counts as a brown dwarf

OpenStax *Astronomy 2e* defines a star as an object that at some point in its life draws all of its energy from fusing hydrogen into helium. Objects below about $0.075\,M_\odot$, roughly 80 Jupiter masses, never get hot enough in the core to do that; these are the brown dwarfs. Their lower boundary is set, by the convention the International Astronomical Union uses, at the mass where deuterium can fuse, about $13\,M_\mathrm{J}$ or $0.012\,M_\odot$. Deuterium burns at a lower temperature than ordinary hydrogen, but it is rare, so the supply runs out early and the burning is a brief episode rather than a power source. Below $13\,M_\mathrm{J}$ an object is usually called a planet, although the boundary is a convention and objects of a few Jupiter masses that formed alone in a cloud blur it.

A useful picture is a three-way split by energy source. Stars settle on the main sequence with fusion balancing their losses. Brown dwarfs burn deuterium briefly, and perhaps a little lithium in the heaviest ones, but run mainly on stored heat. Planets below the deuterium limit fuse nothing at all.

## Why contraction stops: degeneracy against gravity

The [pre-main-sequence](pre-main-sequence-evolution.md) contraction of a young object is governed by the virial theorem: as the radius $R$ falls, half of the gravitational energy released goes into heating the interior, so the central temperature rises roughly as $k_BT_c \sim GMm_p/R$, with $M$ the mass and $m_p$ the proton mass. For a star this continues until fusion takes over. But the electrons are fermions, and squeezing them raises their kinetic energy whatever the temperature, as described for the [degenerate Fermi gas](../../statistical-mechanics/quantum-statistics/degenerate-fermi-gas.md). The Fermi energy of electrons at number density $n_e$ is of order $\hbar^2 n_e^{2/3}/m_e$, and that energy is not available as heat. A crude energy budget per particle is then

$$
k_BT_c \approx \frac{GMm_p}{R} - \frac{\hbar^2}{m_e}\,n_e^{2/3}, \qquad n_e \approx \frac{M}{m_pR^3},
$$

where the density estimate counts one electron per proton mass of material and ignores all numerical factors. Writing $x = 1/R$, the right-hand side is $ax - bx^2$ with $a = GMm_p$ and $b = \hbar^2(M/m_p)^{2/3}/m_e$. It is a downward parabola in $x$: at first heating wins, then the degeneracy term grows faster. Setting the derivative $a - 2bx$ to zero gives the radius of maximum temperature, $R_\ast = 2b/a$, and the maximum itself

$$
k_BT_\text{max} = \frac{a^2}{4b} = \frac{G^2 m_e\, m_p^{8/3}}{4\hbar^2}\,M^{4/3}.
$$

Dimensionally, $G^2m_em_p^{8/3}M^{4/3}/\hbar^2$ has units of $(\mathrm{J\,m})^2\,\mathrm{kg}/(\mathrm{J^2\,s^2})$, which reduces to joules, so the expression is an energy as it should be. The key result is the scaling $T_\text{max}\propto M^{4/3}$: every mass has a ceiling on its central temperature, and lighter objects have lower ceilings. If the ceiling lies below what hydrogen fusion needs, the object becomes a brown dwarf.

![Central temperature of three contracting objects, of 10, 20 and 40 Jupiter masses, plotted against radius as they shrink from left to right in the crude model of the text. Each curve rises, peaks and falls as electron degeneracy takes over; only the curves of the heavier objects climb above the dash-dotted line at 3 million kelvin.](../../../figures/stellar-astronomy/young-stars/brown-dwarf-central-temperature.svg)

## A worked estimate of the limit

Suppose, for illustration, that steady hydrogen fusion needs a central temperature of about $3\times10^6\unit{K}$. Inverting the formula,

$$
M = \left(\frac{4\hbar^2 k_BT}{G^2m_e m_p^{8/3}}\right)^{3/4}.
$$

```python
G, mp, me, hb, k = 6.674e-11, 1.673e-27, 9.109e-31, 1.0546e-34, 1.381e-23
Msun, MJ, RJ = 1.989e30, 1.898e27, 7.149e7
T = 3e6
M = (4 * hb**2 * k * T / (G**2 * me * mp**(8/3)))**0.75
a, b = G * M * mp, hb**2 * (M / mp)**(2/3) / me
print(f"M = {M/Msun:.3f} Msun = {M/MJ:.0f} MJ, radius at maximum = {2*b/a/RJ:.2f} RJ")
```

```output
M = 0.018 Msun = 19 MJ, radius at maximum = 0.66 RJ
```

The crude model gives about $0.02\,M_\odot$, a factor of four below the value of $0.075\,M_\odot$ that detailed models produce. The gap is no surprise: every numerical factor in the density, the Fermi energy and the virial temperature was dropped, and fusion must not merely start but balance the luminosity. Because $M\propto T^{3/4}$ and the result depends on powers of the dropped factors, modest errors in each multiply up. What the estimate does get right is the order of magnitude, the reason a limit exists, and the radius: the object stops at a size comparable to Jupiter. That matches the observation reported in OpenStax that brown dwarfs from about 13 to 80 Jupiter masses all have roughly Jupiter's radius.

## Checks and limiting cases

The near-constant radius is itself a check. For a fully degenerate body, pressure balance gives $R\propto M^{-1/3}$, so adding mass makes it slightly smaller, not larger, unlike stars on the main sequence. Across the brown dwarf range, a factor of six in mass, this predicts a change in radius of only $6^{-1/3}\approx0.55$, and the thermal pressure that remains in young objects partly offsets it. At much lower masses, the electrostatic forces between ions and electrons become as important as degeneracy and $R$ grows with $M$, as it does for ordinary solid and liquid bodies. Between the two regimes the radius passes through a broad maximum, which is why cold bodies across a wide range of masses all have similar sizes.

In the opposite limit, a large mass, the ceiling $T_\text{max}$ climbs well above the fusion threshold and degeneracy never becomes important before ignition; the object becomes an ordinary main-sequence star.

## Cooling and atmospheres

With no steady energy source, a brown dwarf's luminosity and effective temperature fall throughout its life. OpenStax notes that young brown dwarfs have spectra like late M stars, from about M6.5 onwards, and over a billion years or more they cool through L (about $2400$ to $1300\unit{K}$), T ($1300$ to $700\unit{K}$) and Y. The atmospheric changes behind those classes, dust clouds in L dwarfs, methane in T dwarfs and ammonia in Y dwarfs, are described on [spectral types L, T and Y](../spectra-and-classification/spectral-types-l-t-and-y.md). The coldest known example cited there, WISE 0855-0714, is at about $250\unit{K}$.

The cooling has an awkward consequence: a spectral type does not fix a mass. A young brown dwarf and an old very-low-mass star can share a late M or early L spectrum, so an independent mass, from a binary orbit, or an age, from membership in a young cluster, is needed to decide which an object is. Lithium offers another test. Stars near the hydrogen limit are fully convective and mix their lithium down to the hot centre and destroy it once the core is warm enough, while the lightest brown dwarfs never get that hot, so a strong lithium line in an object of a given temperature points towards a brown dwarf.

## Finding them

Brown dwarfs are faint and emit mostly in the infrared, so their discovery waited for large telescopes and sensitive infrared detectors. OpenStax dates the first discovery to 1988, with thousands known since. Wide-field infrared surveys find isolated ones by their extreme colours; deep imaging of young clusters finds free-floating ones while they are still relatively warm; and companions are found next to nearby stars, where the host provides a distance and an age.

## Common misconceptions

Brown dwarfs are not brown; at L temperatures they would look a dull deep red, and the coolest emit very little visible light at all. Nor are they failed stars in the sense of having started fusion and stopped: they do fuse deuterium, but never hydrogen at a rate that balances their luminosity. The boundary with planets is a definition by mass, not by formation, so a $15\,M_\mathrm{J}$ companion formed in a disc counts as a brown dwarf by the deuterium rule, while some astronomers prefer a definition based on how the object formed. Finally, the hydrogen limit is not a single fixed number: it shifts slightly with chemical composition.

## Place in the wiki

This page continues the [pre-main-sequence evolution](pre-main-sequence-evolution.md) of the lowest-mass objects and relies on the [degenerate Fermi gas](../../statistical-mechanics/quantum-statistics/degenerate-fermi-gas.md), the same physics that supports [white dwarfs](../../astrophysics/compact-objects/white-dwarfs.md) at much higher densities. Their spectra are classified on [spectral types L, T and Y](../spectra-and-classification/spectral-types-l-t-and-y.md), and their numbers relative to stars are part of the [initial mass function](../clusters-and-populations/initial-mass-function.md). Their siblings of slightly higher mass are the young stars described on *T Tauri stars*.
