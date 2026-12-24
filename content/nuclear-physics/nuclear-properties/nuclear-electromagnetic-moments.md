---
id: nuclear-physics/nuclear-properties/nuclear-electromagnetic-moments
title: Nuclear electromagnetic moments
summary: Magnetic dipole and electric quadrupole moments that reveal nuclear structure and shape.
prerequisites: [nuclear-physics/nuclear-properties/nuclear-spin]
tags: [nuclear-physics, magnetic-moment, quadrupole-moment, schmidt-lines, nuclear-shape]
aliases: [momenti elettromagnetici nucleari, momento magnetico nucleare, momento di quadrupolo nucleare]
references:
  - title: Nuclear magnetic moment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_magnetic_moment
    license: CC-BY-SA-4.0
    note: Checked the orbital and spin g-factors of the free nucleons and the measured moments of hydrogen, deuterium, lithium-7, carbon-13 and potassium-39.
  - title: Shape of the atomic nucleus
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/The_shape_of_the_atomic_nucleus
    license: CC-BY-SA-4.0
    note: Checked that large quadrupole moments away from magic numbers rule out spherical shapes, and that prolate ground states are the more common.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A nucleus is far too small to be photographed, but it can be made to interact with electric and magnetic fields, and its response says how charge and current are arranged inside. Two numbers carry most of that information. The **magnetic dipole moment** tells how the nucleus behaves as a tiny magnet, and depends on which nucleons carry the [nuclear spin](nuclear-spin.md). The **electric quadrupole moment** tells whether its charge is spread as a sphere, a cigar or a disc.

## The idea in words

Seen from far away, any distribution of charge can be described by a series of terms of increasing detail: total charge, dipole, quadrupole and so on. Currents have a similar series that begins with the magnetic dipole.

For a nucleus the list is short. Nuclear states have a definite parity to very high accuracy, so their charge density is the same at $\vec r$ and $-\vec r$, and the electric dipole moment, which would change sign, must vanish. The first electric term beyond the total charge is the quadrupole. The first magnetic term is the dipole.

A second restriction comes from spin. A moment has an orientation, and the only direction a nucleus at rest can offer is that of its spin $I$. A nucleus with $I=0$ has no preferred direction and shows neither moment. A dipole needs $I\ge\tfrac12$ and a quadrupole needs $I\ge1$.

## Precise statement

**Magnetic dipole.** The magnetic moment operator is proportional to the spin operator $\vec I$:

$$
\vec\mu=g_I\,\mu_N\,\frac{\vec I}{\hbar},\qquad \mu_N=\frac{e\hbar}{2m_p}=5.0508\times10^{-27}\unit{J/T}=3.1525\times10^{-8}\unit{eV/T}.
$$

Here $\mu_N$ is the *nuclear magneton*, $e$ the elementary charge, $m_p$ the proton mass, $\hbar$ the reduced Planck constant and $g_I$ a pure number, the *g-factor*. Tables quote $\mu=g_II\mu_N$, the value of $\mu_z$ in the substate $M_I=I$. In a magnetic field $\vec B$ along $z$ the energy is $-\vec\mu\cdot\vec B$, so neighbouring substates are separated by $|g_I|\mu_NB$.

**Electric quadrupole.** With $\rho$ the charge density in the substate $M_I=I$,

$$
Q=\frac1e\int\rho(\vec r)\left(3z^2-r^2\right)\dd^3r .
$$

It is an area, quoted in barns, $1\unit{b}=100\unit{fm^2}$. For a spherical charge $\langle z^2\rangle=\langle r^2\rangle/3$ and $Q=0$. A positive $Q$ means charge stretched along the spin axis (*prolate*); a negative one means charge flattened towards the equator (*oblate*).

The condition $I\ge1$ is the triangle rule for adding angular momenta. The function $3z^2-r^2$ carries two units of angular momentum, and two states of spin $I$ can be connected by it only if $2I\ge2$; see [tensor operators](../../quantum-mechanics/angular-momentum/tensor-operators.md).

## Magnetic moment of one unpaired nucleon

In the simplest shell model all nucleons but one are paired to zero, and the odd nucleon carries both the spin and the moment. If its orbital and spin angular momenta are $\vec\ell$ and $\vec s$, with total $\vec j=\vec\ell+\vec s$, then in units of $\hbar$

$$
\vec\mu=\mu_N\left(g_\ell\,\vec\ell+g_s\,\vec s\right).
$$

A proton has $g_\ell=1$ and $g_s=5.586$. A neutron has no charge, so $g_\ell=0$, but $g_s=-3.826$. These spin factors are measured. A structureless particle described by the Dirac equation would have $2$ and $0$, and the difference is a sign that nucleons are composite.

The vectors $\vec\ell$ and $\vec s$ are not separately fixed in direction; only $\vec j$ is. So only the component of $\vec\mu$ along $\vec j$ survives in the expectation value:

$$
\mu=\frac{\langle\vec\mu\cdot\vec j\rangle}{j(j+1)}\,j .
$$

The two scalar products follow from squaring $\vec s=\vec j-\vec\ell$ and $\vec\ell=\vec j-\vec s$, with $s(s+1)=\tfrac34$:

$$
\vec\ell\cdot\vec j=\tfrac12\left[j(j+1)+\ell(\ell+1)-\tfrac34\right],\qquad
\vec s\cdot\vec j=\tfrac12\left[j(j+1)-\ell(\ell+1)+\tfrac34\right].
$$

For $j=\ell+\tfrac12$, insert $\ell=j-\tfrac12$, so $\ell(\ell+1)=j^2-\tfrac14$. The products become $\tfrac12(2j-1)(j+1)$ and $\tfrac12(j+1)$. For $j=\ell-\tfrac12$, $\ell(\ell+1)=(j+\tfrac12)(j+\tfrac32)$, and they become $\tfrac12j(2j+3)$ and $-\tfrac12j$. Therefore

$$
\frac{\mu}{\mu_N}=\left(j-\tfrac12\right)g_\ell+\tfrac12g_s\quad\left(j=\ell+\tfrac12\right),
$$

$$
\frac{\mu}{\mu_N}=\frac{j}{j+1}\left[\left(j+\tfrac32\right)g_\ell-\tfrac12g_s\right]\quad\left(j=\ell-\tfrac12\right).
$$

Plotted against $j$ these are the **Schmidt lines**.

![Schmidt lines and measured magnetic moments of odd-A nuclei. Left: odd proton. Right: odd neutron. The solid line and filled circles are for j = l + 1/2, the dashed line and open squares for j = l − 1/2. Oxygen-17 and fluorine-17 lie almost on their line; most other points fall between the two lines](../../../figures/nuclear-physics/nuclear-properties/schmidt-lines.svg)

## Quadrupole moment and shape

**One proton outside a sphere.** Take a proton with $j=\ell+\tfrac12$ in the substate $m=j$. Its angular distribution is that of the spherical harmonic $Y_{\ell\ell}$, proportional to $\sin^{2\ell}\theta$, for which $\langle\cos^2\theta\rangle=1/(2\ell+3)$. Then $3\langle\cos^2\theta\rangle-1=-2\ell/(2\ell+3)$, and with $2\ell=2j-1$

$$
Q_\text{sp}=-\frac{2j-1}{2j+2}\,\langle r^2\rangle .
$$

The same result holds for $j=\ell-\tfrac12$. The orbit lies near the equator, so the sign is negative. Its size cannot exceed the mean square radius $\langle r^2\rangle$, which is a few tens of $\mathrm{fm^2}$ at most, a fraction of a barn.

**A deformed nucleus.** Many nuclei have moments of several barns, which one proton cannot supply: the whole charge $Ze$ must be deformed. Model it as a uniform spheroid with half-axis $c$ along its symmetry axis $z'$ and $a$ across it. For a uniform sphere of radius $R$, $\langle z^2\rangle=R^2/5$. Stretching the axes separately gives $\langle z'^2\rangle=c^2/5$ and $\langle x'^2\rangle=\langle y'^2\rangle=a^2/5$. Since $3z'^2-r^2=2z'^2-x'^2-y'^2$, the **intrinsic** quadrupole moment is

$$
Q_0=\tfrac25Z\left(c^2-a^2\right).
$$

![Three spheroids of equal volume with symmetry axis z′. Left, dashed: oblate, c smaller than a, negative intrinsic moment. Centre, dotted: sphere, zero moment. Right, solid: prolate, c larger than a, positive moment, drawn with the axis ratio 1.33 found for erbium-167](../../../figures/nuclear-physics/nuclear-properties/quadrupole-shapes.svg)

The laboratory does not see $Q_0$ directly, because the symmetry axis is not fixed in space: even for $M_I=I$ its direction fluctuates. For a rigid rotor whose spin $I$ comes from motion along the symmetry axis, averaging over orientations gives the measured, or *spectroscopic*, value

$$
Q=\frac{I(2I-1)}{(I+1)(2I+3)}\,Q_0 .
$$

It vanishes for $I=0$ and $I=\tfrac12$ however deformed the nucleus is, and tends to $Q_0$ for large $I$.

## Worked examples

**Oxygen-17.** The odd neutron is in $d_{5/2}$, so $j=\ell+\tfrac12$ and $\mu=\tfrac12g_s\mu_N=-1.913\,\mu_N$. The measured value is $-1.894\,\mu_N$, a difference of one percent.

**Bismuth-209.** The odd proton is in $h_{9/2}$, with $\ell=5$ and $j=\ell-\tfrac12$. The formula gives $\tfrac{4.5}{5.5}(6-2.793)=2.62$, while the measured moment is $4.09\,\mu_N$. The assignment of the orbit is right, but the core is not inert.

**Erbium-167.** Here $Z=68$, $I=\tfrac72$ and $Q=3.57\unit{b}$. The orientation factor is $3.5\times6/(4.5\times10)=0.467$, so $Q_0=7.65\unit{b}=765\unit{fm^2}$ and $c^2-a^2=5\times765/(2\times68)=28.1\unit{fm^2}$. Requiring the volume of a sphere of radius $1.2\times167^{1/3}=6.61\unit{fm}$, that is $a^2c=(6.61\unit{fm})^3$, gives $c=8.01\unit{fm}$ and $a=6.00\unit{fm}$: a cigar one third longer than it is wide.

## Checks

- **Units.** $e\hbar/m_p$ has units $\mathrm{C\,J\,s/kg}=\mathrm{J/T}$. In $Q$, the charge divided by $e$ is a number and the rest is an area.
- **Free nucleon.** For $\ell=0$, $j=\tfrac12$ the first formula gives $\tfrac12g_s$, that is $2.793\,\mu_N$ for the proton and $-1.913\,\mu_N$ for the neutron, as it must. $Q_\text{sp}$ vanishes for $j=\tfrac12$.
- **Size of the splitting.** For the proton in $1\unit{T}$, $g_I\mu_NB=1.761\times10^{-7}\unit{eV}$, a frequency of $42.58\unit{MHz}$, the one used in magnetic resonance.

## Common mistakes and limits

- **Confusing the nuclear and the Bohr magneton.** The nuclear magneton is 1836 times smaller, because the proton is 1836 times heavier than the electron.
- **Expecting the neutron to have no moment.** It has no net charge, but its internal currents and spins give $-1.913\,\mu_N$.
- **Reading $Q=0$ as "spherical".** Even-even nuclei have $I=0$ and show no quadrupole moment in the ground state, yet many are strongly deformed.
- **Trusting the Schmidt lines too far.** They ignore polarization of the core, currents due to meson exchange, and mixing of configurations. A neutron outside a closed core should give $Q=0$, but oxygen-17 has $Q=-0.026\unit{b}$: the neutron distorts the charged core.
- **Adding moments as numbers.** The deuteron has $0.857\,\mu_N$, close to but not equal to $2.793-1.913=0.880$. The small difference is evidence that its state is not purely one with $\ell=0$, as its nonzero $Q=0.0029\unit{b}$ confirms.

## Connections

The moments rest on the spin and parity rules of [nuclear spin](nuclear-spin.md) and on the radius rule of [nuclear size](nuclear-size.md). The magnetic moment is the basis of [magnetic resonance imaging](../../medical-physics/medical-physics/magnetic-resonance-imaging.md) and of the hyperfine structure of atomic lines. The Schmidt lines test the *nuclear shell model*. Large quadrupole moments between closed shells are the main evidence for the *collective model* and for *deformed nuclei*, and those of the *deuteron* reveal the tensor part of the nuclear force.
