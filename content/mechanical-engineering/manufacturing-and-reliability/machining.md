---
id: mechanical-engineering/manufacturing-and-reliability/machining
title: "Machining"
summary: "Chip formation, cutting forces and power, tool wear with Taylor's equation, and the most economical speed."
prerequisites: [mechanical-engineering/manufacturing-and-reliability/metal-forming]
tags: [machining, cutting-forces, tool-wear, taylor-equation, turning]
aliases: ["lavorazioni per asportazione di truciolo", "equazione di Taylor", "usura utensile"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Tool wear"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Tool_wear
    license: CC-BY-SA-4.0
    note: "Checked: flank and crater wear; tool life depends on speed, feed and depth with constants n, C found by experiment; rake face can exceed 700 °C; about 80% of the cutting energy leaves in the chip."
---

A lathe tool does not split metal as an axe splits wood. The hard edge pushes into the workpiece, the metal ahead of it is sheared violently, and it slides away up the tool as a **chip**. **Machining** is the shaping of a part by removing such chips: in *turning* the part rotates against a fixed tool, in *milling* a toothed cutter rotates, in *drilling* a bit makes a hole. It gives accurate dimensions and smooth surfaces, but it turns metal into chips and wears out tools. Two questions follow. How much force and power does the cut need? How fast should it run?

## Chip formation

Take the simplest case, **orthogonal cutting**: a straight edge perpendicular to the cutting velocity $v$. It removes a layer of thickness $t_1$ (the uncut chip thickness) and width $w$. The chip has thickness $t_2$, usually larger than $t_1$. The face of the tool that touches the chip is the **rake face**. It is tilted by the **rake angle** $\alpha$ from the normal to the machined surface.

In the ideal model the metal changes into chip on a single **shear plane**, at the **shear angle** $\phi$ to the cutting direction. Let $l$ be the length of this plane in the drawing. Seen from the work, $t_1 = l\sin\phi$. Seen from the chip, $t_2 = l\cos(\phi - \alpha)$. Their ratio, the **chip thickness ratio** $r = t_1/t_2$, can be measured, and

$$
r\,(\cos\phi\cos\alpha + \sin\phi\sin\alpha) = \sin\phi
\quad\Rightarrow\quad
\tan\phi = \frac{r\cos\alpha}{1 - r\sin\alpha} .
$$

The volume entering equals the volume leaving, so the chip moves along the rake face with speed $rv$, slower than the cut. Crossing the shear plane, the metal receives a shear strain

$$
\gamma = \cot\phi + \tan(\phi - \alpha) .
$$

This is the plastic flow of [metal forming](metal-forming.md), but with a large strain given in a very thin zone.

![Left: orthogonal cutting drawn to scale for the worked example, with uncut thickness 0.25 mm, chip thickness 0.60 mm and rake angle 10 degrees. The metal shears along the inclined plane. Right: cost of turning one part against cutting speed. The cutting cost falls with speed, the cost of changing tools rises steeply, and their sum has a minimum at 146 m/min.](../../../figures/mechanical-engineering/manufacturing-and-reliability/orthogonal-cutting-and-cost.svg)

## Forces and power

A force sensor under the tool measures the **cutting force** $F_c$, along $v$, and the **thrust force** $F_t$, perpendicular to the machined surface. The same resultant can be resolved along other directions. On the rake face it gives a friction force $F$ and a normal force $N$, and on the shear plane a shear force $F_s$:

$$
F = F_c\sin\alpha + F_t\cos\alpha, \quad
N = F_c\cos\alpha - F_t\sin\alpha, \quad
F_s = F_c\cos\phi - F_t\sin\phi .
$$

The thrust is perpendicular to the motion and does no work, so the power is $P = F_cv$. The volume removed per unit time is $Q = w\,t_1v$. Their ratio is the **specific cutting energy**

$$
k_c = \frac{P}{Q} = \frac{F_c}{w\,t_1} .
$$

It is an energy per volume, $\mathrm{J/mm^3}$, and also a stress: $1\unit{J/mm^3} = 1000\unit{N/mm^2}$. Tables of $k_c$ for each material give force and power without solving the mechanics. In turning with a straight edge perpendicular to the axis, $t_1$ is the **feed** $f$ (the advance per revolution) and $w$ is the **depth of cut** $a_p$.

## Worked example: a turning cut

A steel bar is turned with feed $f = 0.25\unit{mm}$, depth $a_p = 2.0\unit{mm}$ and rake angle $\alpha = 10^\circ$. Take as measured $t_2 = 0.60\unit{mm}$, $F_c = 1000\unit{N}$ and $F_t = 400\unit{N}$. These are illustrative values of realistic size.

- **Geometry.** $r = 0.25/0.60 = 0.417$, so $\tan\phi = 0.442$ and $\phi = 23.9^\circ$. The shear strain is $\gamma = 2.51$, far beyond the uniform strain reached in a tensile test.
- **Friction.** $F = 568\unit{N}$ and $N = 915\unit{N}$, an apparent friction coefficient of $0.62$.
- **Shear stress.** $F_s = 753\unit{N}$ acts on an area $w\,t_1/\sin\phi = 1.24\unit{mm^2}$, so $\tau = 609\unit{MPa}$.
- **Power.** $k_c = 1000/(2.0\cdot0.25) = 2000\unit{N/mm^2} = 2.0\unit{J/mm^3}$. At $v = 146\unit{m/min}$, that is $2.43\unit{m/s}$, $P = 2.43\unit{kW}$ at the edge. The motor must also supply the losses of the machine.

**Check by energy.** Shearing takes $\tau\gamma = 1.53\unit{J/mm^3}$. Friction on the rake face takes $Frv/(w\,t_1v) = 568\cdot0.417/0.50 = 473\unit{N/mm^2} = 0.47\unit{J/mm^3}$. The sum is $2.00\unit{J/mm^3}$, equal to $k_c$. About three quarters of the energy goes into shearing the chip and one quarter into friction. Nearly all of it becomes heat, and most leaves with the chip.

## Tool wear and Taylor's equation

The hot tool wears in two main places. **Flank wear** is a flat that rubs on the freshly cut surface; it spoils dimensions and finish. **Crater wear** is a hollow dug by the chip in the rake face, where the temperature is highest. A tool is declared worn when, for example, the flank wear reaches a chosen width. The cutting time up to that point is the **tool life** $T$.

Tests at several speeds, with everything else fixed, fall close to a straight line on logarithmic axes. This is **Taylor's equation**:

$$
v\,T^{\,n} = C .
$$

It is an empirical fit. With $v$ in $\mathrm{m/min}$ and $T$ in $\mathrm{min}$, $C$ is the speed that gives a life of one minute. The exponent $n$ depends mainly on the tool material and is well below $1$. Since $T = (C/v)^{1/n}$, life falls steeply: for $n = 0.25$, raising the speed by $10\%$ divides the life by $1.1^4 = 1.46$.

## The most economical speed

Let $c_0$ be the cost per minute of machine and operator, $t_c$ the time to change a tool, and $C_t$ the cost of a new edge. Turning a length $\ell$ of diameter $d$ takes a time $t_m = \pi d\ell/(fv) = B/v$, where $B$ is the path length of the edge on the part. Each part uses a fraction $t_m/T$ of a tool life. The cost that depends on speed is

$$
c(v) = c_0\frac Bv + (c_0t_c + C_t)\,\frac Bv\left(\frac vC\right)^{1/n} .
$$

Set the derivative with respect to $v$ to zero and multiply by $v^2/B$:

$$
-c_0 + \left(\frac1n - 1\right)(c_0t_c + C_t)\left(\frac vC\right)^{1/n} = 0 .
$$

Because $(v/C)^{1/n} = 1/T$, the condition gives directly the best tool life:

$$
T_e = \left(\frac1n - 1\right)\left(t_c + \frac{C_t}{c_0}\right), \qquad v_e = \frac{C}{T_e^{\,n}} .
$$

Neither the size of the part nor its power appears. If the goal is maximum output rather than minimum cost, set $C_t = 0$: then $T_p = (1/n - 1)\,t_c$, which is shorter, so the speed is higher.

**Numbers.** Let $n = 0.25$, $C = 300\unit{m/min}$, $c_0 = 1$ currency unit per minute, $t_c = 2\unit{min}$ and $C_t = 4$ units. Then $T_e = 3\cdot(2 + 4) = 18\unit{min}$ and $v_e = 300/18^{0.25} = 146\unit{m/min}$. For $d = 60\unit{mm}$, $\ell = 200\unit{mm}$ and $f = 0.25\unit{mm}$, $B = 151\unit{m}$ and $t_m = 1.04\unit{min}$, so one edge makes about $17$ parts. The cost is $1.38$ units per part. For maximum output $T_p = 6\unit{min}$ and $v_p = 192\unit{m/min}$: the time per part, tool changes included, falls from $1.15$ to $1.05\unit{min}$, but the cost rises to $1.57$ units. At $240\unit{m/min}$ the cost is $2.17$ units.

## Common mistakes and limits

- **"Faster is cheaper."** Above $v_e$ the tool changes cost more than the time saved.
- **Mixing units in Taylor's equation.** $C$ has a value tied to $\mathrm{m/min}$ and minutes. In other units it changes.
- **Extrapolating Taylor's line.** Outside the tested range other wear mechanisms can act, such as a built-up edge of welded metal at low speed.
- **Treating $k_c$ as a constant of the material.** It rises when the feed is very small, because the rounded edge ploughs as well as cuts.
- **Trusting one shear plane too far.** The real zone has a thickness. Merchant's minimum-energy argument predicts $\phi = 45^\circ + \alpha/2 - \beta/2$, with $\beta = \arctan(F/N)$. Here that gives $34^\circ$, not the $24^\circ$ found from the chip.

The feed also controls the finish and the achievable [tolerances](../machine-elements/tolerances-and-fits.md), and [statistical process control](statistical-process-control.md) detects the drift caused by tool wear. The hardness of the tool relative to the work, measured as in [hardness testing](../../materials-engineering/mechanical-behaviour/hardness-testing.md), decides whether cutting is possible at all. Shapes that a cutting edge cannot reach may suit [additive manufacturing](additive-manufacturing.md).
