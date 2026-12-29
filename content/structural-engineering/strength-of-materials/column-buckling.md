---
id: structural-engineering/strength-of-materials/column-buckling
title: "Buckling of columns"
summary: "The critical load of a slender column, effective length, slenderness ratio, and why real columns fail below Euler's value."
prerequisites: [differential-equations/ordinary-differential-equations/second-order-linear-odes, structural-engineering/strength-of-materials/beam-deflections]
tags: [buckling, columns, stability, slenderness]
aliases: ["instabilità a carico di punta", "carico critico euleriano", "instabilità delle colonne"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Euler's critical load"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Euler%27s_critical_load
    license: CC-BY-SA-4.0
    note: "Read for the list of assumptions, and that slender columns have a critical stress below yield while stocky ones yield first. Formulas were derived here, not checked there."
---

Press down on the end of a thin plastic ruler standing on a table. At first it stays straight. At a certain push it suddenly bows sideways, although the plastic is nowhere near breaking. This is **buckling**: a loss of stability, not a failure of the material. A slightly bent column gives the load a lever arm, so the load tries to bend it further, while the bending stiffness tries to straighten it. Below a **critical load** the stiffness wins; above it the load wins. The critical load therefore depends on stiffness and length, and not on the strength of the material.

## The critical load of a pinned column

Take a straight, uniform, elastic column of length $L$ (in $\mathrm{m}$), pinned at both ends so that the ends can rotate but not move sideways. It carries an axial compressive force of magnitude $P$ (in $\mathrm{N}$) through its axis. Its Young's modulus is $E$ (in $\mathrm{Pa}$) and its [second moment of area](second-moment-of-area.md) is $I$ (in $\mathrm{m^4}$). On this page $P$ and the stresses derived from it are magnitudes of compression, the usual choice for columns; with tension positive they would carry a minus sign.

Suppose the column is slightly bent, with a sideways deflection $w(x)$ at distance $x$ from one end. Cut it at $x$. The load acts along the line through the pins, at distance $w$ from the cut section, so the section carries a bending moment of magnitude $Pw$. This moment curves the column towards the line of the load, so the curvature is negative where $w$ is positive. For small slopes the equation of [beam deflections](beam-deflections.md) gives

$$
EI\,\frac{\dd^2 w}{\dd x^2} = -Pw
\qquad\Longrightarrow\qquad
\frac{\dd^2 w}{\dd x^2} + k^2 w = 0, \quad k^2 = \frac{P}{EI} .
$$

This is a [second-order linear equation](../../differential-equations/ordinary-differential-equations/second-order-linear-odes.md) with general solution

$$
w(x) = a\sin kx + b\cos kx .
$$

The pins impose $w(0) = 0$, hence $b = 0$, and $w(L) = 0$, hence $a\sin kL = 0$. Either $a = 0$, and the column is straight, or $\sin kL = 0$, that is $kL = n\pi$ with $n = 1, 2, 3, \dots$. So a bent equilibrium exists at the loads $P_n = n^2\pi^2EI/L^2$. The smallest is **Euler's critical load**,

$$
P_\text{cr} = \frac{\pi^2 EI}{L^2} ,
$$

and its shape is half a sine wave. The higher modes matter when bracing prevents the lower ones: a sideways support at mid-height forces $n = 2$ and multiplies the critical load by four.

Units: $[EI]/[L^2]$ is $\mathrm{(N/m^2)\,m^4/m^2 = N}$, as it should be. As $L \to 0$ the formula gives an infinite load, a sign that some other failure must take over for short columns.

The amplitude $a$ stays undetermined, because the small-slope equation is linear. It says when the straight shape stops being stable, not how far the column then bends.

## Effective length

Other supports change the boundary conditions but not the idea. The result is written with an **effective length** $KL$:

$$
P_\text{cr} = \frac{\pi^2 EI}{(KL)^2} .
$$

For the ideal cases $KL$ is the length of the half sine wave, between two points of zero bending moment, to which the buckled shape belongs.

- **Pinned at both ends:** $K = 1$.
- **Fixed at the base, free at the top:** the shape is half of the arch of a pinned column twice as long, so $K = 2$.
- **Fixed at both ends, no sideways movement:** the moment vanishes at a quarter and at three quarters of the height. The middle half behaves as a pinned column, so $K = 0.5$.
- **Fixed at one end, pinned at the other:** the boundary conditions give $\tan kL = kL$, whose first positive root is $kL = 4.493$. Then $K = \pi/4.493 = 0.699$.

Since $K$ enters squared, a column fixed at both ends carries four times the critical load of the same column with pinned ends, and one fixed at the base and free at the top carries a quarter of it. Real joints are neither perfectly fixed nor perfectly pinned, so $K$ has to be estimated with care.

![Left: buckled shapes of four columns of equal length, with deflections exaggerated; circles are pins and thick bars are fixed ends. Right: mean compressive stress at failure for steel with $E = 210$ GPa and yield strength 235 MPa. The upper lines are the ideal straight column, limited by yield and then by Euler's curve (dashed). The lower line marks first yield of a tube with an initial bow of 1/500 of its length. Square and circle: the worked example.](../../../figures/structural-engineering/strength-of-materials/column-buckling-modes-and-strength.svg)

## Slenderness ratio

Divide $P_\text{cr}$ by the cross-sectional area $A$ and define the **radius of gyration** $r = \sqrt{I/A}$ (in $\mathrm{m}$). The critical stress is

$$
\sigma_\text{cr} = \frac{\pi^2 E I}{A\,(KL)^2} = \frac{\pi^2 E}{\lambda^2},
\qquad \lambda = \frac{KL}{r} .
$$

The dimensionless number $\lambda$ is the **slenderness ratio**. If the stress is to remain elastic, $\sigma_\text{cr}$ must not exceed the yield strength $\sigma_y$. The two are equal at

$$
\lambda_1 = \pi\sqrt{\frac{E}{\sigma_y}} ,
$$

which is $93.9$ for steel with $E = 210\unit{GPa}$ and $\sigma_y = 235\unit{MPa}$. An ideal column with $\lambda < \lambda_1$ yields before it buckles; one with $\lambda > \lambda_1$ buckles first. For slender columns a stronger steel hardly helps, because the values of $E$ of different steels are nearly the same.

## Why real columns fail earlier

No real column is perfectly straight. Let its unloaded shape already have a small bow $w_0 = e_0\sin(\pi x/L)$, with pinned ends. The moment is now $P(w_0 + w)$, where $w$ is the additional deflection, so

$$
EI\,\frac{\dd^2 w}{\dd x^2} = -P\,(w_0 + w) .
$$

Try $w = C\sin(\pi x/L)$, which satisfies the end conditions. Since $EI\pi^2/L^2 = P_\text{cr}$, the equation becomes $P_\text{cr}C = P(e_0 + C)$, so $C = Pe_0/(P_\text{cr} - P)$. The total deflection at mid-height is

$$
\delta = e_0 + C = \frac{e_0}{1 - P/P_\text{cr}} .
$$

The bow grows from the first newton of load: it is doubled at half the critical load and ten times larger at $0.9\,P_\text{cr}$. The largest compressive stress adds the mean stress $\sigma = P/A$ to the bending stress $P\delta c/I$, where $c$ is the distance from the centroid to the outermost fibre. With $I = Ar^2$,

$$
\sigma_\text{max} = \sigma\left[1 + \frac{e_0 c}{r^2}\,\frac{1}{1 - \sigma/\sigma_\text{cr}}\right] .
$$

Setting $\sigma_\text{max} = \sigma_y$ gives the load at first yield. It lies below both $\sigma_yA$ and $P_\text{cr}$, as the lower curve in the figure shows. The gap is widest near $\lambda_1$, where the two ideal limits meet. Residual stresses from rolling or welding and loads applied off-centre lower the strength further, so design codes use column curves fitted to such effects instead of Euler's formula alone.

## Worked example

A steel tube of outer diameter $60\unit{mm}$ and wall $4\unit{mm}$ is $3\unit{m}$ long and pinned at both ends, with the same steel as above. The inner diameter is $52\unit{mm}$.

1. **Section:** $A = \frac{\pi}{4}(60^2 - 52^2) = 703.7\unit{mm^2}$, $I = \frac{\pi}{64}(60^4 - 52^4) = 2.773\times10^5\unit{mm^4}$ and $r = \sqrt{I/A} = 19.85\unit{mm}$.
2. **Slenderness:** $\lambda = 3000/19.85 = 151$, above $\lambda_1$, so the column is slender.
3. **Euler load:** $P_\text{cr} = \pi^2(210\,000)(2.773\times10^5)/3000^2 = 63.9\unit{kN}$, a mean stress of $90.7\unit{MPa}$. Yielding of the whole section would need $165\unit{kN}$.
4. **With a bow** $e_0 = L/500 = 6\unit{mm}$: here $c = 30\unit{mm}$ and $e_0c/r^2 = 0.457$. Solving the quadratic equation for $\sigma$ gives $72.3\unit{MPa}$, or $50.9\unit{kN}$: $80\%$ of the Euler load and $31\%$ of the yield load.

A solid round bar with the same area has a diameter of $29.9\unit{mm}$ and buckles, in theory, at $9.1\unit{kN}$. The tube carries seven times more with the same steel, because its material lies far from the axis.

## Common mistakes and limits

- **Using the wrong $I$.** With equal supports in all directions, a column buckles about the axis of *smallest* $I$. If the supports differ, compute $KL/r$ for both principal axes and take the larger.
- **Using Euler's formula for stocky columns.** For $\lambda < \lambda_1$ it predicts a stress above yield, which the column cannot reach.
- **Treating $P_\text{cr}$ as a safe load.** It is an ideal upper estimate for an elastic column; the allowable load needs imperfections and a safety margin.
- **Checking stress alone.** At $64\unit{kN}$ the mean stress in the tube is only $39\%$ of yield, yet the tube is at its critical load.
- **Forgetting other modes.** Thin walls can wrinkle locally, and open thin-walled sections can twist as they buckle. Neither is covered here.

The model assumes a linear elastic material, small slopes, negligible self-weight and a load that keeps its direction. The critical loads are eigenvalues of a boundary value problem, in the same sense as the [eigenvalues](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) of a matrix. [Energy methods](energy-methods-for-structures.md) give approximate values when the section varies, and the choice of loads and margins belongs to [structural loads and safety](../structural-analysis/structural-loads-and-safety.md).
