---
id: aerospace-engineering/flight-mechanics/aircraft-stability
title: Stability and control of aircraft
summary: Centre of gravity, neutral point and static margin, control surfaces, and the natural modes of flight.
prerequisites: [mechanics/rigid-body/eulers-equations, aerospace-engineering/flight-mechanics/steady-level-flight]
tags: [stability, static-margin, control-surfaces, phugoid, flight-mechanics]
aliases: [stabilità e controllo del velivolo, margine statico, punto neutro]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Longitudinal stability
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Longitudinal_stability
    license: CC-BY-SA-4.0
    note: "Checked in words: static margin and neutral point, negative slope of pitching moment with incidence for stability, tail volume ratio, downwash at the tail."
---

A dart flies point first because its weight is in front and its feathers are behind. If it yaws or pitches, the air pushes on the feathers and turns it back. An aircraft with a tail works in the same way. A gust that raises the nose increases the lift of both wing and tail. If the combined *increase* acts behind the centre of gravity, it pushes the nose down again and the aircraft is **stable**. If it acts in front, the disturbance grows. Stability is therefore mainly a question of where the mass is compared with where the added lift acts. Control is the opposite skill: moving the balance on purpose.

## Balance of pitching moments

[Steady flight](steady-level-flight.md) requires zero total force and also zero total moment about the centre of gravity. Let $M$ be the pitching moment about it, in $\mathrm{N\,m}$, positive when it raises the nose. With wing area $S$, mean chord $\bar c$ and dynamic pressure $q = \tfrac12\rho V^2$, its coefficient is $C_m = M/(qS\bar c)$.

Measure positions rearwards from the leading edge of the mean chord, in units of $\bar c$: the centre of gravity at $h$, the aerodynamic centre of the wing at $h_\text{ac}$, close to $0.25$ at low speed. About the aerodynamic centre the wing's moment coefficient $C_{m,\text{ac}}$ does not depend on the angle of attack (see [airfoils](../aerodynamics/airfoils.md)). The tail has area $S_t$ and its lift acts a distance $l$ behind the wing's aerodynamic centre. Its lift coefficient $C_{L,t}$ is referred to $S_t$, and we take the same $q$ at the tail as at the wing.

Take moments first about the wing's aerodynamic centre. Only $C_{m,\text{ac}}$ and the tail lift contribute, the latter with a nose-down moment $qS_tC_{L,t}\,l$. To move to the centre of gravity, add the moment of the total lift $qSC_L$ with arm $(h - h_\text{ac})\bar c$. Dividing by $qS\bar c$,

$$
C_m = C_{m,\text{ac}} + (h - h_\text{ac})\,C_L - V_H\,C_{L,t}, \qquad V_H = \frac{S_t\,l}{S\,\bar c} .
$$

The pure number $V_H$ is the **tail volume ratio**. Drag and thrust moments and the fuselage are neglected.

## Neutral point and static margin

Let $a_w$ and $a_t$ be the lift slopes of wing and tail, per radian. The wing deflects the air down by the downwash angle $\varepsilon$, which grows with the angle of attack $\alpha$. When $\alpha$ rises by $\dd\alpha$, the tail feels only $(1 - \dd\varepsilon/\dd\alpha)\,\dd\alpha$. So

$$
\frac{\dd C_{L,t}}{\dd\alpha} = a_t\left(1 - \frac{\dd\varepsilon}{\dd\alpha}\right), \qquad
a = \frac{\dd C_L}{\dd\alpha} = a_w + \frac{S_t}{S}\,a_t\left(1 - \frac{\dd\varepsilon}{\dd\alpha}\right) .
$$

Differentiate the moment equation and divide by $a$:

$$
\frac{\dd C_m}{\dd C_L} = h - h_\text{ac} - V_H\,\frac{a_t}{a}\left(1 - \frac{\dd\varepsilon}{\dd\alpha}\right) = -(h_n - h),
$$

$$
h_n = h_\text{ac} + V_H\,\frac{a_t}{a}\left(1 - \frac{\dd\varepsilon}{\dd\alpha}\right) .
$$

The position $h_n$ is the **neutral point**, where the added lift of the whole aircraft acts. The **static margin** is $h_n - h$. If it is positive, the centre of gravity lies ahead of the neutral point, $C_m$ falls as $C_L$ rises, and the aircraft is *statically stable* in pitch.

![Top: wing and tail sections of the example aircraft, to scale, with the centre of gravity (dot, c.g.) ahead of the neutral point (diamond). Arrow lengths are not to scale. Bottom: pitching moment against lift coefficient at fixed elevator for three positions of the centre of gravity. Only the falling line gives a stable trimmed flight: a rise in lift brings a nose-down moment.](../../../figures/aerospace-engineering/flight-mechanics/static-margin-and-pitching-moment.svg)

Stability alone is not enough. A trimmed flight at positive $C_L$ needs $C_m = 0$ there, so the falling line must start from $C_{m0} > 0$ at zero lift. The setting of the tail provides this.

## Controls

A control surface is a hinged trailing edge that changes the lift of the surface in front of it. The **elevator** on the horizontal tail controls pitch, the **ailerons** near the wing tips control roll by raising the lift on one side and lowering it on the other, and the **rudder** on the fin controls yaw.

Let $\delta$ be the elevator angle in radians, positive with the trailing edge down, and $a_e$ the tail lift coefficient per radian of $\delta$. Neglecting the small change of total lift, trim requires

$$
C_{m0} - (h_n - h)C_L - V_Ha_e\,\delta = 0 \quad\Rightarrow\quad \frac{\dd\delta}{\dd C_L} = -\frac{h_n - h}{V_Ha_e} .
$$

To fly slowly, at larger $C_L$, a stable aircraft needs the elevator trailing edge further up. The needed travel grows with the static margin. A forward centre of gravity thus gives more stability but demands more elevator, and the travel available sets the forward limit. The neutral point, with a margin, sets the rear limit.

## Worked example

Take the light aircraft of the performance page: $S = 16\unit{m^2}$, aspect ratio $7.5$, so $\bar c = \sqrt{16/7.5} = 1.46\unit{m}$. Its tail has $S_t = 3.2\unit{m^2}$, aspect ratio $4$ and $l = 4.5\unit{m}$. For elliptical loading the lift slope is $2\pi/(1 + 2/A\!R)$, which gives $a_w = 4.96$ and $a_t = 4.19$ per radian. Far behind the wing $\dd\varepsilon/\dd\alpha = 2a_w/(\pi A\!R) = 0.421$.

1. Tail volume: $V_H = 3.2\cdot4.5/(16\cdot1.46) = 0.616$.
2. Total lift slope: $a = 4.96 + 0.2\cdot4.19\cdot0.579 = 5.45$ per radian.
3. Neutral point: $h_n = 0.25 + 0.616\cdot(4.19/5.45)\cdot0.579 = 0.524$.
4. With the centre of gravity at $h = 0.35$ the static margin is $0.174$, or $25\unit{cm}$.
5. With $a_e = 2.1$ per radian, $\dd\delta/\dd C_L = -0.135\unit{rad} = -7.7^\circ$ per unit of $C_L$. Going from cruise ($C_L = 0.364$) to minimum power ($C_L = 1.30$) moves the trailing edge up by about $7^\circ$.

The centre of gravity is *behind* the wing's aerodynamic centre and the aircraft is still stable, thanks to the tail. In practice the fuselage usually moves the neutral point forward, so the true margin is smaller.

## Natural modes

Static stability says that the first reaction is in the right direction. **Dynamic stability** asks whether the motion that follows dies out. In general, rotations about the three axes are coupled as in [Euler's equations](../../mechanics/rigid-body/eulers-equations.md). For small disturbances of a symmetric aircraft in straight flight, pitching separates from rolling and yawing.

**Short period.** The nose swings about the flight path at almost constant speed. The restoring moment is $-qS\bar c\,a(h_n - h)\,\Delta\alpha$, so with pitch moment of inertia $I_y$ and damping ignored

$$
\omega_\text{sp} \approx \sqrt{\frac{qS\bar c\,a(h_n - h)}{I_y}} .
$$

At $55\unit{m/s}$, with $I_y = 1800\unit{kg\,m^2}$, this is $4.8\unit{rad/s}$, a period of $1.3\unit{s}$. The motion of tail and wing through the air normally damps it strongly.

**Phugoid.** The aircraft slowly exchanges height and speed at nearly constant angle of attack. Without losses, a rise $z$ reduces $V^2$ from $V_0^2$ to $V_0^2 - 2gz$. Lift follows $V^2$, so the net vertical force is $mg(V^2/V_0^2 - 1) = -2mg^2z/V_0^2$, a spring:

$$
\ddot z = -\frac{2g^2}{V_0^2}\,z \quad\Rightarrow\quad T_\text{ph} = \sqrt2\,\pi\,\frac{V_0}{g} .
$$

At $55\unit{m/s}$ the period is $25\unit{s}$. Drag damps it weakly.

The sideways modes are the **roll** mode, a quick decay of roll rate; the **spiral**, a slow drift into or out of a banked turn; and the **Dutch roll**, a combined yawing and rolling oscillation. The fin supplies most of the yaw stability, and wings angled upwards (dihedral) make the aircraft roll away from a sideslip.

## Checks, mistakes and connections

- **Limits.** Without a tail $V_H = 0$ and $h_n = h_\text{ac}$. To be stable by itself, a flying wing must then have its centre of gravity ahead of the aerodynamic centre.
- **Dimensions.** $qS\bar c/I_y$ is $\mathrm{N\,m/(kg\,m^2)} = \mathrm{s^{-2}}$, so $\omega_\text{sp}$ is a frequency.
- **"The tail must push down."** The tail load at trim may have either sign. Stability depends on how it *changes* with $\alpha$.
- **"Neutral point and centre of pressure are the same."** The centre of pressure is where the total lift acts and it moves with $\alpha$. The neutral point is where *changes* of lift act.
- **"More stable is better."** A large margin makes the aircraft sluggish and costs trim drag. Some aircraft fly with a small or negative margin and rely on [feedback control](../../control-engineering/classical-control/pid-control.md).
- **Fuel and load.** Burning fuel or moving cargo shifts $h$, so the margin must be checked for the whole flight.
- **Limits of the model.** It assumes small angles, attached flow and a rigid structure. Bending and twisting of the structure belong to [aircraft structures and flutter](aircraft-structures-and-flutter.md).
