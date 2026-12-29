---
id: structural-engineering/strength-of-materials/beam-deflections
title: "Beam deflections"
summary: "Deflection by integration, superposition and standard cases, and the limits set on a floor beam."
prerequisites: [structural-engineering/strength-of-materials/stresses-in-beams]
tags: [strength-of-materials, beams, deflection, stiffness]
aliases: [deformazione delle travi, equazione della linea elastica, freccia di una trave]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Deflection (engineering)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Deflection_(engineering)
    license: CC-BY-SA-4.0
    note: "Checked: beam equation, deflection curves for a uniform load and for a tip load, four of the five standard cases (not the fixed-ended beam), superposition, limits as fractions of the span."
---
A bookshelf that sags in the middle is not necessarily about to break. It may be far from its strength limit and still look wrong, or let the books slide together. Strength asks how large the stress is; stiffness asks how far the beam moves. The two are linked by the bending moment. At each section the moment gives the beam a small curvature, and the deflection is what results when all these small bends are added up along the length. Adding up twice, first from curvature to slope and then from slope to displacement, is the whole method.

## The equation of the deflected beam

Let $x$ run along the beam, in metres, and let $v(x)$ be the displacement of its axis, in metres, positive **downward**. The bending moment $M$ is positive when the beam sags, and the load per unit length $w$ is positive downward, as in the [shear and moment diagrams](shear-and-moment-diagrams.md).

Elastic bending gives a radius of curvature $R$ with $1/R = M/(EI)$, where $E$ is Young's modulus and $I$ the [second moment of area](second-moment-of-area.md). The product $EI$, in $\mathrm{N\,m^2}$, is the bending stiffness. The curvature of a graph $v(x)$ is

$$
\frac 1R = \frac{|v''|}{\left(1 + v'^2\right)^{3/2}} \approx |v''| ,
$$

because the slopes $v'$ of ordinary beams are small: at $v' = 0.01$ the error is $0.015\%$. A sagging beam has its lowest point in the middle. With $v$ measured downward this is a maximum of $v$, so $v'' < 0$ where $M > 0$:

$$
EI\,\frac{\dd^2 v}{\dd x^2} = -M(x) .
$$

If $EI$ is constant, two more derivatives with $M'' = -w$ give $EI\,v'''' = w$. The dimensions agree: $\mathrm{N\,m^2}$ times $\mathrm{m/m^4}$ is $\mathrm{N/m}$.

Each integration brings a constant, fixed by the supports. At a pin or roller $v = 0$ and the beam is free to rotate. At a fixed end $v = 0$ and $v' = 0$. Where the formula for $M$ changes, for example under a point load, $v$ and $v'$ must be continuous.

## Integration: a uniform load

A simply supported beam of span $L$ carries a uniform load $w$. Its moment is $M = \tfrac w2(Lx - x^2)$. Integrate once:

$$
EI\,v'' = -\frac w2\left(Lx - x^2\right), \qquad
EI\,v' = -\frac w2\left(\frac{Lx^2}{2} - \frac{x^3}{3}\right) + C_1 .
$$

By symmetry the slope is zero at $x = L/2$, so

$$
C_1 = \frac w2\left(\frac{L^3}{8} - \frac{L^3}{24}\right) = \frac{wL^3}{24} .
$$

Integrate again. Since $v(0) = 0$, the second constant is zero:

$$
v(x) = \frac{w}{24EI}\left(L^3x - 2Lx^3 + x^4\right) .
$$

At $x = L$ the bracket is $L^4 - 2L^4 + L^4 = 0$, so the other support condition holds too. At midspan the bracket is $\left(\tfrac12 - \tfrac14 + \tfrac1{16}\right)L^4 = \tfrac5{16}L^4$, and

$$
v_\text{max} = \frac{5\,wL^4}{384\,EI}, \qquad |v'|_\text{end} = \frac{wL^3}{24\,EI} .
$$

The fourth power dominates design. Doubling the span under the same load per metre multiplies the bending moment by $4$ and the deflection by $16$.

## Standard cases

The same procedure gives the cases below. $P$ is a point load and $W = wL$ the total of a uniform load, so that the numbers can be compared directly.

| Beam and load | Largest $\lvert M\rvert$ | Largest deflection |
|---|---|---|
| simply supported, $P$ at midspan | $PL/4$ | $PL^3/(48EI)$ |
| simply supported, uniform $W$ | $WL/8$ | $5WL^3/(384EI)$ |
| both ends fixed, uniform $W$ | $WL/12$ | $WL^3/(384EI)$ |
| cantilever, $P$ at the tip | $PL$ | $PL^3/(3EI)$ |
| cantilever, uniform $W$ | $WL/2$ | $WL^3/(8EI)$ |

![Deflected shapes of three beams with the same span, stiffness and total load, all to one scale, with sag exaggerated. The numbers are the largest deflection in units of $WL^3/EI$. Fixing the ends divides the sag under a uniform load by five.](../../../figures/structural-engineering/strength-of-materials/beam-deflected-shapes.svg)

As a check of the fourth row, a cantilever fixed at $x = 0$ has $M = -P(L - x)$, so $EI\,v'' = P(L - x)$. With $v(0) = v'(0) = 0$, two integrations give $v = P(3Lx^2 - x^3)/(6EI)$, and at the tip $PL^3/(3EI)$.

## Superposition

The equation $EI\,v'' = -M$ is linear, and for small deflections of a linear elastic beam $M$ is proportional to the loads. The deflection caused by several loads together is therefore the sum of the deflections caused by each one alone, on the same supports.

Superposition also solves beams with more supports than equilibrium can handle. Prop the tip of a cantilever carrying a uniform load $w$, so that it cannot move. The load alone would lower the tip by $wL^4/(8EI)$, and the unknown reaction $R_B$ alone would raise it by $R_BL^3/(3EI)$. The prop does not yield, so the two are equal:

$$
\frac{R_BL^3}{3EI} = \frac{wL^4}{8EI} \quad\Rightarrow\quad R_B = \frac{3wL}{8} .
$$

This idea is developed for [statically indeterminate structures](../structural-analysis/statically-indeterminate-structures.md).

## Worked example: a floor beam

The steel beam sized for strength in [stresses in beams](stresses-in-beams.md) has $L = 6\unit{m}$, $I = 81.5\times10^{-6}\unit{m^4}$ and height $300\unit{mm}$. The load is $w = 18\unit{kN/m}$. Suppose that half of it is permanent and half is variable (people and furniture). With $E = 210\unit{GPa}$, $EI = 17.1\times10^6\unit{N\,m^2}$.

**Total deflection.**

$$
v_\text{max} = \frac{5\times18\times10^3\times6^4}{384\times17.1\times10^6} = 0.0178\unit{m} = 17.8\unit{mm} .
$$

The slope at the supports is $9.47\times10^{-3}\unit{rad}$, about half a degree.

![Bending moment, slope and deflection of the floor beam. The deflection is drawn downward. The slope is zero at midspan (dotted line), where the deflection is greatest, and is steepest at the supports, where the moment is zero.](../../../figures/structural-engineering/strength-of-materials/floor-beam-deflection.svg)

**Limits.** Deflection limits are written as fractions of the span. They protect partitions, ceilings and finishes, and the comfort of the users, more than safety. Values differ between codes, countries and uses. As examples, take $L/300 = 20\unit{mm}$ for the total and $L/360 = 16.7\unit{mm}$ for the variable load. The total is $17.8\unit{mm}$, or $L/338$. The variable part is half of it, $8.9\unit{mm}$, or $L/676$. Both pass.

**An extra load.** A partition adds $10\unit{kN}$ at midspan. By superposition the sag grows by $PL^3/(48EI) = 2.6\unit{mm}$, to $20.4\unit{mm}$, just over the $20\unit{mm}$ limit. The moment also grows, by $PL/4 = 15\unit{kN\,m}$, so the strength must be checked again.

## Strength or stiffness?

Which check decides? For a section symmetric about its neutral axis, of height $h$, the largest stress is $\sigma = Mh/(2I)$ with $M = wL^2/8$. Eliminating $w$ from the deflection formula gives

$$
\frac{v_\text{max}}{L} = \frac{5}{24}\,\frac{\sigma}{E}\,\frac Lh .
$$

At a given stress, the relative sag depends on the slenderness $L/h$ and on $\sigma/E$. For steel stressed to $157\unit{MPa}$, the limit $L/300$ is reached at $L/h = 21$. Shallower beams than this are governed by deflection, deeper ones by strength. Aluminium has about one third of the modulus of steel, so at the same stress the limiting slenderness is three times smaller. This also shows why a stronger grade of steel does not cure a sagging beam: its $E$ is practically the same. The cure is a larger $I$, a shorter span or stiffer end connections.

## Common mistakes and limits

- **Mixing units.** With $E$ in $\mathrm{MPa}$ and $I$ in $\mathrm{mm^4}$, put $L$ in $\mathrm{mm}$ and $w$ in $\mathrm{N/mm}$. Conveniently, $1\unit{kN/m} = 1\unit{N/mm}$.
- **Losing the sign.** With $v$ upward the equation is $EI\,v'' = +M$. Choose one convention and test it on a sagging beam.
- **Assuming that ends are perfectly pinned or fixed.** Real connections lie between, and the two extremes differ by a factor of five.
- **Ignoring shear deformation.** The equation counts bending alone. In the example shear adds about $3\%$. In short deep beams, or beams with soft cores, it can be large.
- **Ignoring time.** Concrete and timber creep, so their sag under permanent load keeps growing for a long time after loading.
- **Checking the static sag alone.** A light, long floor can satisfy its limit and still vibrate unpleasantly under footsteps.
- **Large deflections.** If the slopes are not small, as in a bent fishing rod, the exact curvature is needed and superposition fails.

Integration becomes laborious when loads and sections vary. [Energy methods](energy-methods-for-structures.md) find the displacement at one chosen point, and the [direct stiffness method](../structural-analysis/direct-stiffness-method.md) assembles whole frames from beam elements. The same differential equation, with an axial compressive force added, leads to [column buckling](column-buckling.md).
