---
id: electromagnetism/magnetostatics/lorentz-force
title: Lorentz force
summary: The force on a charge moving in electric and magnetic fields.
prerequisites: [electromagnetism/electrostatics-in-vacuum/electric-field]
tags: [electromagnetism, magnetic-field, charged-particle-motion, cyclotron-motion, magnetostatics]
aliases: [forza di Lorentz, forza magnetica su una carica in moto]
references:
  - title: Lorentz force
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lorentz_force
    license: CC-BY-SA-4.0
    note: Checked the force law, the zero work of the magnetic part, the force on a wire, the force density, the validity in relativity, and the roles of Heaviside and Lorentz.
  - title: Cyclotron motion
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cyclotron_motion
    license: CC-BY-SA-4.0
    note: Checked how the radius scales with mass, speed, charge and field, that the frequency does not depend on radius or speed, and the relativistic form in terms of momentum.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A charge at rest next to a magnet feels nothing. Set it moving, and a force appears that pushes it sideways: never forwards, never backwards, always at right angles to its motion. That sideways push bends the paths of electrons in a vacuum tube, holds protons on a circle in an accelerator, and turns the common kinds of electric motor. Together with the familiar electric force it makes up the Lorentz force, the complete rule for how electromagnetic fields act on charges.

The rule does a second job. Just as the [electric field](../electrostatics-in-vacuum/electric-field.md) is defined as the force per unit charge on a charge at rest, the magnetic field is defined by the extra force that appears when the charge moves.

## The force law

A point charge $q$ (in $\mathrm{C}$) that moves with [velocity](../../mechanics/kinematics/velocity.md) $\vec v$ (in $\mathrm{m/s}$) through an electric field $\vec E$ (in $\mathrm{V/m}$) and a magnetic field $\vec B$ feels the force

$$
\vec F=q\left(\vec E+\vec v\times\vec B\right).
$$

Both fields are taken at the present position of the charge. The unit of $\vec B$ is the **tesla**. From $F=qvB$,

$$
1\unit{T}=1\unit{\frac{N}{C\cdot m/s}}=1\unit{\frac{N}{A\cdot m}} .
$$

The [cross product](../../geometry/vector-algebra/cross-product.md) carries all the geometry. If $\theta$ is the angle between $\vec v$ and $\vec B$, the magnetic part has magnitude $|q|vB\sin\theta$. It is perpendicular to both vectors, and for positive $q$ its direction follows the right-hand rule; for negative $q$ it is reversed. A charge that moves along $\vec B$ feels no magnetic force at all.

**How the law defines the magnetic field.** First measure the force on a test charge at rest: this gives $\vec E$. Then send the charge through the same point with different velocities and subtract $q\vec E$. Along one line of directions the remaining force is zero: that line is the direction of $\vec B$. The force on a charge moving at right angles to that line gives the magnitude, $B=F/(|q|v)$, and the right-hand rule fixes the sense. It is an experimental fact that a single vector $\vec B$ accounts for the force at every velocity.

## The magnetic force does no work

The [power](../../mechanics/work-and-energy/power.md) delivered to the charge is $\vec F\cdot\vec v$. Since $\vec v\times\vec B$ is perpendicular to $\vec v$,

$$
\vec F\cdot\vec v=q\vec E\cdot\vec v+q(\vec v\times\vec B)\cdot\vec v=q\vec E\cdot\vec v .
$$

Only the electric field changes the kinetic energy. A purely magnetic field turns the velocity without changing the speed.

## Motion in a uniform magnetic field

Take $\vec E=0$ and $\vec B=B\,\uK$ with $B>0$, and let the particle have mass $m$ and a speed small compared with that of light. [Newton's second law](../../mechanics/newtonian-dynamics/newtons-laws.md) reads $m\dot{\vec v}=q\,\vec v\times\vec B$. Since $\vec v\times\uK=v_y\,\uI-v_x\,\uJ$,

$$
\dot v_x=\omega v_y,\qquad \dot v_y=-\omega v_x,\qquad \dot v_z=0,\qquad \omega=\frac{qB}{m} .
$$

The component along the field is constant. Differentiating the first equation and using the second gives $\ddot v_x=-\omega^2v_x$, a harmonic oscillation. If the transverse velocity is initially $v_\perp$ along $x$, the solution is

$$
v_x=v_\perp\cos\omega t,\qquad v_y=-v_\perp\sin\omega t .
$$

The transverse velocity turns at the constant rate $|\omega|$, so the motion across the field is [uniform circular motion](../../mechanics/kinematics/uniform-circular-motion.md). The radius follows from $v_\perp=|\omega|r$:

$$
r=\frac{mv_\perp}{|q|B},\qquad T=\frac{2\pi}{|\omega|}=\frac{2\pi m}{|q|B}.
$$

The rate $|\omega|$ is the **cyclotron frequency** (an angular frequency). The period does not contain the speed: a faster particle runs round a larger circle in the same time. Seen with $\vec B$ pointing towards the viewer, positive charges circulate clockwise and negative charges anticlockwise, as on the left of the figure. If $v_z\neq0$ the circle is stretched into a helix along the field.

![Both panels have the magnetic field pointing out of the page. Left: a positive charge (solid) and a negative charge (dashed) leave the same point with the same velocity and circle in opposite senses; the force always points to the centre. Right: a positive charge released from rest in crossed fields moves along a cycloid and drifts at right angles to both fields.](../../../figures/electromagnetism/magnetostatics/orbits-and-crossed-fields.svg)

## Crossed fields: the velocity selector and the drift

Now add a uniform $\vec E$ perpendicular to $\vec B$. The two forces cancel when $\vec E+\vec v\times\vec B=0$. Try the velocity

$$
\vec v_E=\frac{\vec E\times\vec B}{B^2} .
$$

Using $(\vec a\times\vec b)\times\vec c=\vec b(\vec a\cdot\vec c)-\vec a(\vec b\cdot\vec c)$ and $\vec E\cdot\vec B=0$, we get $\vec v_E\times\vec B=-\vec E$, as needed. A particle with this velocity goes straight, whatever its charge or mass. Its speed is $E/B$, assumed here to be small compared with that of light. A pair of slits behind such a region therefore picks out one speed, which makes a **velocity selector**.

For any other particle, write $\vec v=\vec v_E+\vec u$. The electric force cancels against $q\vec v_E\times\vec B$, leaving $m\dot{\vec u}=q\,\vec u\times\vec B$: circular motion (plus a steady motion along $\vec B$ if there is any), seen from a frame that moves with $\vec v_E$. The path is a circle carried along at the drift velocity. A charge released from rest traces the cycloid on the right of the figure. On average it moves neither along $\vec E$ nor along $\vec B$, but at right angles to both.

## The force on a current

In a wire the moving charges hand their sideways push to the material. With $n$ carriers per unit volume, each with charge $q$ and mean velocity $\vec v$, the magnetic force on a piece of wire of cross-section $A$ and length $\dd\ell$ is

$$
\dd\vec F=(nA\,\dd\ell)\,q\,\vec v\times\vec B .
$$

The current is the charge crossing the section per second, $I=nqvA$. Let $\dd\vec\ell$ have length $\dd\ell$ and point along the current. Then $nqA\,\dd\ell\,\vec v=I\,\dd\vec\ell$, also for negative carriers, because $q\vec v$ points along the current for either sign. So

$$
\dd\vec F=I\,\dd\vec\ell\times\vec B .
$$

For a straight wire of length $\ell$ in a uniform field, $\vec F=I\,\vec\ell\times\vec B$. For charge spread through space with charge density $\rho$ and *current density* $\vec J$, the force per unit volume is $\rho\vec E+\vec J\times\vec B$.

## Worked examples

**A proton in a magnet.** A proton ($m=1.673\times10^{-27}\unit{kg}$, $q=1.602\times10^{-19}\unit{C}$) crosses a field of $0.50\unit{T}$ at right angles, with $v=1.0\times10^{6}\unit{m/s}$. The force is $qvB=8.0\times10^{-14}\unit{N}$. This looks tiny, but it is about $5\times10^{12}$ times the proton's weight. The orbit has

$$
r=\frac{1.673\times10^{-27}\times1.0\times10^{6}}{1.602\times10^{-19}\times0.50}\unit{m}=2.1\unit{cm},
\qquad T=\frac{2\pi m}{qB}=1.3\times10^{-7}\unit{s}.
$$

It makes $7.6$ million turns per second. Doubling the speed doubles the radius and leaves this number unchanged.

**A velocity selector.** With $E=3.0\times10^{4}\unit{V/m}$ and $B=0.020\unit{T}$, only particles with $v=E/B=1.5\times10^{6}\unit{m/s}$ pass undeflected.

**A wire.** A wire of length $10\unit{cm}$ carrying $5.0\unit{A}$ across a field of $0.30\unit{T}$ feels $F=I\ell B=0.15\unit{N}$, roughly the weight of a $15\unit{g}$ object.

## Checks

**Dimensions.** $[vB]=\mathrm{(m/s)\cdot N\,s/(C\,m)=N/C}$, the unit of $\vec E$. For the radius, $mv/(qB)$ has units $\mathrm{(kg\,m/s)/(N\,s/m)}=\mathrm{m}$.

**Limits.** As $B\to0$ the radius goes to infinity and the path becomes a straight line. As $m\to\infty$ the particle is too heavy to deflect, and again $r\to\infty$.

**High speed.** The force law itself stays valid at any speed, provided it is set equal to $\dd\vec p/\dd t$ with the relativistic momentum. In a magnetic field $r=p_\perp/(|q|B)$ still holds, but the period then grows with energy.

## Common mistakes and limits

- **Drawing the force along $\vec B$.** Field lines of $\vec B$ are not lines of force. The magnetic force is perpendicular to them.
- **Forgetting the sign of the charge.** The right-hand rule gives the direction of $\vec v\times\vec B$; an electron is pushed the opposite way.
- **Saying that magnets do work on moving charges.** They redirect; an electric field, sometimes one set up by the charges themselves, supplies the energy.
- **Treating $\vec E$ and $\vec B$ as separate from the observer.** The velocity in the law is measured in a chosen reference frame. In a frame moving with the charge the magnetic part is zero, and the same push appears there as an electric force. The split depends on the observer; the law does not.

The law is classical. It leaves out the force on a particle's intrinsic magnetic moment, the reaction to its own radiation, and quantum effects. Heaviside gave the correct magnetic force on a moving charge in the 1880s, and Lorentz derived the full expression in 1895.

## Connections

The electric part of the law comes from the [electric field](../electrostatics-in-vacuum/electric-field.md). What produces $\vec B$ is the subject of the *Biot-Savart law* and *Ampere's law*. The force on a wire leads to the *torque on current loops*, and the push on the charges of a moving conductor is one half of the *Faraday-Neumann-Lenz law*. In relativity the two fields join into the *electromagnetic field tensor*.
