---
id: experimental-methods/modern-physics-laboratory/millikan-oil-drop-experiment
title: Millikan oil-drop experiment
summary: Measurement of the elementary charge from the motion of charged oil droplets in an electric field.
prerequisites: []
tags: [modern-physics-laboratory, elementary-charge, charge-quantization, viscous-drag, electric-field]
aliases: [esperimento di Millikan, esperienza della goccia d'olio]
references:
  - title: Oil drop experiment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Oil_drop_experiment
    license: CC-BY-SA-4.0
    note: Checked the apparatus, the fall and rise method, the authors and dates (1909, 1913), Millikan's value 1.5924(17)e-19 C, the air viscosity error and the dispute over excluded drops.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Spray a fine mist of oil between two horizontal metal plates and look at it through a microscope with light from the side. Each droplet shines like a star on a dark sky and sinks slowly through the air. Now connect a battery to the plates. Some of the stars stop, turn round and climb. They carry a little electric charge, and the speed at which they climb tells how much. Robert Millikan and Harvey Fletcher used this in Chicago, in work begun around 1909 and published in its main form in 1913, to show that charge comes in equal portions and to measure the size of one portion.

The idea is to weigh an electric force against gravity. A drop less than a micrometre in radius weighs so little that the force on a few electrons can lift it. Air drag then turns the forces, which are too small to measure directly, into speeds, which need only a ruler and a stopwatch.

## Two speeds, two force balances

A drop has radius $r$ (in $\mathrm{m}$) and charge of magnitude $q$ (in $\mathrm{C}$). The oil has density $\rho$ and the air density $\rho_\text{air}$. The air has viscosity $\eta$ (in $\mathrm{Pa\,s}$) and resists the slow motion of a small sphere with a force proportional to its speed $v$, the *Stokes law* of [viscous drag](../../mechanics/newtonian-dynamics/drag-forces.md):

$$
F_\text{D} = b\,v,\qquad b = 6\pi\eta r .
$$

**Field off.** The drop falls and almost at once reaches its [terminal velocity](../../mechanics/newtonian-dynamics/terminal-velocity.md) $v_\text{f}$, at which drag balances the weight less the buoyancy of the air:

$$
\tfrac43\pi r^3(\rho-\rho_\text{air})\,g = 6\pi\eta r\,v_\text{f}.
$$

**Field on.** A voltage $V$ across plates a distance $d$ apart gives a uniform field $E = V/d$. Its direction is chosen so that the electric force $qE$ points up. If it exceeds the weight, the drop rises at a steady speed $v_\text{r}$. Drag now points down, on the same side as the weight:

$$
qE = \tfrac43\pi r^3(\rho-\rho_\text{air})\,g + 6\pi\eta r\,v_\text{r}.
$$

![Left: forces on a negatively charged drop, drawn to scale. With the field off it falls and drag balances the weight; with the field on it rises, and the electric force balances weight plus drag. Right: the sum of the falling and rising speeds for one drop that changed its charge between runs. The four points lie on a line through the origin at whole numbers of charges](../../../figures/experimental-methods/modern-physics-laboratory/oil-drop-forces-and-steps.svg)

## From the speeds to the charge

The first balance gives the radius. Divide both sides by $\tfrac43\pi r g(\rho-\rho_\text{air})$:

$$
r = \sqrt{\frac{9\,\eta\,v_\text{f}}{2(\rho-\rho_\text{air})g}} .
$$

In the second balance, replace the weight by $6\pi\eta r\,v_\text{f}$, which it equals by the first:

$$
\boxed{\,q = \frac{6\pi\eta r\,(v_\text{f}+v_\text{r})}{E}\,}
$$

Everything on the right is measurable. The formula has a useful structure. For a given drop and field, the factor $6\pi\eta r/E$ is a constant, so

$$
q\ \propto\ v_\text{f}+v_\text{r}.
$$

If a drop picks up or loses an ion while we watch it, its falling speed stays the same and its rising speed jumps. The *ratios* of the sums $v_\text{f}+v_\text{r}$ are ratios of charges, with no need to know the viscosity, the radius or the density. That makes the evidence for quantization more robust than the value of $e$ itself.

## The correction to Stokes's law

Stokes's law treats air as a continuous fluid. The drops are so small that their radius is only about ten times the [mean free path](../../thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md) of the air molecules, and the air slips past the surface a little. The drag is smaller than $6\pi\eta rv$:

$$
b = \frac{6\pi\eta r}{1+a/r},\qquad a\approx0.08\unit{\mu m}\ \text{in air at atmospheric pressure}.
$$

The length $a$ is comparable to the mean free path and grows as the pressure falls. With the new $b$, the first balance becomes $r^2(1+a/r) = r_0^2$, where $r_0$ is the uncorrected radius found above. This is the quadratic equation $r^2+ar-r_0^2 = 0$, whose positive root is

$$
r = -\frac a2+\sqrt{\frac{a^2}{4}+r_0^2}.
$$

The charge is then $q = b\,(v_\text{f}+v_\text{r})/E$ with the corrected $b$ and $r$.

## Worked example

Take $\rho-\rho_\text{air} = 885\unit{kg/m^3}$, $\eta = 1.83\times10^{-5}\unit{Pa\,s}$, $V = 500\unit{V}$ and $d = 6.0\unit{mm}$, so $E = 8.33\times10^4\unit{V/m}$. A drop takes $18.0\unit{s}$ to fall $1.00\unit{mm}$ (illustrative data), hence $v_\text{f} = 5.56\times10^{-5}\unit{m/s}$.

**Radius.**

$$
r_0 = \sqrt{\frac{9\times1.83\times10^{-5}\times5.56\times10^{-5}}{2\times885\times9.81}}\unit{m} = 0.726\unit{\mu m},
$$

and with $a = 0.082\unit{\mu m}$ the corrected radius is $r = 0.686\unit{\mu m}$. The drag coefficient is $b = 6\pi\eta r/(1+a/r) = 2.11\times10^{-10}\unit{N\,s/m}$. The drop's effective weight is $b\,v_\text{f} = 1.2\times10^{-14}\unit{N}$.

**Charges.** The same drop is timed over $1.00\unit{mm}$ on the way up in four runs, between which a weak ionizing source changes its charge.

| Rise time (s) | 7.42 | 5.10 | 3.83 | 2.60 |
|---|---|---|---|---|
| $v_\text{r}$ (mm/s) | 0.135 | 0.196 | 0.261 | 0.385 |
| $v_\text{f}+v_\text{r}$ (mm/s) | 0.190 | 0.252 | 0.317 | 0.440 |
| $q$ ($10^{-19}\unit{C}$) | 4.83 | 6.38 | 8.03 | 11.17 |
| $n$ | 3 | 4 | 5 | 7 |
| $q/n$ ($10^{-19}\unit{C}$) | 1.610 | 1.596 | 1.607 | 1.595 |

The first three charges differ by $1.55$ and $1.65\times10^{-19}\unit{C}$, and the last step, $3.13\times10^{-19}\unit{C}$, is twice as large. Dividing by a unit near $1.6\times10^{-19}\unit{C}$ gives almost whole numbers. A line $q = ne$ through the origin, fitted by *least squares*, gives $e = 1.60\times10^{-19}\unit{C}$, in agreement with the exact SI value $1.602176634\times10^{-19}\unit{C}$.

**Without the slip correction** the same data would give $1.89\times10^{-19}\unit{C}$, $18\,\%$ too large. The charges would still be equally spaced, but by the wrong amount.

## Checks

- **Dimensions.** $\eta r v/E$ has units $\mathrm{(Pa\,s)\,m\,(m/s)/(N/C)}$. Since $\mathrm{Pa\,m^2} = \mathrm{N}$, this is $\mathrm{C}$.
- **A balanced drop.** Setting $v_\text{r}=0$ gives $qE = $ weight. For the drop above with $n = 3$ this happens at $147\unit{V}$. One could measure $q$ by finding that voltage, but the fall is still needed for the radius.
- **An uncharged drop.** For $q=0$ the formula gives $v_\text{r} = -v_\text{f}$: the drop keeps falling whatever the field.
- **Terminal speed.** The time constant is $m/b\approx6\unit{\mu s}$, so the drop reaches its steady speed long before anyone can press a stopwatch.

## Sources of error and common mistakes

- **The viscosity.** Since $r\propto\sqrt\eta$, the uncorrected charge varies as $\eta^{3/2}$: an error of $1\,\%$ in $\eta$ becomes $1.5\,\%$ in $e$. Millikan's final value, $1.592\times10^{-19}\unit{C}$, was $0.6\,\%$ low, more than his quoted error of $0.1\,\%$, because the accepted viscosity of air was wrong. An error common to all drops is not reduced by measuring more drops.
- **Choosing drops with large charges.** With $30$ charges, neighbouring values differ by $3\,\%$, about the size of the timing errors, and the steps vanish in the noise. Slow drops with few charges are best.
- **Assuming what is to be shown.** Dividing each charge by the known $e$ and rounding will always give integers. A fair analysis looks for equal spacing first, and asks whether another unit would fit as well.
- **Brownian motion.** Air molecules jostle the drop. For the example, the random displacement in $18\unit{s}$ is about $0.03\unit{mm}$, or $3\,\%$ of the path, so each time should be measured repeatedly and averaged.
- **Air currents and evaporation.** The chamber is closed, and the oil is of a type with very low vapour pressure, so that the drop keeps its mass while it is observed.
- **Discarding data silently.** Millikan's notebooks contain drops that he left out of the publication. Historians have argued about whether he was right to do so; according to one study, the choice changed the result little but made the quoted error smaller.

## Connections

The experiment gives direct evidence for the quantization stated in [electric charge](../../electromagnetism/electrostatics-in-vacuum/electric-charge.md), by means of [terminal velocity](../../mechanics/newtonian-dynamics/terminal-velocity.md) and [viscous drag](../../mechanics/newtonian-dynamics/drag-forces.md). Together with the *electron charge-to-mass ratio* it fixes the electron's mass, $m = 1.602\times10^{-19}/(1.759\times10^{11})\unit{kg} = 9.11\times10^{-31}\unit{kg}$. Since 2019 the value of $e$ is exact by definition in the SI, so today the experiment tests the apparatus, or the viscosity of air, more than the constant.
