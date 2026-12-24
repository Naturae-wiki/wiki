---
id: quantum-mechanics/one-dimensional-problems/infinite-square-well
title: Infinite square well
summary: A particle confined between impenetrable walls, with discrete energies and standing-wave states.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/schrodinger-equation
tags: [quantum-mechanics, bound-states, energy-quantization, standing-waves]
aliases: [buca di potenziale infinita, particella in una scatola]
references:
  - title: Particle in a box
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Particle_in_a_box
    license: CC-BY-SA-4.0
    note: Checked the uncertainty product 0.568 for n = 1, its growth with n, the positive ground-state energy and the sinc form of the momentum wave function.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The infinite square well is the simplest system in which confinement produces discrete energies. A particle moves freely along a segment and cannot leave it. In classical mechanics it could bounce between the walls with any speed, including zero. In quantum mechanics its wave function must vanish at both walls, and only certain waves fit. Those waves are the stationary states, and each has its own definite energy.

## The idea in words

Think of a guitar string held at both ends. It can vibrate steadily only in patterns with a whole number of half wavelengths between the ends, the [normal modes of a string](../../mechanics/mechanical-waves/normal-modes-of-a-string.md). The wave function of a confined particle obeys the same boundary conditions, so it has the same shapes.

The step from shape to energy is where quantum mechanics enters. A wave of wavelength $\lambda$ is associated with a momentum of magnitude $h/\lambda$, where $h$ is Planck's constant. A shorter wavelength means a larger momentum and a larger kinetic energy. Since the allowed wavelengths form a discrete list, so do the energies. Squeezing the particle into a smaller region shortens every wavelength and raises every energy.

## Precise statement

A particle of mass $m$ moves on a line in the potential energy

$$
V(x)=\begin{cases}0 & 0<x<L\\ +\infty & \text{elsewhere}\end{cases}
$$

where $L$ is the width of the well, in metres. The stationary states are the normalized solutions $\psi(x)$ of the time-independent [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md) with energy $E$. They are labelled by a positive integer $n=1,2,3,\dots$:

$$
\psi_n(x)=\sqrt{\frac2L}\,\sin\frac{n\pi x}{L}\quad(0<x<L),\qquad
E_n=\frac{\hbar^2\pi^2n^2}{2mL^2}=\frac{n^2h^2}{8mL^2}
$$

Outside the well $\psi_n=0$. Here $\hbar=h/2\pi$, energies are in joules, and $\psi_n$ has units $\mathrm{m^{-1/2}}$, so that $|\psi_n|^2\,\dd x$ is a probability.

![Left: the four lowest levels of an electron in an infinite well 1 nm wide, with the wave function of each state drawn on its level; the spacing grows with n. Right: the probability densities, which have n equal maxima and average to the classical value 1/L](../../../figures/quantum-mechanics/one-dimensional-problems/infinite-square-well-states.svg)

## Derivation

**Boundary conditions.** An infinite potential is an idealization of a very high one. For a wall of finite height $V_0$, the wave function inside the wall decays over a distance $\hbar/\sqrt{2m(V_0-E)}$, a result obtained on the *Finite square well* page. As $V_0\to\infty$ this distance goes to zero, so $\psi=0$ outside. The wave function is continuous, hence $\psi(0)=\psi(L)=0$.

**Sign of the energy.** Inside the well the equation is $-\frac{\hbar^2}{2m}\psi''=E\psi$. Multiply it by $\psi^*$ and integrate from $0$ to $L$. Integrating by parts, the boundary terms vanish because $\psi$ does, and

$$
E\int_0^L|\psi|^2\,\dd x=\frac{\hbar^2}{2m}\int_0^L|\psi'|^2\,\dd x
$$

The right-hand side is never negative. It is zero only if $\psi$ is constant, and a constant that vanishes at the walls is zero everywhere, which is not a state. So $E>0$.

**Solutions.** Set $k=\sqrt{2mE}/\hbar$, a positive wavenumber in $\mathrm{m^{-1}}$. The equation becomes $\psi''=-k^2\psi$, with general solution $\psi=A\sin kx+B\cos kx$. The condition $\psi(0)=0$ gives $B=0$. The condition $\psi(L)=0$ then gives $A\sin kL=0$. Since $A=0$ would leave no wave function, $\sin kL=0$, so $k_n=n\pi/L$ with $n$ a positive integer. Negative $n$ only changes the sign of $\psi$, which describes the same physical state. Substituting $k_n$ in $E=\hbar^2k^2/2m$ gives the energies above.

**Normalization.** Using $\sin^2u=(1-\cos2u)/2$, we get $\int_0^L\sin^2(n\pi x/L)\,\dd x=L/2$, because the cosine integrates to zero over whole periods. Hence $|A|^2=2/L$. The phase of $A$ is arbitrary, and we choose $A>0$.

**Orthogonality.** For $n\neq l$, the identity $2\sin u\sin v=\cos(u-v)-\cos(u+v)$ turns $\int_0^L\psi_l\psi_n\,\dd x$ into two integrals of cosines over whole numbers of half periods, both zero. The $\psi_n$ are the functions of a [Fourier](../../analysis/fourier-analysis-and-transforms/fourier-series.md) sine series, so any state in the well can be written as $\psi=\sum_nc_n\psi_n$. This is a special case of a [Sturm-Liouville problem](../../differential-equations/ordinary-differential-equations/sturm-liouville-problems.md).

## Worked example: an electron in one nanometre

Take $m=9.109\times10^{-31}\unit{kg}$ and $L=1.00\unit{nm}$. Then

$$
E_1=\frac{(6.626\times10^{-34}\unit{J\,s})^2}{8\,(9.109\times10^{-31}\unit{kg})(1.00\times10^{-9}\unit{m})^2}=6.02\times10^{-20}\unit{J}=0.376\unit{eV}
$$

The next levels are $4E_1=1.50\unit{eV}$, $9E_1=3.38\unit{eV}$ and $16E_1=6.02\unit{eV}$. A photon emitted in the transition from $n=2$ to $n=1$ carries $3E_1=1.13\unit{eV}$ and has wavelength $hc/3E_1=1.10\times10^{3}\unit{nm}$, in the near infrared. Halving the width multiplies all these energies by four.

**Where is the electron?** The probability of finding it in the middle third of the well is $\int_{L/3}^{2L/3}|\psi_n|^2\,\dd x$. For $n=1$ this is $\tfrac13+\tfrac{\sqrt3}{2\pi}=0.609$. A classical particle bouncing at constant speed would give $0.333$.

**Motion.** A single stationary state has a density that does not change in time. Motion requires a superposition. For $(\psi_1+\psi_2)/\sqrt2$, the two parts acquire phases $e^{-\mathrm iE_1t/\hbar}$ and $e^{-\mathrm iE_2t/\hbar}$, and the mean position becomes

$$
\langle x\rangle(t)=\frac L2-\frac{16L}{9\pi^2}\cos\frac{(E_2-E_1)t}{\hbar}
$$

It oscillates between $0.32L$ and $0.68L$ with period $h/(E_2-E_1)=3.67\times10^{-15}\unit{s}$. This is the quantum version of bouncing back and forth.

## Checks

**Dimensions.** $\hbar^2/(mL^2)$ has units $\mathrm{J^2\,s^2/(kg\,m^2)}$. Since $1\unit{J}=1\unit{kg\,m^2/s^2}$, this reduces to joules.

**Uncertainty.** By symmetry $\langle x\rangle=L/2$, and $\langle p\rangle=0$ because $\psi_n$ is real. The spreads are $\sigma_p=n\pi\hbar/L$ and $\sigma_x=L\sqrt{\tfrac1{12}-\tfrac1{2n^2\pi^2}}$. For $n=1$ the product is $0.568\,\hbar$, above the minimum $\hbar/2$ allowed by the *uncertainty principle*, and it grows with $n$.

**Force on the walls.** Moving a wall outward slowly lowers the energy, so the state pushes on it with force $-\dd E_n/\dd L=2E_n/L$. A classical particle of speed $v$ transfers momentum $2mv$ to one wall every $2L/v$ seconds, a mean force $mv^2/L=2E/L$. The two agree.

**Classical limit.** For large $n$ the density $\tfrac2L\sin^2(n\pi x/L)$ oscillates so rapidly that any real detector sees its average, $1/L$, which is the classical uniform density. A bead of $1\unit{g}$ moving at $1\unit{cm/s}$ in a $10\unit{cm}$ box has $n=2mvL/h\approx3\times10^{27}$. Neighbouring levels then differ by a fraction $2/n$ of the energy, far too little to detect.

## Common mistakes

- **Allowing $n=0$.** It gives $\psi=0$ everywhere, meaning no particle. The lowest energy is $E_1>0$, the *zero-point energy*: a confined particle cannot be at rest.
- **Expecting equal spacing.** The gap $E_{n+1}-E_n=(2n+1)E_1$ grows with $n$. Equal spacing belongs to the *quantum harmonic oscillator*.
- **Requiring $\psi'$ to be continuous at the walls.** The slope of $\psi_n$ jumps there. Continuity of $\psi'$ follows from the Schrödinger equation only when the potential jump is finite.
- **Saying that the momentum is exactly $\pm\hbar k_n$.** The function $\sin k_nx$ extends only over the well, so it is not a sum of two infinite plane waves. A momentum measurement gives a continuous distribution, peaked near $\pm\hbar k_n$ for large $n$ and with peak widths of order $\hbar/L$.
- **Reading a node as a barrier.** A particle in state $n=2$ does not "cross" the midpoint from one half to the other. The state occupies both halves at once, and the density vanishes at a single point.

## Limits and connections

Real walls are finite, and that changes the picture in two ways. The wave function leaks into the walls, and only a finite number of bound states exists. Both effects are treated on the *Finite square well* page. The model is therefore best for the low levels of deep wells. It also neglects relativity, which is safe while $E_n\ll mc^2$, with $c$ the speed of light.

The well is the first estimate for electrons confined in thin semiconductor layers, small crystals and long molecules. In three dimensions a rectangular box separates into three independent wells, by [separation of variables](../../differential-equations/partial-differential-equations/separation-of-variables.md), and the energies add. *Central potentials* extend the same reasoning to a spherical box, where the radial function vanishes at the surface.
