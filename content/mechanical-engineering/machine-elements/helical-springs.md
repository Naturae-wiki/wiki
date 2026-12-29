---
id: mechanical-engineering/machine-elements/helical-springs
title: "Springs in machines"
summary: "Stiffness and stress of coil springs, leaf and disc springs, and springs in series and parallel."
prerequisites: [structural-engineering/strength-of-materials/torsion-of-shafts, mechanics/newtonian-dynamics/spring-force]
tags: [springs, torsion, stiffness, machine-elements]
aliases: ["molle elicoidali", "molle a balestra", "molle a tazza"]
references:
  - title: "Coil spring"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Coil_spring"
    license: "CC-BY-SA-4.0"
    note: "Checked: the wire of a tension or compression coil spring works in torsion and depends on the shear modulus; Young's modulus governs torsion springs. Formulas are derived here."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A straight steel wire is very hard to stretch by hand, but the same wire wound into a coil is easily pulled or squeezed. The steel has not become softer. The shape has changed what the load does to it: when you compress a coil spring, the wire hardly shortens, it **twists**. Each short piece turns by a small angle, and a long wire adds up many small twists into a large movement. Leaf and disc springs work with other deformations, but the aim is the same: to obtain a chosen stiffness and store energy without overstressing the material. This page finds the stiffness and stress of these springs, and what happens when they are combined.

## The coil spring: force and twist

Let $D$ be the mean coil diameter, measured between wire centres, $d$ the wire diameter and $N$ the number of **active** coils, those free to deform. A force $F$ (in $\mathrm{N}$) acts along the axis of the coil. Cut the wire anywhere and look at the part of the spring above the cut. The force $F$ acts at distance $D/2$ from the wire, so equilibrium requires at the cut a transverse force $F$ and a moment

$$
T = \frac{FD}{2} .
$$

If the coils are nearly flat, with a small pitch angle, this moment is directed along the wire, so it is a torque. It is the same at every point, whatever the length of the spring.

From the [torsion of shafts](../../structural-engineering/strength-of-materials/torsion-of-shafts.md), a wire of length $\ell$ twists by $\varphi = T\ell/(GJ)$, with $J = \pi d^4/32$ and $G$ the shear modulus (in $\mathrm{Pa}$). The wire length is $\ell = \pi DN$. The deflection $\delta$ follows from energy: the work of the slowly applied force equals the energy stored in twisting,

$$
\tfrac12F\delta = \tfrac12T\varphi
\quad\Rightarrow\quad
\delta = \frac{D}{2}\,\varphi = \frac D2\cdot\frac{FD}{2}\cdot\frac{\pi DN}{G\,\pi d^4/32} = \frac{8FD^3N}{Gd^4} .
$$

The **spring rate** $k = F/\delta$, in $\mathrm{N/m}$ or $\mathrm{N/mm}$, is therefore

$$
k = \frac{Gd^4}{8D^3N} .
$$

This is the constant $k$ of [Hooke's law](../../mechanics/newtonian-dynamics/spring-force.md), now expressed through geometry and material. The fourth power is important: a wire 5% thicker makes the spring 22% stiffer.

![Left: a coil spring cut along its axis, with D/d = 8. The axial force F acts at a distance D/2 from the wire, so every section of the wire carries the torque FD/2. Right: force against deflection for disc springs, up to flattening, for four ratios of cone height h to thickness t. The unit F1 is the force that would flatten a disc with h = t.](../../../figures/mechanical-engineering/machine-elements/coil-and-disc-springs.svg)

## Stress in the wire

Torsion alone gives the surface stress $16T/(\pi d^3) = 8FD/(\pi d^3)$. Two effects raise it at the inner side of the coil. The transverse force $F$ adds a direct shear. The curvature matters too: a fibre on the inside of the bend is shorter than one on the outside, and suffers the same twist over less length. Both depend on the **spring index** $C = D/d$. The usual correction is the **Wahl factor**:

$$
\tau_\text{max} = K_W\,\frac{8FD}{\pi d^3}, \qquad
K_W = \frac{4C - 1}{4C - 4} + \frac{0.615}{C} .
$$

For a large index $K_W \to 1$ and the simple formula returns. Springs with $C$ below about 4 are hard to wind and strongly stressed on the inside. Those above about 12 are floppy and tangle easily.

**Worked example.** A steel compression spring has $d = 4.0\unit{mm}$, $D = 32\unit{mm}$, $N = 8$ and $G = 80\unit{GPa}$, and carries $F = 200\unit{N}$. Working in newtons and millimetres,

$$
k = \frac{80\,000\cdot4.0^4}{8\cdot32^3\cdot8} = 9.77\unit{N/mm}, \qquad
\delta = \frac{200}{9.77} = 20.5\unit{mm} .
$$

The index is $C = 8$ and $K_W = 1.184$. The uncorrected stress is $255\unit{MPa}$, so $\tau_\text{max} = 302\unit{MPa}$. The stored energy is $\tfrac12F\delta = 2.05\unit{J}$, in a wire of only $79\unit{g}$. With one closed coil at each end, the spring becomes solid at a length of $(8 + 2)\cdot4.0 = 40\unit{mm}$, so its free length must be more than $60.5\unit{mm}$ to leave some gap at this load.

## Leaf and disc springs

**Leaf springs** bend. A cantilever of length $L$, width $b$ and thickness $t$, loaded by $F$ at its tip, is stressed most at the root, by $6FL/(bt^2)$. The rest of the material is badly used. If the width falls linearly to zero at the tip, moment and width decrease together and the surface stress is the same everywhere. The curvature is then constant, $1/\rho = M/(EI) = 12FL/(Eb_0t^3)$, where $b_0$ is the root width, and the tip moves by $L^2/(2\rho)$:

$$
\delta = \frac{6FL^3}{Eb_0t^3}, \qquad \sigma = \frac{6FL}{b_0t^2} .
$$

A wide triangle is impractical, so it is cut into $n$ strips of width $b$, which are stacked: $b_0 = nb$. The leaves must be free to slide on each other. For $F = 1000\unit{N}$, $L = 500\unit{mm}$, and five steel leaves of $60\unit{mm}$ by $8\unit{mm}$ with $E = 206\unit{GPa}$, this gives $\sigma = 156\unit{MPa}$ and $\delta = 23.7\unit{mm}$. Rubbing between the leaves also gives some damping.

**Disc springs**, or Belleville washers, are shallow cones of sheet that are pressed flat. They give large forces in little space. Let $D_e$ be the outer diameter, $t$ the thickness, $h$ the free height of the cone and $s$ the deflection. The usual approximate theory, quoted here without proof, gives

$$
F = \frac{4E\,s}{(1 - \nu^2)\,M D_e^2}\left[(h - s)\left(h - \frac s2\right)t + t^3\right] ,
$$

where $\nu$ is Poisson's ratio and $M$ a number that depends on the ratio of the diameters, $0.69$ for a ratio near 2. The curve is not a straight line. The derivative of $s[(h - s)(h - s/2) + t^2]$ is $h^2 - 3hs + \tfrac32s^2 + t^2$, whose least value, at $s = h$, is $t^2 - \tfrac12h^2$. So:

- for small $h/t$ the spring is nearly linear;
- for $h/t = \sqrt2$ the stiffness vanishes at flattening, and the force is almost constant before it;
- for $h/t > \sqrt2$ the force passes a maximum and then *decreases*, so under a constant load the disc can snap through.

A steel disc ($E = 206\unit{GPa}$, $\nu = 0.3$) with $D_e = 50\unit{mm}$, inner diameter $25.4\unit{mm}$, $t = 2.0\unit{mm}$ and $h = 1.4\unit{mm}$ needs $5.9\unit{kN}$ to be flattened, only $1.4\unit{mm}$ of travel.

## Springs in series and parallel

In **parallel** the springs have the same deflection and their forces add: $k = k_1 + k_2$. In **series** they carry the same force and their deflections add: $1/k = 1/k_1 + 1/k_2$. The result is softer than either spring.

A coil spring is itself a series of coils, and this explains why $k \propto 1/N$. Cutting the example spring in half gives two springs of $19.5\unit{N/mm}$, not two of half the stiffness. Disc springs use both rules. Discs nested the same way are in parallel and double the force. Discs stacked in alternate directions are in series and double the travel.

What decides is the shared quantity, not the drawing. A mass held between two springs, one on each side, looks like a series arrangement, but both springs change length by the same amount, so their stiffnesses add.

## Checks, mistakes and limits

- **Dimensions.** $Gd^4/D^3$ is in $\mathrm{(N/m^2)\,m^4/m^3} = \mathrm{N/m}$.
- **Energy.** The simple formulas give an energy per unit volume of $\tau^2/(4G)$, with $\tau$ the uncorrected surface stress. For $255\unit{MPa}$ this is $0.203\unit{MJ/m^3}$. Times the wire volume, $1.01\times10^{-5}\unit{m^3}$, it returns $2.05\unit{J}$.
- **Using Young's modulus for a coil spring under axial force.** The wire twists, so $G$ matters. In a *torsion spring*, whose ends are turned about the axis, the wire bends and $E$ matters.
- **Counting all coils.** Closed end coils rest on their seats and do not deflect.
- **Using the outer diameter for $D$.** In the example, $36$ in place of $32\unit{mm}$ makes the computed rate 30% too low.
- **Stronger steel for a stiffer spring.** Heat treatment changes the strength greatly but $G$ very little. Stiffness comes from geometry.
- **Long slender compression springs** can bow sideways, like [columns](../../structural-engineering/strength-of-materials/column-buckling.md), and need a guide.
- **Fast loading.** The spring has mass and its own vibrations. With both ends held, the lowest frequency is $\tfrac12\sqrt{k/m_s}$, where $m_s$ is the active mass; in the example it is $175\unit{Hz}$. Excitation near it makes coils surge and may cause clashing.

Because springs are often loaded millions of times, [fatigue](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md) commonly sets the permitted stress. Spring stiffness is the starting quantity of [vibration isolation](../mechanisms-and-vibrations/vibration-isolation.md) and keeps the follower on its [cam](../mechanisms-and-vibrations/cams-and-followers.md). The same series and parallel rules describe a [bolted joint](bolted-and-welded-joints.md), where the bolt and the plates are the springs.
