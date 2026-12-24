---
id: quantum-mechanics/three-dimensional-problems/aharonov-bohm-effect
title: Aharonov-Bohm effect
summary: Phase shift of a charged particle encircling a magnetic flux even where the field itself vanishes.
prerequisites:
  - quantum-mechanics/three-dimensional-problems/charged-particle-in-magnetic-field
tags: [quantum-mechanics, vector-potential, gauge-invariance, interference, magnetic-flux]
aliases: [effetto Aharonov-Bohm]
references:
  - title: Aharonov–Bohm effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Aharonov%E2%80%93Bohm_effect
    license: CC-BY-SA-4.0
    note: Checked the history (Ehrenberg and Siday 1949, Aharonov and Bohm 1959), the experiments of Chambers 1960, Webb 1985 and Tonomura 1986, and the dependence on enclosed flux.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A long, tightly wound solenoid has a magnetic field inside and almost none outside. A classical charge that passes by without entering feels no magnetic force, and cannot tell whether the current is on. A quantum particle can. If its wave passes on both sides of the solenoid at once, the interference pattern behind it depends on the magnetic flux inside, in a region that the particle never visits. This is the Aharonov-Bohm effect.

## The idea in words

An interference pattern records the difference between the phases collected along two routes. In a magnetic field the phase of a charged particle depends on the vector potential along its route, and the vector potential outside a solenoid is not zero: it circulates around the coil. One route runs partly along this circulation and the other partly against it. The two phases shift in opposite senses, and the fringes move.

On a single route the extra phase means nothing, since a change of gauge can alter it at will. What no change of gauge can alter is the total around the closed loop made by the two routes together. That total is fixed by the flux through the loop.

## Precise statement

Let a particle of charge $q$ (in $\mathrm C$, with sign) move only in a region where $\vec B=0$, and let the region surround a tube carrying the magnetic flux $\Phi$ (in webers, $1\unit{Wb}=1\unit{T\,m^2}$). For a closed loop $C$ in this region that goes once around the tube, the phase difference due to the flux is

$$
\Delta\varphi_\text{AB}=\frac q\hbar\oint_C\vec A\cdot\dd\vec\ell=\frac{q\Phi}{\hbar}=2\pi\,\frac{q\Phi}{h}
$$

where $\vec A$ is the vector potential (in $\mathrm{T\,m}$), and the direction of $C$ and the positive direction of the flux are related by the right-hand rule. The second equality is [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md).

Phases matter only up to multiples of $2\pi$. The observable effects are therefore periodic in $\Phi$, with period

$$
\Phi_0=\frac h{|q|},\qquad \frac he=4.136\times10^{-15}\unit{Wb}\ \text{for an electron}
$$

![Left: two paths from a source through two slits to a screen, on either side of a solenoid whose vector potential circulates around it. Right: electron intensity on the screen without flux (dashed) and with a quarter of a flux quantum (solid); the fringes move up by a quarter of their spacing under an unchanged envelope](../../../figures/quantum-mechanics/three-dimensional-problems/aharonov-bohm-fringes.svg)

## Derivation

**The potential outside.** Let the solenoid be infinitely long, along $z$, with radius $b$. Let $\rho$ be the distance from its axis and $\phi$ the angle around it. By symmetry choose $\vec A=A(\rho)\,\vers\phi$. A circle of radius $\rho>b$ encloses the whole flux, so $2\pi\rho A=\Phi$ and

$$
\vec A=\frac{\Phi}{2\pi\rho}\,\vers\phi\qquad(\rho>b)
$$

Its curl vanishes for $\rho>b$, because $\rho A$ is constant there. The field is zero but the potential is not.

**Why it cannot be removed.** Locally $\vec A=\nabla\chi$ with $\chi=\Phi\phi/2\pi$. On the page on the [charged particle in a magnetic field](charged-particle-in-magnetic-field.md) such a potential was removed by multiplying the wave function by a phase. Here $\chi$ grows by $\Phi$ after one turn, so the phase $e^{\mathrm iq\chi/\hbar}$ does not return to its value unless $q\Phi/h$ is an integer. The transformation is not allowed on the whole region. It is allowed on any part of it that does not surround the solenoid, because there $\phi$ can be defined without a jump.

**One route.** Let $\psi_1^{(0)}$ be the wave that travels along route 1 when $\Phi=0$. Route 1 lies in a part of space that does not surround the solenoid. In that part the integral of $\vec A$ from the source to $\vec r$ does not depend on the path, and its gradient is $\vec A$. The gauge argument then gives the wave in the presence of the flux:

$$
\psi_1(\vec r)=\exp\!\Big(\frac{\mathrm iq}\hbar\int_1^{\vec r}\vec A\cdot\dd\vec\ell\Big)\,\psi_1^{(0)}(\vec r)
$$

The same holds for route 2, with the integral along route 2. Each beam alone has the same density as without flux.

**Two routes.** The Schrödinger equation is linear, so on the screen $\psi=\psi_1+\psi_2$. Let $\delta_0$ be the phase difference $\arg\psi_1-\arg\psi_2$ without flux. With flux it becomes

$$
\delta=\delta_0+\frac q\hbar\Big(\int_1\vec A\cdot\dd\vec\ell-\int_2\vec A\cdot\dd\vec\ell\Big)=\delta_0+\frac q\hbar\oint\vec A\cdot\dd\vec\ell
$$

because going out along 1 and back along 2 is a closed loop. The intensity is

$$
|\psi|^2=|\psi_1|^2+|\psi_2|^2+2|\psi_1||\psi_2|\cos\!\Big(\delta_0+\frac{q\Phi}\hbar\Big)
$$

Under a gauge transformation with a single-valued $\chi$ the loop integral of $\nabla\chi$ is zero, so the result is gauge invariant.

## The shift of the fringes

In the figure, $\vec B$ points out of the page. Out along the lower path and back along the upper one is a counterclockwise loop, so route 1 is the lower path. Let $d$ be the distance between the slits, $D\gg d$ the distance to the screen, $\lambda$ the wavelength and $y$ the height on the screen. The lower path is longer by about $yd/D$, hence $\delta_0=2\pi yd/(\lambda D)$. The central fringe, where $\delta=0$, moves to

$$
y_0=-\frac{q\Phi}{h}\,\frac{\lambda D}{d}
$$

The factor $\lambda D/d$ is the distance between fringes. For an electron, $q=-e$, the pattern moves up. One flux quantum moves every fringe exactly onto the next, and the pattern looks as if nothing had happened.

## Worked examples

**Electron beam.** Electrons of kinetic energy $50\unit{keV}$ have, with the relativistic formula, $\lambda=5.36\unit{pm}$. With $d=10\unit{\mu m}$ and $D=1\unit m$ the fringes are $0.536\unit{\mu m}$ apart. A flux $h/4e=1.03\times10^{-15}\unit{Wb}$ shifts them by $0.134\unit{\mu m}$. A thin iron wire magnetized to $2.1\unit T$ carries a whole quantum $h/e$ when its diameter is only $50\unit{nm}$. A wire of diameter $1\unit{\mu m}$ carries about $400$ quanta. The effect is large on the atomic scale; the difficulty is to keep the field away from the beam.

**A particle on a ring.** Interference between slits is not essential. Let a particle of mass $m$ be confined to a circle of radius $R$ around the solenoid. The component of the kinetic momentum along the circle is $-\mathrm i(\hbar/R)\,\partial/\partial\phi-q\Phi/2\pi R$. The wave function $e^{\mathrm in\phi}$ must be single-valued, so $n$ is an integer, and

$$
E_n=\frac{\hbar^2}{2mR^2}\Big(n-\frac{q\Phi}{h}\Big)^2
$$

The energies depend on a flux that the particle never touches. For an electron with $R=10\unit{nm}$ the prefactor is $0.381\unit{meV}$. The ground state energy rises from $0$ to a quarter of this value, $0.095\unit{meV}$, at half a flux quantum. There two values of $n$ are equally good. It then falls back to zero at one quantum, where the whole set of levels is the same as at the start.

**A metal ring.** In a small cold ring the electrical resistance oscillates as a function of the applied field. For a radius of $400\unit{nm}$ the period $h/e$ corresponds to a change of field of $h/(e\pi R^2)=8.2\unit{mT}$. In this case the field also acts on the metal itself, so the periodicity, rather than the absence of field, is the sign of the effect.

## Checks

**Dimensions.** $\mathrm{C\,Wb}=\mathrm{C\,T\,m^2}=\mathrm{J\,s}$, so $q\Phi/\hbar$ is a pure number.

**Classical comparison.** Suppose that the same flux filled the space between the beams uniformly, over a length $w$, so that $\Phi=Bwd$. The Lorentz force would deflect particles of momentum $p=h/\lambda$ by the angle $|q|Bw/p$. On the screen this is a displacement $|q|BwD/p=(|q|\Phi/h)(\lambda D/d)$, equal to the fringe shift found above, and in the same direction. The difference is that a force moves the whole pattern, envelope included. In the Aharonov-Bohm effect the envelope stays where it was.

**Limiting cases.** For $\Phi=0$ or $q=0$ nothing happens. If one slit is closed, the interference term disappears and the flux has no influence on the density.

## Common mistakes

- **Concluding that $\vec A$ can be measured at a point.** Only the loop integral, modulo $h/q$, enters any result.
- **Blaming a small stray field.** A real solenoid leaks a little, but the predicted shift depends on the enclosed flux and not on the leakage. Shielding the field completely does not remove it.
- **Expecting a net push.** The force on the particle is zero. The fringes redistribute the probability within the envelope.
- **Taking a flux quantum as a property of all magnetic flux.** The flux in an ordinary solenoid can have any value. The quantum $h/e$ is only the period of the effect.
- **Using $h/e$ for superconductors.** There the charge carriers are pairs with $|q|=2e$, and the relevant quantum is $h/2e=2.068\times10^{-15}\unit{Wb}$.

## History, limits and connections

Werner Ehrenberg and Raymond Siday described the effect in 1949, and Yakir Aharonov and David Bohm analysed it independently in 1959. Robert Chambers reported a first observation in 1960, with a thin iron whisker. Critics objected that the electrons might have met stray field. In 1986 Akira Tonomura and collaborators answered the objection by using a superconductor to exclude the field from the electron paths. Oscillations with period $h/e$ in the resistance of normal metal rings were reported by Richard Webb and collaborators in 1985.

The derivation assumes a constant flux, an ideal separation between beam and field, and two beams that remain coherent. If the environment records which route was taken, the interference and the effect are lost.

The lesson is that in quantum theory the field $\vec B$ at the position of the particle is not a complete description of the magnetic influence on it, while $\vec A$ contains more than is observable. The complete and non-redundant information is the phase around every closed loop. In geometry this is called a holonomy, and it is described on the page on [fibre bundles and gauge connections](../../geometry/differential-geometry/fiber-bundles-and-gauge-connections.md). The fact that only the number of turns around the flux matters makes the effect a topological one, in the sense of [topology for physicists](../../geometry/differential-geometry/topology-for-physicists.md). The *Berry phase* generalizes the same structure to loops in a space of parameters.
