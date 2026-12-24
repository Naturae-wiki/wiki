---
id: quantum-mechanics/three-dimensional-problems/landau-levels
title: Landau levels
summary: Discrete, highly degenerate energy levels of a charged particle in a uniform magnetic field.
prerequisites:
  - quantum-mechanics/three-dimensional-problems/charged-particle-in-magnetic-field
  - quantum-mechanics/one-dimensional-problems/quantum-harmonic-oscillator
tags: [quantum-mechanics, landau-levels, magnetic-field, degeneracy, cyclotron]
aliases: [livelli di Landau]
references:
  - title: Landau levels
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Landau_levels
    license: CC-BY-SA-4.0
    note: Checked Landau's 1930 paper, the mapping to a shifted harmonic oscillator, the degeneracy as a ratio of fluxes and equal in every level, and the low-temperature condition.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A charged particle in a uniform magnetic field moves on circles, always with the same period. In quantum mechanics a periodic motion has discrete energies, and here they are equally spaced, like those of a harmonic oscillator. Each level contains an enormous number of states, one for every flux quantum that crosses the sample. Lev Landau published this result in 1930 in a study of the diamagnetism of metals. It is also the starting point for the quantum Hall effect.

## The idea in words

The magnetic force bends the path of the particle into a circle in the plane perpendicular to the field. A faster particle makes a larger circle and takes the same time to complete it. A frequency independent of the amplitude is the signature of a [harmonic oscillator](../one-dimensional-problems/quantum-harmonic-oscillator.md), and the quantum levels are those of an oscillator with this frequency.

The centre of the circle can be anywhere, and its position does not affect the energy. All these positions give states of the same energy. They are not infinitely many per unit area, because a quantum state cannot be localized without limit. Each occupies an area crossed by one quantum of magnetic flux.

## Precise statement

A spinless particle of mass $m$ and charge $q$ moves in a uniform field of magnitude $B$ along $z$. Define the **cyclotron frequency** $\omega_\text c$, in $\mathrm{rad/s}$, and the **magnetic length** $\ell_B$:

$$
\omega_\text c=\frac{|q|B}{m},\qquad \ell_B=\sqrt{\frac{\hbar}{|q|B}}
$$

The energies are

$$
E_{n}(p_z)=\hbar\omega_\text c\left(n+\tfrac12\right)+\frac{p_z^2}{2m},\qquad n=0,1,2,\dots
$$

where $p_z$ is the momentum along the field. If the motion along $z$ is frozen, as in a thin layer, only the first term varies. The number of states per level in a sample of area $S$ is then

$$
N=\frac{|q|BS}{h}=\frac{S}{2\pi\ell_B^2}=\frac{\Phi}{h/|q|}
$$

where $\Phi=BS$ is the flux through the sample and $h/e=4.136\times10^{-15}\unit{T\,m^2}$ is the flux quantum for a charge $e$. This number is the same for every $n$.

## Derivation in the Landau gauge

**Reduction to one dimension.** Use the Hamiltonian of a [charged particle in a magnetic field](charged-particle-in-magnetic-field.md) with the vector potential $\vec A=B(0,x,0)$. For the motion in the plane

$$
H=\frac{\hat p_x^2}{2m}+\frac{(\hat p_y-qBx)^2}{2m}
$$

The coordinate $y$ does not appear, so $H$ commutes with $\hat p_y$ and we can look for states of definite $\hat p_y=\hbar k$, where $k$ is a wavenumber in $\mathrm{m^{-1}}$:

$$
\psi(x,y)=e^{\mathrm iky}f(x)
$$

**A displaced oscillator.** On such a state $\hat p_y$ becomes the number $\hbar k$. Taking $qB$ out of the square and defining $x_k=\hbar k/(qB)$, the equation for $f$ is

$$
-\frac{\hbar^2}{2m}f''+\frac12m\omega_\text c^2\,(x-x_k)^2f=E\,f
$$

because $(qB)^2/m=m\omega_\text c^2$. This is a harmonic oscillator centred at $x_k$, with natural length $\sqrt{\hbar/m\omega_\text c}=\ell_B$. Its energies do not depend on the centre, so they do not depend on $k$. The states are

$$
\psi_{n,k}\propto e^{\mathrm iky}\,H_n\!\left(\frac{x-x_k}{\ell_B}\right)e^{-(x-x_k)^2/2\ell_B^2}
$$

with $H_n$ the [Hermite polynomials](../../differential-equations/special-functions/hermite-polynomials.md).

**Counting.** Let the sample be a rectangle with sides $L_x$ and $L_y$, much larger than $\ell_B$. Periodic conditions in $y$ require $kL_y=2\pi j$ with $j$ an integer. Neighbouring values of $k$ differ by $2\pi/L_y$, and the centres by

$$
\Delta x=\frac{\hbar}{|q|B}\,\frac{2\pi}{L_y}=\frac{h}{|q|BL_y}
$$

The centre must lie inside the sample, $0<x_k<L_x$. The number of allowed values is $L_x/\Delta x=|q|BL_xL_y/h$, which is $N$.

![Left: for three values of the wavenumber the effective potential is the same parabola with a different centre, so the levels coincide; shaded curves are the n = 0 densities. Right: without the field the states fill energy uniformly; at 10 T each slice of width 17.3 meV gathers into one level at its middle](../../../figures/quantum-mechanics/three-dimensional-problems/landau-level-states.svg)

## The same result without choosing a gauge

The levels cannot depend on the gauge, and an algebraic argument shows this directly. The components of the kinetic momentum $\hat{\vec\pi}=\hat{\vec p}-q\vec A$ satisfy $[\hat\pi_x,\hat\pi_y]=\mathrm i\hbar qB$ for any choice of $\vec A$. Take $q>0$ and define

$$
\hat X=-\frac{\hat\pi_y}{m\omega_\text c},\qquad \hat P=\hat\pi_x
$$

Then $[\hat X,\hat P]=-[\hat\pi_y,\hat\pi_x]/(m\omega_\text c)=\mathrm i\hbar qB/(m\omega_\text c)=\mathrm i\hbar$, the commutator of a position with its momentum. The Hamiltonian becomes

$$
H=\frac{\hat\pi_x^2+\hat\pi_y^2}{2m}=\frac{\hat P^2}{2m}+\frac12m\omega_\text c^2\hat X^2
$$

which is an oscillator of frequency $\omega_\text c$. Its spectrum follows from the commutator alone. For $q<0$, change the sign of $\hat X$.

## Worked example: electrons in a semiconductor layer

Conduction electrons in gallium arsenide respond to fields as if their mass were about $0.067\,m_\text e$, where $m_\text e$ is the electron mass. Take a thin layer with $B=10\unit T$.

- **Frequency:** $\omega_\text c=eB/m=2.63\times10^{13}\unit{rad/s}$, that is $4.18\unit{THz}$.
- **Spacing:** $\hbar\omega_\text c=17.3\unit{meV}$. The levels lie at $8.6$, $25.9$, $43.2\unit{meV}$ and so on. For a free electron the spacing would be only $1.16\unit{meV}$.
- **Magnetic length:** $\ell_B=8.11\unit{nm}$. It does not depend on the mass.
- **States per level:** $eB/h=2.42\times10^{15}\unit{m^{-2}}$ for each spin direction. A layer of $1\unit{mm^2}$ has $2.4\times10^9$ states per level.

Suppose the layer holds $3.0\times10^{15}$ electrons per square metre. Counting the two spin directions as separate levels, the **filling factor** is $3.0/2.42=1.24$. All the electrons fit in the two spin states of $n=0$. Raising the field to $12.4\unit T$ brings the filling factor to exactly $1$.

To resolve the levels, thermal agitation must be weak: $k_\text BT\ll\hbar\omega_\text c$, with $k_\text B$ the Boltzmann constant and $T$ the temperature. Here $\hbar\omega_\text c/k_\text B=201\unit K$. For free electrons at $1\unit T$ it is only $1.34\unit K$. A second condition is that the electron complete a good part of a circle before being scattered: $\omega_\text c\tau\gg1$, where $\tau$ is the mean time between collisions.

## Checks

**Dimensions.** $\mathrm{C\,T/kg}=\mathrm{s^{-1}}$ for $\omega_\text c$, and $\mathrm{J\,s/(C\,T)}=\mathrm{m^2}$ for $\ell_B^2$.

**Weak field.** As $B\to0$ the levels merge, and the number of states must agree with free motion. In two dimensions, free particles have $m/2\pi\hbar^2$ states per unit area and energy. An interval $\hbar\omega_\text c$ contains $(m/2\pi\hbar^2)(\hbar|q|B/m)=|q|B/h$ states per unit area, the capacity of one level. The field rearranges the states without creating or destroying any.

**Classical radius.** Setting $\tfrac12mv^2=\hbar\omega_\text c(n+\tfrac12)$, the radius $v/\omega_\text c$ of the circle is $\ell_B\sqrt{2n+1}$. The flux through it is $\pi\ell_B^2(2n+1)B=(n+\tfrac12)h/|q|$. Successive orbits differ by one flux quantum.

**Ground-state energy.** The lowest energy is $\tfrac12\hbar\omega_\text c$, not zero, because the two components of velocity do not commute. It rises with $B$, which means that the orbital response is diamagnetic.

## Common mistakes

- **Reading $\hbar k$ as the velocity along $y$.** The velocity operator is $(\hat p_y-qBx)/m$, and its mean in $\psi_{n,k}$ is $(\hbar k-qBx_k)/m=0$. The energy does not depend on $k$, so nothing drifts. The label $k$ measures the position of the centre.
- **Attaching meaning to the stripes.** In this gauge the states are strips along $y$. In the symmetric gauge they can be chosen as rings. Both sets span the same level.
- **Forgetting the motion along the field.** In a bulk material $p_z$ varies continuously, so the energies form overlapping bands and there are no gaps between levels.
- **Leaving out spin.** The spin of a free electron adds almost exactly $\pm\tfrac12\hbar\omega_\text c$, so the two spin states of adjacent levels nearly coincide. In a crystal the effective mass changes this relation.
- **Using this formula for graphene.** Its electrons behave as massless particles, and their levels grow as $\sqrt n$ with one level at zero energy.

## Limits and connections

The derivation neglects interactions between the particles, disorder and the edges of the sample. Disorder broadens each level into a band. Near an edge the confining potential bends the levels upwards, and the states there do carry current. These effects are essential for the *Integer quantum Hall effect*, and the interactions for the fractional one.

As $B$ changes, the capacity of the levels changes and they cross the Fermi energy of a metal one after another. The resulting oscillations of its magnetization are used to measure Fermi surfaces. The [free Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md) is the starting point for that description, and *Ladder operators for the harmonic oscillator* develop the algebra used above.
