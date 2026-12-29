---
id: structural-engineering/structural-analysis/earthquake-response-of-structures
title: "Earthquake response of structures"
summary: "Structures as oscillators shaken at the base, response spectra, ductility and base isolation."
prerequisites: [mechanics/oscillations/driven-oscillator, structural-engineering/structural-analysis/structural-loads-and-safety]
tags: [earthquakes, response-spectrum, ductility, base-isolation]
aliases: [risposta sismica delle strutture, spettro di risposta, isolamento sismico]
references:
  - title: "Response spectrum"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Response_spectrum
    license: CC-BY-SA-4.0
    note: "Checked: definition as peak response of a series of oscillators under one base motion, 5% nominal damping, validity for linear systems, SRSS combination of separated modes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Stand in a bus that starts with a jerk. Nobody pushes you, yet you lurch backwards, because your feet were moved and your body was not. A building in an earthquake is in the same position. The ground moves its foundations, the mass above lags behind, and the columns bend between the two. An earthquake is therefore not a load of fixed size. It is a motion, and the forces depend on the building: on its mass, on how fast it can swing, on how it dissipates energy, and on whether it can yield without breaking.

## Equation of motion

Model a one-storey building as a mass $m$, in $\mathrm{kg}$, on columns of total lateral stiffness $k$, in $\mathrm{N/m}$, with a damper of constant $c$, in $\mathrm{kg/s}$. Let $u_g(t)$ be the horizontal displacement of the ground and $u(t)$ the displacement of the mass **relative to the ground**, in metres. The columns and the damper feel only $u$, while Newton's law needs the total acceleration:

$$
m(\ddot u + \ddot u_g) = -ku - c\dot u .
$$

Divide by $m$ and set $\omega = \sqrt{k/m}$ and $\zeta = c/(2m\omega)$, the **damping ratio**, a pure number:

$$
\ddot u + 2\zeta\omega\,\dot u + \omega^2u = -\ddot u_g(t) .
$$

This is a [driven oscillator](../../mechanics/oscillations/driven-oscillator.md) with $\beta = \zeta\omega$ and a force per unit mass of $-\ddot u_g$. The difference is that the drive is short and irregular, so there is no steady state. The mass has vanished except through the natural period $T = 2\pi/\omega$. For a given ground motion, two buildings with the same $T$ and $\zeta$ have the same $u(t)$, whatever their size.

## Response spectrum

For design the whole history is seldom needed; the peak is. Solve the equation numerically for a given record $\ddot u_g(t)$ and note the largest $|u|$. This is the **spectral displacement** $S_d(T, \zeta)$. The largest force in the columns is

$$
F_\text{max} = kS_d = m\,\omega^2S_d = m\,S_a, \qquad S_a = \left(\frac{2\pi}{T}\right)^2S_d .
$$

$S_a$, in $\mathrm{m/s^2}$ or in units of $g = 9.81\unit{m/s^2}$, is the **spectral (pseudo-)acceleration**: the uniform acceleration that, applied as a static load $mS_a$, produces the same peak force in the columns. A plot of $S_a$ against $T$ is a **response spectrum**. Its two ends follow from the equation of motion:

- **Very stiff, $T \to 0$.** The mass moves with the ground, so $S_a$ tends to the peak ground acceleration and $S_d \to 0$.
- **Very flexible, $T \to \infty$.** The mass stays still in space while the ground moves below it, so $S_d$ tends to the peak ground displacement and $S_a \to 0$.

In between, periods close to those dominant in the shaking are amplified. The figure uses a synthetic motion, made from filtered random noise and scaled to a peak of $0.30g$. It resembles a record but belongs to no real earthquake. For $\zeta = 0.05$ its spectrum peaks at $1.10g$ near $T = 0.25\unit{s}$, about $3.7$ times the ground peak. For $\zeta = 0.02$ the peak is $1.92g$, for $\zeta = 0.20$ it is $0.50g$.

![Top: a synthetic ground acceleration with peak 0.30 g. Bottom: its response spectrum for three damping ratios ζ. The dotted line is the ground peak. Short-period structures are amplified above the ground peak and long-period ones fall far below it. The two dots are the fixed-base and the isolated building of the example; the second has a damping ratio of 0.15.](../../../figures/structural-engineering/structural-analysis/synthetic-response-spectrum.svg)

The jagged shape is an accident of one record. Design codes use smooth spectra that represent many motions for a given site and probability, and they treat the result as an accidental or seismic action in the sense of [structural loads and safety](structural-loads-and-safety.md). Soft soil can amplify the motion and move the peak to longer periods.

A building of several storeys has several [normal modes](../../mechanics/oscillations/normal-modes.md). Each responds as one oscillator with its own period and a share of the mass. The peaks of the modes do not occur together, so they are not added. When the periods are well separated, a common estimate is the square root of the sum of the squares.

## Worked example

A low building is represented by one mode with $m = 1.0\times10^6\unit{kg}$, $T = 0.50\unit{s}$ and $\zeta = 0.05$. For the motion of the figure the computed values are $S_d = 36.6\unit{mm}$ and

$$
S_a = \left(\frac{2\pi}{0.50}\right)^2\times0.0366 = 5.78\unit{m/s^2} = 0.59g .
$$

If it stays elastic, the horizontal force at the base, the **base shear**, is $mS_a = 5.8\unit{MN}$. That is $59\%$ of its weight, applied sideways. Designing an ordinary building to resist this without any damage would be expensive. There are two other ways: let it yield under control, or change its period.

## Ductility

Suppose the columns yield at a force $F_y$ smaller than the elastic demand $F_e = mS_a$. The ratio $R = F_e/F_y$ is the **strength reduction factor**. After yielding, the force stays near $F_y$ while the displacement grows to $u_\text{max}$, beyond the yield displacement $u_y = F_y/k$. The **ductility demand** is $\mu = u_\text{max}/u_y$. As in [plastic analysis](plastic-analysis-of-structures.md), the structure survives if its sections can deform that far.

How much ductility does a given $R$ cost? Two approximate rules bracket many cases:

- **Equal displacement**, for fairly long periods. The yielding structure moves about as far as the elastic one, $u_\text{max} \approx S_d$. Since $u_y = S_d/R$, it follows that $\mu \approx R$.
- **Equal energy**, for shorter periods. The area under the elastic force-displacement line, $\tfrac12F_eS_d$, equals that under the yielding one, $F_yu_\text{max} - \tfrac12F_yu_y$. Dividing by $\tfrac12F_yu_y$ gives $R^2 = 2\mu - 1$.

These are observations about typical motions, not laws. The same synthetic motion, with $\zeta = 0.05$ and an elastic, perfectly plastic spring, gives:

| $T$ | $R$ | elastic $S_d$ | $u_\text{max}$ | $\mu$ |
|---|---|---|---|---|
| $1.0\unit{s}$ | $2$ | $116\unit{mm}$ | $91\unit{mm}$ | $1.6$ |
| $1.0\unit{s}$ | $4$ | $116\unit{mm}$ | $105\unit{mm}$ | $3.6$ |
| $0.5\unit{s}$ | $2$ | $37\unit{mm}$ | $37\unit{mm}$ | $2.0$ |
| $0.5\unit{s}$ | $4$ | $37\unit{mm}$ | $54\unit{mm}$ | $5.9$ |

At $T = 1.0\unit{s}$ a structure with one quarter of the elastic strength moves no farther than the elastic one. At $T = 0.5\unit{s}$ the same reduction costs more, $\mu = 5.9$, which lies between $R = 4$ and the $8.5$ of the equal-energy rule. The benefit is paid for in damage: yielded steel has dissipated energy as heat, and the building may be left leaning.

Ductility must be planned. In **capacity design** chosen regions, usually the ends of beams, are detailed to yield many times. Columns, joints and shear resistance are made stronger, so that they stay below their limits. This avoids a **soft storey**, in which the hinges gather in the columns of one floor and that floor collapses.

## Base isolation

The spectrum suggests the second way: move to the right. Bearings of rubber and steel, or sliding bearings, are placed between the foundation and the building. They are stiff vertically and soft horizontally. The period then depends on the bearings.

Give the building of the example bearings with $T = 2.5\unit{s}$ and $\zeta = 0.15$. The stiffness needed is $k = m(2\pi/T)^2 = 6.3\unit{MN/m}$, against $158\unit{MN/m}$ before. For the same motion $S_a = 0.082g$, so the elastic force falls from $5.8$ to $0.80\unit{MN}$, about seven times less. The displacement rises from $37$ to $127\unit{mm}$, but it is now concentrated in the bearings, and the building above moves almost as a rigid block. A gap all round and flexible pipes must allow for it. The principle is that of [vibration isolation](../../mechanical-engineering/mechanisms-and-vibrations/vibration-isolation.md).

## Checks, mistakes and limits

- **Dimensions.** $\omega^2S_d$ is $[T]^{-2}[L]$, an acceleration.
- **"A stronger building is always safer."** Stiffening shortens $T$ and can move it towards the peak of the spectrum, which raises the force.
- **Taking the peak ground acceleration as the force on the building.** In the example $S_a$ is about twice the ground peak for the fixed base and about a quarter of it for the isolated one.
- **Isolating on soft ground without checking.** If the site itself shakes at long periods, isolation can lose its benefit or make matters worse.
- **Confusing $S_a$ with total acceleration.** $\omega^2S_d$ measures the spring force. The true peak acceleration also includes the damper force; the difference is small for light damping.
- **Using an elastic spectrum for a yielding structure.** Superposition fails after yield, so ductility needs the approximate rules above or a step-by-step calculation.

The model leaves out vertical shaking, twisting of irregular buildings, interaction with the soil, and the extra moment of the weight acting on the displaced structure. The motion itself comes from [seismic waves](../../geophysics/solid-earth/seismic-waves.md), and its measurement is treated in [earthquake seismology](../../geophysics/solid-earth/earthquake-seismology.md).
