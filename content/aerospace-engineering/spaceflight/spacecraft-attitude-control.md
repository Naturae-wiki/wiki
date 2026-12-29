---
id: aerospace-engineering/spaceflight/spacecraft-attitude-control
title: "Spacecraft attitude control"
summary: "Pointing a satellite: gravity gradient, spin stabilisation, reaction wheels and their desaturation."
prerequisites: [mechanics/rigid-body/eulers-equations, control-engineering/classical-control/pid-control]
tags: [spaceflight, attitude-control, reaction-wheels, angular-momentum]
aliases: ["controllo d'assetto dei satelliti", "stabilizzazione a gradiente di gravità", "ruote di reazione"]
references:
  - title: Spacecraft attitude control
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Spacecraft_attitude_control
    license: CC-BY-SA-4.0
    note: "Checked: long axis towards Earth and need for damping, spin stabilisation, wheels exchanging momentum, unloading by thrusters or magnetic torquers, two-axis limit of the latter."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A camera must look at the ground, an antenna at a station, a solar panel at the Sun. The direction in which a satellite points is its **attitude**. There is no ground to push against, so a satellite can turn in two ways. Either something outside exerts a torque on it, or one part of it turns one way while the rest turns the other way. The second method is quick and precise, but it does not change the total angular momentum. Small torques from outside never stop, and the momentum they bring has to be stored somewhere and finally removed. Attitude control is largely the bookkeeping of angular momentum.

## The momentum balance

Let the body have principal moments of inertia $I_x, I_y, I_z$ in $\mathrm{kg\,m^2}$, and let it carry a wheel whose axis is along $y$. For rotation about $y$ alone, with angular velocity $\omega$ in $\mathrm{rad/s}$, the total angular momentum is

$$
H = I_y\,\omega + h ,
$$

where $h$, in $\mathrm{N\,m\,s}$, is the momentum of the wheel relative to the body, and $I_y$ includes the wheel. The external torque $\tau$, in $\mathrm{N\,m}$, changes $H$, so $\dot H = \tau$ gives

$$
I_y\,\dot\omega = \tau - \dot h .
$$

The motor that speeds up the wheel pushes the body backwards with the torque $-\dot h$. In three dimensions, [Euler's equations](../../mechanics/rigid-body/eulers-equations.md) add products of the rates and of the wheel momenta. This page keeps to one axis.

## Torque from the gravity gradient

Gravity is stronger on the lower end of a satellite than on the upper end. Let $\vec R$ be the position of the centre of mass from the Earth's centre, $\vers{u} = \vec R/R$ the outward vertical, and $\vec\rho$ the position of a mass element from the centre of mass. The torque about the centre of mass is

$$
\vec\tau = -\mu\int\frac{\vec\rho\times(\vec R + \vec\rho)}{|\vec R + \vec\rho|^3}\,\dd m, \qquad
\frac{1}{|\vec R + \vec\rho|^3} \approx \frac{1}{R^3}\left(1 - \frac{3\,\vers{u}\cdot\vec\rho}{R}\right),
$$

with $\mu = 398\,600\unit{km^3/s^2}$ and $\rho \ll R$. In the numerator only $\vec\rho\times\vec R$ survives. The first term of the expansion then vanishes, because $\int\vec\rho\,\dd m = 0$. What remains is

$$
\vec\tau = \frac{3\mu}{R^3}\int(\vec\rho\times\vers{u})(\vec\rho\cdot\vers{u})\,\dd m .
$$

Now tilt the body by $\theta$ about $y$, the normal to the orbit. In body axes $\vers{u} = (-\sin\theta, 0, \cos\theta)$. Products of inertia are zero along principal axes, so the $y$ component of the integral is $u_xu_z\int(\rho_z^2 - \rho_x^2)\,\dd m = u_xu_z\,(I_x - I_z)$. On a circular orbit $\mu/R^3 = n^2$, where $n$ is the orbital angular rate, hence

$$
\tau_y = -\tfrac32\,n^2\,(I_x - I_z)\sin2\theta .
$$

If $I_x > I_z$, the torque opposes the tilt. A long body therefore tends to hang along the vertical, with either end down. The orbital frame turns at a constant rate on a circular orbit, so $I_y\ddot\theta = \tau_y$. For small $\theta$ the body oscillates about the vertical at the angular frequency

$$
\omega_\text{lib} = n\sqrt{\frac{3\,(I_x - I_z)}{I_y}} .
$$

Nothing in this equation damps the swing, so a passive satellite needs a damper. Stability in the other two axes requires further conditions on the moments. The method costs no energy but is weak, and suits coarse pointing towards the Earth.

![Left: a long body tilted from the vertical. Seen in the frame that turns with the orbit, the net forces on its ends pull outward above and inward below, and turn it back. Centre: a slew of 10 degrees by a reaction wheel; the wheel takes up momentum and gives it back. Right: a steady disturbance of $2.52\times10^{-5}$ N m fills the wheel, which must be unloaded each time it reaches its limit.](../../../figures/aerospace-engineering/spaceflight/gravity-gradient-and-wheel-momentum.svg)

## Spin stabilisation

A body spinning about a principal axis with moment $I_s$ has angular momentum $H = I_s\omega_s$. A torque $\tau$ perpendicular to $\vec H$ turns its direction at the rate $\tau/H$, as for a [gyroscope](../../mechanics/rigid-body/gyroscope.md). Take $I_s = 100\unit{kg\,m^2}$ at $10$ turns per minute, so $H = 105\unit{N\,m\,s}$. A constant torque of $2.52\times10^{-5}\unit{N\,m}$ moves the axis by $1.2^\circ$ in a day. The same torque on a body of the same inertia, initially at rest, gives $\tfrac12(\tau/I)t^2$, which is already $2.6^\circ$ after ten minutes.

Which axis should carry the spin? A rigid body can spin stably about the axis of largest or of smallest moment. Real satellites flex and carry sloshing liquid, and so lose kinetic energy while $H$ stays constant. Since the energy of a pure spin is $H^2/(2I_s)$, the state of lowest energy is the spin about the axis of **largest** moment. A long thin body spun about its long axis slowly goes over into a tumble, unless something acts against it. Spin also makes instruments sweep round, so parts that must point steadily have to be turned backwards on a bearing.

## Reaction wheels

With three or more wheels, whose axes do not all lie in one plane, the body can be turned about any axis. The simplest control law is the PD part of a [PID controller](../../control-engineering/classical-control/pid-control.md), with $\theta$ the pointing error and constant target:

$$
-\dot h = -K_p\,\theta - K_d\,\dot\theta \quad\Rightarrow\quad I_y\ddot\theta + K_d\dot\theta + K_p\theta = \tau .
$$

Choosing the closed-loop natural frequency $\omega_0$ and damping ratio $\zeta$ fixes the gains: $K_p = I_y\omega_0^2$ and $K_d = 2\zeta I_y\omega_0$. A constant $\tau$ leaves an error $\theta = \tau/K_p$, which an integral term removes.

However well the loop works, the balance $\dot H = \tau$ still holds. If the attitude is held fixed, $\dot h = \tau$, and the wheel accelerates for as long as the disturbance lasts. At its maximum speed it is **saturated**: it can no longer absorb momentum in that direction, and control is lost. Before that comes **desaturation**, also called momentum dumping. An external torque is applied on purpose, and the controller, holding the attitude, lets the wheel slow down.

- **Thrusters** give a large torque but use propellant.
- **Magnetic torquers** are coils with a magnetic moment $\vec m$ in the field $\vec B$ of the Earth. Their [torque](../../electromagnetism/magnetostatics/magnetic-torque.md) $\vec m\times\vec B$ needs only electrical power. It is weak, and it is always perpendicular to $\vec B$, so at any instant one axis is out of reach.

## Worked example

A satellite on a circular orbit of radius $6871\unit{km}$ has $I_x = 110$, $I_y = 100$ and $I_z = 70\unit{kg\,m^2}$. Its wheel stores at most $4.0\unit{N\,m\,s}$.

1. **Orbit.** $n = \sqrt{\mu/R^3} = 1.109\times10^{-3}\unit{rad/s}$, with period $94.5\unit{min}$.
2. **Free swing.** $\omega_\text{lib} = n\sqrt{3\cdot40/100} = 1.095\,n$, a period of $86.2\unit{min}$.
3. **Slew.** Take $\omega_0 = 0.10\unit{rad/s}$ and $\zeta = 1$, so $K_p = 1.0\unit{N\,m/rad}$ and $K_d = 20\unit{N\,m\,s/rad}$. From an error $\theta_0 = 10^\circ = 0.1745\unit{rad}$ at rest, $\theta = \theta_0(1 + \omega_0t)e^{-\omega_0t}$. The motor torque is largest at the start, $K_p\theta_0 = 0.17\unit{N\,m}$. The wheel momentum peaks at $I_y\omega_0\theta_0/\mathrm{e} = 0.64\unit{N\,m\,s}$ after $10\unit{s}$ and returns to zero. The error is below $0.1^\circ$ after $67\unit{s}$.
4. **Disturbance.** To look obliquely along the orbit, the satellite is held at $\theta = -10^\circ$ from the vertical. The torque is $\tau = 1.5\,n^2\cdot40\cdot\sin20^\circ = 2.52\times10^{-5}\unit{N\,m}$, always with the same sign. The PD loop would leave an error of $2.5\times10^{-5}\unit{rad}$, about $5$ arcseconds.
5. **Saturation.** The wheel gains $0.143\unit{N\,m\,s}$ per orbit, and fills in $4.0/(2.52\times10^{-5}) = 1.59\times10^5\unit{s}$, or $1.8$ days.
6. **Unloading.** Two thrusters push in opposite directions, each on a line $0.50\unit{m}$ from the centre of mass. With exhaust speed $2200\unit{m/s}$ they need $4.0/(0.50\cdot2200) = 3.6\times10^{-3}\unit{kg}$, or $3.6\unit{g}$, of propellant each time. A coil of $10\unit{A\,m^2}$ perpendicular to a field of $3.0\times10^{-5}\unit{T}$ gives $3.0\times10^{-4}\unit{N\,m}$, about $12$ times the disturbance, so it could unload the wheel continuously.

The torque is tiny, yet it decides the design, because it acts without pause.

## Checks, mistakes and connections

- **Dimensions.** $n^2I$ is in $\mathrm{s^{-2}\,kg\,m^2} = \mathrm{N\,m}$.
- **Limits.** For $I_x = I_z$, as for a sphere, the gravity-gradient torque vanishes at every angle. It also vanishes at $\theta = 90^\circ$, but that equilibrium is unstable when $I_x > I_z$.
- **"Wheels remove disturbances."** They store the momentum that disturbances bring. Removing it takes an external torque.
- **Unloading by braking the wheel alone.** Without an external torque the satellite would simply start to turn.
- **Cyclic and steady torques.** A torque that changes sign every half orbit fills and empties the wheel by itself. The steady part is what forces unloading.
- **One axis at a time.** In rapid manoeuvres about several axes the omitted products matter, and a spinning wheel resists being turned like any gyroscope.

Sunlight pressure, air drag and the satellite's own magnetism are other disturbances; the same forces also alter the orbit, as in [orbital perturbations](orbital-perturbations.md). The attitude decides which faces see the Sun, a main input to [spacecraft thermal control](spacecraft-thermal-control.md). Measured rates and star directions are commonly combined with a [Kalman filter](../../control-engineering/state-space-control/kalman-filter.md).
