---
id: mechanical-engineering/machine-elements/belts-clutches-and-brakes
title: "Belts, clutches and brakes"
summary: "Machine elements that work by friction: the capstan equation, disc clutches, and the heat a brake must absorb."
prerequisites: [mechanics/newtonian-dynamics/static-friction, mechanics/newtonian-dynamics/kinetic-friction]
tags: [machine-elements, friction, belts, clutches, brakes]
aliases: [cinghie, frizioni e freni, "equazione di Eulero-Eytelwein"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Capstan equation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Capstan_equation
    license: CC-BY-SA-4.0
    note: "Checked in words: exponential growth with friction coefficient and wrap angle, independence of the radius, inextensible flexible line, and the higher effective friction of a V-belt."
---

In most machines friction is a loss to be reduced. In belts, clutches and brakes it does the work. A belt grips a pulley and carries power to another shaft. A clutch presses two discs together so that one turns the other. A brake presses a pad on a disc and turns motion into heat. The three share one question: with a given pressing force and a given coefficient of friction, how large a torque can the contact carry before it slips? When it does slip, a second question follows: where does the heat go?

## The capstan equation

Wrap a flat belt around part of a pulley. Let $T_1$ be the tension on the tight side and $T_2$ on the slack side, in newtons, $\beta$ the angle of contact (the **wrap angle**, in radians) and $\mu$ the coefficient of [static friction](../../mechanics/newtonian-dynamics/static-friction.md). The belt is taken as perfectly flexible, inextensible and light.

Isolate a small piece of belt that covers an angle $\dd\alpha$. Its ends are pulled with $T$ and $T + \dd T$, in directions that each differ by $\dd\alpha/2$ from the tangent at the middle. The pulley pushes outwards with a normal force $\dd N$ and holds the piece back with a friction force of at most $\mu\,\dd N$.

- **Along the radius:** $\dd N = (2T + \dd T)\sin(\dd\alpha/2)$. For small angles, and neglecting products of small quantities, $\dd N = T\,\dd\alpha$.
- **Along the tangent, at the point of slipping:** $\dd T\cos(\dd\alpha/2) = \mu\,\dd N$, so $\dd T = \mu\,\dd N$.

Eliminating $\dd N$ gives $\dd T/T = \mu\,\dd\alpha$. Integrate from the slack side to the tight side:

$$
\ln\frac{T_1}{T_2} = \mu\beta \quad\Rightarrow\quad \frac{T_1}{T_2} = e^{\mu\beta} .
$$

This is the **capstan equation**, or Euler-Eytelwein formula. The pressure on the pulley is largest where the belt is already tight, so each piece adds friction in proportion to the tension it receives. That is why the growth is exponential. The radius of the pulley has cancelled. For a rope with $\mu = 0.3$, one full turn multiplies the holding force by $6.6$, two turns by $43$ and three by $286$.

The equation describes the *limit*. While the belt does not slip, $T_1/T_2$ is anything up to $e^{\mu\beta}$.

![Left: a flat belt on a pulley with a wrap angle of 165 degrees and a friction coefficient of 0.3, at the point of slipping. The height of the shaded band is proportional to the local tension, which grows from the slack side to the tight side. Right: the tension ratio at slip against the wrap angle, on a logarithmic scale, for this flat belt and for a V-belt in a 38 degree groove. The dots are the two cases of the example.](../../../figures/mechanical-engineering/machine-elements/belt-friction-tension.svg)

## Belt drives

The net pull on the rim is $T_1 - T_2$. With belt speed $v$ the power transmitted is

$$
P = (T_1 - T_2)\,v .
$$

**Worked example.** A drive must carry $5.0\unit{kW}$ at $v = 10\unit{m/s}$, so $T_1 - T_2 = 500\unit{N}$. The smaller pulley has the smaller wrap, $\beta = 165^\circ = 2.880\unit{rad}$, and with equal friction it slips first. With $\mu = 0.30$ the ratio is $e^{0.864} = 2.37$, so at the point of slipping

$$
T_2 = \frac{500}{2.372 - 1} = 364\unit{N}, \qquad T_1 = 864\unit{N} .
$$

A belt has no way to make its own slack-side tension. It must be stretched at assembly, here to an average of about $614\unit{N}$ on each side, and this pull loads the bearings all the time.

**V-belts.** A V-belt sits in a groove whose sides make an angle $2\psi$ and touches only the sides. If each side presses with $\dd N'$, the radial balance is $2\,\dd N'\sin\psi = T\,\dd\alpha$, while the friction is $2\mu\,\dd N'$. The effect is the same as an increased coefficient $\mu/\sin\psi$. For $2\psi = 38^\circ$ it is $0.30/0.3256 = 0.921$, and the ratio becomes $14.2$. The same $500\unit{N}$ now needs only $T_2 = 38\unit{N}$ and $T_1 = 538\unit{N}$, an average of $288\unit{N}$, less than half that of the flat belt.

**Speed.** A moving belt also needs a net inward force to follow the curve. With mass $m'$ per metre this takes a tension $m'v^2$, which gives no grip. In the formula $T_1$ and $T_2$ are then replaced by $T_1 - m'v^2$ and $T_2 - m'v^2$. For $m' = 0.20\unit{kg/m}$ it is $20\unit{N}$ at $10\unit{m/s}$ but $80\unit{N}$ at $20\unit{m/s}$.

## Disc clutches

A disc clutch presses flat rings of inner radius $r_i$ and outer radius $r_o$ together with an axial force $F$. A thin ring at radius $r$ under pressure $p$ carries the normal force $p\,2\pi r\,\dd r$, and so the torque $\mu p\,2\pi r^2\,\dd r$. The total depends on how $p$ is distributed.

**Uniform wear.** On a run-in clutch, wear is roughly proportional to $p$ times the sliding speed, hence to $pr$. If the rings stay flat, the wear is the same everywhere, so $pr = C$. Then $F = 2\pi C(r_o - r_i)$ and the torque is $\mu\,2\pi C(r_o^2 - r_i^2)/2$. With $N$ pairs of rubbing faces,

$$
\tau = \mu FN\,\frac{r_o + r_i}{2} .
$$

**Uniform pressure.** On new, well-aligned faces $p$ is constant, and the same integrals give

$$
\tau = \mu FN\,\frac23\,\frac{r_o^3 - r_i^3}{r_o^2 - r_i^2} .
$$

For $r_i = 60\unit{mm}$, $r_o = 100\unit{mm}$, $\mu = 0.35$, $F = 3.0\unit{kN}$ and one disc gripped on both faces ($N = 2$), the first formula gives $168\unit{N\,m}$ and the second $171.5\unit{N\,m}$. They differ by $2\%$, and the lower one is the usual choice for design. Adding discs multiplies the torque without raising $F$ or the diameter.

**Slip heat.** Let a motor turn at constant speed $\omega_0$ while the clutch brings a load of moment of inertia $I$ from rest to $\omega_0$. The motor supplies $\int\tau\omega_0\,\dd t = I\omega_0^2$, because $\tau = I\,\dd\omega/\dd t$. The load keeps $\tfrac12I\omega_0^2$, and the other half becomes heat, whatever the torque. With $I = 0.80\unit{kg\,m^2}$ and $1500$ revolutions per minute ($157.1\unit{rad/s}$) the heat is $9.9\unit{kJ}$ per start. At $168\unit{N\,m}$ the start lasts $0.75\unit{s}$.

## Brakes and heat

A disc brake is a clutch with one side held still. Its torque is seldom the hard part. The energy is. A car of $1400\unit{kg}$ that stops from $30\unit{m/s}$ must lose

$$
E = \tfrac12mv^2 = \tfrac12 \times 1400 \times 30^2 = 630\unit{kJ} .
$$

At a steady deceleration of $6.0\unit{m/s^2}$ the stop takes $5.0\unit{s}$. The braking power starts at $mav = 252\unit{kW}$ and averages $126\unit{kW}$. Discs cannot pass so much heat to the air in so short a time, so they must store it. Suppose each front disc takes $35\%$ of the energy, $220.5\unit{kJ}$, and has a mass of $7.0\unit{kg}$ of iron with specific heat $460\unit{J/(kg\,K)}$. Ignoring cooling, its mean temperature rises by

$$
\Delta T = \frac{220\,500}{7.0 \times 460} = 68\unit{K} .
$$

The rubbing surface gets hotter than this mean for a moment. Several stops in a row add up. A long descent is a different problem: holding $15\unit{m/s}$ on a $6\%$ slope, without help from the engine or air resistance, means $mg \times 0.06 \times 15 = 12.4\unit{kW}$ for as long as the hill lasts. After $51\unit{s}$ the brakes have taken as much energy as in the hard stop. Then cooling to the air decides the final temperature. If the lining becomes too hot, its friction coefficient can drop. This is **brake fade**, and it is the reason for descending in a low gear.

## Checks, mistakes and limits

**Limiting cases.** With $\mu = 0$ or $\beta = 0$, $T_1 = T_2$: a frictionless pulley only changes the direction of the [tension](../../mechanics/newtonian-dynamics/tension.md). For a narrow ring, $r_i \to r_o$, both clutch formulas give $\mu FNr_o$.

Mistakes to avoid:

- **Wrap angle in degrees.** The exponent needs radians.
- **Using the limit ratio at every load.** A lightly loaded belt has a ratio well below $e^{\mu\beta}$.
- **Forgetting that sliding friction may be lower.** Once a belt or clutch slips, [kinetic friction](../../mechanics/newtonian-dynamics/kinetic-friction.md) applies. The torque may fall, and the slipping heats the surfaces.
- **Expecting a larger area to give more torque.** At a given $F$ only the radii count. Area lowers the pressure, the wear and the temperature.

Friction coefficients vary with temperature, speed, wear and moisture, and a trace of oil can change them greatly, so real designs keep a margin. Real belts also stretch. The belt creeps slightly on the pulley, and the speed ratio is not exact. Where it must be, [gears](gears-and-gear-trains.md) or toothed belts are used. The kinetic energy that a brake turns to heat can instead be stored in a [flywheel](../mechanisms-and-vibrations/flywheels.md) or a battery.
