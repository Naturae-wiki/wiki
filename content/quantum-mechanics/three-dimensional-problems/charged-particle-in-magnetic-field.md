---
id: quantum-mechanics/three-dimensional-problems/charged-particle-in-magnetic-field
title: Charged particle in a magnetic field
summary: Quantum Hamiltonian with the vector potential, minimal coupling and gauge invariance.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/schrodinger-equation
tags: [quantum-mechanics, minimal-coupling, vector-potential, gauge-invariance]
aliases: [particella carica in campo magnetico, accoppiamento minimale]
references:
  - title: Pauli equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pauli_equation
    license: CC-BY-SA-4.0
    note: Checked, in the text only, minimal coupling, canonical and kinetic momentum, and the weak uniform field expansion in the symmetric gauge. Gauge invariance is not covered.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A magnetic field pushes a moving charge sideways and does no work on it. There is therefore no potential energy $V(\vec r)$ that describes it, and the usual recipe of adding $V$ to the kinetic energy fails. Quantum mechanics includes the field in another way: through the vector potential, which changes the relation between momentum and velocity. The price is a choice of description that has no physical meaning. The reward is a principle, gauge invariance, that reappears in every theory of the fundamental forces.

## The idea in words

For a particle without a magnetic field, momentum and velocity are the same thing up to a factor $m$. In a field they separate. The **canonical momentum** $\vec p$ is the quantity represented by $-\mathrm i\hbar\nabla$, which measures how fast the phase of the wave function changes in space. The **kinetic momentum** $\vec\pi$ is mass times velocity. The two differ by the charge times the vector potential.

The vector potential can be changed without changing the field. If we do so, the phase of the wave function must change from point to point to compensate. Neither the phase gradient nor the vector potential means anything alone; their combination, the velocity, does.

## Precise statement

A spinless particle of mass $m$ (in $\mathrm{kg}$) and charge $q$ (in $\mathrm C$, with sign, so $q=-e$ for an electron) moves in an electric field $\vec E$ and a magnetic field $\vec B$ given by the scalar potential $\phi$ (in $\mathrm V$) and the vector potential $\vec A$ (in $\mathrm{T\,m}$):

$$
\vec B=\nabla\times\vec A,\qquad \vec E=-\nabla\phi-\frac{\partial\vec A}{\partial t}
$$

The Hamiltonian is

$$
H=\frac{(\hat{\vec p}-q\vec A)^2}{2m}+q\phi,\qquad \hat{\vec p}=-\mathrm i\hbar\nabla
$$

The replacement of $\hat{\vec p}$ by $\hat{\vec\pi}=\hat{\vec p}-q\vec A$ in the free Hamiltonian is called **minimal coupling**. For any smooth function $\chi(\vec r,t)$, in $\mathrm{T\,m^2}$, the **gauge transformation**

$$
\vec A'=\vec A+\nabla\chi,\qquad \phi'=\phi-\frac{\partial\chi}{\partial t},\qquad \psi'=e^{\mathrm iq\chi/\hbar}\,\psi
$$

leaves $\vec E$, $\vec B$ and the form of the [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md) unchanged.

## Where the Hamiltonian comes from

**Classical origin.** The Lorentz force $q(\vec E+\vec v\times\vec B)$ follows from the Lagrangian $\tfrac12mv^2-q\phi+q\vec v\cdot\vec A$, as shown on the page on [velocity-dependent potentials](../../mechanics/lagrangian-mechanics/velocity-dependent-potentials.md). The momentum conjugate to position is $\vec p=m\vec v+q\vec A$. The energy is $\tfrac12mv^2+q\phi$, and expressing it through $\vec p$ gives $H$. Quantization turns the canonical momentum, not $m\vec v$, into $-\mathrm i\hbar\nabla$.

**The velocity operator.** The quantum rule can be tested on its own terms. The Schrödinger equation gives, for the mean of the operator $\hat x$, $\dd\langle\hat x\rangle/\dd t=\langle[\hat x,H]\rangle/\mathrm i\hbar$. The only part of $H$ that does not commute with $\hat x$ is $\hat\pi_x^2/2m$. Since $[\hat x,\hat\pi_x]=[\hat x,\hat p_x]=\mathrm i\hbar$, we get $[\hat x,\hat\pi_x^2]=2\mathrm i\hbar\,\hat\pi_x$. So

$$
\frac{\dd\langle\hat x\rangle}{\dd t}=\frac{\langle\hat\pi_x\rangle}{m}
$$

and the velocity operator is $\hat{\vec v}=\hat{\vec\pi}/m$.

**Components of the velocity do not commute.** Apply $\hat\pi_x\hat\pi_y-\hat\pi_y\hat\pi_x$ to a wave function. The products of two derivatives cancel, and so do the products of two components of $\vec A$. The mixed terms leave only derivatives of $\vec A$:

$$
[\hat\pi_x,\hat\pi_y]=\mathrm i\hbar q\left(\frac{\partial A_y}{\partial x}-\frac{\partial A_x}{\partial y}\right)=\mathrm i\hbar qB_z
$$

**The Lorentz force.** Take $\vec B$ uniform along $z$ and $\phi=0$. The [commutator](../postulates-and-formalism/commutators.md) of $\hat\pi_x$ with $H$ is $[\hat\pi_x,\hat\pi_y^2]/2m=\mathrm i\hbar qB\,\hat\pi_y/m$. The same calculation for $\hat\pi_y$ gives the opposite sign, so

$$
m\frac{\dd\langle\hat v_x\rangle}{\dd t}=qB\,\langle\hat v_y\rangle,\qquad
m\frac{\dd\langle\hat v_y\rangle}{\dd t}=-qB\,\langle\hat v_x\rangle
$$

These are the components of $q\vec v\times\vec B$. The mean velocity turns at the angular frequency $|q|B/m$, exactly as in classical mechanics.

## Gauge invariance

Let $U=e^{\mathrm iq\chi/\hbar}$. Differentiating the product $U\psi$,

$$
(-\mathrm i\hbar\nabla-q\vec A')\,U\psi=U\,(-\mathrm i\hbar\nabla+q\nabla\chi-q\vec A-q\nabla\chi)\,\psi=U\,(-\mathrm i\hbar\nabla-q\vec A)\,\psi
$$

The gradient of the phase cancels the change of $\vec A$. Applying the operator twice gives $\hat{\vec\pi}'^2U\psi=U\hat{\vec\pi}^2\psi$. The same happens in time:

$$
\Big(\mathrm i\hbar\frac{\partial}{\partial t}-q\phi'\Big)U\psi=U\Big(\mathrm i\hbar\frac{\partial}{\partial t}-q\frac{\partial\chi}{\partial t}-q\phi+q\frac{\partial\chi}{\partial t}\Big)\psi=U\Big(\mathrm i\hbar\frac{\partial}{\partial t}-q\phi\Big)\psi
$$

So if $\psi$ solves the equation with $(\vec A,\phi)$, then $U\psi$ solves it with $(\vec A',\phi')$. The density $|\psi|^2$ is the same, and so are the mean velocity and the probability current, which in a field is

$$
\vec j=\frac\hbar m\,\mathrm{Im}(\psi^*\nabla\psi)-\frac qm\,\vec A\,|\psi|^2
$$

It satisfies the continuity equation $\partial|\psi|^2/\partial t=-\nabla\cdot\vec j$.

Two consequences are used constantly. First, if $\chi$ does not depend on time, $U$ turns every stationary state in one gauge into a stationary state of the same energy in the other. Energy levels can therefore be computed in whichever gauge makes the algebra shortest. Second, a statement about the wave function is physical only if it survives multiplication by $U$. The positions of the zeros of $\psi$ pass this test, since $U$ never vanishes. The property of being real, or of having a definite canonical momentum, does not.

## Uniform field

Two common choices for a uniform field $B$ along $z$ are the **Landau gauge** $\vec A_\text L=B(0,x,0)$ and the **symmetric gauge** $\vec A_\text S=\tfrac B2(-y,x,0)$. The [curl](../../geometry/vector-and-tensor-calculus/curl.md) of each is $(0,0,B)$. They are related by $\chi=\tfrac12Bxy$, since $\nabla\chi=\tfrac B2(y,x,0)=\vec A_\text L-\vec A_\text S$.

![Arrows of the vector potential in the xy plane. Left: Landau gauge, arrows parallel to y that grow with x. Right: symmetric gauge, arrows that circulate around the origin. The fields look different, but the circulation around the dashed square is the same, and so is the magnetic field](../../../figures/quantum-mechanics/three-dimensional-problems/two-gauges-for-a-uniform-field.svg)

In the symmetric gauge $\nabla\cdot\vec A=0$, so $\hat{\vec p}$ and $\vec A$ can be exchanged in their scalar product. Expanding the square,

$$
H=\frac{\hat p^2}{2m}-\frac{qB}{2m}\,\hat L_z+\frac{q^2B^2}{8m}\,(x^2+y^2)+q\phi
$$

where $\hat L_z=\hat x\hat p_y-\hat y\hat p_x$ is the $z$ component of the canonical angular momentum. The linear term is the energy of a magnetic moment $q\hat{\vec L}/2m$ in the field. The quadratic term raises the energy and produces [diamagnetism](../../condensed-matter-physics/magnetism/diamagnetism.md).

## Worked examples

**Sizes in an atom.** For an electron with $L_z=\hbar$ in a field of $1\unit T$, the linear term has magnitude $e\hbar B/2m_\text e=5.79\times10^{-5}\unit{eV}$. For $\langle x^2+y^2\rangle=2a_0^2$, with $a_0=0.0529\unit{nm}$ the Bohr radius, the quadratic term is $e^2B^2a_0^2/4m_\text e=1.23\times10^{-10}\unit{eV}$. The ratio of the two is $2\times10^{-6}$ and is proportional to $B$. This is why the quadratic term is usually neglected in atoms, although not for free electrons, whose orbits are large.

**One state in two gauges.** An electron has, in the symmetric gauge, a real wave function: a packet centred at $x_0=100\unit{nm}$, $y=0$. Let $B=1\unit T$. A real function has $\langle\hat{\vec p}\rangle=0$, but

$$
\langle\hat v_y\rangle=\frac{0-q\,\tfrac B2x_0}{m}=\frac{eBx_0}{2m_\text e}=8.79\times10^3\unit{m/s}
$$

In the Landau gauge the same state is $e^{-\mathrm ieBxy/2\hbar}\,\psi$. Now $\langle\hat p_y\rangle=-\tfrac12eBx_0=-8.01\times10^{-27}\unit{kg\,m/s}$ and $\langle-qA_y\rangle=+eBx_0$. Their sum is again $\tfrac12eBx_0$, so the velocity is unchanged. The canonical momentum is not.

## Checks

**Dimensions.** $\mathrm{C\,T\,m}=\mathrm{kg\,m/s}$, so $q\vec A$ is a momentum. The phase $q\chi/\hbar$ is $\mathrm{C\,T\,m^2/(J\,s)}$, a pure number.

**Limiting case.** If $\vec B$ and $\vec E$ vanish everywhere in space and the potentials do not depend on time, we can take $\phi=0$ and write $\vec A=\nabla\chi$ and remove it with a gauge transformation. The free Schrödinger equation returns.

**Uncertainty.** The commutator gives $\Delta v_x\,\Delta v_y\ge\hbar|q|B/2m^2$. For an electron at $10\unit T$, the two components cannot both be sharper than about $1.0\times10^4\unit{m/s}$. No state has zero kinetic energy in the plane.

## Common mistakes

- **Calling $-\mathrm i\hbar\nabla/m$ the velocity.** In a field it depends on the gauge, so it cannot be the result of a measurement.
- **Transforming $\vec A$ but not $\psi$.** Then the state changes: its velocity shifts by $-q\nabla\chi/m$.
- **Losing the order of factors.** In general $\hat{\vec p}\cdot\vec A+\vec A\cdot\hat{\vec p}=2\vec A\cdot\hat{\vec p}-\mathrm i\hbar\,\nabla\cdot\vec A$.
- **Using the wrong sign for the electron.** With $q=-e$ the kinetic momentum is $\hat{\vec p}+e\vec A$.
- **Expecting a gauge-invariant $\psi$.** Only $|\psi|^2$, $\vec j$ and similar combinations are.

## Limits and connections

The field here is classical and prescribed, and the particle is non-relativistic. Spin adds a term $-\hat{\vec\mu}_s\cdot\vec B$, where $\hat{\vec\mu}_s$ is the spin magnetic moment. For an electron this term is as important as the orbital one.

In a uniform field the spectrum of $H$ consists of *Landau levels*. If the region of zero field has a hole crossed by magnetic flux, the potential cannot be removed by a single-valued phase, and the *Aharonov-Bohm effect* appears. Requiring invariance under phase changes that vary from point to point is also the starting point of quantum electrodynamics.
