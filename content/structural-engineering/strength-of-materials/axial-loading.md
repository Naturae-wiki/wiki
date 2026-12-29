---
id: structural-engineering/strength-of-materials/axial-loading
title: "Bars under axial load"
summary: "Stress, strain and elongation of rods, thermal stresses, and the load sharing of bars in parallel."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/linear-elasticity-and-hookes-law, mechanics/angular-momentum/static-equilibrium]
tags: [strength-of-materials, axial-load, thermal-stress, stiffness]
aliases: [sforzo normale, trazione e compressione semplice, sollecitazione assiale]
references:
  - title: "Young's modulus"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Young%27s_modulus"
    license: "CC-BY-SA-4.0"
    note: "Definition of E as tensile stress over extensional strain in the elastic range; values for steel (200 GPa) and aluminium (68 GPa)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Pull on a straight bar along its axis and it becomes slightly longer; push and it becomes slightly shorter. A tie rod, the hanger of a suspended floor and a short column all work this way. An elastic bar under axial load is a very stiff spring, and most of this page follows from that picture. Two questions matter: how hard is the material working, and how much does the bar change length? When several bars share a load, the two questions cannot be separated, because the stiffer bar takes the larger share.

## Stress, strain and elongation

Consider a straight bar of length $L$ (in $\mathrm{m}$) and cross-sectional area $A$ (in $\mathrm{m^2}$). Cut it in thought at a section and apply [static equilibrium](../../mechanics/angular-momentum/static-equilibrium.md) to one of the two pieces. The internal force that balances the external loads on that piece, directed along the axis, is the **axial force** $N$, in $\mathrm{N}$. It is positive in tension and negative in compression.

If the resultant acts through the centroid of the section, and the section is far enough from the ends and from holes, the stress is practically uniform. The **normal stress** is then

$$
\sigma = \frac NA ,
$$

usually given in $\mathrm{MPa}$, with $1\unit{MPa} = 1\unit{N/mm^2}$. The **strain** $\varepsilon$ is the change in length per unit length, a pure number. In the elastic range, [Hooke's law](../../continuum-mechanics/stress-and-constitutive-laws/linear-elasticity-and-hookes-law.md) for a bar free to contract sideways is $\sigma = E\varepsilon$, where $E$ is Young's modulus.

Now take a short slice of length $\dd x$. It lengthens by $\varepsilon\,\dd x = \sigma\,\dd x/E = N\,\dd x/(EA)$. Adding all the slices gives the elongation

$$
\delta = \int_0^L \frac{N(x)}{E\,A(x)}\,\dd x .
$$

This form allows a force or an area that varies slowly along the bar. When $N$, $E$ and $A$ are constant it becomes

$$
\delta = \frac{NL}{EA}, \qquad\text{or}\qquad N = k\,\delta \quad\text{with}\quad k = \frac{EA}{L} .
$$

The product $EA$, in $\mathrm{N}$, is the **axial rigidity**, and $k$, in $\mathrm{N/m}$, is the stiffness of the equivalent spring. The dimensions agree: $\mathrm{N\,m}$ divided by $\mathrm{(N/m^2)\,m^2}$ leaves metres.

**Example.** A steel tie rod has $L = 3.0\unit{m}$, diameter $20\unit{mm}$ and $E = 200\unit{GPa}$, and carries $N = 60\unit{kN}$. Its area is $A = \pi(20)^2/4 = 314\unit{mm^2}$, so

$$
\sigma = \frac{60\,000}{314} = 191\unit{MPa}, \qquad
\varepsilon = \frac{191}{200\,000} = 9.55\times10^{-4}, \qquad
\delta = 9.55\times10^{-4}\times3000 = 2.86\unit{mm} .
$$

The stress is large for a structural steel, yet the rod grows by less than one part in a thousand. This is why the original length and area can be used in the formulas.

**A varying force.** A bar of density $\rho$ hanging under its own weight carries, at height $x$ above the lower end, the weight of the part below: $N(x) = \rho gAx$. The integral gives $\delta = \rho gL^2/(2E)$. The area cancels, and the result is half of what the whole weight would produce if it hung from the lower end. For the rod above, the largest stress due to its own weight is $\rho gL = 7850\times9.81\times3.0 = 0.23\unit{MPa}$, negligible beside $191\unit{MPa}$.

## Thermal stress

A free bar heated uniformly by $\Delta T$ expands by a strain $\alpha\,\Delta T$, where $\alpha$, in $\mathrm{K^{-1}}$, is the coefficient of [linear expansion](../../thermodynamics/temperature-and-heat/thermal-expansion.md). No stress is needed for this. The total strain is therefore the sum of an elastic part and a thermal part:

$$
\varepsilon = \frac{\sigma}{E} + \alpha\,\Delta T .
$$

Stress is linked to the elastic part alone. Put the bar between two rigid walls and heat it: the total strain is forced to be zero, so

$$
\sigma = -E\alpha\,\Delta T .
$$

The minus sign says that heating a restrained bar compresses it. For steel with $\alpha = 12\times10^{-6}\unit{K^{-1}}$ and $\Delta T = 30\unit{K}$, $\sigma = -72\unit{MPa}$, whatever the length or area of the bar. The *force* $\sigma A$ does grow with the area, so making a restrained bar thicker does not lower the thermal stress and increases the push on the walls.

A gap changes the answer. Let a $10\unit{m}$ bar have $2.0\unit{mm}$ of clearance. Free, it would grow by $3.6\unit{mm}$. The first $2.0\unit{mm}$ cost nothing, and the remaining $1.6\unit{mm}$ are suppressed, which gives $\sigma = -200\,000\times1.6/10\,000 = -32\unit{MPa}$. Expansion joints work in this way.

## Bars in parallel

Let a steel rod lie inside an aluminium tube with the same axis and the same length $L$, both fixed to rigid end plates that stay parallel. A tensile force $P$ pulls the plates apart. Equilibrium gives a single equation for two unknown forces, $N_1 + N_2 = P$. The problem is **statically indeterminate**: equilibrium alone cannot solve it.

The missing equation comes from geometry. The plates force both bars to have the same elongation, so they have the same strain $\varepsilon$. This is the **compatibility** condition. With $N_i = E_iA_i\varepsilon$,

$$
\varepsilon = \frac{P}{E_1A_1 + E_2A_2}, \qquad
N_i = \frac{E_iA_i}{E_1A_1 + E_2A_2}\,P, \qquad
\sigma_i = E_i\,\varepsilon .
$$

The load divides in proportion to the axial rigidities, and the stresses are in the ratio of the moduli. If the two materials are the same, both stresses reduce to $P/(A_1 + A_2)$, as expected.

![Left: section of a steel rod inside an aluminium tube, joined by rigid plates and pulled by a force $P$ (diameters to scale with each other, length shortened). Right: force against common elongation for a length of 500 mm. At a total of 100 kN the rod carries 62 kN and the tube 38 kN, because the line of the rod is steeper.](../../../figures/structural-engineering/strength-of-materials/axial-load-sharing.svg)

**Example.** The rod has diameter $20\unit{mm}$; the tube has outer and inner diameters $40$ and $30\unit{mm}$. Let $L = 500\unit{mm}$ and $P = 100\unit{kN}$, with $E = 200\unit{GPa}$ for steel and $70\unit{GPa}$ for aluminium.

| | $A$ ($\mathrm{mm^2}$) | $EA$ ($\mathrm{MN}$) | force ($\mathrm{kN}$) | stress ($\mathrm{MPa}$) |
|---|---|---|---|---|
| steel rod | 314 | 62.8 | 62.0 | 197 |
| aluminium tube | 550 | 38.5 | 38.0 | 69 |

The common strain is $100\,000/(101.3\times10^6) = 9.87\times10^{-4}$ and the elongation is $0.49\unit{mm}$. The rod has the smaller area but takes the larger force. Dividing $P$ by the total area would give $116\unit{MPa}$, which is the stress in neither part and badly underestimates that in the steel.

## Heating two materials joined together

Now remove $P$ and heat the assembly by $\Delta T = 40\unit{K}$, with $\alpha_1 = 12\times10^{-6}$ for the steel and $\alpha_2 = 23\times10^{-6}\unit{K^{-1}}$ for the aluminium. Each part obeys $N_i = E_iA_i(\varepsilon - \alpha_i\Delta T)$, and the forces must add to zero. Hence

$$
\varepsilon = \frac{E_1A_1\alpha_1 + E_2A_2\alpha_2}{E_1A_1 + E_2A_2}\,\Delta T = 6.47\times10^{-4} .
$$

This is a weighted mean of the two free strains, $4.80\times10^{-4}$ for steel and $9.20\times10^{-4}$ for aluminium. The steel is stretched beyond its free length and the aluminium is held back:

$$
\sigma_1 = 200\,000\,(6.47 - 4.80)\times10^{-4} = +33\unit{MPa}, \qquad
\sigma_2 = 70\,000\,(6.47 - 9.20)\times10^{-4} = -19\unit{MPa} .
$$

The forces are $+10.5$ and $-10.5\unit{kN}$, which balance. So stresses can exist with no external load at all. Because the equations are linear, load and heating can be superposed: together they give $197 + 33 = 231\unit{MPa}$ in the steel, after rounding, and $69 - 19 = 50\unit{MPa}$ in the aluminium. If a sum exceeds the yield stress, found in a [tensile test](../../materials-engineering/mechanical-behaviour/tensile-test.md), these elastic formulas no longer apply.

## Common mistakes and limits

- **Applying $\sigma = E\varepsilon$ to the total strain when the temperature changes.** Subtract $\alpha\,\Delta T$ first. A free heated bar has strain without stress; a fully restrained one has stress without strain.
- **Sharing a load by area.** That is right only for equal moduli. For equal lengths, use $EA$; for different lengths with the same elongation, use $EA/L$.
- **Forgetting where the load acts.** A force away from the centroid also bends the bar, and the stress is no longer uniform.
- **Trusting $N/A$ near holes and load points.** The stress there can be several times higher, the subject of [stress concentrations](stress-concentrations.md).
- **Checking a slender bar in compression by stress alone.** It may bow sideways at a stress well below yield, as explained in [buckling of columns](column-buckling.md).

Bars under axial load are the members of [trusses](../structural-analysis/trusses.md). The three steps used for the rod and tube, equilibrium, material law and compatibility, return in all [statically indeterminate structures](../structural-analysis/statically-indeterminate-structures.md), and the same reasoning with angles in place of lengths gives the [torsion of shafts](torsion-of-shafts.md).
