---
id: mechanical-engineering/manufacturing-and-reliability/metal-forming
title: "Metal forming"
summary: "Rolling, forging, extrusion and sheet bending: forces from the flow stress, friction, and springback."
prerequisites: [materials-engineering/mechanical-behaviour/tensile-test, structural-engineering/strength-of-materials/yield-criteria]
tags: [metal-forming, rolling, forging, flow-stress, springback]
aliases: ["lavorazioni per deformazione plastica", "laminazione", "ritorno elastico"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Rolling (metalworking)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Rolling_(metalworking)
    license: CC-BY-SA-4.0
    note: "Checked: hot rolling is above the recrystallization temperature, cold below; friction limits the thickness reduction per pass, beyond it the rolls slip; rolls bend under load."
---

A ductile metal can be given a new shape without removing or melting any of it. Squeeze it, push it through a hole or bend it beyond yield, and it keeps most of the deformation. This is **metal forming**. Flat rolls thin a slab into sheet (*rolling*). Dies squeeze a hot billet into the shape of a crankshaft (*forging*). A ram pushes metal through an opening to make a long profile (*extrusion*). A punch bends a sheet (*bending*). In each case the engineer asks the same questions: how large is the force, what does friction add to it, and what happens when the tool lets go?

## Flow stress

The **flow stress** $\sigma_f$ (in $\mathrm{MPa}$) is the true stress needed to keep the metal deforming plastically in simple tension or compression. It is read from the true stress-strain curve of the [tensile test](../../materials-engineering/mechanical-behaviour/tensile-test.md). At large strain the elastic part is negligible and the volume stays constant.

- **Cold forming** takes place well below the recrystallisation temperature. The metal work-hardens, and a common approximation is $\sigma_f = K\varepsilon^n$, with $\varepsilon$ the true strain, $K$ in $\mathrm{MPa}$ and $n$ dimensionless.
- **Hot forming** takes place above it. New grains replace the deformed ones, so hardening largely disappears, and $\sigma_f$ is lower. It then depends strongly on the strain rate $\dot\varepsilon$, often as $\sigma_f = C\dot\varepsilon^{\,m}$.

Hot forming needs smaller forces and allows large reductions. Cold forming gives a stronger metal, a better surface and closer dimensions.

If the strain rises from $0$ to $\varepsilon$, the plastic work per unit volume is $\int_0^{\varepsilon}\sigma_f\,\dd\varepsilon'$. Dividing by $\varepsilon$ gives the **mean flow stress**, for the cold law

$$
\bar\sigma_f = \frac1\varepsilon\int_0^{\varepsilon}K\varepsilon'^{\,n}\,\dd\varepsilon' = \frac{K\varepsilon^n}{1+n} .
$$

This gives a quick estimate for extrusion. Pushing a billet from area $A_0$ to area $A_1$ gives a strain $\ln(A_0/A_1)$. When the ram moves by $s$, its work $Fs$ deforms the volume $A_0s$, so the ideal force is $F = A_0\,\bar\sigma_f\ln(A_0/A_1)$. Friction and internal shearing raise the real force above this value.

## Friction hill in forging

Squash a flat disc of radius $R$ and height $h$ between two flat dies. The metal must flow outwards, and friction on both faces opposes it. The pressure therefore has to be greater in the middle than at the edge.

Let $p(r)$ be the pressure on the dies, $\mu$ the friction coefficient, and $\sigma_r$ and $\sigma_\theta$ the radial and circumferential stresses, tension positive. Take a small sector between $r$ and $r + \dd r$ with angle $\dd\theta$. Friction pulls inwards on two faces, each of area $r\,\dd\theta\,\dd r$. The radial forces balance if

$$
\dd(\sigma_r r)\,h\,\dd\theta - \sigma_\theta\,h\,\dd r\,\dd\theta - 2\mu p\,r\,\dd r\,\dd\theta = 0 .
$$

A uniformly spreading disc has equal radial and circumferential strains, and therefore $\sigma_\theta = \sigma_r$. The balance reduces to

$$
\frac{\dd\sigma_r}{\dd r} = \frac{2\mu p}{h} .
$$

The axial stress is $-p$. Neglecting the effect of the friction shear on yielding, both [yield criteria](../../structural-engineering/strength-of-materials/yield-criteria.md) give $\sigma_r - (-p) = \sigma_f$, so $\dd\sigma_r = -\dd p$. Then $\dd p/p = -2\mu\,\dd r/h$. The outer edge is free, $\sigma_r = 0$, which means $p(R) = \sigma_f$. Integrating,

$$
p(r) = \sigma_f\,e^{2\mu(R - r)/h}, \qquad \bar p \approx \sigma_f\left(1 + \frac{2\mu R}{3h}\right) .
$$

The average uses $e^x \approx 1 + x$ and the mean of $R - r$ over the disc, which is $R/3$. The force is $F = \bar p\,\pi R^2$.

![Left: a disc between flat dies, with the radial stresses and the friction acting on one slab element. Right: the resulting pressure across a disc of 40 mm diameter for a friction coefficient of 0.10. The thinner the disc, the higher the peak, which is called the friction hill.](../../../figures/mechanical-engineering/manufacturing-and-reliability/friction-hill-upsetting.svg)

For $R = 20\unit{mm}$ and $\mu = 0.10$, the pressure at the centre is $1.11\,\sigma_f$ when $h = 40\unit{mm}$, but $2.72\,\sigma_f$ when $h = 4\unit{mm}$. Thin forgings are expensive in force, and lubrication matters most for them.

## Worked example: cold rolling a strip

A steel strip of width $w = 300\unit{mm}$ goes from $h_0 = 4.0$ to $h_1 = 3.0\unit{mm}$ between rolls of radius $R = 200\unit{mm}$, with $\mu = 0.08$. The metal is the model steel of the tensile test page, $K = 800\unit{MPa}$ and $n = 0.20$, starting annealed.

**Contact.** Each roll removes half the draft $h_0 - h_1$. By Pythagoras the contact length is $L \approx \sqrt{R(h_0 - h_1)} = \sqrt{200\cdot1.0} = 14.1\unit{mm}$.

**Can the rolls grip?** At entry the roll pressure $p$ pushes the strip back with a component $p\sin\alpha$, while friction pulls it in with $\mu p\cos\alpha$, where $\alpha$ is the contact angle. Entry without help needs $\mu \ge \tan\alpha \approx L/R$, so $h_0 - h_1 \le \mu^2R = 1.28\unit{mm}$. The pass is possible. This friction is necessary, whereas in forging it was only a cost.

**Flow stress.** The strip is wide and does not spread, so it deforms in plane strain. With von Mises, stress and strain are both multiplied by $2/\sqrt3$. The equivalent strain is $\tfrac{2}{\sqrt3}\ln(4/3) = 0.332$, and

$$
\bar\sigma_f = \frac{800\cdot0.332^{0.20}}{1.20} = 535\unit{MPa}, \qquad \tfrac{2}{\sqrt3}\,\bar\sigma_f = 618\unit{MPa} .
$$

**Force.** For a plane strip the friction hill gives an average factor of about $1 + \mu L/(2\bar h)$, with $\bar h = 3.5\unit{mm}$. This is $1.16$, so $\bar p = 717\unit{MPa}$ and

$$
F = \bar p\,wL = 717\cdot300\cdot14.1 = 3.04\times10^6\unit{N} = 3.04\unit{MN} .
$$

**Power.** Suppose the force acts at the middle of the contact. The torque on each roll is $FL/2 = 21.5\unit{kN\,m}$. If the strip leaves at about $2.0\unit{m/s}$, the rolls turn at about $10\unit{rad/s}$ and the two together need $430\unit{kW}$.

**Check.** The ideal plastic work per unit volume is $618\cdot\ln(4/3) = 178\unit{MJ/m^3}$. The volume flow is $0.300\cdot0.0030\cdot2.0 = 0.0018\unit{m^3/s}$, which gives $320\unit{kW}$. The estimated power is larger, as it must be, since it includes friction.

## Springback in bending

Bend a sheet of thickness $t$ to a radius $R_i$ measured at mid-thickness, large compared with $t$. If nearly the whole thickness has yielded without hardening, the stress is $+\sigma_Y$ in the outer half and $-\sigma_Y$ in the inner half. The moment per unit width is $M = \sigma_Y t^2/4$. Releasing the tool removes $M$, and the unloading is elastic. The curvature falls by $M/(EI)$, with $I = t^3/12$ per unit width:

$$
\frac1{R_i} - \frac1{R_f} = \frac{\sigma_Y t^2/4}{E\,t^3/12} = \frac{3\sigma_Y}{E\,t} .
$$

Here $R_f$ is the final radius. For $t = 2\unit{mm}$, $E = 210\unit{GPa}$ and $R_i = 50\unit{mm}$, a sheet with $\sigma_Y = 250\unit{MPa}$ opens to $R_f = 54.9\unit{mm}$. With $\sigma_Y = 700\unit{MPa}$ it opens to $66.7\unit{mm}$. Strong, thin sheets of low modulus spring back most. Toolmakers compensate by overbending. In the limit $\sigma_Y \to 0$ springback vanishes, as expected. For a wide sheet, plane strain changes $\sigma_Y$ and $E$ by moderate factors.

## Common mistakes and limits

- **Using the initial yield stress.** Cold metal hardens during the operation. Use the mean flow stress for work and power, and the final value for the force at the end of a forging stroke.
- **Applying the friction hill without a limit.** The friction shear $\mu p$ cannot exceed the shear yield stress of the metal. Beyond that the metal sticks to the die, and the exponential formula overestimates the pressure.
- **Treating the tools as rigid.** Rolls bend and flatten under load, so the strip can come out thicker in the middle than at its edges.
- **Forgetting residual stresses.** After springback the total moment is zero, but the stress at each depth is not.

The slab method ignores internal shearing and gives estimates, which finite element programs refine. The theory behind the flow is [plasticity](../../continuum-mechanics/stress-and-constitutive-laws/plasticity.md), and hardening by cold work is explained in [strengthening of metals](../../materials-engineering/microstructure-and-metals/strengthening-of-metals.md). Formed parts are often finished by [machining](machining.md), where the same plastic flow is concentrated in a very thin zone.
