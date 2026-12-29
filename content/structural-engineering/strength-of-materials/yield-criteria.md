---
id: structural-engineering/strength-of-materials/yield-criteria
title: "Yield criteria"
summary: "Tresca and von Mises: predicting yield under combined stresses from a simple tensile test."
prerequisites: [structural-engineering/strength-of-materials/mohrs-circle, materials-engineering/mechanical-behaviour/tensile-test]
tags: [yielding, von-mises, tresca, equivalent-stress, strength-of-materials]
aliases: [criteri di resistenza, criterio di von Mises, criterio di Tresca]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Von Mises yield criterion"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Von_Mises_yield_criterion
    license: CC-BY-SA-4.0
    note: "Checked: von Mises stress in principal stresses, plane-stress ellipse, form with one normal and one shear stress, pure shear at 0.577 of tensile yield, distortion-energy meaning."
  - title: "Yield surface"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Yield_surface
    license: CC-BY-SA-4.0
    note: "Checked: Tresca criterion as maximum shear stress equal to half the tensile yield stress, no yield under equal principal stresses, Mohr-Coulomb for soil and concrete."
---

A tensile test pulls a bar in one direction and gives one number, the stress at which the metal starts to deform permanently. A real part is rarely loaded so simply. A drive shaft is bent and twisted together, and a pressure vessel is stretched in two directions. We cannot test every combination, so we need a rule that condenses a whole stress state into one number to compare with the tensile result. Such a rule is a **yield criterion**. For ductile metals the two usual ones rest on the same observation: yielding is a sliding process, driven by shear, and pressing equally from all sides hardly affects it. Only differences between the principal stresses matter.

## The two criteria

Let $\sigma_1 \ge \sigma_2 \ge \sigma_3$ be the principal stresses at a point, found for example with [Mohr's circle](mohrs-circle.md), with tension positive. Let $\sigma_Y$ be the yield stress from a [tensile test](../../materials-engineering/mechanical-behaviour/tensile-test.md); for metals without a sharp yield point the proof stress $R_{p0.2}$ takes its place. All are in $\mathrm{MPa}$. The material is assumed isotropic, with equal yield stress in tension and compression.

**Tresca (maximum shear stress).** Yield begins when the greatest shear stress at the point reaches the value it has in the tensile test at yield. The greatest shear is $\tau_{\max} = (\sigma_1 - \sigma_3)/2$. In the test $\sigma_1 = \sigma_Y$ and $\sigma_2 = \sigma_3 = 0$, so $\tau_{\max} = \sigma_Y/2$. Equating the two,

$$
\sigma_{\mathrm T} = \sigma_1 - \sigma_3 = \sigma_Y .
$$

**Von Mises (distortion energy).** Yield begins when the elastic energy spent on changing the shape, per unit volume, reaches its value in the tensile test at yield. The result, derived below, is

$$
\sigma_{\mathrm{vM}} = \sqrt{\tfrac12\left[(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2\right]} = \sigma_Y .
$$

The quantities $\sigma_{\mathrm T}$ and $\sigma_{\mathrm{vM}}$ are **equivalent stresses**: the tension in a simple bar that would be equally close to yield. While they are below $\sigma_Y$ the point is elastic, and the **safety factor** against yield, when all loads grow in proportion, is $n = \sigma_Y/\sigma_{\mathrm{eq}}$, with $\sigma_{\mathrm{eq}}$ either of the two.

## Deriving the von Mises stress

For an isotropic elastic material with Young's modulus $E$ and Poisson's ratio $\nu$, [Hooke's law](../../continuum-mechanics/stress-and-constitutive-laws/linear-elasticity-and-hookes-law.md) gives the principal strain $\varepsilon_1 = [\sigma_1 - \nu(\sigma_2 + \sigma_3)]/E$, and similarly for the others. The energy per unit volume, in $\mathrm{J/m^3}$, is $u = \tfrac12(\sigma_1\varepsilon_1 + \sigma_2\varepsilon_2 + \sigma_3\varepsilon_3)$. Write

$$
S = \sigma_1^2 + \sigma_2^2 + \sigma_3^2, \qquad
P = \sigma_1\sigma_2 + \sigma_2\sigma_3 + \sigma_3\sigma_1 ,
\qquad u = \frac{S - 2\nu P}{2E} .
$$

Part of this energy only changes the volume. It is the energy of the mean stress $\sigma_m = (\sigma_1+\sigma_2+\sigma_3)/3$ acting equally in all directions. Putting $\sigma_m$ three times in the formula gives $S = P = 3\sigma_m^2$, and since $\sigma_m^2 = (S + 2P)/9$,

$$
u_v = \frac{3(1-2\nu)\,\sigma_m^2}{2E} = \frac{(1-2\nu)(S + 2P)}{6E} .
$$

The rest is the distortion energy. The two parts simply add, because the stresses left after removing the mean sum to zero and so do no work through a uniform change of volume:

$$
u_d = u - u_v = \frac{3S - 6\nu P - (1-2\nu)(S+2P)}{6E} = \frac{1+\nu}{3E}\,(S - P) .
$$

Expanding the squares shows that $(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2 = 2(S - P)$. In the tensile test at yield $S = \sigma_Y^2$ and $P = 0$. Setting the two values of $u_d$ equal, the factor $(1+\nu)/(3E)$ cancels and $S - P = \sigma_Y^2$ remains, which is the criterion above. The elastic constants have disappeared, so only the tensile yield stress is needed.

## Plane stress: a hexagon and an ellipse

At a free surface one principal stress is zero. Call the other two $\sigma_a$ and $\sigma_b$, in no particular order. Von Mises becomes

$$
\sigma_a^2 - \sigma_a\sigma_b + \sigma_b^2 = \sigma_Y^2 ,
$$

an ellipse. Tresca becomes a hexagon, because the largest and smallest of $\sigma_a$, $\sigma_b$ and $0$ change from one region to another.

![Yield limits in plane stress, in units of the tensile yield stress: the von Mises ellipse (solid) passes through the six corners of the Tresca hexagon (dashed). The dotted line is pure shear. The square is the shaft of the worked example; raising its loads in proportion moves it along the solid line to the Tresca limit (diamond) and then to the von Mises limit (circle).](../../../figures/structural-engineering/strength-of-materials/tresca-von-mises-plane-stress.svg)

The hexagon lies inside the ellipse, so Tresca never predicts a higher yield load than von Mises. The gap is widest in pure shear (and equally wide when one stress is twice the other). In pure shear $\sigma_1 = \tau$, $\sigma_2 = 0$, $\sigma_3 = -\tau$. Tresca gives $2\tau = \sigma_Y$, so yield at $\tau = 0.5\,\sigma_Y$. Von Mises gives $\sqrt3\,\tau = \sigma_Y$, so yield at $\tau = 0.577\,\sigma_Y$, about 15% higher.

A common case is one normal stress $\sigma$ together with a shear $\tau$, as on the surface of a shaft. The principal stresses are $\sigma/2 \pm \sqrt{\sigma^2/4 + \tau^2}$, and inserting them gives

$$
\sigma_{\mathrm T} = \sqrt{\sigma^2 + 4\tau^2}, \qquad
\sigma_{\mathrm{vM}} = \sqrt{\sigma^2 + 3\tau^2} .
$$

## Worked example: a shaft bent and twisted

A solid steel shaft of diameter $d = 40\unit{mm}$ carries a steady bending moment $M = 500\unit{N\,m}$ and a torque $T = 600\unit{N\,m}$. Its yield stress is $\sigma_Y = 355\unit{MPa}$. The critical point is on the surface, where bending and [torsion](torsion-of-shafts.md) stresses are both greatest:

$$
\sigma = \frac{32M}{\pi d^3} = 79.6\unit{MPa}, \qquad
\tau = \frac{16T}{\pi d^3} = 47.7\unit{MPa} .
$$

The principal stresses are $101.9$, $0$ and $-22.4\unit{MPa}$. Then

- Tresca: $\sigma_{\mathrm T} = 101.9 + 22.4 = 124.3\unit{MPa}$, so $n = 355/124.3 = 2.86$;
- von Mises: $\sigma_{\mathrm{vM}} = \sqrt{79.6^2 + 3 \times 47.7^2} = 114.8\unit{MPa}$, so $n = 355/114.8 = 3.09$.

The two differ by about 8%. Comparing only the largest principal stress with $\sigma_Y$ would give $n = 3.48$, which is too optimistic, because it ignores the compressive stress that adds to the shear.

**Checks.** With $\tau = 0$ both formulas return $\sigma$, as they must in simple tension. With $\sigma_1 = \sigma_2 = \sigma_3$ both equivalent stresses vanish: uniform pressure alone does not cause yield. Every term is a stress, so the units agree.

## Common mistakes and limits

- **Forgetting the zero principal stress.** With $\sigma_a = 120$ and $\sigma_b = 80\unit{MPa}$ at a free surface, Tresca gives $120 - 0 = 120\unit{MPa}$, not $120 - 80 = 40\unit{MPa}$.
- **Reading a sign into the equivalent stress.** $\sigma_{\mathrm{vM}}$ is never negative and does not tell tension from compression.
- **Adding equivalent stresses of separate loads.** Add the stress components first, at the same point and in the same axes, then compute the equivalent stress once.
- **Using these rules for brittle or granular materials.** Cast iron, concrete and soil are much stronger in compression than in tension, and pressure strengthens them. They need other criteria, such as [Mohr-Coulomb](../geotechnical-and-hydraulic-engineering/soil-shear-strength.md) for soils.
- **Taking yield as the only failure.** A ductile part under high triaxial tension can have a small $\sigma_{\mathrm{vM}}$ and still fracture. Repeated loads can break a part well below yield by [fatigue](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md), which matters for a rotating shaft, and slender parts can [buckle](column-buckling.md) first.

For ductile metals, test results generally lie closer to von Mises, which is also smooth and convenient in computer programs. Tresca is simpler by hand and errs on the safe side. Reaching the limit at one point does not mean collapse: what happens next is the subject of [plasticity](../../continuum-mechanics/stress-and-constitutive-laws/plasticity.md). Yield usually starts where the stress is locally raised, at the holes and notches described in [stress concentrations](stress-concentrations.md).
