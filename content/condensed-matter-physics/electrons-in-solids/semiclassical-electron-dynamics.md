---
id: condensed-matter-physics/electrons-in-solids/semiclassical-electron-dynamics
title: Semiclassical electron dynamics
summary: Equations of motion for wave packets in bands under external fields, leading to Bloch oscillations and holes.
prerequisites:
  - condensed-matter-physics/electrons-in-solids/effective-mass
  - condensed-matter-physics/electrons-in-solids/metals-insulators-and-semiconductors
tags: [condensed-matter, energy-bands, bloch-oscillations, holes, cyclotron-motion]
aliases: [dinamica semiclassica degli elettroni, modello semiclassico]
references:
  - title: Bloch oscillation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bloch_oscillation
    license: CC-BY-SA-4.0
    note: Checked the 1929 prediction by Bloch, the 1992 observation in semiconductor superlattices, the cold-atom observations and why ordinary crystals rarely show the effect.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A constant force on a free electron makes it go faster and faster. In a perfect crystal the same force would make it swing back and forth. A magnetic field drives some electrons of a metal round one way and others round the opposite way, although all have the same charge. Both facts follow from two short equations. They treat the electron as a particle with a position and a wave vector, and let quantum mechanics enter through the bands.

## The idea in words

A [Bloch state](blochs-theorem.md) extends over the whole crystal, so it has no position. By superposing Bloch states of one band with nearly equal wave vectors we obtain a **wave packet**. It is spread over many cells, but it is still small compared with the distances over which the applied fields change. It has a position $\vec r$ and a wave vector $\vec k$, both slightly uncertain.

The lattice and the applied fields then have separate roles. The lattice determines the bands $E(\vec k)$, and through them how fast the packet moves for a given $\vec k$. The applied fields change $\vec k$. This is called *semiclassical* because the applied fields are treated classically and the lattice quantum mechanically.

## Precise statement

An electron has charge $-e$. In an electric field $\vec{\mathcal E}$ (in V/m) and a magnetic field $\vec B$ (in T), a packet in the band $E(\vec k)$ obeys

$$
\frac{\dd\vec r}{\dd t}=\vec v(\vec k)=\frac1\hbar\nabla_{\vec k}E,\qquad
\hbar\frac{\dd\vec k}{\dd t}=-e\left(\vec{\mathcal E}+\vec v\times\vec B\right) .
$$

The band index does not change, and wave vectors that differ by a reciprocal lattice vector describe the same state.

The first equation is the Bloch velocity, which is also the group velocity of the packet. The second was derived for a uniform force on the [effective mass](effective-mass.md) page. For the magnetic part we give a consistency argument, not a proof. A static magnetic field cannot change the energy of the electron. Indeed

$$
\frac{\dd E}{\dd t}=\nabla_{\vec k}E\cdot\frac{\dd\vec k}{\dd t}=\vec v\cdot(-e)\left(\vec{\mathcal E}+\vec v\times\vec B\right)=-e\,\vec v\cdot\vec{\mathcal E} ,
$$

which is the power supplied by the electric field alone.

The equations hold when the fields vary slowly over the packet and are too weak and too slow to lift the electron to another band. They also assume a crystal symmetric under both time reversal and spatial inversion. Without one of these, the velocity can acquire an extra term perpendicular to the force, which involves the *Berry curvature* of the band.

## Bloch oscillations

Take a one-dimensional band of total width $W$ in a crystal of period $a$,

$$
E(k)=-\frac W2\cos ka,\qquad v(k)=\frac{Wa}{2\hbar}\sin ka ,
$$

and a constant field $\mathcal E$ along $x$. Then $k(t)=k(0)-e\mathcal Et/\hbar$ changes steadily. When it has moved through $2\pi/a$ the electron is back in the same state. This takes the **Bloch period**

$$
T_\text B=\frac h{e\mathcal Ea} .
$$

The velocity is periodic in $k$, so it is periodic in time, with average zero. The electron oscillates in space. Conservation of energy gives the size of the oscillation: $E(k)+e\mathcal Ex$ is constant, because the force $-e\mathcal E$ has potential energy $e\mathcal Ex$. While $E$ sweeps the whole band, $x$ covers a distance

$$
\Delta x=\frac W{e\mathcal E} .
$$

Starting from the bottom, the displacement along the force is $\frac{W}{2e\mathcal E}(1-\cos2\pi t/T_\text B)$, the curve in the figure. The stronger the field, the *shorter* the excursion.

![Left: an electron starting at the bottom of a band in a constant electric field. Its displacement along the force, solid, in units of W/eE, and its velocity, dashed, in units of the maximum, are periodic. Right: constant-energy lines of a square lattice, first zone dashed. In a magnetic field towards the reader the electron goes anticlockwise around filled states at Γ and clockwise around empty states at M; the dotted square is the half-filled case](../../../figures/condensed-matter-physics/electrons-in-solids/bloch-oscillation-and-orbits.svg)

## Holes

The current of a completely [full band](metals-insulators-and-semiconductors.md) is zero, so $\sum_\text{all}\vec v(\vec k)=0$. If some states are empty, the sum over the occupied ones is minus the sum over the empty ones. The current density of a crystal of volume $V$ is therefore

$$
\vec\jmath=-\frac eV\sum_\text{occupied}\vec v=+\frac eV\sum_\text{empty}\vec v .
$$

The band carries current as if only the empty states were present, each with charge $+e$.

An empty state moves in $\vec k$-space with the states around it, so its $\vec k$ obeys the same equation as an electron. Near the top of the band, at $\vec k_0$, let $E=E_v-\hbar^2|\vec k-\vec k_0|^2/2m_h$ with $m_h>0$. Then $\vec v=-\hbar(\vec k-\vec k_0)/m_h$, and

$$
m_h\frac{\dd\vec v}{\dd t}=-\hbar\frac{\dd\vec k}{\dd t}=+e\left(\vec{\mathcal E}+\vec v\times\vec B\right) .
$$

This is Newton's law for a particle of charge $+e$ and positive mass $m_h$: the **hole**. The two signs, of the charge and of the curvature, have been moved together. It is a second description of the same electrons. In one band we use either the electrons or the holes, never the sum of the two.

## Orbits in a magnetic field

With $\vec{\mathcal E}=0$, $\dd\vec k/\dd t$ is perpendicular to $\vec B$ and to $\vec v$. So the component of $\vec k$ along $\vec B$ is constant and so is the energy. The electron moves along the curve where a surface of constant energy is cut by a plane perpendicular to $\vec B$. The orbit in real space, seen along $\vec B$, has the same shape, turned by $90^\circ$ and scaled by $\hbar/eB$.

Let $A(E)$ be the area enclosed in the plane at energy $E$, in $\mathrm{m^{-2}}$. The speed along the curve is $eBv_\perp/\hbar=(eB/\hbar^2)|\nabla_\perp E|$, where $\perp$ marks components perpendicular to $\vec B$. The strip between the curves of energies $E$ and $E+\dd E$ has width $\dd E/|\nabla_\perp E|$, hence area $\dd A=\dd E\oint\dd k/|\nabla_\perp E|$. The time for one turn is then

$$
T_c=\frac{\hbar^2}{eB}\oint\frac{\dd k}{|\nabla_\perp E|}=\frac{\hbar^2}{eB}\left|\frac{\dd A}{\dd E}\right|=\frac{2\pi m_c}{eB},\qquad m_c=\frac{\hbar^2}{2\pi}\left|\frac{\dd A}{\dd E}\right| .
$$

$m_c$ is the **cyclotron mass**. Unlike the mass tensor, it belongs to a whole orbit.

If the curve encloses occupied states, $\vec v$ points outwards. If it encloses empty states, $\vec v$ points inwards and the electron circulates in the opposite sense, as a positive charge would. On a [Fermi surface](fermi-surfaces.md) that extends across the repeated zones some orbits are *open*: they never close.

## Worked examples

**A crystal.** With $a=0.3\unit{nm}$ and a field of $10^5\unit{V/m}$, $T_\text B=1.4\times10^{-10}\unit s$. In copper at room temperature electrons collide about every $2.5\times10^{-14}\unit s$, some five thousand times sooner. Each electron covers a tiny part of the zone before it is scattered. This is why ordinary metals show a steady current and not an oscillation. To make $T_\text B$ equal to the collision time would take $5.5\times10^8\unit{V/m}$.

**A superlattice.** Alternating thin layers of two semiconductors give an artificial period, say $10\unit{nm}$, with narrow bands, say $W=20\unit{meV}$. At $10^6\unit{V/m}$ the period is $0.41\unit{ps}$, a frequency of $2.4\unit{THz}$, and the excursion is $20\unit{nm}$, two periods. Bloch's work of 1929 contained the prediction. The oscillations were first observed in such superlattices in 1992, and later with cold atoms in standing waves of light.

**A cyclotron mass.** For the square lattice of the figure, $E=-\frac W4(\cos k_xa+\cos k_ya)$, with $W=8\unit{eV}$ and $a=0.3\unit{nm}$, the mass at the bottom is $4\hbar^2/Wa^2=0.42\,m_e$. Computing $A(E)$ numerically on the solid curve, a quarter of the way up the band, gives $m_c=0.58\,m_e$. Integrating the equations of motion step by step gives the same period, $21\unit{ps}$ at $1\unit T$.

## Checks

**Dimensions.** $h/(e\mathcal Ea)$ is $\mathrm{J\,s/J}=\mathrm s$, and $\hbar^2A/E$ is $\mathrm{(J\,s)^2\,m^{-2}/J}=\mathrm{kg}$.

**Free electrons.** For $E=\hbar^2k^2/2m_e$ the area is $A=2\pi m_eE_\perp/\hbar^2$, with $E_\perp$ the energy of the motion across $\vec B$. So $m_c=m_e$ for every orbit, and $T_c=2\pi m_e/eB=36\unit{ps}$ at $1\unit T$. For $a\to0$ the zone is infinitely wide, $T_\text B\to\infty$, and the acceleration never reverses.

## Common mistakes and limits

- **Taking $\hbar\vec k$ for the momentum.** Its rate of change contains only the applied force. The lattice also exchanges momentum with the electron, and that is how the velocity can reverse.
- **Giving a hole the velocity opposite to that of the empty state.** The velocity is the same. The charge is what changes sign.
- **Forgetting collisions.** The equations describe the motion between collisions. A closed orbit is completed only if $\omega_c\tau\gg1$, with $\omega_c=2\pi/T_c$ and $\tau$ the time between collisions.
- **Using them in very strong fields.** If $e\mathcal Ea$ is not small compared with $E_g^2/W$, where $E_g$ is the gap to the next band, the electron can tunnel across the gap (*Zener tunnelling*).
- **Expecting all of quantum mechanics.** The orbits here have any energy. In a strong field they are quantized, and that needs an extra rule.

## Connections

The page extends the [effective mass](effective-mass.md) from the band edges to the whole band. Adding collisions gives the theory of conduction, and in crossed electric and magnetic fields the *Hall effect*, whose sign separates electrons from holes. Quantizing the area of the orbits leads to the *de Haas-van Alphen effect*. Holes are the working language of *doping* and of the *p-n junction*.
