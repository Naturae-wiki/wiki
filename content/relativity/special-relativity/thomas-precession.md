---
id: relativity/special-relativity/thomas-precession
title: Thomas precession
summary: A relativistic kinematic rotation of a spinning body in accelerated motion, arising from composing non-collinear boosts.
prerequisites: [relativity/special-relativity/relativistic-velocity-addition]
tags: [relativity, special-relativity, precession, spin, boost, wigner-rotation]
aliases: [precessione di Thomas]
references:
  - title: Thomas precession
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Thomas_precession
    license: CC-BY-SA-4.0
    note: Checked the history (Silberstein 1914, Thomas 1925), the missing factor one half in the doublet separation, the retrograde sense and the link with the Wigner rotation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Carry a gyroscope round a circle, taking great care never to twist it. When it comes back to the start, does it point in the original direction? Newtonian mechanics says yes. Relativity says no: it has turned a little, in the sense opposite to the motion round the circle. No torque has acted. The rotation comes from the way velocities, and the frames that go with them, combine when they are not parallel. It is tiny for everyday speeds, but for the spin of an electron in an atom it halves an effect that would otherwise come out twice too large.

## The idea in words

At each instant the gyroscope has a rest frame. A moment later its velocity is slightly different, and so is its rest frame. "Never twisting it" means that each rest frame is obtained from the *previous one* by a pure boost, a change of velocity without rotation of the axes. The page on [relativistic velocity addition](relativistic-velocity-addition.md) showed that composing velocities in different directions gives different results in the two orders, and that the final frames differ by a rotation. So a chain of small rotation-free boosts does not, in general, lead to the frame that one would reach by a single rotation-free boost from the laboratory. The difference is a small rotation at each step, and the steps add up.

## Statement

A body moves in an inertial laboratory frame with velocity $\vec v(t)$ and acceleration $\vec a = \dd\vec v/\dd t$, and no torque acts on it in its rest frame. Describe its orientation, at each instant, with axes obtained from the laboratory axes by a single pure boost to the velocity $\vec v(t)$. With respect to these axes the body rotates with the angular velocity

$$
\vec\omega_T = \frac{\gamma^2}{\gamma+1}\,\frac{\vec a\times\vec v}{c^2},\qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}},
$$

in radians per second of *laboratory* time. Only the component of $\vec a$ perpendicular to $\vec v$ counts. For uniform motion on a circle with angular velocity $\vec\omega$, $\vec a\times\vec v = -\omega v^2\,\vers\omega$, where $\vers\omega$ is the unit vector along $\vec\omega$, and since $\gamma^2v^2/c^2 = \gamma^2 - 1$,

$$
\vec\omega_T = -(\gamma - 1)\,\vec\omega .
$$

In each turn the body rotates backwards by the angle $2\pi(\gamma-1)$.

## Derivation

Let the body move along $x$ at speed $v$, and in the time $\dd t$ let its velocity change by $\delta v$ along $y$. (A change along $x$ composes with $v$ along one line, where the order does not matter, and gives no rotation.) Three frames are needed:

- $S'$, reached from the laboratory $S$ by the boost $\vec v = (v, 0)$: the rest frame of the body now;
- $S''$, reached from $S'$ by a small pure boost: the rest frame a moment later, with axes carried along without twisting. The body keeps its orientation with respect to $S''$;
- $\bar S$, reached from $S$ by the single pure boost $(v, \delta v)$. It has the same velocity as $S''$, and its axes are our standard of "no rotation".

Since $S''$ and $\bar S$ move together, they can differ only by a rotation. To find it, compare how the two describe one and the same vector: *the velocity of the laboratory*. We work to first order in $\delta v$.

**In $\bar S$.** A pure boost $(v, \delta v)$ makes the laboratory move with the opposite velocity,

$$
\vec w_{\bar S} = -(v, \delta v).
$$

**In $S''$.** First find the boost from $S'$ to $S''$. The transverse velocity component transforms with a factor $\gamma$: an object with velocity $(v, \delta v)$ in $S$ has in $S'$

$$
u'_x = 0,\qquad u'_y = \frac{\delta v}{\gamma\,(1 - v^2/c^2)} = \gamma\,\delta v .
$$

So $S''$ moves in $S'$ at $\gamma\,\delta v$ along $y'$. The laboratory moves in $S'$ at $(-v, 0)$. Transform this to $S''$: the component along the boost becomes $0 - \gamma\,\delta v$, and the component across it is divided by a factor that differs from $1$ only in second order. Hence

$$
\vec w_{S''} = -(v, \gamma\,\delta v).
$$

**Compare.** The vector has the same length in both frames to first order, but in $\bar S$ it is inclined to the $x$ axis by $\delta\theta = \delta v/v$, and in $S''$ by $\gamma\,\delta\theta$. If the components of a vector appear turned by the additional angle $(\gamma-1)\,\delta\theta$ counterclockwise, the axes themselves are turned by the same angle *clockwise*. So $S''$, and the body with it, is rotated with respect to $\bar S$ by

$$
\delta\phi = -(\gamma - 1)\,\frac{\delta v}{v} .
$$

Since $\vec v\times\delta\vec v = v\,\delta v\,\vers z$, where $\vers z$ is the unit vector along $z$, the general form is

$$
\delta\vec\phi = -\frac{\gamma-1}{v^2}\,\vec v\times\delta\vec v = \frac{\gamma-1}{v^2}\,\delta\vec v\times\vec v .
$$

Finally $\gamma - 1 = (\gamma^2-1)/(\gamma+1) = \gamma^2v^2/[c^2(\gamma+1)]$. Dividing by $\dd t$ gives the formula stated above.

The picture behind it: when the velocity turns by $\delta\theta$ for the laboratory, it turns by $\gamma\,\delta\theta$ for the co-moving frame. In a complete circle the laboratory counts $2\pi$ and the sequence of co-moving frames counts $2\pi\gamma$. The excess $2\pi(\gamma-1)$ is the angle by which the carried axes have fallen back.

![Left: the same small change of velocity in laboratory axes and in the axes of the co-moving frame, drawn for γ = 2. The transverse change is γ times larger in the second, and so is the angle. Right: an arrow carried without torque round a circle at 0.6 c, where γ = 1.25. While the orbit is run counterclockwise the arrow turns clockwise, 11.25 degrees for each eighth of a turn. After one turn it has fallen back by 90 degrees](../../../figures/relativity/special-relativity/thomas-precession-orbit.svg)

## When torques act too

If the body has angular momentum $\vec s$ and a torque makes it precess in the co-moving frame, the two rotations add. In the laboratory description

$$
\frac{\dd\vec s}{\dd t} = (\vec\omega_L + \vec\omega_T)\times\vec s,
$$

where $\vec\omega_L$ is the precession due to the torque, per unit of laboratory time. Here $\vec s$ is the angular momentum in the rest frame of the body.

**The spin of an electron in an atom.** An electron (charge $-e$, mass $m$) moves slowly, $v \ll c$, in the electric field $\vec E$ of a nucleus. In its rest frame there is a magnetic field $\vec B' = -\vec v\times\vec E/c^2$. The spin has the magnetic moment $-g\,\frac{e}{2m}\vec s$ with $g \approx 2$, and in a magnetic field it precesses with $\vec\omega_L = g\,\frac{e}{2m}\vec B'$. The equation of motion $m\vec a = -e\vec E$ removes the field: $\vec E = -m\vec a/e$, so $\vec B' = \frac{m}{e}\,\frac{\vec v\times\vec a}{c^2}$ and

$$
\vec\omega_L = \frac g2\,\frac{\vec v\times\vec a}{c^2},\qquad
\vec\omega_T \approx \frac12\,\frac{\vec a\times\vec v}{c^2} = -\frac12\,\frac{\vec v\times\vec a}{c^2} .
$$

The sum is $\frac{g-1}{2}\,\vec v\times\vec a/c^2$. With $g = 2$ it is half of $\vec\omega_L$. This *Thomas factor* of one half is what Llewellyn Thomas found in 1925 and published the year after; the kinematic effect itself had been noticed earlier, by Ludwik Silberstein in 1914. The factor removed a discrepancy of a factor two between the calculated and the observed splitting of spectral lines by *spin-orbit coupling*.

## Worked examples

**An orbit at 0.6 c.** With $\gamma = 1.25$, a torque-free gyroscope falls back by $360^\circ\times0.25 = 90^\circ$ per turn. After four turns it points as at the start.

**The hydrogen atom.** In Bohr's picture of the lowest state $v = c/137.04$, so $\gamma - 1 = 2.66\times10^{-5}$. The orbital angular velocity is $v/r = 2.188\times10^6/5.292\times10^{-11} = 4.13\times10^{16}\unit{rad/s}$, and $\omega_T = 1.10\times10^{12}\unit{rad/s}$. The angle per turn is only $35$ seconds of arc, but there are more than $10^{15}$ turns in a second. (The orbit is a model: the estimate gives orders of magnitude.)

**Muons in a storage ring.** A particle of charge $q$ circles in a magnetic field $B$ perpendicular to its velocity, with no electric field. All rates are along $-\vec B$, in laboratory time. The momentum turns at $\omega_c = qB/\gamma m$. The field in the rest frame is $\gamma B$ and the clock there is slow by $\gamma$, so the torque turns the spin at $\omega_L = gqB/2m$. Thomas precession contributes $-(\gamma-1)\,\omega_c$. The spin therefore turns *relative to the momentum* at

$$
\omega_a = \omega_L - (\gamma-1)\,\omega_c - \omega_c = \frac{gqB}{2m} - \gamma\,\frac{qB}{\gamma m} = \frac{g-2}{2}\,\frac{qB}{m} .
$$

The factors $\gamma$ have cancelled. For muons, with $(g-2)/2 = 0.001166$ and $B = 1.45\unit{T}$, this is $1.44\times10^6\unit{rad/s}$, one turn in $4.4\unit{\mu s}$. Measuring this slow drift gives $g - 2$ directly, and leaving out Thomas precession would give a wrong rate, one that depends on $\gamma$.

## Checks and limiting cases

- **Dimensions.** $\vec a\times\vec v/c^2$ has units $(\mathrm{m/s^2})(\mathrm{m/s})/(\mathrm{m^2/s^2}) = \mathrm{s^{-1}}$.
- **Slow motion.** $\gamma^2/(\gamma+1) \to 1/2$, so $\omega_T \approx av/2c^2$ for perpendicular $\vec a$ and $\vec v$, which vanishes as $c \to \infty$.
- **Straight line.** $\vec a \parallel \vec v$ gives $\vec\omega_T = 0$.
- **Finite steps.** For the velocities $0.6\,c$ and $0.8\,c$ at right angles, the rotation between the two orders of composition is $18.9^\circ$. Thomas precession is the version of this *Wigner rotation* for infinitesimal steps.

## Common mistakes

- **Looking for the torque.** There is none. The effect does not depend on what causes the acceleration, nor on the mass, the charge or the size of the spin.
- **Losing the sign.** The rotation is opposite to that of the velocity, $\vec a\times\vec v$ and not $\vec v\times\vec a$.
- **Asking for the orientation without naming the axes.** The angle at an intermediate point refers to axes boosted from the laboratory. After a closed cycle of velocities it becomes a direct comparison with the initial orientation.
- **Applying it to a satellite.** Here $\vec a$ is caused by non-gravitational forces in flat spacetime. A gyroscope in free fall feels no such acceleration; its precession in orbit is an effect of general relativity, with a different formula.
- **Counting it twice.** Equations for spin that are already written in fully relativistic form, such as the *Dirac equation*, contain it.

## Connections

The page takes the last remark of [relativistic velocity addition](relativistic-velocity-addition.md), that the order matters, to its physical consequence. The mathematical root is that boosts alone do not form a group: the product of two is a boost times a rotation, as described with the [Lorentz group](../../algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups.md). Compared with the [gyroscope](../../mechanics/rigid-body/gyroscope.md) of mechanics, whose precession needs a torque, this one is pure kinematics. It enters atomic physics through *spin-orbit coupling* and the *fine structure* of hydrogen.
