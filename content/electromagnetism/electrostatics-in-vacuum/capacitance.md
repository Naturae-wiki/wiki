---
id: electromagnetism/electrostatics-in-vacuum/capacitance
title: Capacitance
summary: The ratio of stored charge to potential difference for a conductor or pair of conductors.
prerequisites: [electromagnetism/electrostatics-in-vacuum/conductors-in-electrostatics]
tags: [electromagnetism, electrostatics, capacitance, capacitors, conductors]
aliases: [capacità elettrica, capacità di un condensatore, condensatore]
references:
  - title: Capacitance
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Capacitance
    license: CC-BY-SA-4.0
    note: Checked the definitions of self and mutual capacitance, the farad, the parallel-plate formula, the values for the Earth (710 microfarad) and a 20 cm sphere (22.24 pF), and stray capacitance.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Pour the same amount of water into a wide tank and into a narrow pipe: the level rises a little in the first and a lot in the second. Conductors differ in the same way. Put the same charge on two of them and one may rise by a volt, the other by a thousand. Capacitance measures the width of the tank: how much charge a conductor, or a pair of conductors, takes for each volt of potential.

The comparison has a limit worth stating at once. A tank can be full; a capacitance is not a maximum amount of charge but a ratio. How much charge can really be stored depends on the voltage the surroundings withstand before a spark jumps.

## Precise statement

**Isolated conductor.** A [conductor in equilibrium](conductors-in-electrostatics.md) has one potential $\phi$. With the zero of potential at infinity and a charge $Q$ on the conductor, far from everything else, its capacitance is

$$
C = \frac{Q}{\phi}
$$

**Pair of conductors.** Two conductors carrying opposite charges $+Q$ and $-Q$ form a **capacitor**. If $\Delta\phi = \phi_+ - \phi_-$ is the potential difference between them,

$$
C = \frac{Q}{\Delta\phi}
$$

Here $Q$ is the charge on the positive conductor, not the total, which is zero. An isolated conductor is the special case in which the second conductor is a very large sphere at infinity. Capacitance is positive, and its unit is the **farad**, $1\unit{F} = 1\unit{C/V}$. A farad is large: ordinary circuit components range from picofarads ($10^{-12}\unit{F}$) to microfarads and beyond.

## Why the ratio does not depend on the charge

The definition would be useless if $C$ changed with $Q$. It does not, because the equations of electrostatics are linear.

Suppose that with charges $\pm Q$ the field around the two conductors is $\vec E$. Multiply this field by a number $k$ at every point. The new field $k\vec E$ still has zero divergence in the empty space and zero circulation, and it is still perpendicular to the conductors. By [Gauss's law](gauss-law.md) it corresponds to charges $\pm kQ$. The [uniqueness theorem](../boundary-value-problems/uniqueness-theorems.md) for conductors of given charge says that there is only one such field, so $k\vec E$ *is* the field for charges $\pm kQ$. The potential difference is an integral of the field,

$$
\Delta\phi = \int_+^-\vec E\cdot\dd\vec\ell
$$

so it is multiplied by $k$ as well, and the ratio $Q/\Delta\phi$ is unchanged. In vacuum, capacitance depends only on the **geometry**: the shapes, sizes and positions of the conductors.

The same reasoning gives the recipe for computing it: put $\pm Q$ on the conductors, find the field, integrate it to get $\Delta\phi$, divide.

## Three geometries

**Parallel plates.** Two plates of area $A$ face each other at a distance $d$ much smaller than their width. The charge spreads almost uniformly over the inner faces, with density $\sigma = Q/A$, and the field between them is that at the surface of a conductor, $E = \sigma/\varepsilon_0$, uniform across the gap. Then $\Delta\phi = Ed = Qd/(\varepsilon_0A)$ and

$$
C = \frac{\varepsilon_0A}{d}
$$

with $\varepsilon_0 = 8.854\times10^{-12}\unit{F/m}$ (the farad per metre is the same unit as $\mathrm{C^2/(N\,m^2)}$). Bringing the plates closer raises $C$: the same charge produces the same field, but over a shorter path.

**Concentric spheres.** An inner sphere of radius $a$ carries $+Q$ and a shell of inner radius $b$ carries $-Q$. Between them $E = Q/(4\pi\varepsilon_0r^2)$, by Gauss's law, so

$$
\Delta\phi = \frac{Q}{4\pi\varepsilon_0}\int_a^b\frac{\dd r}{r^2} = \frac{Q}{4\pi\varepsilon_0}\left(\frac1a - \frac1b\right)\quad\Rightarrow\quad C = 4\pi\varepsilon_0\,\frac{ab}{b - a}
$$

Letting $b \to \infty$ leaves the capacitance of an **isolated sphere**:

$$
C = 4\pi\varepsilon_0\,a
$$

**Coaxial cylinders.** An inner wire of radius $a$ and an outer tube of inner radius $b$, both of length $\ell \gg b$, carry charges $\pm\lambda\ell$. Between them $E = \lambda/(2\pi\varepsilon_0r)$, so

$$
\Delta\phi = \frac{\lambda}{2\pi\varepsilon_0}\int_a^b\frac{\dd r}{r} = \frac{\lambda}{2\pi\varepsilon_0}\ln\frac ba\quad\Rightarrow\quad \frac C\ell = \frac{2\pi\varepsilon_0}{\ln(b/a)}
$$

![Left: exact field lines near the edge of a parallel-plate capacitor, drawn at equal steps along the middle of the gap; the field is uniform inside and bulges out at the edge. Right: capacitance of two concentric spheres against the gap d between them, in units of that of the isolated inner sphere. For a small gap it follows the parallel-plate formula (dashed), for a large gap it tends to the isolated sphere (dotted)](../../../figures/electromagnetism/electrostatics-in-vacuum/capacitor-edge-and-spheres.svg)

## Capacitors together

**In parallel**, two capacitors have the same potential difference, since their plates are joined in pairs. The charges add: $Q = C_1\Delta\phi + C_2\Delta\phi$, so

$$
C = C_1 + C_2
$$

**In series**, one after the other, the two inner plates and the wire between them form a single isolated conductor that was neutral at the start and stays neutral: if one end takes $-Q$ the other has $+Q$. Both capacitors carry the same charge, and the potential differences add: $\Delta\phi = Q/C_1 + Q/C_2$, so

$$
\frac1C = \frac1{C_1} + \frac1{C_2}
$$

The result is smaller than either: stacking two gaps is like widening one.

## Worked examples

**Two plates.** Square plates of side $10\unit{cm}$, $1.0\unit{mm}$ apart in vacuum:

$$
C = \frac{(8.854\times10^{-12}\unit{F/m})(1.0\times10^{-2}\unit{m^2})}{1.0\times10^{-3}\unit{m}} = 8.85\times10^{-11}\unit{F} = 88.5\unit{pF}
$$

At $100\unit{V}$ the charge is $8.85\unit{nC}$ and the field $1.0\times10^5\unit{V/m}$. To reach $1\unit{F}$ with the same gap would take an area of $1.1\times10^8\unit{m^2}$, a square more than $10\unit{km}$ on a side. Real components do better by rolling up large foils with very thin insulating layers.

**Spheres.** A metal sphere of radius $20\unit{cm}$, such as the top of a small Van de Graaff generator, has $C = 4\pi\varepsilon_0a = 22\unit{pF}$. The Earth, with $a = 6.37\times10^6\unit{m}$, has only $7.1\times10^{-4}\unit{F}$, or $710\unit{\mu F}$: less than some components that fit in a hand.

**A coaxial line.** With $a = 0.50\unit{mm}$ and $b = 2.5\unit{mm}$, $C/\ell = 2\pi\varepsilon_0/\ln5 = 35\unit{pF/m}$ in vacuum. Every metre of cable stores charge whether we want it or not; such *stray* capacitance matters in fast circuits.

**Series and parallel.** Take $C_1 = 2.0\unit{\mu F}$, $C_2 = 3.0\unit{\mu F}$ and a $12\unit{V}$ battery. In parallel $C = 5.0\unit{\mu F}$ and the battery supplies $60\unit{\mu C}$. In series $C = (2.0\times3.0)/(2.0 + 3.0)\unit{\mu F} = 1.2\unit{\mu F}$ and it supplies $14.4\unit{\mu C}$; the potential differences are $14.4/2.0 = 7.2\unit{V}$ and $14.4/3.0 = 4.8\unit{V}$, which add up to $12\unit{V}$. The *smaller* capacitance takes the larger share of the voltage.

## Checks

- **Dimensions.** Every formula is $\varepsilon_0$, in $\mathrm{F/m}$, times a length: $A/d$, $ab/(b - a)$, $\ell/\ln(b/a)$.
- **Spheres with a narrow gap.** Put $b = a + d$ with $d \ll a$. Then $ab \approx a^2$ and $C \approx 4\pi\varepsilon_0a^2/d = \varepsilon_0A/d$ with $A = 4\pi a^2$: the parallel-plate result.
- **Cylinders with a narrow gap.** $\ln(1 + d/a) \approx d/a$ gives $C \approx 2\pi\varepsilon_0a\ell/d = \varepsilon_0A/d$ again.
- **Nested spheres exactly.** Since $ab/(b - a) = a + a^2/(b - a)$, the capacitance of the sphere pair is the sum of the isolated-sphere and parallel-plate values, as the right panel shows.

## Common mistakes and limits

- **Saying that $C$ grows with the charge.** Doubling $Q$ doubles $\Delta\phi$; the ratio stays the same.
- **Using $2\sigma/\varepsilon_0$ or $\sigma/2\varepsilon_0$ between the plates.** Each sheet alone gives $\sigma/2\varepsilon_0$, and between the plates the two add up to $\sigma/\varepsilon_0$.
- **Swapping the rules for series and parallel** with those for resistors, where they are the other way round.
- **Changing the gap without asking what is held fixed.** With the battery connected $\Delta\phi$ is fixed and $Q$ changes; once it is disconnected $Q$ is fixed and $\Delta\phi$ changes.
- **Ignoring the edges.** The parallel-plate formula neglects the field that bulges out at the rim, which slightly increases $C$. The error is small when $d$ is much smaller than the width of the plates.
- **Applying one number to many conductors.** With three or more, each potential depends on every charge, and a whole matrix of coefficients is needed.

## Connections

Capacitance summarizes in one number the equilibrium of [conductors](conductors-in-electrostatics.md). Charging a capacitor takes work, computed on the page on *electrostatic energy*, where it leads to the idea of energy stored in the field. Filling the gap with an insulator raises $C$, as *dielectrics* explain. In circuits a capacitor discharging through a resistor sets a characteristic time, the subject of *RC and RL circuits*.
