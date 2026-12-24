---
id: mechanics/newtonian-dynamics/terminal-velocity
title: "Terminal velocity"
summary: "The limiting speed of a body falling through a fluid, with the full velocity-time solution for linear and quadratic drag."
prerequisites: [mechanics/newtonian-dynamics/drag-forces, mechanics/kinematics/free-fall]
tags: [dynamics, fluids, differential-equations]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Fluid friction\"."
  - title: "Terminal velocity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Terminal_velocity"
    license: "CC-BY-SA-4.0"
    note: "Skydiver at 55 m/s and the times to reach 50, 90 and 99 % of it; correction for buoyancy."
aliases: [velocità limite, velocità terminale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A raindrop falls from a kilometre up. Without air it would hit the ground at $140\unit{m/s}$, about $500\unit{km/h}$; in fact it arrives at a few metres per second. As a falling body picks up speed, the [drag](drag-forces.md) of the air grows, while its weight stays the same. Sooner or later the two are equal. From then on the net force is zero and the speed no longer changes: this is the **terminal velocity** $v_t$. The picture to keep in mind is a gap that closes itself. The difference between weight and drag is what accelerates the body, and the acceleration itself makes the difference shrink. This page finds the final speed and follows the approach to it in time and distance.

## The balance

Take the positive direction downward, and let $m$ be the mass of the body, $v$ its speed and $F_\text{D}(v)$ the drag. Newton's second law is

$$
m\frac{\dd v}{\dd t} = mg - F_\text{D}(v) .
$$

The terminal velocity is the speed at which the right side vanishes, $F_\text{D}(v_t) = mg$. For the two laws of drag it gives

$$
\text{linear, } F_\text{D} = bv:\quad v_t = \frac{mg}{b}, \qquad\qquad
\text{quadratic, } F_\text{D} = \tfrac12C_\text{D}\rho Av^2:\quad v_t = \sqrt{\frac{2mg}{C_\text{D}\rho A}} .
$$

Here $b$ is the coefficient of linear drag in $\mathrm{kg/s}$, $\rho$ the density of the fluid, $A$ the frontal area of the body and $C_\text{D}$ its drag coefficient, a pure number.

The balance is stable, because drag grows with speed. A body slower than $v_t$ has more weight than drag and speeds up; a faster one has more drag than weight and slows down. Whatever the initial velocity, it ends at $v_t$.

**Buoyancy.** The fluid also pushes the body up with the weight of the fluid displaced. For a stone or a person in air this is negligible. For a body in water it is not, and $mg$ must be replaced by $(\rho_\text{body} - \rho)Vg$, where $V$ is the volume of the body.

**Size matters.** For bodies of the same shape and material, $m \propto L^3$ and $A \propto L^2$, with $L$ the size. In the quadratic regime $v_t \propto \sqrt{L}$, so among similar bodies the larger falls faster. This is why a mouse can survive a fall that would kill a horse. In the linear regime $b \propto L$ and $v_t \propto L^2$, an even stronger dependence.

## Approach with linear drag

With $F_\text{D} = bv$ and $v_t = mg/b$, divide the equation of motion by $m$ and define $\tau = m/b = v_t/g$, which is a time:

$$
\frac{\dd v}{\dd t} = g - \frac{v}{\tau} = \frac{v_t - v}{\tau} .
$$

The rate of change is proportional to the distance still missing. Let $u = v_t - v$. Then $\dd u/\dd t = -u/\tau$, whose solution is $u = u(0)\,e^{-t/\tau}$. Starting from rest, $u(0) = v_t$, and

$$
v(t) = v_t\left(1 - e^{-t/\tau}\right).
$$

After a time $\tau$ the body has reached $63\,\%$ of $v_t$, and after $3\tau$ it has reached $95\,\%$.

## Approach with quadratic drag

Since $\tfrac12C_\text{D}\rho A = mg/v_t^2$, the equation of motion becomes

$$
\frac{\dd v}{\dd t} = g\left(1 - \frac{v^2}{v_t^2}\right).
$$

This is a [first-order equation](../../differential-equations/ordinary-differential-equations/first-order-odes.md) with separable variables. Collect $v$ on one side and integrate from rest:

$$
\int_0^v\frac{\dd v'}{1 - v'^2/v_t^2} = \int_0^t g\,\dd t' .
$$

With $v' = v_t s$ the left side is $v_t\int_0^{v/v_t}\dd s/(1 - s^2) = v_t\,\operatorname{artanh}(v/v_t)$, because $\operatorname{artanh}$ has derivative $1/(1 - s^2)$. So $v_t\,\operatorname{artanh}(v/v_t) = gt$, or

$$
v(t) = v_t\tanh\frac{gt}{v_t} .
$$

**Distance.** Integrate $v$ once more, using $\int\tanh x\,\dd x = \ln\cosh x$:

$$
y(t) = \frac{v_t^2}{g}\ln\cosh\frac{gt}{v_t} .
$$

To get the speed after a given fall, eliminate $t$. From the last formula, $\cosh(gt/v_t) = e^{gy/v_t^2}$, and $\tanh^2x = 1 - 1/\cosh^2x$ gives

$$
v^2 = v_t^2\left(1 - e^{-2gy/v_t^2}\right).
$$

![Velocity of a body falling from rest with linear and with quadratic drag of the same terminal velocity $v_t$, compared with free fall (dotted). Both start with slope $g$. The quadratic case follows free fall for longer, because its drag is weak at low speed, and then settles faster.](../../../figures/mechanics/newtonian-dynamics/terminal-velocity.svg)

## Worked example: a skydiver

A skydiver of $80\unit{kg}$, equipment included, falls belly down with $v_t = 55\unit{m/s}$, about $200\unit{km/h}$. The weight is $785\unit{N}$, and in air of density $1.2\unit{kg/m^3}$ the balance requires $C_\text{D}A = 2mg/(\rho v_t^2) = 0.43\unit{m^2}$. The time scale is $v_t/g = 5.6\unit{s}$.

![A skydiver falling from rest with quadratic drag. Left: the speed reaches 50 % of the terminal value after 3.1 s, 90 % after 8.3 s and 99 % after 14.8 s; the dotted line is the fall without air. Right: the weight is constant (dashed), the drag grows with the square of the speed, and the shaded gap between them is the net force, which closes.](../../../figures/mechanics/newtonian-dynamics/skydiver-fall.svg)

After $5\unit{s}$ the speed is $39\unit{m/s}$ instead of the $49\unit{m/s}$ of free fall, and the distance fallen is $109\unit{m}$ instead of $123\unit{m}$. After $15\unit{s}$ the speed is within $1\,\%$ of $v_t$, and the fall so far is $613\unit{m}$. Jumping from higher up does not make it any faster, apart from the effect of thinner air.

Opening a parachute multiplies $C_\text{D}A$. Since $v_t \propto 1/\sqrt{C_\text{D}A}$, landing ten times more slowly, at $5.5\unit{m/s}$, takes a hundred times more: $C_\text{D}A = 43\unit{m^2}$. Just after opening, the diver is far above the *new* terminal velocity, the drag exceeds the weight, and the net force points up until the speed has fallen.

**A cloud droplet** of radius $10\unit{\mu m}$ is in the opposite regime. With Stokes' drag, $b = 6\pi\eta r$, and mass $\tfrac43\pi r^3\rho_w$,

$$
v_t = \frac{mg}{b} = \frac{2\rho_w g r^2}{9\eta} = \frac{2\cdot1000\cdot9.81\cdot(10^{-5})^2}{9\cdot1.8\times10^{-5}} = 0.012\unit{m/s},
$$

reached with $\tau = v_t/g = 1.2\unit{ms}$. Falling one kilometre at this speed would take almost a day, and the slightest upward current holds the droplet up. That is why clouds seem to float. A raindrop $2\unit{mm}$ across, in the nearly quadratic regime, falls at about $6.5\unit{m/s}$.

## Checks

- **Dimensions.** $mg/b$ is $[M][L][T]^{-2}/([M][T]^{-1})$, a speed; $v_t/g$ is a time and $v_t^2/g$ a length.
- **Short times.** $1 - e^{-x} \approx x$ and $\tanh x \approx x$ for small $x$, so both solutions start as $v \approx gt$, which is [free fall](../kinematics/free-fall.md).
- **Short falls.** For $2gy \ll v_t^2$ the last formula becomes $v^2 \approx 2gy$, the free-fall result.
- **No air.** For $\rho \to 0$, $v_t \to \infty$ and the body accelerates for ever.

## Common mistakes

- **"At terminal velocity no forces act."** The forces are there and large; their sum is zero.
- **"Terminal velocity means zero velocity."** It is the acceleration that is zero.
- **"Heavy bodies always fall faster in air."** What counts is $m/(C_\text{D}A)$. A sheet of paper falls faster crumpled than flat, with the same weight.
- **Expecting a moment of arrival.** Mathematically $v_t$ is approached but never reached. In practice a few times $v_t/g$ is enough.
- **Forgetting where the energy goes.** At constant speed the kinetic energy no longer grows. The lost potential energy, $mgv_t = 43\unit{kW}$ for the skydiver, stirs and heats the air.

## Connections

This page combines [drag forces](drag-forces.md) with [free fall](../kinematics/free-fall.md). The exponential approach of the linear case is the same mathematics as in the [damped oscillator](../oscillations/damped-oscillator.md) without its spring.
