---
id: structural-engineering/structural-analysis/plastic-analysis-of-structures
title: "Plastic analysis of structures"
summary: "Plastic hinges, the shape factor and collapse mechanisms, and why a ductile structure carries more than first yield suggests."
prerequisites: [structural-engineering/structural-analysis/statically-indeterminate-structures, structural-engineering/strength-of-materials/stresses-in-beams, structural-engineering/strength-of-materials/yield-criteria]
tags: [plastic-hinge, collapse, beams, limit-analysis]
aliases: [calcolo a rottura, analisi limite delle strutture, cerniera plastica]
references:
  - title: "Plastic bending"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Plastic_bending
    license: CC-BY-SA-4.0
    note: "Checked: plane sections stay plane, outer fibres yield first, a section bent far into the plastic range acts as a plastic hinge, instability can come first. Formulas derived here."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Bend a paper clip and it does not snap at the first permanent kink. It goes on resisting with about the same moment while the kink grows. A steel frame behaves in the same way. When its most stressed fibre yields, very little happens: neighbouring fibres take up the extra load, and then neighbouring sections do. The structure fails only when enough sections have become "kinks" to let it move like a set of hinged bars. **Plastic analysis** ignores the first yield and calculates that final load.

## From first yield to the plastic hinge

Idealise ductile steel as **elastic, perfectly plastic**: the stress grows in proportion to the strain up to the yield stress $\sigma_Y$, in $\mathrm{MPa}$, then stays at $\pm\sigma_Y$ while the strain increases. In a bent beam the stress is almost uniaxial, so each [yield criterion](../strength-of-materials/yield-criteria.md) reduces to $|\sigma| = \sigma_Y$. Plane sections still remain plane.

By the formula for [stresses in beams](../strength-of-materials/stresses-in-beams.md), the extreme fibre yields at the **yield moment**

$$
M_Y = \sigma_Y S ,
$$

where $S = I/y_\text{max}$ is the elastic section modulus, in $\mathrm{m^3}$. If the curvature increases further, yield spreads inward and an elastic core shrinks towards the axis. In the limit the whole compression side is at $-\sigma_Y$ and the whole tension side at $+\sigma_Y$. The moment cannot grow any more. It has reached the **plastic moment** $M_P$.

With no axial force, the two forces must balance: $\sigma_Y A_c = \sigma_Y A_t$. The **plastic neutral axis** therefore divides the section into two equal areas. It coincides with the centroid only for suitable shapes, such as those symmetric about the axis. Each half carries $\sigma_Y A/2$, and

$$
M_P = \sigma_Y Z, \qquad Z = \frac A2\left(\bar y_c + \bar y_t\right) ,
$$

where $\bar y_c$ and $\bar y_t$ are the distances from the plastic neutral axis to the centroids of the two halves. $Z$ is the **plastic section modulus**. (European tables write $W_\text{pl}$ for $Z$ and $W_\text{el}$ for $S$.) The ratio $M_P/M_Y = Z/S$ is the **shape factor**, a property of geometry alone.

**Rectangle $b\times h$.** Each half has its centroid at $h/4$, so $Z = \tfrac{bh}{2}\cdot\tfrac h2 = bh^2/4$. With $S = bh^2/6$ the shape factor is $1.5$.

To see how fast this value is approached, let the elastic core have half-height $\eta h/2$. The full plastic moment is reduced by the missing stress in the core. That missing part is the difference between a rectangular and a triangular stress block over a depth $\eta h$, so it is $\sigma_Y b(\eta h)^2(\tfrac14 - \tfrac16)$. Hence

$$
M = M_P\left(1 - \frac{\eta^2}{3}\right) .
$$

At $\eta = 1$ this is $\tfrac23M_P = M_Y$, as it must be. Because the edge of the core is always at the yield strain, the curvature is $1/\eta$ times that at first yield. At twice the yield curvature ($\eta = 0.5$), $M = 0.917M_P = 1.375M_Y$. At five times it is $0.987M_P$. The section then rotates at nearly constant moment: it has become a **plastic hinge**, a hinge that turns only against the moment $M_P$.

![Left: stresses over the height of a rectangular section at first yield, at twice the yield curvature and in the fully plastic limit, with compression (C) at the top and tension (T) at the bottom. Right: load against midspan deflection for the fixed-ended beam of the example, with ideal hinges. Its stiffness falls when the ends become hinges, and it collapses at the third hinge.](../../../figures/structural-engineering/structural-analysis/plastic-stress-and-load-deflection.svg)

## Collapse mechanisms

A structure collapses when its plastic hinges, with any real hinges, turn it or a part of it into a **mechanism**. A simply supported beam needs one plastic hinge. A structure with redundant supports usually needs more, and between the first hinge and the last its bending moments are **redistributed** from the hinges to sections that still have reserve.

Take a beam of span $L$ fixed at both ends, with a uniform load $w$ in $\mathrm{N/m}$. While it is elastic, the moments are $wL^2/12$ at the ends (hogging) and $wL^2/24$ at midspan. Hinges form first at the ends. The third forms at midspan. During a small further movement each half turns by an angle $\theta$, so midspan drops by $\theta L/2$ and the load drops on average by $\theta L/4$. The [work](../../mechanics/lagrangian-mechanics/virtual-work-principle.md) of the load equals the work dissipated in the hinges, which turn by $\theta$, $2\theta$ and $\theta$:

$$
wL\cdot\frac{\theta L}{4} = M_P(\theta + 2\theta + \theta) \quad\Rightarrow\quad w_P = \frac{16M_P}{L^2} .
$$

Equilibrium confirms it: the free moment $w_PL^2/8 = 2M_P$ is shared as $M_P$ at the ends and $M_P$ at midspan.

## Two bounds

Two theorems make the method reliable for ideal ductile structures with small deflections:

- **Upper bound (kinematic).** The load computed by the work equation from *any* assumed mechanism is equal to or greater than the true collapse load.
- **Lower bound (static).** A load for which *some* distribution of moments satisfies equilibrium and nowhere exceeds $M_P$ is equal to or less than the true collapse load.

If one solution satisfies both, it is exact. The fixed-ended beam above is such a case. A propped cantilever, fixed at one end and simply supported at the other, shows the use of the first theorem. Put one hinge at the fixed end and one at distance $x$ from the simple support, which drops by $\delta$. The rotations are $\delta/(L-x)$ at the fixed end and $\delta/x + \delta/(L-x)$ in the span, so

$$
\frac{wL\,\delta}{2} = M_P\,\delta\left(\frac1x + \frac{2}{L-x}\right) \quad\Rightarrow\quad w = \frac{2M_P\,(L+x)}{L\,x\,(L-x)} .
$$

Guessing midspan gives $w = 12M_P/L^2$, which is on the unsafe side. Setting $\dd w/\dd x = 0$ gives $x^2 + 2Lx - L^2 = 0$, so $x = (\sqrt2 - 1)L = 0.414L$ and $w_P = 11.66M_P/L^2$. The rough guess was wrong by only $3\%$, but in the dangerous direction.

## Worked example

Use the welded I-section of the beam-stress page: height $300\unit{mm}$, flanges $150\times11\unit{mm}$, web $278\times7\unit{mm}$, $\sigma_Y = 235\unit{MPa}$, $S = 543\times10^3\unit{mm^3}$. The flanges contribute $1650\times289$ and the web $7\times278^2/4$ to

$$
Z = 477\times10^3 + 135\times10^3 = 612\times10^3\unit{mm^3} .
$$

The shape factor is $1.13$, much less than for a rectangle because most of the area is already near full stress at first yield. The moments are $M_Y = 127.6\unit{kN\,m}$ and $M_P = 143.8\unit{kN\,m}$.

Fix both ends and let $L = 9\unit{m}$:

| Stage | Load $w$ | Value |
|---|---|---|
| first yield at the ends | $12M_Y/L^2$ | $18.9\unit{kN/m}$ |
| hinges at the ends | $12M_P/L^2$ | $21.3\unit{kN/m}$ |
| collapse | $16M_P/L^2$ | $28.4\unit{kN/m}$ |

The collapse load is $1.50$ times the load at first yield. The factor is a product: $1.13$ from the section and $16/12 = 1.33$ from redistribution. With simple supports only the first factor exists, and the loads are $12.6$ and $14.2\unit{kN/m}$.

The hinges must be able to turn. After the ends become hinges, the extra $7.1\unit{kN/m}$ acts on a beam that behaves as simply supported, whose end slope is $\Delta w\,L^3/(24EI)$. With $E = 210\unit{GPa}$ and $I = 81.5\times10^6\unit{mm^4}$ this is $0.013\unit{rad}$, or $0.7^\circ$, a rotation the end sections must survive without losing strength.

## Limits and common mistakes

- **Applying it to brittle materials.** Glass or cast iron cannot redistribute stress and may break near the first peak. The method needs the long yield plateau seen in the [tensile test](../../materials-engineering/mechanical-behaviour/tensile-test.md) of mild steel.
- **Forgetting buckling.** Thin flanges can wrinkle and a beam can twist sideways before $M_P$ develops or before the hinge has turned enough. Design codes therefore sort sections into classes.
- **Ignoring shear and axial force.** Both use up part of the yield capacity. In the example the web carries a mean shear stress of $66\unit{MPa}$ at collapse, about half its yield value in shear, $136\unit{MPa}$. An axial force shifts the plastic neutral axis and lowers the available moment.
- **Adding load cases.** Superposition fails after yield. Each combination of loads needs its own collapse analysis.
- **Calling collapse load a working load.** Deflections in service must be checked separately, on the elastic structure. Repeated loads can also cause low-cycle fatigue or permanent deformation that grows with each cycle.

One consequence is surprising. For ideal ductile behaviour, uneven settlement of the supports and stresses locked in by welding change the moment at which yield begins, but not the collapse load, because the collapse equation contains only equilibrium and $M_P$. In elastic analysis of [statically indeterminate structures](statically-indeterminate-structures.md) those same effects matter. The ability to yield without falling is also what engineers rely on in the [earthquake response of structures](earthquake-response-of-structures.md), and a similar rectangular stress block appears in [reinforced concrete beams](reinforced-concrete-beams.md).
