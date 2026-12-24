---
id: mechanics/oscillations/energy-of-the-harmonic-oscillator
title: "Energy of the harmonic oscillator"
summary: "Exchange between kinetic and potential energy in simple harmonic motion, and time averages."
prerequisites: [mechanics/oscillations/harmonic-oscillator, mechanics/work-and-energy/elastic-potential-energy]
tags: [oscillations, energy]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Energy in Vibrations\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.5 \"Simple Harmonic Motion\"."
aliases: ["energia dell'oscillatore armonico"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A mass on a spring never has nothing: when it is momentarily at rest, the stretched spring holds all the energy, and when the spring is relaxed, the mass is moving at its fastest. In simple harmonic motion energy flows back and forth between **kinetic** and **potential** form, while the total stays constant. The picture to keep in mind is a ball rolling in a parabolic bowl. Energy is often the quickest way to answer questions about an oscillator, because it links speed and position directly, without asking when.

## Energy at each instant

Take a body of mass $m$ (in $\mathrm{kg}$) on a spring of stiffness $k$ (in $\mathrm{N/m}$), at displacement $x$ from equilibrium. Its kinetic energy is $K = \tfrac12 m\dot x^2$ and its [elastic potential energy](../work-and-energy/elastic-potential-energy.md) is $U = \tfrac12 kx^2$, both in joules. The total $E = K + U$ is constant because of the equation of motion $m\ddot x = -kx$:

$$
\frac{\dd E}{\dd t} = m\dot x\,\ddot x + kx\,\dot x = \dot x\,(m\ddot x + kx) = 0 .
$$

Now insert the solution $x(t) = A\cos(\omega t + \varphi)$ of the [harmonic oscillator](harmonic-oscillator.md), where $A$ is the amplitude, $\varphi$ the phase and $\omega = \sqrt{k/m}$ the angular frequency. The velocity is $\dot x = -\omega A\sin(\omega t + \varphi)$, and $m\omega^2 = k$, so

$$
K = \tfrac12 m\omega^2A^2\sin^2(\omega t + \varphi) = \tfrac12 kA^2\sin^2(\omega t + \varphi), \qquad U = \tfrac12 kA^2\cos^2(\omega t + \varphi) .
$$

Since $\sin^2 + \cos^2 = 1$, the sum is

$$
E = K + U = \tfrac12 kA^2 = \tfrac12 m\omega^2A^2 .
$$

The energy is proportional to the **square of the amplitude**: doubling the amplitude takes four times the energy.

## The exchange

- At the turning points $x = \pm A$ the energy is all potential and the speed is zero.
- At equilibrium, $x = 0$, it is all kinetic, and the speed has its maximum $v_\text{max} = \omega A$.

How fast does it go back and forth? The identities $\sin^2\alpha = \tfrac12(1 - \cos2\alpha)$ and $\cos^2\alpha = \tfrac12(1 + \cos2\alpha)$ turn the two energies into

$$
K = \tfrac12E\left[1 - \cos(2\omega t + 2\varphi)\right], \qquad U = \tfrac12E\left[1 + \cos(2\omega t + 2\varphi)\right] .
$$

Each oscillates about $E/2$ at angular frequency $2\omega$, **twice** that of the motion, and the two are in opposite phase. The reason is symmetry: the body is stretched to the right once per cycle and to the left once per cycle, and the spring stores the same energy both times.

![Kinetic and potential energy of a harmonic oscillator over one period: they oscillate at twice the frequency of the motion, in opposite phase, with constant sum.](../../../figures/mechanics/oscillations/sho-energy.svg)

The spring delivers energy to the mass at the rate $\dot K = \omega E\sin(2\omega t + 2\varphi)$, at most $\omega E$. For $E$ in joules and $\omega$ in $\mathrm{rad/s}$ this is a power in watts.

## Speed at a given position

Conservation of energy, $\tfrac12 mv^2 + \tfrac12 kx^2 = \tfrac12 kA^2$, can be solved for the speed:

$$
v^2 = \frac km\left(A^2 - x^2\right) \quad\Longrightarrow\quad |v| = \omega\sqrt{A^2 - x^2} .
$$

Time has dropped out. The formula gives the magnitude only: the body passes each point in both directions with the same speed. It also shows that $|x|$ can never exceed $A$, since the square root would become imaginary. On an [energy diagram](../work-and-energy/energy-diagrams.md) this is the statement that the body stays where the line $E$ lies above the curve $U(x)$, and the gap between them is $K$, as in the left panel of the next figure.

![Left: the energy of the worked example against position. The parabola is the potential energy; the gap up to the dashed line of total energy is the kinetic energy, shown at $x = 3$ cm. Right: the same motion in phase space, an ellipse traced clockwise, with dots at twelve equal intervals of time.](../../../figures/mechanics/oscillations/energy-parabola-and-phase-ellipse.svg)

## Worked example

A mass $m = 0.20\unit{kg}$ on a spring with $k = 80\unit{N/m}$ oscillates with amplitude $A = 5.0\unit{cm}$.

- Total energy: $E = \tfrac12\cdot80\cdot0.050^2 = 0.10\unit{J}$.
- Angular frequency: $\omega = \sqrt{80/0.20} = 20\unit{rad/s}$, so $v_\text{max} = 20\cdot0.050 = 1.0\unit{m/s}$. Check: $\tfrac12\cdot0.20\cdot1.0^2 = 0.10\unit{J}$.
- At $x = 3.0\unit{cm}$: $U = \tfrac12\cdot80\cdot0.030^2 = 0.036\unit{J}$, leaving $K = 0.064\unit{J}$. The speed is $20\sqrt{0.050^2 - 0.030^2} = 0.80\unit{m/s}$, and $\tfrac12\cdot0.20\cdot0.80^2 = 0.064\unit{J}$ agrees.
- Half and half: $U = E/2$ requires $x^2 = A^2/2$, so $|x| = A/\sqrt2 = 3.5\unit{cm}$, not half the amplitude. At $x = A/2$ only a quarter of the energy is potential.
- Largest power from spring to mass: $\omega E = 20\cdot0.10 = 2.0\unit{W}$.

## Time averages

Over one period $\cos(2\omega t + 2\varphi)$ completes two full cycles and averages to zero. The expressions above then give, with angle brackets for the average over a period,

$$
\langle K\rangle = \langle U\rangle = \tfrac12 E .
$$

Equal sharing is a property of the **quadratic** potential, not of oscillations in general. For a potential $U = c|x|^n$ with $c, n > 0$ the average can be found from the quantity $G = m x\dot x$. Its derivative is $\dot G = m\dot x^2 + x\,m\ddot x = 2K - x\,U'(x) = 2K - nU$. Over a full period $G$ returns to its starting value, so $\langle\dot G\rangle = 0$ and

$$
\langle K\rangle = \frac n2\,\langle U\rangle .
$$

This is a case of the *virial theorem*, and only $n = 2$ gives equal shares. The equal shares reappear in the [equipartition of energy](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md), a statistical result that also rests on quadratic energies. At high temperature $T$ each vibrational mode of a molecule has mean energy $k_\text{B}T$, half kinetic and half potential, where $k_\text{B}$ is the Boltzmann constant.

## Phase space

Use the momentum $p = m\dot x$ instead of the velocity, and draw the state of the oscillator as a point in the plane $(x, p)$. Constant energy means

$$
\frac{p^2}{2m} + \frac12 kx^2 = E \quad\Longleftrightarrow\quad \frac{x^2}{A^2} + \frac{p^2}{(m\omega A)^2} = 1 ,
$$

an ellipse with semi-axes $A$ and $m\omega A$. The point goes round it once per period, clockwise, because when $p > 0$ the position must be increasing. The enclosed area is

$$
\pi\cdot A\cdot m\omega A = \pi m\omega A^2 = \frac{2\pi E}{\omega} .
$$

In the example the semi-axes are $0.050\unit{m}$ and $0.20\unit{kg\,m/s}$, and the area is $0.0314\unit{J\,s}$. The ratio $E/\omega$ is an [adiabatic invariant](../hamiltonian-mechanics/adiabatic-invariants.md): if the spring is slowly made stiffer, $E$ and $\omega$ both grow, but their ratio stays very nearly the same.

## Limits and common mistakes

- **Dimensions.** $[kA^2] = [M][T]^{-2}[L]^2$, which is an energy.
- **Limiting case.** For $A \to 0$ the energy goes to zero: a classical oscillator can sit still at the bottom. A quantum one cannot, and keeps a minimum energy $\tfrac12\hbar\omega$.
- **"The energy depends on the mass."** For a given spring and amplitude it does not: $E = \tfrac12 kA^2$. A heavier mass only moves more slowly. For a given *frequency* and amplitude, on the other hand, $E = \tfrac12 m\omega^2A^2$ grows with $m$. Say what is held fixed.
- **Averaging over position instead of time.** The body spends more time near the turning points, where it is slow, so averages over $x$ and over $t$ differ. It is within $A/2$ of the centre, the middle half of its range, for only a third of the time, and beyond $A/\sqrt2$ for half of it.
- **A hanging mass.** If $x$ is measured from the equilibrium of a mass hanging on a spring, $\tfrac12 kx^2$ already includes gravity, up to a constant. Adding $mgx$ would count it twice.
- **Friction.** With damping, $E$ is no longer constant but decreases, as described in [damped oscillator](damped-oscillator.md).

## Connections

This page applies the [conservation of mechanical energy](../work-and-energy/conservation-of-mechanical-energy.md) to the [harmonic oscillator](harmonic-oscillator.md). The energy stored and the energy lost per cycle together define the [quality factor](quality-factor.md). The same $E \propto A^2$ holds in every small piece of a wave, which is why the power it carries grows with the square of its amplitude ([energy transport by waves](../mechanical-waves/energy-transport-by-waves.md)).
