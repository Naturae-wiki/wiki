---
id: aerospace-engineering/flight-mechanics/aircraft-structures-and-flutter
title: "Aircraft structures and flutter"
summary: "Load factors and the flight envelope, spars, ribs and stressed skins, and the coupling of bending and twist that causes flutter."
prerequisites: [structural-engineering/strength-of-materials/torsion-of-shafts, mechanics/oscillations/coupled-oscillators, aerospace-engineering/flight-mechanics/steady-level-flight, structural-engineering/strength-of-materials/stresses-in-beams]
tags: [aircraft-structures, load-factor, flutter, aeroelasticity]
aliases: [strutture aeronautiche, fattore di carico, sbattimento alare]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Aeroelasticity
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Aeroelasticity
    license: CC-BY-SA-4.0
    note: "Checked in words: flutter as a dynamic instability with positive feedback, divergence, mass balance of control surfaces, ground vibration and flight flutter tests."
---
A wing must be **strong** enough to carry several times the weight of the aircraft, and **stiff** enough to keep its shape in a fast stream of air. These are two different demands. Strength decides how hard the pilot may pull. Stiffness decides how fast the aircraft may fly, because a flexible wing changes its own lift when it twists. Bending and twisting can then feed each other, take energy from the airstream and grow into a violent oscillation called **flutter**. More engine power or a gentler pilot does not cure it: below a certain speed it dies out, above that speed it grows.

## Load factor and flight envelope

The **load factor** is the ratio of lift to weight, $n = L/W$, a pure number. In [steady level flight](steady-level-flight.md) $n = 1$. In a level turn banked at angle $\phi$ the vertical part of the lift holds the weight, $L\cos\phi = W$, so $n = 1/\cos\phi$: a bank of $60^\circ$ gives $n = 2$.

At speed $V$, in air of density $\rho$, a wing of area $S$ gives at most $L = \tfrac12\rho V^2SC_{L,\text{max}}$. This equals $W$ at the stall speed $V_s$, so

$$
n_\text{max}(V) = \left(\frac{V}{V_s}\right)^2 .
$$

The structure sets a second limit, the **limit load factor** $n_\text{lim}$, the largest value expected in service. The two limits meet at $V_A = V_s\sqrt{n_\text{lim}}$. Below $V_A$ the wing stalls before a single full nose-up pull can reach $n_\text{lim}$. Above it, the pilot can overload the structure.

Gusts add load without any action by the pilot. A sudden upward gust of speed $U \ll V$ raises the angle of attack by $U/V$. If $a_w$ is the lift slope of the wing per radian, then

$$
\Delta n = \frac{\tfrac12\rho V^2S\,a_w\,U/V}{W} = \frac{\rho\,U\,V\,a_w}{2\,(W/S)} .
$$

The load grows with speed and falls with **wing loading** $W/S$, in $\mathrm{N/m^2}$: a light wing loading gives a rough ride. The figure collects these limits.

![Flight envelope of a light aircraft at sea level: load factor against airspeed. The shaded region is allowed. It is bounded by stall (curves), by the limit load factors (horizontal lines) and by the greatest permitted speed (vertical line). Dashed lines show the load factor produced by sudden vertical gusts of 7.5 m/s met in level flight, drawn up to 55 m/s; where the upper line lies outside the stall curve, the wing stalls before it reaches that load.](../../../figures/aerospace-engineering/flight-mechanics/manoeuvre-envelope.svg)

## How a wing carries its load

A wing is a cantilever beam fixed at the fuselage. Three groups of parts share the work.

- **Spars** run along the span. Their top and bottom flanges, the caps, carry the bending as a pair of forces: with upward lift the top is compressed and the bottom stretched. If the caps are a height $h$ apart and take the whole moment $M$, each force is $M/h$, as in the [bending of beams](../../structural-engineering/strength-of-materials/stresses-in-beams.md). The thin web between them carries the shear.
- **The stressed skin** closes the section into a tube, which resists torsion.
- **Ribs and stringers** hold the aerofoil shape. They also divide the skin into small panels, so that the compressed side does not [buckle](../../structural-engineering/strength-of-materials/column-buckling.md) too early.

For torsion, consider a thin closed tube of wall thickness $t$. Equilibrium of a piece of wall requires the **shear flow** $q = \tau t$, in $\mathrm{N/m}$, to be the same all round. An element $\dd s$ of the wall at perpendicular distance $r_\perp$ from the axis gives the torque $q\,r_\perp\,\dd s$. Since $r_\perp\,\dd s$ is twice the area of the thin triangle seen from the axis, the total torque is

$$
T = q\oint r_\perp\,\dd s = 2A_\text{c}\,q ,
$$

where $A_\text{c}$ is the area enclosed by the wall. The strain energy per unit length, $\oint q^2/(2Gt)\,\dd s$, equals the work $\tfrac12T\theta'$ of the torque, with $G$ the shear modulus and $\theta'$ the twist per unit length. For uniform $t$ and perimeter $s$,

$$
\theta' = \frac{T\,s}{4A_\text{c}^2\,G\,t} = \frac{T}{GJ_\text{c}}, \qquad J_\text{c} = \frac{4A_\text{c}^2\,t}{s} .
$$

If the same tube is cut open along its length, its stiffness drops to that of a [thin open section](../../structural-engineering/strength-of-materials/torsion-of-shafts.md), $J_\text{o} = st^3/3$. A box $0.70\unit{m}$ wide and $0.20\unit{m}$ high, with walls of $1.0\unit{mm}$, has $A_\text{c} = 0.14\unit{m^2}$ and $s = 1.8\unit{m}$. Then $J_\text{c} = 4.36\times10^{-5}\unit{m^4}$ and $J_\text{o} = 6.0\times10^{-10}\unit{m^4}$, about $73\,000$ times less. For this reason openings in a wing box need stiff covers or strong frames.

## Why bending and twist feed each other

Take a unit length of wing held by springs. It can rise by $w$ (positive up) and twist by $\alpha$ (nose up) about the **elastic axis**, the line where a vertical force causes no twist. Per metre of span the mass is $m$, the moment of inertia about the axis is $I$, and the spring constants are $K_w$ and $K_\alpha$. Two offsets couple the motions:

- the centre of mass lies a distance $x$ **behind** the elastic axis;
- the extra lift acts at the quarter chord, a distance $e$ **in front** of it.

A point $\xi$ behind the axis has height $w - \xi\alpha$. The kinetic energy is then $\tfrac12m\dot w^2 - S_\alpha\dot w\dot\alpha + \tfrac12I\dot\alpha^2$, with $S_\alpha = mx$. In the simplest model the lift follows the twist at once: $\Delta L = Q\alpha$ with $Q = \tfrac12\rho V^2c\,a$, where $c$ is the chord and $a$ the lift slope. Its moment is $e\,Q\alpha$. The equations of motion about equilibrium are

$$
\begin{aligned}
m\ddot w - S_\alpha\ddot\alpha + K_ww &= Q\alpha , \\
I\ddot\alpha - S_\alpha\ddot w + K_\alpha\alpha &= e\,Q\alpha .
\end{aligned}
$$

These are [coupled oscillators](../../mechanics/oscillations/coupled-oscillators.md) with one new feature: $Q\alpha$ enters the first equation, but no matching term in $w$ enters the second. The coupling is not symmetric, so it does not come from a potential energy, and it can deliver net work over a cycle.

Insert $w, \alpha \propto e^{\lambda t}$. A nonzero solution needs a zero determinant:

$$
(m\lambda^2 + K_w)(I\lambda^2 + K_\alpha - eQ) - S_\alpha\lambda^2(S_\alpha\lambda^2 + Q) = 0 ,
$$

which is $P_2\lambda^4 + P_1\lambda^2 + P_0 = 0$ with

$$
P_2 = mI - S_\alpha^2, \quad P_1 = mK_\alpha + IK_w - (me + S_\alpha)Q, \quad P_0 = K_w(K_\alpha - eQ) .
$$

**Divergence.** If $P_0 = 0$, one root is $\lambda = 0$. The spring can no longer hold the twist at $eQ = K_\alpha$, and the wing twists off without oscillating.

**Flutter.** While both roots $\lambda^2$ are real and negative, the section oscillates at two frequencies. As $Q$ grows they approach each other. When $P_1^2 = 4P_2P_0$ they merge, and beyond that $\lambda^2$ is complex. The four values of $\lambda$ then include a conjugate pair with positive real part: an oscillation that grows.

The energy comes from a phase lag. If $\alpha = \alpha_0\cos\omega t$ and $w = w_0\cos(\omega t - \delta)$, the mean power of the lift is $\langle Q\alpha\,\dot w\rangle = \tfrac12\omega Q\alpha_0w_0\sin\delta$. When the plunge lags the twist by between $0^\circ$ and $180^\circ$, the wing is mostly nose up while it rises and nose down while it falls, and the air feeds the motion.

## Worked example

**Strength.** A light aircraft has $W = 10\,787\unit{N}$, $S = 16\unit{m^2}$, span $10.95\unit{m}$ and $V_s = 27.1\unit{m/s}$, with $n_\text{lim} = 3.8$. Then $V_A = 27.1\sqrt{3.8} = 52.8\unit{m/s}$. At $55\unit{m/s}$, with $a_w = 4.7$, a gust of $7.5\unit{m/s}$ gives $\Delta n = 1.76$, so $n = 2.76$. With elliptic loading, the lift of each half wing acts $\tfrac{4}{3\pi}\cdot5.48 = 2.32\unit{m}$ from the root. Leaving out the weight of the wing, which relieves the load, the root moment at $n = 3.8$ is

$$
M = 3.8\times5394\times2.32 = 47.6\unit{kN\,m} .
$$

With caps $0.20\unit{m}$ apart, the cap force is $238\unit{kN}$. Designs commonly require the structure to survive an **ultimate load** of $1.5$ times the limit load, here $357\unit{kN}$. An alloy allowed $400\unit{MPa}$ needs $8.9\unit{cm^2}$ per cap.

**Flutter.** For a different, more flexible section take $m = 60\unit{kg/m}$, $I = 15\unit{kg\,m}$, $c = 2.0\unit{m}$, $a = 5.5$, $e = 0.30\unit{m}$, $\rho = 1.225\unit{kg/m^3}$, and uncoupled frequencies of $3.0\unit{Hz}$ in bending and $8.0\unit{Hz}$ in twist. Hence $K_w = 2.13\times10^4\unit{N/m^2}$ and $K_\alpha = 3.79\times10^4\unit{N}$. Divergence would occur at $V = \sqrt{2K_\alpha/(e\rho ca)} = 137\unit{m/s}$. With $x = 0.10\unit{m}$, the merging condition gives $Q = 5.62\times10^4\unit{N/m}$, that is a flutter speed of $91\unit{m/s}$ at $4.3\unit{Hz}$. At $100\unit{m/s}$ the plunge lags the twist by $120^\circ$, and the amplitude doubles every $0.10\unit{s}$, less than half a cycle.

![Flutter of the section in the example. Top: the two frequencies for a centre of mass 10 cm behind the elastic axis approach each other as airspeed rises and merge at 91 m/s. Bottom: growth rate of the fastest growing motion, zero below the flutter speed, for offsets of 10 cm (solid) and 2 cm (dash-dotted). The smaller offset delays flutter to 111 m/s.](../../../figures/aerospace-engineering/flight-mechanics/flutter-frequencies-and-growth.svg)

Moving mass forward, so that $x$ falls to $0.02\unit{m}$, raises the flutter speed to $111\unit{m/s}$ although total mass and stiffness are unchanged. This is the principle of **mass balancing**, widely used on control surfaces.

## Checks, mistakes and limits

- **Dimensions.** $eQ$ and $K_\alpha$ are moments per unit length and per radian, both in $\mathrm{N}$. $P_1^2$ and $P_2P_0$ have the same units.
- **No air.** For $Q = 0$ the discriminant $P_1^2 - 4P_2P_0$ is positive, and the section has two steady vibrations, at $2.99$ and $8.19\unit{Hz}$ here.
- **No mass offset.** If $S_\alpha = 0$, the discriminant is $[m(K_\alpha - eQ) - IK_w]^2 \ge 0$. The roots $\lambda^2$ never become complex in this model, though divergence remains.
- **"Flutter is resonance."** [Resonance](../../mechanics/oscillations/resonance.md) needs an external periodic force. Flutter occurs in perfectly steady air and creates its own forcing.
- **"A stronger wing cannot flutter."** Flutter depends on stiffness and on where the mass lies. A stronger alloy with the same $G$ and shape changes nothing.
- **"Below $V_A$ any control movement is safe."** The argument covers one pull. Repeated or combined movements can still overload parts such as the tail.
- **Limits of the model.** Real lift lags behind the motion and also depends on $\dot w$, which adds damping or sometimes removes it. The model gives the mechanism, not a design speed. Near the speed of sound, moving shocks change the result ([transonic flight](../aerodynamics/transonic-flight.md)). Engineers combine calculation with ground vibration tests and careful flight tests.

Repeated gust loads far below the limit also matter, through [fatigue](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md). Fibre directions in [composite laminates](../../materials-engineering/ceramics-polymers-composites/composite-laminates.md) can be chosen to add torsional stiffness, and bridges can suffer a related instability, treated in [wind effects on structures](../../structural-engineering/structural-analysis/wind-effects-on-structures.md).
