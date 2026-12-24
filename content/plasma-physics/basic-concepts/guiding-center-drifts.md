---
id: plasma-physics/basic-concepts/guiding-center-drifts
title: Guiding center drifts
summary: "Slow drift of the gyration center due to field gradients, curvature and external forces such as E cross B."
prerequisites: [plasma-physics/basic-concepts/single-particle-motion-in-fields]
tags: [plasma-physics, plasma, guiding-center, grad-b-drift, curvature-drift, magnetic-confinement]
aliases: [deriva del centro di guida, derive del centro guida]
references:
  - title: "Guiding-centre Lagrangian and quasi-symmetry"
    author: "Ted Jacobson"
    url: "https://arxiv.org/abs/2408.05919"
    license: "CC-BY-4.0"
    note: "Sections 3 and 5: gradient, curvature and E x B drift velocities, their size, and the two drifts adding in a 1/r field."
  - title: "A Short Introduction to Plasma Physics"
    author: "K. Wiesemann"
    url: "https://arxiv.org/abs/1404.0509"
    license: "CC-BY-3.0"
    note: "Section 3.1: drift under a constant force, E x B drift equal for all charges, opposite drifts for charge-independent forces."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In a uniform magnetic field a charged particle circles a field line and slides along it. Real fields are not uniform: they are stronger near the magnet than far from it, and their lines bend. The particle still circles, but its circle no longer closes. Where the field is stronger the path curves more tightly, where it is weaker the path opens out, and after each turn the particle comes back slightly displaced to one side. Turn after turn these displacements add up to a slow, steady **drift** of the centre of the circle, across the field.

Following every turn would be wasteful. An electron in a fusion device completes more than $10^{11}$ turns per second, while the drift may take a millisecond to cross the machine. The **guiding-centre approximation** averages over the fast circle and keeps only the motion of its centre. The surprise is that almost every drift comes from one formula already derived for a constant force.

## The assumptions and the master formula

A particle has charge $q$ (with its sign), mass $m$, velocity components $v_\parallel$ along the magnetic field $\vec B$ and $v_\perp$ across it, cyclotron frequency $\omega_c = |q|B/m$ and Larmor radius $r_L = v_\perp/\omega_c$, as in [single-particle motion in fields](single-particle-motion-in-fields.md). We assume that

- the field changes little across one orbit: $r_L \ll L$, where $L = B/|\nabla B|$ or the radius of curvature of the field lines;
- it changes little during one turn;
- all speeds are much less than that of light.

The velocity is then a fast rotation, plus sliding along $\vec B$, plus a slow drift. For a steady force $\vec F$ across a uniform field, the previous page found the drift

$$
\vec v_F = \frac{\vec F\times\vec B}{qB^2} .
$$

With $\vec F = q\vec E$ the charge cancels, and $\vec v_E = \vec E\times\vec B/B^2$ is the same for ions and electrons. For a force that does not depend on the charge, the drift is opposite for opposite charges. What remains is to find the average force that a non-uniform field exerts on a gyrating particle.

## Drift in a field gradient

Let $\vec B = B(y)\,\uK$ with straight field lines, and near the guiding centre, placed at $y=0$, let $B(y) \approx B_0 + B'y$. To lowest order the orbit is the uniform-field one. With $\Omega = qB_0/m$,

$$
v_x = v_\perp\cos\Omega t,\qquad v_y = -v_\perp\sin\Omega t,\qquad y = \frac{v_\perp}{\Omega}\cos\Omega t .
$$

The $y$ component of the magnetic force is $F_y = -qv_xB$. Insert the orbit into it:

$$
F_y = -qv_\perp\cos\Omega t\left(B_0 + B'\,\frac{v_\perp}{\Omega}\cos\Omega t\right).
$$

Average over one turn. The first term averages to zero and $\cos^2\Omega t$ to $\tfrac12$, so

$$
\langle F_y\rangle = -\frac{q v_\perp^2B'}{2\Omega} = -\frac{mv_\perp^2}{2B_0}\,B' = -\mu B' .
$$

Here $\mu = mv_\perp^2/(2B)$ is the magnetic moment of the orbit. The $x$ component, $F_x = qv_yB$, contains only $\sin\Omega t$ and $\sin\Omega t\cos\Omega t$, which average to zero. In vector form the average force across the field is $\langle\vec F\rangle = -\mu\nabla_\perp B$. It pushes towards the weaker field whatever the sign of the charge, as expected of a diamagnetic loop. The master formula turns it into the **grad-B drift**,

$$
\vec v_{\nabla B} = \frac{-\mu\nabla B\times\vec B}{qB^2} = \frac{mv_\perp^2}{2qB^3}\,\vec B\times\nabla B .
$$

Its size is $v_{\nabla B} = \tfrac12v_\perp r_L/L$: the drift is slower than the particle by about the small ratio $r_L/L$, which confirms that the approximation is consistent.

![Left: computed orbits of an ion and an electron of equal energy in a field that points out of the page and grows upwards (denser dots). Each loop is tighter at the top than at the bottom, so the ion creeps to the left and the electron to the right. The mass ratio is set to 2.25 so that both orbits can be seen. Right: cross-section of a torus with a purely toroidal field, whose strength falls away from the axis. The drifts carry ions up and electrons down, an electric field E builds up between them, and the E × B drift then carries the whole plasma outwards](../../../figures/plasma-physics/basic-concepts/grad-b-and-torus-drifts.svg)

## Drift along curved field lines

Let the field line have a radius of curvature $R_c$, and let $\vec R_c$ be the vector from the centre of curvature to the line. A particle sliding along it at $v_\parallel$ follows the bend. In the frame that turns with the particle it feels a [centrifugal force](../../mechanics/kinematics/centrifugal-force.md)

$$
\vec F_c = \frac{mv_\parallel^2}{R_c}\,\vers{R}_c = mv_\parallel^2\,\frac{\vec R_c}{R_c^2} ,
$$

and the master formula gives the **curvature drift**,

$$
\vec v_c = \frac{mv_\parallel^2}{qB^2}\,\frac{\vec R_c\times\vec B}{R_c^2} .
$$

The mechanism can also be read without the rotating frame. To follow the bend the particle needs a centripetal force. Only $q\vec v\times\vec B$ can supply it, and for that there must be a velocity component across the field: the drift.

**The two drifts come together.** Where no current flows and the fields are steady, $\nabla\times\vec B=0$, and a curved field cannot have uniform strength. Take circular field lines, $\vec B = B(r)\,\vers\varphi$. The axial component of the [curl](../../geometry/vector-and-tensor-calculus/curl.md) is $\frac1r\frac{\dd(rB)}{\dd r}=0$, so $B\propto1/r$ and

$$
\nabla B = -\frac{B}{R_c^2}\,\vec R_c .
$$

Substituting this into the grad-B drift, $\vec B\times\nabla B = (B/R_c^2)\,\vec R_c\times\vec B$, so both drifts have the same direction and add:

$$
\vec v_{\nabla B} + \vec v_c = \frac{m}{q}\left(v_\parallel^2 + \tfrac12v_\perp^2\right)\frac{\vec R_c\times\vec B}{R_c^2B^2} .
$$

For a Maxwellian plasma at temperature $T$, $\langle v_\parallel^2\rangle = k_BT/m$ and $\langle v_\perp^2\rangle = 2k_BT/m$, so the average is $2k_BT/(|q|BR_c)$. At a given temperature it does not depend on the mass: ions and electrons drift at equal speeds in opposite directions.

## Drift in a changing electric field

If $\vec E_\perp$ varies slowly in time, so does $\vec v_E$. In the frame moving with $\vec v_E$ there is an inertial force $-m\,\dd\vec v_E/\dd t$. With $\vec B$ constant and $(\dot{\vec E}\times\vec B)\times\vec B = -B^2\dot{\vec E}_\perp$, the master formula gives

$$
\vec v_p = -\frac{m}{qB^2}\left(\frac{\dot{\vec E}\times\vec B}{B^2}\right)\times\vec B = \frac{m}{qB^2}\,\frac{\dd\vec E_\perp}{\dd t} ,
$$

the **polarization drift**. It points along the change of the electric field and is much larger for ions, because it is proportional to the mass. Because ions and electrons move by different amounts, it is a current, important in low-frequency waves.

## Worked example: why a simple torus leaks

Bend a solenoid into a ring to remove its ends. Take major radius $R_c=3.0\unit{m}$, $B=5.0\unit{T}$, and deuterons at $k_BT = 10\unit{keV}$.

- **Size of the orbit.** The thermal speed is $\sqrt{k_BT/m} = 6.9\times10^5\unit{m/s}$ and the corresponding Larmor radius $2.9\unit{mm}$, a thousandth of $R_c$. The approximation is excellent.
- **Drift speed.** $2k_BT/(eBR_c) = 2\times10^4\unit{V}/(5.0\unit{T}\times3.0\unit{m}) = 1.3\times10^3\unit{m/s}$, vertical.
- **Consequence.** The drift covers $1\unit{m}$ in $0.75\unit{ms}$. Far sooner, the separated charges create a vertical electric field, whose $\vec E\times\vec B$ drift carries both species outwards, whichever way $\vec B$ points.

The cure is to twist the field lines into helices with an additional *poloidal* field. A particle sliding along a twisted line is carried from the top of the cross-section to the bottom. Its vertical drift then takes it away from the centre in one half of its path and back towards it in the other, and the charges can flow along the lines to cancel the electric field. This is the principle of the tokamak.

## Worked example: a ring current around the Earth

Near the equator the Earth's field is roughly a dipole, $B = B_\text{s}(R_E/r)^3$ with $B_\text{s} = 3.1\times10^{-5}\unit{T}$ and $R_E = 6371\unit{km}$. At $r = 5R_E$, $B = 2.48\times10^{-7}\unit{T}$ and $|\nabla B| = 3B/r$. Take a proton of kinetic energy $K = 100\unit{keV}$ moving entirely across the field, so that only the gradient acts:

$$
v_{\nabla B} = \frac{\mu|\nabla B|}{qB} = \frac{3K}{qBr} = \frac{3\times10^5\unit{V}}{2.48\times10^{-7}\unit{T}\times3.19\times10^7\unit{m}} = 3.8\times10^4\unit{m/s} .
$$

It circles the Earth in $2\pi r/v_{\nabla B} = 5.3\times10^3\unit{s}$, about $88$ minutes. Its Larmor radius is $184\unit{km}$, against a gradient length $r/3 = 1.06\times10^4\unit{km}$. The field points north and $\nabla B$ points to the Earth, so $\vec B\times\nabla B$ points west: protons drift westwards and electrons eastwards. Both contribute to a westward **ring current**, whose field at the Earth's surface opposes the Earth's own near the equator. The electric fields of the magnetosphere are ignored here.

## Checks

- **Dimensions.** $\mu\nabla B/(qB)$ is $\mathrm{(J/T)(T/m)/(C\,T)} = \mathrm{N/(C\,T)} = \mathrm{m/s}$.
- **Uniform field.** For $\nabla B\to0$ and $R_c\to\infty$ both drifts vanish.
- **Numerical orbit.** The orbits in the figure have $r_L/L=0.25$ for the ion, not really small. Averaged over whole turns, the computed ion drift is $0.126\,v_\perp$, against $0.125\,v_\perp$ from the formula: right to about $1\%$, even here.
- **Energy.** $\vec v_{\nabla B}$ and $\vec v_c$ come from a magnetic force, which does no work. They change the energy only if they carry the particle along an electric field.

## Common mistakes and limits

- **Giving all drifts the same sign rule.** The $\vec E\times\vec B$ drift moves the plasma as a whole. Gradient, curvature and gravity drifts separate charges and drive currents.
- **Expecting motion along the force.** The drift is perpendicular to it. A particle pushed towards weaker field moves sideways, not towards weaker field.
- **Forgetting the gradient along the field.** $-\mu\nabla B$ also has a component along $\vec B$. It causes no drift, but slows particles entering stronger field: the magnetic mirror.
- **Identifying particle drifts with fluid flow.** Pressure gradients cause a flow, the diamagnetic drift, in which no guiding centre moves; see [fluid description of plasmas](../magnetohydrodynamics/fluid-description-of-plasmas.md).
- **Using the formulas near a null of $\vec B$,** where $r_L$ is no longer small, or for fields oscillating near $\omega_c$.

## Connections

The master formula, the magnetic moment and the $\vec E\times\vec B$ drift come from [single-particle motion in fields](single-particle-motion-in-fields.md). The page *magnetic mirrors and adiabatic invariants* studies the force along the field and shows why $\mu$ stays constant. *Magnetic confinement and tokamaks* starts from the leaking torus above, and *planetary magnetospheres* from the ring current.
