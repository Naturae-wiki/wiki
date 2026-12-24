---
id: cosmology/homogeneous-universe/cosmological-principle
title: Cosmological principle
summary: The assumption that the universe is homogeneous and isotropic on large scales.
prerequisites: []
tags: [cosmology, homogeneity, isotropy, hubble-law]
aliases: [principio cosmologico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: Cosmological principle
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cosmological_principle
    license: CC-BY-SA-4.0
    note: checked the statement, the relation between isotropy and homogeneity, the perfect cosmological principle and the observational status
---

The **cosmological principle** states that, averaged over large enough scales, the universe is the same everywhere and in every direction: it is **homogeneous** and **isotropic**. It is an extension of the Copernican idea that we occupy no special place, and it is the starting assumption of standard cosmology. It turns the description of the whole universe into the description of a few functions of time alone, such as a density $\rho(t)$ and an expansion rate $H(t)$.

## Statement

Two properties are assumed, both about the distribution of matter and radiation and both at a fixed cosmic time:

- **Homogeneity**: every place is equivalent. Any local average (density, temperature, number of galaxies per unit volume) takes the same value whatever point it is centred on.
- **Isotropy**: every direction is equivalent. An observer looking out in any direction sees, on average, the same thing.

"Large scales" is essential. On the scale of a planet, a galaxy or a cluster of galaxies the universe is plainly lumpy. The principle is a statement about averages: if the density is smoothed over spheres of radius $R$ and the relative fluctuation $\delta = (\rho - \bar\rho)/\bar\rho$ is measured from sphere to sphere, its typical size falls as $R$ grows, and it becomes small compared with $1$ for $R$ of order $100\unit{Mpc}$ and above ($1\unit{Mpc} \approx 3.086\times10^{22}\unit{m}$). The universe is therefore assumed to be **statistically** homogeneous and isotropic, in the way a gas is uniform even though it is made of molecules.

The statement refers to observers moving with the average matter around them (**comoving observers**). An observer moving fast relative to that matter sees the sky brighter ahead and dimmer behind, and so does not see it isotropic; this is how the motion of the Solar System relative to the cosmic background is measured (see below).

## Isotropy and homogeneity

The two properties are not independent.

**Isotropy about every point implies homogeneity.** Take any two points $Q$ and $Q'$ and their midpoint $M$. They are at the same distance from $M$, so if the universe is isotropic about $M$ any average quantity, say the density, must be the same at $Q$ as at $Q'$. Since $Q$ and $Q'$ were arbitrary, the density is the same everywhere.

**Isotropy about one point is not enough** in general: a universe arranged in concentric shells around us would look isotropic to us and to no one else. Observations can only show isotropy about our own position; adding the Copernican assumption that our position is not special extends it to every point, and homogeneity follows.

**Homogeneity does not imply isotropy.** A universe that is the same everywhere but expands faster along one axis than along the others, or is filled with a uniform magnetic field, is homogeneous and still has a preferred direction. The cosmological principle assumes both properties.

## Uniform expansion and Hubble's law

The principle strongly restricts how matter can move. Treat it in the Newtonian way, valid for velocities small compared with $c$ and distances small compared with the size of the observable universe. Let a comoving observer $A$ measure the velocity field $\vec v_A(\vec r)$ of the matter at position $\vec r$. A second comoving observer $B$, sitting at $\vec r_B$ and moving with $\vec v_A(\vec r_B)$, measures relative positions $\vec r\,' = \vec r - \vec r_B$ and relative velocities $\vec v_A(\vec r) - \vec v_A(\vec r_B)$. Homogeneity requires $B$ to find the same law as $A$, $\vec v_B(\vec r\,') = \vec v_A(\vec r\,')$, so

$$
\vec v_A(\vec r - \vec r_B) = \vec v_A(\vec r) - \vec v_A(\vec r_B) \quad \text{for all } \vec r, \vec r_B .
$$

A continuous function with this additive property is linear, $v_i = M_{ij} r_j$, with a matrix $M$ that may depend on time but not on position. Isotropy then fixes $M$. Its antisymmetric part would describe a rigid rotation $\vec v = \vec\omega \times \vec r$ about the axis $\vec\omega$, and its symmetric part, unless all its eigenvalues are equal, would expand the matter faster along some [principal axes](../../geometry/vector-and-tensor-calculus/cartesian-tensors.md) than along others. Both pick out directions, so $M$ must be a multiple of the identity:

$$
\vec v = H(t)\,\vec r .
$$

This is **Hubble's law**: every comoving observer sees every other galaxy moving straight away from it (or towards it, if $H<0$) with a speed proportional to its distance, and all observers measure the same $H$ at the same cosmic time. The figure shows that one and the same velocity field looks like a radial outflow centred on whichever galaxy is chosen as the observer, so the pattern singles out no centre.

![The same uniform expansion $\vec v = H\vec r$ seen by two galaxies. Left: velocities measured by observer A (disc). Right: velocities of the same galaxies measured by observer B (square), obtained by subtracting B's own velocity. Each observer sees all the others receding radially, with speed proportional to distance.](../../../figures/cosmology/homogeneous-universe/hubble-flow-two-observers.svg)

**Dimensional check.** $[H] = [T]^{-1}$, so $H r$ has dimensions $[L][T]^{-1}$, those of a velocity.

**Example.** With a present value $H_0 = 70\unit{km\,s^{-1}\,Mpc^{-1}}$, a galaxy $100\unit{Mpc}$ away recedes at $70 \times 100 = 7000\unit{km/s}$. In SI units $H_0 = 7\times10^{4}\unit{m/s} / 3.086\times10^{22}\unit{m} \approx 2.27\times10^{-18}\unit{s^{-1}}$, and the characteristic time $1/H_0 \approx 4.4\times10^{17}\unit{s} \approx 14\times10^{9}$ years.

**Scale factor.** Because the flow is linear, all distances between comoving galaxies grow by the same factor. Writing $\vec r(t) = a(t)\,\vec x$ with fixed **comoving coordinates** $\vec x$ gives $\dot{\vec r} = \dot a\,\vec x = (\dot a/a)\,\vec r$, so $H = \dot a / a$. Mass conservation, $\partial\rho/\partial t + \nabla\cdot(\rho\vec v) = 0$, with a uniform $\rho(t)$ and $\nabla\cdot(H\vec r) = 3H$, gives

$$
\frac{\dd \rho}{\dd t} = -3H\rho = -3\frac{\dot a}{a}\rho \quad\Longrightarrow\quad \rho\,a^3 = \text{const},
$$

the statement that the mass inside a comoving volume $\propto a^3$ is unchanged. **Limiting case:** for $H \to 0$ the galaxies are at rest relative to one another and $\rho$ is constant, a static homogeneous universe.

The general-relativistic version of these results is the FLRW metric, the most general spacetime geometry compatible with the cosmological principle, in which $a(t)$ appears as the only dynamical function.

## A static homogeneous universe and the dark night sky

Homogeneity alone already leads to a striking puzzle. Suppose the universe were static, infinite, infinitely old and homogeneous, filled with stars of luminosity $L$ at a uniform number density $n$. A thin shell of radius $r$ and thickness $\dd r$ around us holds $4\pi r^2 n\,\dd r$ stars, each delivering a flux $L/(4\pi r^2)$, so the shell contributes

$$
\dd F = 4\pi r^2 n\,\dd r \cdot \frac{L}{4\pi r^2} = nL\,\dd r ,
$$

the same for every shell. Summed over infinitely many shells, the flux grows without limit (in practice until nearer stars block the more distant ones, leaving every line of sight ending on a stellar surface). The night sky should be as bright as the surface of a star. That it is dark is Olbers' paradox; its resolution comes from dropping "static" and "infinitely old", not from dropping homogeneity.

## Observational status and stronger versions

**Evidence.** The cosmic microwave background, with mean temperature $T_0 \approx 2.725\unit{K}$, is the most isotropic thing we observe. Its largest departure is a dipole of amplitude $\Delta T \approx 3.36\times10^{-3}\unit{K}$, interpreted as the Doppler effect of our motion: $v/c = \Delta T/T_0$ gives $v \approx 370\unit{km/s}$. Once the dipole is removed, the remaining fluctuations are of order $30\times10^{-6}\unit{K}$, a relative level $\Delta T/T \sim 10^{-5}$. Surveys of millions of galaxies show the density contrast smoothed on scales of order $100\unit{Mpc}$ falling to about $10$ per cent and decreasing further on larger scales, with the scale above which the distribution is effectively uniform estimated between roughly $100$ and a few hundred megaparsecs depending on the method.

**Open questions.** Some structures, such as large quasar groups and the largest galaxy walls, have been reported with sizes comparable to or above the homogeneity scale, and some studies of distant quasars and radio galaxies find a dipole larger than the one inferred from the cosmic background. Whether these are statistical flukes, systematic errors or real departures from the principle is still debated; within the standard model the principle remains an excellent approximation.

**Perfect cosmological principle.** A stronger version requires the universe to look the same not only at every place but also at every time. It was the basis of the steady-state model, which needed continuous creation of matter to keep the density constant while the universe expands. The observed evolution of the galaxy and quasar populations with distance, and above all the thermal cosmic background, show that the universe was different in the past, and this stronger form is no longer held.
