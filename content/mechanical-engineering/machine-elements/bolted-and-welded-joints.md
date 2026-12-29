---
id: mechanical-engineering/machine-elements/bolted-and-welded-joints
title: "Bolted and welded joints"
summary: "Preload and tightening torque, how a joint shares the external load, and the strength of fillet welds."
prerequisites: [structural-engineering/strength-of-materials/axial-loading, structural-engineering/strength-of-materials/stress-concentrations]
tags: [bolts, preload, welds, joints, machine-elements]
aliases: ["collegamenti bullonati e saldati", "giunzioni bullonate", "serraggio delle viti"]
references:
  - title: "Bolted joint"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bolted_joint"
    license: "CC-BY-SA-4.0"
    note: "Checked: load sharing by stiffness, 50/40/10% torque split, nut factor 0.20 for friction 0.15, torque-wrench scatter of 25-35%, preload of 75% of proof load, effect on fatigue. Welds are derived here."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Tightening a bolt does more than stop the nut from falling off. It stretches the bolt like a very stiff spring, and the stretched bolt squeezes the plates together. A joint tightened in this way behaves almost like one solid piece. When a load tries to pull the plates apart, most of it is used up in relieving the squeeze, and the bolt hardly notices. This hidden force, the **preload**, is the most important quantity in a bolted joint, and it is also hard to control. A welded joint has no such spring: it is one continuous piece of metal, and the question there is how much area carries the force.

## From torque to preload

Let $F_i$ be the preload (in $\mathrm{N}$) and $T$ the torque on the nut (in $\mathrm{N\,m}$). Turn the nut slowly by one full turn against a constant force $F_i$. The work done, $2\pi T$, goes to three places.

- **Stretching.** The nut advances by the thread pitch $p$: work $F_ip$.
- **Thread friction.** The thread flanks are inclined at the half-angle $\alpha = 30^\circ$ for ISO metric threads, so the normal force on them is about $F_i/\cos\alpha$. With friction coefficient $\mu$ and mean thread radius $r_2$, the work is $2\pi r_2\,\mu F_i/\cos\alpha$.
- **Friction under the nut.** At the mean radius $r_h$ of the bearing face, the work is $2\pi r_h\,\mu F_i$.

Dividing by $2\pi$,

$$
T = F_i\left(\frac{p}{2\pi} + \frac{\mu r_2}{\cos\alpha} + \mu r_h\right) = KF_id .
$$

This neglects the small helix angle of the thread. The right-hand form collects everything into the dimensionless **nut factor** $K$, with $d$ the nominal diameter.

**Example.** An M12 bolt has $p = 1.75\unit{mm}$, $r_2 = 5.43\unit{mm}$ and a tensile stress area $A_t = 84.3\unit{mm^2}$. Its nut has $r_h = 7.75\unit{mm}$. For strength class 8.8 the proof stress, the largest at which no permanent stretch is accepted, is $580\unit{MPa}$. Aim for a preload of 75% of that:

$$
F_i = 0.75\cdot580\cdot84.3 = 36.7\unit{kN} .
$$

With $\mu = 0.15$ the bracket is $0.279 + 0.941 + 1.163 = 2.382\unit{mm}$, so $T = 87\unit{N\,m}$ and $K = 0.20$. Only 12% of the torque stretches the bolt. The threads take 39% and the nut face 49%.

This explains the difficulty. If the surfaces are better lubricated than assumed and $\mu = 0.10$, the same $87\unit{N\,m}$ gives $52\unit{kN}$, that is $616\unit{MPa}$, above the proof stress. A torque wrench measures torque, not preload, and the scatter in preload is typically some 25 to 35%.

## How the joint shares a load

Model the bolt and the squeezed part of the plates as two springs with stiffness $k_b$ and $k_m$ (in $\mathrm{N/m}$), as for bars under [axial load](../../structural-engineering/strength-of-materials/axial-loading.md). After tightening, the bolt is in tension $F_i$ and the plates are in compression $F_i$.

Now an external force $P$ pulls the plates apart, applied, in this simple model, at the bolt head and the nut. While the plates still touch, bolt and plates lengthen by the same $\Delta\delta$. The bolt tension rises by $k_b\Delta\delta$ and the clamping force $F_c$ falls by $k_m\Delta\delta$. Equilibrium of one plate requires $P = F_b - F_c$, hence $P = (k_b + k_m)\Delta\delta$ and

$$
F_b = F_i + CP, \qquad F_c = F_i - (1 - C)P, \qquad C = \frac{k_b}{k_b + k_m} .
$$

The number $C$ is the **joint constant**. The equations hold until $F_c = 0$, where the plates **separate**, at

$$
P_\text{sep} = \frac{F_i}{1 - C} .
$$

Beyond that the bolt carries everything, $F_b = P$.

![Left: forces in the example joint against external load. The bolt force (solid) rises slowly until the plates separate at 45 kN; the clamping force (dashed) falls to zero there. The dotted line is a bolt without preload; dots mark P = 20 kN. Right: section of a fillet weld with equal legs. The throat is the shortest way through the weld.](../../../figures/mechanical-engineering/machine-elements/preloaded-joint-and-fillet-weld.svg)

**Example, continued.** The bolt clamps steel plates with a total thickness of $40\unit{mm}$, and $E = 205\unit{GPa}$. Taking $A_t$ over the whole length, $k_b = EA_t/L = 432\unit{kN/mm}$. The pressure spreads in the plates, and a rough model replaces the squeezed region by a ring of outer diameter $25\unit{mm}$ and inner diameter $13\unit{mm}$. Its area is $358\unit{mm^2}$, so $k_m = 1835\unit{kN/mm}$ and $C = 0.19$.

Let $P$ vary between $0$ and $20\unit{kN}$.

| | no load | $P = 20\unit{kN}$ |
|---|---|---|
| bolt force | $36.7\unit{kN}$ | $40.5\unit{kN}$ |
| clamping force | $36.7\unit{kN}$ | $20.5\unit{kN}$ |

The bolt feels only $3.8\unit{kN}$ of the $20\unit{kN}$. Its stress amplitude is $3.8/2$ divided by $A_t$, or $23\unit{MPa}$. Without preload the same load would give $119\unit{MPa}$, more than five times as much. Threads are severe [stress concentrations](../../structural-engineering/strength-of-materials/stress-concentrations.md), so this reduction can decide whether the bolt survives [fatigue](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md). The mean stress is higher with preload, but in bolts the smaller amplitude normally matters more.

Now let the preload come out 30% too low, at $25.7\unit{kN}$. Separation moves from $45$ to $32\unit{kN}$, and the clamping force left at $P = 20\unit{kN}$ is only $9.5\unit{kN}$. A joint is therefore checked twice: against overloading with the highest likely preload, and against opening with the lowest.

**Loads across the bolt.** If the plates are pulled sideways, friction resists up to $\mu F_c$ at each interface. With $\mu = 0.15$ and no external tension, that is $5.5\unit{kN}$ here. Beyond it the plates slip until the shank bears on the hole. Repeated slip can also unscrew the nut.

## Strength of a fillet weld

A **fillet weld** fills the corner between two plates with metal of roughly triangular section. Let both legs have length $z$. Suppose the weld, of length $\ell$, carries a force $F$ along its length. On a plane through the root at angle $\theta$ to one leg, the path through the triangle has length

$$
s(\theta) = \frac{z}{\cos\theta + \sin\theta} .
$$

The mean shear stress $F/(s\ell)$ is greatest where $s$ is smallest. The denominator is greatest at $\theta = 45^\circ$, where it equals $\sqrt2$. The shortest path is the **throat**:

$$
a = \frac{z}{\sqrt2} = 0.707\,z, \qquad \tau = \frac{F}{a\,\ell} .
$$

When the force is across the weld, the throat carries both normal and shear stress. A common simplification, on the safe side, is to divide the whole force by the throat area and compare it with the shear strength in every case.

**Example.** A bar is joined to a plate by two side welds with $z = 6\unit{mm}$ and $\ell = 80\unit{mm}$ each, and pulls with $60\unit{kN}$. The throat is $a = 4.24\unit{mm}$, so

$$
\tau = \frac{60\,000}{2\cdot4.24\cdot80} = 88\unit{MPa} .
$$

As an illustration, the simplified method of Eurocode 3 for a steel with tensile strength $360\unit{MPa}$ gives a design strength of $360/(\sqrt3\cdot0.8\cdot1.25) = 208\unit{MPa}$, so these welds could carry a design force of $141\unit{kN}$. Codes also set minimum sizes and rules for effective length, and values differ between countries.

## Checks, mistakes and limits

- **Dimensions.** $F_ip/2\pi$ is a force times a length, a torque. $C$ is a ratio of stiffnesses.
- **Limiting cases.** Very stiff plates ($k_m \to \infty$) give $C \to 0$: the bolt force stays at $F_i$ until separation. A soft gasket gives $C \to 1$, and the bolt feels nearly all of $P$.
- **Adding preload and load.** $F_b = F_i + P$ is wrong for stiff plates. In the example it gives $56.7$ instead of $40.5\unit{kN}$.
- **Tightening less "to spare the bolt".** Low preload brings separation closer and raises the load variation.
- **Forgetting settlement.** Surfaces flatten after tightening. Here the bolt stretches by only $85\unit{\mu m}$ and the plates shorten by $20\unit{\mu m}$, so $5\unit{\mu m}$ of flattening costs about 5% of the preload. Long bolts are less sensitive.
- **Using the leg instead of the throat.** It underestimates the weld stress by 29%.
- **Checking welds for steady load only.** The edge of a weld is a notch, often with tensile residual stress, and is a common starting point for fatigue cracks.
- **Loads off the axis.** A force that does not pass through the joint also bends it, and levering of the plates can add to the bolt force.

How the joint is made, and what the heat does to the metal, is the subject of [welding](../manufacturing-and-reliability/welding.md). The idea of stiffness sharing returns in [springs](helical-springs.md) and in *statically indeterminate structures*. Hidden defects in welds are looked for by [nondestructive testing](../../materials-engineering/mechanical-behaviour/nondestructive-testing.md).
