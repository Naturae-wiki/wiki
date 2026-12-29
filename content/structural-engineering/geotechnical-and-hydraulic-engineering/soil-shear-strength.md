---
id: structural-engineering/geotechnical-and-hydraulic-engineering/soil-shear-strength
title: "Shear strength of soils"
summary: "Friction angle and cohesion in the Mohr-Coulomb criterion, and drained and undrained strength."
prerequisites: [structural-engineering/geotechnical-and-hydraulic-engineering/effective-stress, structural-engineering/strength-of-materials/mohrs-circle]
tags: [soil-mechanics, shear-strength, mohr-coulomb, friction-angle, undrained-strength]
aliases: [resistenza al taglio dei terreni, criterio di Mohr-Coulomb, resistenza non drenata]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Investigation on the inclination angle of undrained shear slip surface in saturated soils based on mixture theory"
    author: "Hu Yayuan, Zhou Jian"
    url: https://arxiv.org/abs/2602.10128
    license: CC-BY-4.0
    note: "Checked: effective-stress failure plane at 45° + φ′/2, horizontal undrained envelope independent of total stress, undrained circles of equal radius, and the debate on the slip angle."
---

Pour dry sand on a table and it forms a cone whose sides cannot be made steeper than a certain angle. Try to steepen them and grains slide down. A soil under a foundation or in a hillside usually fails in the same way: not by crushing its grains, but by letting one mass of soil slide over another. The stress that resists this sliding is the **shear strength**. In sand it comes from friction and from the interlocking of grains, so it grows when the grains are pressed together harder. A saturated clay obeys the same law, but it can hide it, because water trapped in its pores decides how hard the particles are pressed.

## The Mohr-Coulomb criterion

On this page **compression is positive**, as is usual in soil mechanics. Consider a plane through the soil that carries a normal stress $\sigma$ and a shear stress $\tau$, with pore pressure $u$. The [effective stress](effective-stress.md) on it is $\sigma' = \sigma - u$. The **Mohr-Coulomb criterion** says that the soil fails when, on some plane, the shear stress reaches

$$
\tau_f = c' + \sigma'\tan\varphi' .
$$

- $\tau_f$ is the shear strength on that plane, in $\mathrm{kPa}$.
- $\varphi'$ is the **effective friction angle**. Its tangent plays the part of a coefficient of friction.
- $c'$ is the **effective cohesion**, in $\mathrm{kPa}$, the intercept of the line at $\sigma' = 0$.

The first term does not depend on pressure and the second is proportional to it. For clean uncemented sand $c'$ is taken as zero. The two parameters are found by fitting a straight line to tests, so they describe a soil in a given state and over a given range of stress. They are not constants of the mineral.

## Failure in terms of principal stresses

In a **triaxial test** a cylinder of soil is squeezed by a cell pressure all round and then by an extra axial load. The largest and smallest principal effective stresses are $\sigma'_1$ (axial) and $\sigma'_3$ (radial). On which plane does the sample fail, and at what $\sigma'_1$?

Draw [Mohr's circle](../strength-of-materials/mohrs-circle.md) for the effective stresses, with centre $s' = (\sigma'_1 + \sigma'_3)/2$ and radius $t = (\sigma'_1 - \sigma'_3)/2$. Each plane is a point of the circle. As long as the circle stays below the line $\tau_f$, the soil holds. Failure begins when the circle **touches** the line.

The radius drawn to the point of contact is perpendicular to the line, so its length equals the distance from the centre to the line. The line $\tau = c' + \sigma'\tan\varphi'$ passes at a height $c' + s'\tan\varphi'$ above the centre, and its perpendicular distance is that height times $\cos\varphi'$:

$$
t = c'\cos\varphi' + s'\sin\varphi' .
$$

Insert $s'$ and $t$, multiply by 2 and collect the terms in $\sigma'_1$ and $\sigma'_3$:

$$
\sigma'_1\,(1 - \sin\varphi') = \sigma'_3\,(1 + \sin\varphi') + 2c'\cos\varphi' .
$$

Now define

$$
N_\varphi = \frac{1 + \sin\varphi'}{1 - \sin\varphi'} = \tan^2\!\left(45^\circ + \frac{\varphi'}{2}\right) .
$$

Since $\cos\varphi' = \sqrt{(1 - \sin\varphi')(1 + \sin\varphi')}$, we have $\cos\varphi'/(1 - \sin\varphi') = \sqrt{N_\varphi}$, and the criterion becomes

$$
\sigma'_1 = N_\varphi\,\sigma'_3 + 2c'\sqrt{N_\varphi} .
$$

The radius to the contact point makes an angle $90^\circ + \varphi'$ with the direction from the centre to $\sigma'_1$. Angles on the circle are twice the angles in the material, so the normal of the failure plane is at

$$
\theta_f = 45^\circ + \frac{\varphi'}{2}
$$

from the direction of $\sigma'_1$. In a sample loaded vertically, the critical plane is therefore inclined at $45^\circ + \varphi'/2$ to the horizontal. If $\varphi' > 0$, it is not the plane of greatest shear, which is at $45^\circ$. A steeper plane carries slightly less shear stress but is pressed together much less.

## Worked example: two drained tests

Two samples of the same soil are loaded slowly with open drains, so $u = 0$ and total and effective stresses coincide. The first fails at $\sigma'_1 = 310\unit{kPa}$ under $\sigma'_3 = 100\unit{kPa}$, the second at $850\unit{kPa}$ under $300\unit{kPa}$.

1. Subtracting the criterion for one test from the other removes $c'$: $N_\varphi = (850 - 310)/(300 - 100) = 2.70$.
2. Friction angle: $\varphi' = 2\arctan\sqrt{2.70} - 90^\circ = 27.4^\circ$.
3. Cohesion: $310 = 2.70 \times 100 + 2c'\sqrt{2.70}$, so $c' = 40/3.286 = 12.2\unit{kPa}$.
4. Critical plane: $\theta_f = 45^\circ + 13.7^\circ = 58.7^\circ$.

**Check.** In test 1 the contact point is at $\sigma' = 156.8\unit{kPa}$, $\tau = 93.3\unit{kPa}$. The criterion gives $12.2 + 156.8\tan27.35^\circ = 93.3\unit{kPa}$. The greatest shear stress in the sample is larger, $105\unit{kPa}$, but it acts on a plane with $\sigma' = 205\unit{kPa}$, where the strength is $118\unit{kPa}$.

![Top: the two drained tests of the worked example. The strength line touches both circles, and the dotted radii to the contact points are perpendicular to it. Bottom: the undrained clay example. The total stress circles for cell pressures of 200 and 300 kPa (dashed) have the same size and share one effective circle (solid), which touches the effective strength line.](../../../figures/structural-engineering/geotechnical-and-hydraulic-engineering/mohr-coulomb-drained-undrained.svg)

## Drained and undrained strength

Shearing also makes the skeleton want to change volume. Loose sand and soft clay tend to contract, while dense sand and stiff, heavily overconsolidated clay tend to dilate. What follows depends on whether water has time to move.

**Drained** conditions mean loading so slow, or soil so permeable, that no excess pore pressure remains. The strength is found from $c'$, $\varphi'$ and the known $u$.

**Undrained** conditions mean loading so fast that water cannot leave. A saturated soil then keeps nearly constant volume, because water and grains are almost incompressible, and the tendency to change volume appears as a change of pore pressure instead. If the soil wants to contract, $u$ rises and $\sigma'$ falls.

Take a soft saturated clay with $c' = 0$ and $\varphi' = 25^\circ$, consolidated under $200\unit{kPa}$ with $u = 0$. The drains are closed and the axial load is raised. The clay fails when $\sigma_1 - \sigma_3 = 120\unit{kPa}$. A difference of principal stresses is the same in total and effective terms, so with $N_\varphi = 2.464$

$$
\sigma'_3 = \frac{120}{2.464 - 1} = 82.0\unit{kPa}, \qquad u = 200 - 82.0 = 118.0\unit{kPa} .
$$

Repeat the test on an identical sample, but raise the cell pressure to $300\unit{kPa}$ after closing the drains. The extra $100\unit{kPa}$ goes into the water, $\sigma'$ does not change, and the clay again fails at $120\unit{kPa}$, now with $u = 218.0\unit{kPa}$. In total stresses the circles have equal radius, and the line that touches them is horizontal. Its height is the **undrained shear strength**

$$
c_u = \frac{\sigma_1 - \sigma_3}{2} = 60\unit{kPa} .
$$

Using $\tau_f = c_u$ with total stresses is called a "$\varphi_u = 0$" analysis. It does not mean that the clay has no friction. Compare the drained case: at a constant cell pressure of $200\unit{kPa}$, the same clay would fail at a stress difference of $1.464 \times 200 = 292.8\unit{kPa}$, more than twice as much.

This difference decides which moment is critical. Under an embankment on soft clay the end of construction is often the most dangerous time, since [consolidation](consolidation-of-clay.md) later raises $\sigma'$. After an excavation in stiff clay the danger can grow with time, as the reduced pore pressure recovers and $\sigma'$ falls.

## Checks, mistakes and limits

**Dimensions.** $\tan\varphi'$ and $N_\varphi$ are pure numbers, so each term of the criterion is a stress.

**Limiting cases.** With $c' = 0$ and $\sigma'_3 = 0$ the formula gives $\sigma'_1 = 0$: dry sand cannot stand as an unsupported column. With $\varphi = 0$ and $c = c_u$, $N_\varphi = 1$ and $\sigma_1 - \sigma_3 = 2c_u$, the undrained result. This is also the form of the Tresca [yield criterion](../strength-of-materials/yield-criteria.md) for metals.

Mistakes to avoid:

- **Mixing the two descriptions.** Use $c'$, $\varphi'$ with effective stresses, or $c_u$ with total stresses.
- **Treating $c_u$ as a constant of the clay.** It depends on the void ratio, so it usually increases with depth and after consolidation, and it also varies with the type and speed of the test.
- **Relying on a small $c'$ near the surface.** It often comes from fitting a straight line to a slightly curved envelope, and at low stress it can overestimate the strength.

The criterion ignores the intermediate principal stress and treats strength as one number, whereas dense soil passes a **peak** and then weakens towards a **critical state**, in which it shears at constant volume. The inclination of real slip surfaces in undrained soil is also debated, with predictions between $45^\circ$ and $45^\circ + \varphi'/2$.

This strength sets the [bearing capacity of foundations](bearing-capacity-of-foundations.md). It also sets the push of soil on walls and the safety of slopes, treated in [earth pressure and slope stability](earth-pressure-and-slope-stability.md), where $N_\varphi$ returns as the passive pressure coefficient.
