---
id: quantum-mechanics/relativistic-quantum-mechanics/klein-gordon-equation
title: Klein-Gordon equation
summary: Relativistic wave equation for spin zero particles, with negative-energy solutions and probability density issues.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/schrodinger-equation
tags: [quantum-mechanics, relativistic-quantum-mechanics, klein-gordon, spin-zero, antiparticles]
aliases: [equazione di Klein-Gordon]
references:
  - title: Klein–Gordon equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Klein%E2%80%93Gordon_equation
    license: CC-BY-SA-4.0
    note: Checked the 1925-1926 history, the non-positive conserved density, the negative energies, the antiparticle reading, the non-relativistic limit and the failure for strong Coulomb fields.
  - title: Pion
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pion
    license: CC-BY-SA-4.0
    note: Checked the mass (139.57 MeV/c^2) and the zero spin of the charged pion used in the example.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Schrödinger equation is built on the Newtonian kinetic energy $p^2/2m$, so it fails for particles that move at a good fraction of the speed of light. The Klein-Gordon equation is the most direct repair: it applies the same recipe to the relativistic relation between energy and momentum. It describes particles without spin, such as pions. It also shows, in the simplest setting, why relativity and the quantum mechanics of a *single* particle do not fit together.

## The idea in words

In quantum mechanics a plane wave carries energy through its frequency and momentum through its wavelength. A wave equation is then a statement about which frequency goes with which wavelength. For the [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md) the statement is $E=p^2/2m$. Special relativity says instead $E^2=(pc)^2+(mc^2)^2$, where $c$ is the speed of light and $mc^2$ the rest energy.

The new relation contains $E$ squared, and the two difficulties of the theory come from that square. A square has two roots, so for each momentum there is a solution of positive energy and one of negative energy. And a squared energy becomes a *second* time derivative, which changes the conserved density: it is no longer $|\psi|^2$, and it can be negative.

![Left: the two energy branches of the Klein–Gordon equation, separated by a gap of twice the rest energy. Right: densities of a sum of two waves, both of positive energy, with the numbers of the worked example. The Klein–Gordon density ρ is negative in the shaded regions, while the squared modulus of ψ never is](../../../figures/quantum-mechanics/relativistic-quantum-mechanics/klein-gordon-branches-and-density.svg)

## Precise statement

Let $\psi(\vec r,t)$ be a complex function with a single component. For a free particle of mass $m$ the **Klein-Gordon equation** is

$$
\frac{1}{c^2}\frac{\partial^2\psi}{\partial t^2}-\nabla^2\psi+\left(\frac{mc}{\hbar}\right)^2\psi=0 .
$$

The constant $mc/\hbar$ is an inverse length. Its reciprocal $\hbar/mc$ is the reduced Compton wavelength of the particle.

We use the metric $\eta=\operatorname{diag}(1,-1,-1,-1)$, written $(+,-,-,-)$, and coordinates $x^\mu=(ct,\vec r)$ with $\mu=0,1,2,3$. The four-momentum is $p^\mu=(E/c,\vec p)$, the derivatives are $\partial_\mu=(\frac1c\partial_t,\nabla)$, and a repeated index is summed. The equation then reads

$$
\left(\partial_\mu\partial^\mu+\frac{m^2c^2}{\hbar^2}\right)\psi=0 .
$$

The operator $\partial_\mu\partial^\mu=\frac{1}{c^2}\partial_t^2-\nabla^2$ is the same in every inertial frame. So if $\psi$ is a **scalar**, meaning that its value at an event does not depend on the frame, the whole equation keeps its form under [Lorentz transformations](../../algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups.md). A one-component scalar has nothing that a rotation could mix, and this is why the particle has spin zero.

## Where it comes from

**The equation.** In the Schrödinger theory energy and momentum are replaced by $E\to\mathrm i\hbar\,\partial_t$ and $\vec p\to-\mathrm i\hbar\nabla$. Apply this to $E^2=c^2p^2+m^2c^4$ and let both sides act on $\psi$:

$$
-\hbar^2\frac{\partial^2\psi}{\partial t^2}=-\hbar^2c^2\nabla^2\psi+m^2c^4\psi .
$$

Dividing by $\hbar^2c^2$ gives the stated form. Why not take the root and use $E=\sqrt{c^2p^2+m^2c^4}$? The square root of a differential operator contains derivatives of every order. It treats time and space differently and makes the change of $\psi$ at one point depend on its values at distant points.

**Plane waves.** Insert $\psi=A\,e^{\mathrm i(\vec p\cdot\vec r-Et)/\hbar}$. The two derivatives give $-E^2/\hbar^2$ and $-p^2/\hbar^2$, so

$$
E=\pm E_p,\qquad E_p=\sqrt{c^2p^2+m^2c^4} .
$$

No energy lies between $-mc^2$ and $+mc^2$. The lower branch cannot be discarded by decree, because an interaction can turn a solution of the upper branch into a mixture of both.

**The conserved density.** Multiply the equation by $\psi^*$ and subtract the complex conjugate of the result. The mass terms cancel. Since $\psi^*\partial_t^2\psi-\psi\,\partial_t^2\psi^*=\partial_t(\psi^*\partial_t\psi-\psi\,\partial_t\psi^*)$, and likewise for the space derivatives, what remains is

$$
\frac{1}{c^2}\frac{\partial}{\partial t}\left(\psi^*\frac{\partial\psi}{\partial t}-\psi\frac{\partial\psi^*}{\partial t}\right)-\nabla\cdot(\psi^*\nabla\psi-\psi\nabla\psi^*)=0 .
$$

Multiplying by $\mathrm i\hbar/2m$ turns this into $\partial_t\rho+\nabla\cdot\vec j=0$ with

$$
\rho=\frac{\mathrm i\hbar}{2mc^2}\left(\psi^*\frac{\partial\psi}{\partial t}-\psi\frac{\partial\psi^*}{\partial t}\right),\qquad
\vec j=\frac{\hbar}{m}\,\mathrm{Im}(\psi^*\nabla\psi) .
$$

The current $\vec j$ is the Schrödinger one. The density is new. For a plane wave it equals $(E/mc^2)|A|^2$, which is negative on the lower branch.

## Worked example: a density that turns negative

One might hope that keeping only positive energies makes $\rho$ positive. It does not. Take a charged pion, with $mc^2=139.57\unit{MeV}$, in a sum of a wave at rest and a wave with $pc=3mc^2=418.7\unit{MeV}$ along $x$:

$$
\psi=a\,e^{-\mathrm iE_1t/\hbar}+b\,e^{\mathrm i(px-E_2t)/\hbar},\qquad a=2b>0 .
$$

The energies are $E_1=139.6\unit{MeV}$ and $E_2=\sqrt{10}\,mc^2=441.4\unit{MeV}$, both positive. With $\theta=[px-(E_2-E_1)t]/\hbar$, the definition of $\rho$ gives

$$
\rho=\frac{1}{mc^2}\left[E_1a^2+E_2b^2+(E_1+E_2)\,ab\cos\theta\right]=\left(7.162+8.325\cos\theta\right)b^2 .
$$

It oscillates between $15.49\,b^2$ and $-1.16\,b^2$. The pattern repeats every $2\pi\hbar/p=2.96\unit{fm}$, and $\rho$ is negative over $17\%$ of each period. Meanwhile $|\psi|^2=(5+4\cos\theta)\,b^2$ stays positive, but it is not the density of a conserved quantity: when a packet contains both signs of the energy, $\int|\psi|^2\,\dd^3r$ changes with time in general. At $\cos\theta=-1$ the bracket factorizes as $(a-b)(E_1a-E_2b)$, so negative values appear whenever $a/b$ lies between $1$ and $E_2/E_1$. If the two energies are nearly equal, as for slow particles, this window closes.

## What the density means

A probability cannot be negative, so $\rho$ is not a probability density. Multiplied by a charge $q$, however, $q\rho$ is an acceptable *charge* density, because charge can have either sign. In quantum field theory the wave function is replaced by a field operator. The solutions $e^{+\mathrm iE_pt/\hbar}$ then describe **antiparticles**, with positive energy $E_p$ and charge $-q$, and particles can be created and destroyed in pairs. What is conserved is the total charge, not the number of particles. The page on the [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md) carries this out for a real field, for which $\rho=0$ and the particle is its own antiparticle.

## Checks

**Dimensions.** Every term of the equation is $\psi$ divided by a length squared. In $\rho$, the factor $\hbar\,\partial_t/mc^2$ is an energy over an energy, so $\rho$ has the dimensions of $|\psi|^2$.

**Slow particles.** Take out the fast phase of the rest energy, $\psi=\phi\,e^{-\mathrm imc^2t/\hbar}$. Substitution gives, with no approximation,

$$
\mathrm i\hbar\frac{\partial\phi}{\partial t}-\frac{\hbar^2}{2mc^2}\frac{\partial^2\phi}{\partial t^2}=-\frac{\hbar^2}{2m}\nabla^2\phi .
$$

If $\phi$ has kinetic energies of order $K\ll mc^2$, the second term is smaller than the first by a factor $K/2mc^2$. Dropping it leaves the free Schrödinger equation, and $\rho\to|\phi|^2$. The probability interpretation returns where it should.

**Massless limit.** For $m=0$ the equation is the ordinary wave equation with speed $c$.

## Common mistakes and limits

- **Using $|\psi|^2$ as the probability density.** Its integral is not constant in time as soon as both branches are present.
- **Blaming only the negative energies for $\rho<0$.** The example has none. The cause is the time derivative inside $\rho$.
- **Giving only $\psi$ at the start.** The equation is of second order in time, so both $\psi$ and $\partial_t\psi$ are needed. The extra freedom is that of choosing the share of each branch.
- **Applying it to the electron.** With a static potential energy $V$ the equation becomes $(\mathrm i\hbar\partial_t-V)^2\psi=(-\hbar^2c^2\nabla^2+m^2c^4)\psi$. For hydrogen it predicts a spread of the $n=2$ levels of $1.21\times10^{-4}\unit{eV}$, which is $8/3$ of the value $4.53\times10^{-5}\unit{eV}$ given by the theory with spin.
- **Expecting it to hold in any field.** For a point charge $Ze$ the s states lose meaning when $Z\alpha>\tfrac12$, that is $Z\ge69$, where $\alpha\approx1/137$ is the fine-structure constant.

## History and connections

Schrödinger found this equation at the end of 1925, before his famous one, and left it aside because its hydrogen fine structure disagreed with experiment. Oskar Klein, Walter Gordon, Vladimir Fock and others published it independently in 1926. After Dirac's equation of 1928 it was largely neglected, until Wolfgang Pauli and Victor Weisskopf reinterpreted it in 1934 as the equation of a quantum field of spin zero.

The *Dirac equation* takes the "square root" that we avoided here, with the help of matrices, and gains both spin and a positive density. The *Klein paradox* shows what the lower branch does in a strong potential.
