---
id: structural-engineering/strength-of-materials/stress-concentrations
title: "Stress concentrations"
summary: "Why holes, notches and corners multiply the stress, stress concentration factors, and Saint-Venant's principle."
prerequisites: [structural-engineering/strength-of-materials/axial-loading]
tags: [stress-concentration, notches, saint-venant, strength-of-materials]
aliases: [concentrazione delle tensioni, effetto d'intaglio, principio di Saint-Venant]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Stress concentration"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Stress_concentration
    license: CC-BY-SA-4.0
    note: "Checked: definition of the factor and its independence of size, value 3 at a circular hole, elliptical-hole formula, sharp-crack limit, ductile and brittle behaviour, drilling a crack tip."
---

Drill a small hole in a wide plate and pull the plate. The hole removes very little material, so one might expect the stress to rise very little. In fact, at two points on the edge of the hole the stress is three times the stress far away, however small the hole is. The force that would have passed through the missing material must go round it, and it crowds into the material just beside the hole. Notches, grooves, threads and sharp inner corners act in the same way. Such a local rise is a **stress concentration**, and it is where cracks often start. A short distance away the disturbance has faded, and the simple formulas are valid again.

## The stress concentration factor

In [axial loading](axial-loading.md) the stress is the force divided by the area, $F/A$. This assumes that the stress is spread evenly, which is false close to a hole. We keep the simple formula as a **nominal stress** $\sigma_{\mathrm{nom}}$, in $\mathrm{MPa}$, and correct it with a dimensionless factor:

$$
\sigma_{\max} = K_t\,\sigma_{\mathrm{nom}} .
$$

For a linear elastic, isotropic material in a plane problem, $K_t$ depends on the shape and the type of load, not on the size of the part or on Young's modulus. If every dimension is doubled at the same nominal stress, the peak stress is unchanged. Engineers read $K_t$ from charts or fitted formulas, or compute it numerically.

The nominal stress needs a definition. For a plate of width $w$ and thickness $t$ with a central hole of diameter $d$, one can use the **gross** section, $F/(wt)$, or the **net** section, $F/[(w-d)t]$. The peak stress is the same, so the two factors differ, and a chart must say which one it uses.

## Why three at a circular hole

Take a wide plate under a uniform tension $\sigma$, with a circular hole of radius $a$. Use polar coordinates: $r$ is the distance from the centre and $\theta$ the angle from the direction of the pull. The pull is the sum of two simpler loads, each of size $\sigma/2$:

- equal tension $\sigma/2$ in both directions of the plate;
- tension $\sigma/2$ along the pull and compression $\sigma/2$ across it, which is a pure shear.

Added together they give $\sigma$ along the pull and zero across it. In a linear material the stresses add too.

**First load.** For equal tension $p$ in all directions of the plate, the elastic solution around the hole is

$$
\sigma_r = p\left(1 - \frac{a^2}{r^2}\right), \qquad
\sigma_\theta = p\left(1 + \frac{a^2}{r^2}\right) .
$$

The radial stress is zero at the free edge $r = a$, and both tend to $p$ far away. At the edge the hoop stress is $\sigma_\theta = 2p$.

**Second load.** For tension $q$ along $\theta = 0$ and compression $q$ across it, the solution is

$$
\begin{aligned}
\sigma_r &= q\cos2\theta\left(1 - \frac{4a^2}{r^2} + \frac{3a^4}{r^4}\right), \\
\sigma_\theta &= -q\cos2\theta\left(1 + \frac{3a^4}{r^4}\right), \\
\tau_{r\theta} &= -q\sin2\theta\left(1 + \frac{2a^2}{r^2} - \frac{3a^4}{r^4}\right) .
\end{aligned}
$$

At $r = a$ both brackets on the free surface vanish, $1 - 4 + 3 = 0$ and $1 + 2 - 3 = 0$, as they should. Far away the pure shear state remains. These stresses also satisfy equilibrium and the compatibility of strains, so they are the solution. At the edge $\sigma_\theta = -4q\cos2\theta$.

**Sum.** With $p = q = \sigma/2$, the stress along the edge of the hole is

$$
\sigma_\theta(a, \theta) = \sigma\,(1 - 2\cos2\theta) .
$$

Beside the hole, at $\theta = 90^\circ$, it is $3\sigma$, so $K_t = 3$. At $\theta = 0$, on the line of the pull, it is $-\sigma$: there the edge is compressed. Along the section through the hole, perpendicular to the pull,

$$
\sigma_\theta(r, 90^\circ) = \frac{\sigma}{2}\left(2 + \frac{a^2}{r^2} + \frac{3a^4}{r^4}\right) .
$$

**Check by equilibrium.** The extra force on one side of the hole, per unit thickness, is

$$
\int_a^\infty \left(\sigma_\theta - \sigma\right)\dd r
= \frac{\sigma}{2}\left(a + a\right) = \sigma a .
$$

This is exactly the force that half of the missing material would have carried. The force has gone round the hole.

![Left: stress along the section beside a circular hole in a wide plate, three times the distant stress at the edge and close to it a few radii away. Right: for a plate of finite width, the factor based on the gross section (dashed) rises with hole size, while the one based on the net section (solid) falls. Dots mark the worked example.](../../../figures/structural-engineering/strength-of-materials/hole-stress-concentration.svg)

**Sharper shapes.** For an elliptical hole with half-width $a$ across the pull and half-length $b$ along it, elasticity theory gives, at the ends of the width,

$$
K_t = 1 + \frac{2a}{b} = 1 + 2\sqrt{\frac{a}{\rho}} ,
$$

where $\rho = b^2/a$ is the radius of curvature at those ends. A circle, $a = b$, returns 3. A hole three times as wide as it is long gives 7. As $\rho$ goes to zero the factor grows without limit, so for a crack this method stops being useful and [fracture mechanics](../../continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md) takes over.

## Worked example: a steel strip with a hole

A strip $w = 100\unit{mm}$ wide and $t = 10\unit{mm}$ thick, with a central hole $d = 20\unit{mm}$, carries $F = 60\unit{kN}$. The yield stress is $235\unit{MPa}$.

- Gross stress: $60\,000/(100 \times 10) = 60\unit{MPa}$.
- Net stress: $60\,000/(80 \times 10) = 75\unit{MPa}$.
- Factor on the net section, from the common approximation $K_t \approx 2 + (1 - d/w)^3$: $2 + 0.8^3 = 2.51$.
- Peak stress: $2.51 \times 75 = 188\unit{MPa}$, which is $3.14$ times the gross stress.

The average net stress is about a third of the yield stress, but the peak is at 80% of it. The edge of the hole starts to yield at a force of $60 \times 235/188 = 75\unit{kN}$. If the steel is ductile, the yielded zone then stops taking more stress and passes the extra load to its neighbours. Neglecting hardening, the whole net section yields at about $235 \times 800 = 188\unit{kN}$. So for a steady load on a ductile metal the peak often matters little. For a brittle material, or for a load repeated many times, it can decide the life of the part.

**Limiting case.** As $d/w \to 0$ the approximation gives $2 + 1 = 3$, the wide plate result.

## Saint-Venant's principle

How far does the disturbance reach? The formula for the section beside the hole gives $1.22\,\sigma$ at $r = 2a$ and $1.04\,\sigma$ at $r = 4a$. The effect has almost gone after a distance of about one or two hole diameters.

This illustrates **Saint-Venant's principle**: if the loads on a small part of a body are replaced by others with the same resultant force and moment, the stresses change noticeably only near that part, within a distance comparable to its size. In a long flat strip of width $w$ pulled at its ends, the part of the stress that depends on how the force is applied decays, to leading order, as $\mathrm{e}^{-4.21x/w}$, where $x$ is the distance from the end. At $x = w$ the factor is about $0.015$. This is why $F/A$ is reliable away from the grips of a bar.

The principle has limits. In thin-walled open sections and in strongly anisotropic materials, such as [fibre composites](../../materials-engineering/ceramics-polymers-composites/fibre-composites.md), end effects can reach much further.

## Common mistakes and limits

- **Mixing gross and net.** Using $K_t = 2.51$ with the gross stress in the example gives $151\unit{MPa}$, which is 20% too low.
- **Thinking a small hole is harmless.** For a round hole in a wide plate the factor stays 3 at any size. The size changes the volume under high stress, not the peak.
- **Using $K_t$ after yield.** It is an elastic factor and overestimates the peak stress once the material flows.
- **Thinking that removing material always does harm.** Shallow relief grooves beside a sharp notch can lower the peak stress by guiding the force around it more gradually, and drilling a round hole at the tip of a crack can slow its growth by blunting the tip.

Near a notch the stress is usually not uniaxial, so the full state should be compared with yield through the [yield criteria](yield-criteria.md). Under repeated loads, notches are the usual starting point of [fatigue](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md), which is why [shaft design](../../mechanical-engineering/machine-elements/shaft-design.md) pays attention to shoulders, keyways and grooves.
