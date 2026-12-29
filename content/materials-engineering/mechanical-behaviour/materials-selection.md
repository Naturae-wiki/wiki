---
id: materials-engineering/mechanical-behaviour/materials-selection
title: "Materials selection"
summary: "Material indices and property charts that pick the lightest, cheapest or stiffest material for a function."
prerequisites: [materials-engineering/mechanical-behaviour/classes-of-engineering-materials, materials-engineering/mechanical-behaviour/tensile-test]
tags: [materials-selection, material-index, ashby-chart, lightweight-design]
aliases: ["selezione dei materiali", "indici di merito dei materiali", "diagrammi di Ashby"]
references:
  - title: "Material selection"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Material_selection"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: charts plot two properties on logarithmic scales, a higher performance index is better by convention, tension and bending have different indices, value of saved mass depends on use."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Which is better for a light structure, steel or aluminium? Asked like this, the question has no answer. For a rod that is pulled, the two are practically equal. For a beam that is bent, an aluminium one can weigh about 60% as much. The best material depends on what the part *does*. **Materials selection** turns that function into a formula and extracts from it one combination of properties, the **material index**. The material with the largest index makes the best part, whatever its size and load. The picture to keep in mind is a chart of all materials with a straight line moving across it: the last materials it touches are the winners.

## From function to index

Before calculating, state four things.

- **Function:** what the part does, such as carrying tension or bending.
- **Constraints:** what must be satisfied, such as a given length and stiffness.
- **Objective:** what should be as small or as large as possible, such as mass or cost.
- **Free variables:** what the designer may still choose, usually the size of the section and the material.

Write an equation for the objective, use the constraint to eliminate the free dimension, and collect what remains. Often the result separates into

$$
m = f(\text{load, geometry})\cdot\frac1M ,
$$

where $m$ is the mass in $\mathrm{kg}$ and $M$ contains only material properties. $M$ is the index. Ranking the materials then needs no knowledge of $f$.

## Three stiff, light parts

Let $E$ be [Young's modulus](../../continuum-mechanics/stress-and-constitutive-laws/elastic-moduli.md) in $\mathrm{Pa}$ and $\rho$ the density in $\mathrm{kg/m^3}$. Each part has length $L$ and required stiffness $k$, force divided by displacement, in $\mathrm{N/m}$.

**Tie.** For a rod in tension of cross-section $A$, $k=EA/L$, so $A=kL/E$ and

$$
m = \rho AL = kL^2\,\frac{\rho}{E}, \qquad M_1=\frac E\rho .
$$

This is the specific modulus found in [classes of engineering materials](classes-of-engineering-materials.md).

**Beam.** Take a square section of side $b$ that may grow in both directions. Its [second moment of area](../../structural-engineering/strength-of-materials/second-moment-of-area.md) is $I=b^4/12=A^2/12$. The [bending stiffness](../../structural-engineering/strength-of-materials/beam-deflections.md) is $k=C_1EI/L^3$, where $C_1$ depends on the supports; it is $48$ for a beam on two simple supports loaded at the centre. Solve for the area and insert it:

$$
A=\left(\frac{12kL^3}{C_1E}\right)^{1/2}, \qquad
m=\rho AL=\left(\frac{12k}{C_1}\right)^{1/2}L^{5/2}\,\frac{\rho}{E^{1/2}}, \qquad M_2=\frac{E^{1/2}}{\rho} .
$$

**Panel.** A flat plate has fixed width $w$ and free thickness $h$, so $I=wh^3/12$. Then $h=[12kL^3/(C_1Ew)]^{1/3}$ and

$$
m=\rho wLh=\left(\frac{12kw^2}{C_1}\right)^{1/3}L^2\,\frac{\rho}{E^{1/3}}, \qquad M_3=\frac{E^{1/3}}{\rho} .
$$

The exponent falls from $1$ to $\tfrac12$ to $\tfrac13$, so density counts more and more. The reason is geometric. A less dense material gives a thicker section at the same mass, and in bending the stiffness grows with the square of the area of the beam and with the cube of the thickness of the panel.

**Other constraints.** If the part must not yield, use the yield strength $\sigma_y$. A tie carrying a force $F$ needs $A=F/\sigma_y$, which gives $M=\sigma_y/\rho$. In a square beam the bending stress is $6M_b/b^3$ for a bending moment $M_b$, so $A=b^2\propto\sigma_y^{-2/3}$ and $M=\sigma_y^{2/3}/\rho$.

**Cost.** If the objective is the cost of the material, with a price $c$ per kilogram, replace $\rho$ by $c\rho$ in each index.

## Reading a property chart

Plot $E$ against $\rho$ with both axes logarithmic. Materials with the same index $M=E^{1/n}/\rho$ satisfy

$$
\log E = n\log\rho + n\log M .
$$

This is a straight line of slope $n$: $1$ for the tie, $2$ for the beam, $3$ for the panel. A larger $M$ moves the line up and to the left. Draw a line of the correct slope and slide it that way; the materials still above it are the candidates.

![Left: chart of Young's modulus against density with typical room-temperature values. The three lines pass through steel, with slopes 1, 2 and 3 for a tie, a beam and a panel; a material above a line gives a lighter part than steel. Right: mass of each part of equal stiffness, divided by the mass of the steel one.](../../../figures/materials-engineering/mechanical-behaviour/material-index-lines.svg)

## Worked example

A square beam on two supports has $L=1.0\unit{m}$ and must have $k=1.0\times10^5\unit{N/m}$ at its centre. The design load there is $F=1000\unit{N}$, which gives a deflection of $10\unit{mm}$. For steel,

$$
b=\left(\frac{kL^3}{4E}\right)^{1/4}=\left(\frac{1.0\times10^5}{4\cdot2.1\times10^{11}}\right)^{1/4}=18.6\unit{mm}, \qquad m=7850\cdot1.0\cdot b^2=2.71\unit{kg} .
$$

The largest bending moment is $FL/4$, so the largest [stress](../../structural-engineering/strength-of-materials/stresses-in-beams.md) is $\sigma=6(FL/4)/b^3=1.5FL/b^3$. The allowable stresses below are illustrative.

| Material | $E$ (GPa) | $\rho$ ($\mathrm{Mg/m^3}$) | $E^{1/2}/\rho$ | $b$ (mm) | $m$ (kg) | $\sigma$ (MPa) | allowable (MPa) |
|---|---|---|---|---|---|---|---|
| Steel | 210 | 7.85 | 1.85 | 18.6 | 2.71 | 234 | 350 |
| Titanium alloy | 114 | 4.43 | 2.41 | 21.6 | 2.07 | 148 | 830 |
| Aluminium alloy | 70 | 2.70 | 3.10 | 24.4 | 1.61 | 103 | 280 |
| Wood, along the grain | 12 | 0.60 | 5.77 | 38.0 | 0.87 | 27 | 40 |
| Carbon-epoxy, along the fibres | 139 | 1.56 | 7.56 | 20.6 | 0.66 | 172 | 600 |

The index is in $\mathrm{GPa^{1/2}\,m^3/Mg}$. The product of $m$ and the index is the same in every row, about $5.0$, as the theory requires.

**Reading the table.** Aluminium saves $40\%$ of the mass of steel. Wood, which would be the heaviest tie in this group, is the second lightest beam. As a panel it would beat even the carbon-epoxy.

**Second constraint.** All stresses are within the allowable values. If the load could reach $1600\unit{N}$, the steel beam would arrive at $374\unit{MPa}$ and the wooden one at $44\unit{MPa}$. Both would then need a larger section, fixed by strength rather than stiffness. In general, calculate the mass from each constraint and keep the larger one.

**Mass against cost.** Suppose, for illustration, that steel costs $1$ unit per kilogram and aluminium $3$. The beams cost $2.71$ and $4.84$ units, so aluminium saves $1.09\unit{kg}$ for $2.13$ units more. It is worth choosing if each kilogram saved is worth more than $1.95$ units. This *exchange value* depends on use: saved mass is worth far more in an aircraft than in a building.

## Checks

- **Dimensions.** In the beam formula $kL^5/E$ has the units $\mathrm{(N/m)\,m^5/(N/m^2)=m^6}$. Its square root is $\mathrm{m^3}$, and $\rho$ times a volume is a mass.
- **Limit.** If two materials have equal $E$, each index reduces to comparing densities.

## Common mistakes and limits

- **Using $E/\rho$ for everything.** It is right for tension. For bending it would rank aluminium level with steel.
- **Forgetting the assumption about shape.** The indices compare sections of the *same* shape. Tubes and I-beams are stiffer than a solid square of equal area, by a factor $\varphi=12I/A^2$, and the beam index becomes $(\varphi E)^{1/2}/\rho$. A steel section with $\varphi=2.8$ equals the solid aluminium square. How thin a wall can be made without local buckling differs between materials.
- **Forgetting space.** The wooden beam is twice as wide as the steel one. If the outer size is fixed, a high $E$ matters more than a low $\rho$.
- **Trusting one index.** Fracture toughness, [fatigue](fatigue-of-materials.md), corrosion, joining, temperature and recycling can exclude the winner. First remove the materials that fail a fixed limit, then rank the rest.
- **Reading a chart as data.** The values are typical. Final design needs the certified properties of the actual product, from tests such as the [tensile test](tensile-test.md).

The same method gives indices for springs, flywheels, columns and heat exchangers: only the function and the constraint change. The strong direction dependence of [fibre composites](../ceramics-polymers-composites/fibre-composites.md) needs special care, since the table assumes that all fibres lie along the beam.
