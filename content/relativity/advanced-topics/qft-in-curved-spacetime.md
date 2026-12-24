---
id: relativity/advanced-topics/qft-in-curved-spacetime
title: Quantum field theory in curved spacetime
summary: Quantum fields on a fixed curved background, with particle creation and the Unruh effect.
prerequisites: [relativity/foundations-of-general-relativity/curved-spacetime]
tags: [general-relativity, quantum-fields, bogoliubov-transformation, particle-creation, unruh-effect, vacuum]
aliases: [teoria quantistica dei campi nello spaziotempo curvo, effetto Unruh, creazione di particelle in spaziotempo curvo]
references:
  - title: Quantum field theory in curved spacetime
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_field_theory_in_curved_spacetime
    license: CC-BY-SA-4.0
    note: "No preferred vacuum without a timelike symmetry, particle number depends on the observer, creation by time-dependent fields (Parker 1968), range of validity."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A child on a swing can gain height with no push from outside, by bending and stretching the legs at the right moments. The length of the pendulum changes, and the motion grows. But a swing hanging perfectly still stays still, however much its length varies.

A quantum oscillator is never perfectly still. Even in its lowest state it has zero-point fluctuations, and a change of its parameters can amplify them. A quantum field is a collection of oscillators, and in curved spacetime their frequencies can depend on time. So geometry can create particles out of the vacuum. A second surprise follows from the same mathematics: whether the vacuum is empty depends on who is looking.

In this theory only the field is quantum. The metric is a given classical background, as the metric of a room is given to someone studying sound in it.

## The field equation

Take the simplest field, a real scalar $\phi$ whose quanta have mass $m$. With signature $(-,+,+,+)$, $g$ the determinant of the [metric](../foundations-of-general-relativity/curved-spacetime.md) and $g^{\mu\nu}$ its inverse, the wave equation is

$$
\frac1{\sqrt{-g}}\,\partial_\mu\left(\sqrt{-g}\,g^{\mu\nu}\partial_\nu\phi\right)-\left(\frac{mc}\hbar\right)^2\phi = 0 .
$$

In flat spacetime it becomes $-\ddot\phi/c^2+\nabla^2\phi-(mc/\hbar)^2\phi = 0$. There, each plane wave oscillates at $\omega = \sqrt{c^2k^2+(mc^2/\hbar)^2}$, and quantization turns it into a harmonic oscillator whose quanta are particles, as on the page on the [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md) (which uses the opposite signature and $\hbar = c = 1$). We have added no direct coupling between $\phi$ and curvature. This is the simplest choice, not the only one.

## What is a particle?

In flat spacetime we write each mode as $\hat q = \sqrt\hbar\,(\hat a f+\hat a^\dagger f^*)$, where $f = e^{-i\omega t}/\sqrt{2\omega}$ has *positive frequency*, $\hat a$ removes a quantum, and the vacuum is the state with $\hat a|0\rangle = 0$. The split between $f$ and $f^*$ uses the time $t$. Inertial observers all agree on it, because a Lorentz transformation keeps positive frequencies positive.

In a general spacetime no time coordinate is preferred. Let $f$ and $h$ be positive-frequency solutions for two choices, for example "early" and "late". Each is a combination of the other and its conjugate:

$$
f = A\,h+B\,h^* ,
$$

with complex numbers $A$ and $B$ (usually called $\alpha$ and $\beta$; here $\alpha$ is an acceleration). Substituting in $\hat q = \sqrt\hbar\,(\hat a f+\hat a^\dagger f^*)$ and collecting what multiplies $h$,

$$
\hat b = A\,\hat a+B^*\hat a^\dagger .
$$

This is a **Bogoliubov transformation**. The commutators $[\hat a,\hat a^\dagger] = [\hat b,\hat b^\dagger] = 1$ require $|A|^2-|B|^2 = 1$. In the state with no $a$-quanta, the mean number of $b$-quanta is

$$
N = \langle0|\hat b^\dagger\hat b|0\rangle = |B|^2\,\langle0|\hat a\,\hat a^\dagger|0\rangle = |B|^2 .
$$

One vacuum is full of the other's particles as soon as positive and negative frequencies mix.

## Particles from expansion

Consider a universe with one dimension of space, $\dd s^2 = a(\eta)^2(-c^2\dd\eta^2+\dd x^2)$, where $a$ is a pure number that grows with the time $\eta$. Here $\sqrt{-g} = a^2$ and the inverse metric has a factor $a^{-2}$, so they cancel in the derivatives:

$$
\frac1{a^2}\left(-\frac1{c^2}\frac{\partial^2\phi}{\partial\eta^2}+\frac{\partial^2\phi}{\partial x^2}\right)-\left(\frac{mc}\hbar\right)^2\phi = 0 .
$$

For a wave of wavenumber $k$, $\phi\propto q(\eta)\,e^{ikx}$, this is an oscillator with variable frequency:

$$
\frac{\dd^2q}{\dd\eta^2}+\omega(\eta)^2q = 0,\qquad \omega^2 = c^2k^2+\left(\frac{mc^2}\hbar\right)^2a(\eta)^2 .
$$

Suppose $\omega = \omega_1$ early and $\omega_2$ late, so that "particle" has a clear meaning at both ends.

**Sudden change.** Let $\omega$ jump at $\eta = 0$. Then $q$ and $\dd q/\dd\eta$ are continuous there:

$$
\frac{1}{\sqrt{2\omega_1}} = \frac{A+B}{\sqrt{2\omega_2}},\qquad
\frac{-i\omega_1}{\sqrt{2\omega_1}} = \frac{-i\omega_2(A-B)}{\sqrt{2\omega_2}} .
$$

So $A+B = \sqrt{\omega_2/\omega_1}$ and $A-B = \sqrt{\omega_1/\omega_2}$. Their product is $A^2-B^2 = 1$, as it must be, and

$$
N = B^2 = \frac{(\omega_2-\omega_1)^2}{4\,\omega_1\omega_2} .
$$

**Smooth change.** For $\omega^2$ rising as $\tanh(\eta/\Delta)$ from $\omega_1^2$ to $\omega_2^2$ the equation has an exact solution, which gives

$$
N = \frac{\sinh^2\left[\frac\pi2\Delta(\omega_2-\omega_1)\right]}{\sinh(\pi\Delta\,\omega_1)\,\sinh(\pi\Delta\,\omega_2)} .
$$

We quote it, and the figure checks it against a numerical integration. For $\Delta\to0$ it returns the sudden result. For slow changes it tends to $e^{-2\pi\Delta\,\omega_1}$: a quantum oscillator changed gently stays in its lowest state. The quanta appear in pairs with opposite $k$, since a homogeneous universe conserves the total momentum.

For $m = 0$, $\omega = ck$ does not change and nothing is created. In three dimensions of space a massless scalar field gets one more term from $a(\eta)$, and particles can be created. Classical Maxwell equations, however, are again insensitive to $a$, so expansion alone does not make photons in this approximation. Leonard Parker studied creation by cosmic expansion in the 1960s.

![Left: path of an observer with constant acceleration (thick) in flat spacetime, with marks at equal intervals of the observer's own time. The thin lines are equally spaced crests of a light wave: the observer meets fewer and fewer of them per mark. The dashed line is the horizon: light sent from beyond it never reaches the observer. Right: particles created per mode when the frequency doubles, against the duration of the change; the curve is the exact formula, the circles a numerical integration, the dotted line the sudden limit 1/8](../../../figures/relativity/advanced-topics/accelerated-observer-and-particle-creation.svg)

## The Unruh effect

Now take flat, empty spacetime, and an observer with constant proper acceleration $\alpha$. From the page on curved spacetime, with own time $\tau$,

$$
ct = \frac{c^2}\alpha\sinh\frac{\alpha\tau}c,\qquad x = \frac{c^2}\alpha\cosh\frac{\alpha\tau}c
\quad\Longrightarrow\quad ct-x = -\frac{c^2}\alpha\,e^{-\alpha\tau/c} .
$$

A massless wave moving to the right with positive frequency $\omega$ for inertial observers is $e^{-i\omega(t-x/c)}$. Along the accelerated path it becomes

$$
\exp\left(i\,b\,e^{-\alpha\tau/c}\right),\qquad b = \frac{\omega c}\alpha .
$$

Its frequency falls without end, so for this observer it is not a single tone. Its component along $e^{-i\Omega\tau}$, with $\Omega>0$, is

$$
F(\Omega) = \int_{-\infty}^{\infty}e^{i\Omega\tau}\exp\left(ib\,e^{-\alpha\tau/c}\right)\dd\tau = \frac c\alpha\int_0^\infty z^{-i\nu-1}\,e^{ibz}\,\dd z,\qquad \nu = \frac{c\,\Omega}\alpha,
$$

with $z = e^{-\alpha\tau/c}$. The last integral is a Gamma function: $\int_0^\infty z^{s-1}e^{-pz}\dd z = \Gamma(s)\,p^{-s}$, continued to $s = -i\nu$ and $p = -ib = b\,e^{-i\pi/2}$. (The oscillating integral is defined by a small damping.) Since $p^{i\nu} = b^{i\nu}e^{\pi\nu/2}$,

$$
|F(\Omega)|^2 = \frac{c^2}{\alpha^2}\,|\Gamma(i\nu)|^2\,e^{\pi\nu},\qquad
|F(-\Omega)|^2 = \frac{c^2}{\alpha^2}\,|\Gamma(i\nu)|^2\,e^{-\pi\nu} .
$$

$F(-\Omega)$ measures the negative-frequency part, the $B$ of the previous sections. Hence $|B|^2/|A|^2 = e^{-2\pi\nu}$ for every $\omega$. The condition $|A|^2-|B|^2 = 1$, summed over the inertial modes for one normalized wave packet of the observer, then gives $N(e^{2\pi\nu}-1) = 1$:

$$
N(\Omega) = \frac1{e^{2\pi c\,\Omega/\alpha}-1} .
$$

This is Planck's distribution $1/(e^{\hbar\Omega/k_\text BT}-1)$ with

$$
T_\text U = \frac{\hbar\alpha}{2\pi ck_\text B} .
$$

The vacuum of inertial observers is, for the accelerated one, a warm bath. A thermometer carried along would, in principle, show $T_\text U$.

## Worked examples

**Doubling.** With $k = 0$, let $a$ double, so $\omega_2 = 2\omega_1$. Suddenly: $N = 1/8$. With $\Delta = 1/\omega_1$: $N = 0.0017$. With $\Delta = 2/\omega_1$: $N = 3.5\times10^{-6}$.

**Expansion today.** For quanta as heavy as the electron $mc^2/\hbar = 7.8\times10^{20}\unit{s^{-1}}$, while the universe expands at the rate $2.3\times10^{-18}\unit{s^{-1}}$. The change is slow by a factor $3\times10^{38}$, and creation is utterly negligible.

**Acceleration.** At $\alpha = 9.81\unit{m/s^2}$, $T_\text U = 4.0\times10^{-20}\unit K$. To reach $1\unit K$ one needs $2.5\times10^{20}\unit{m/s^2}$.

## Checks

- **Dimensions.** $\hbar\alpha/ck_\text B$ is $\mathrm{(J\,s)(m/s^2)/[(m/s)(J/K)]} = \mathrm K$.
- **Limits.** $T_\text U\to0$ for $\alpha\to0$, when the observer is inertial, and for $\hbar\to0$, when nothing is quantum.
- **Equilibrium in the rocket.** At height $h$ the proper acceleration is $c^2/(c^2/\alpha+h) = \alpha/(1+\alpha h/c^2)$. So $T$ is lower higher up by the same factor by which clocks run faster, as required for a gas in equilibrium when energy is redshifted on the way up.

## Limits and common mistakes

- **"Particles are what exists; fields describe them."** Here it is the reverse. The field and its measurable correlations are common to all observers, the count of particles is not.
- **"Energy comes from nothing."** In an expanding universe the field alone does not conserve energy, as its frequencies depend on time. In the Unruh case the agent that accelerates the detector pays.
- **"Every gravitational field creates particles."** A static one without horizons, such as that of an ordinary star, has a time symmetry and a stable vacuum.
- **Defining particles while the metric changes fast.** Between the early and late stages $N$ has no unique meaning.
- **Range of validity.** The metric must vary slowly on the Planck time, $5.4\times10^{-44}\unit s$, and the quanta must not carry enough energy to alter it. If they do, a first correction puts the mean energy-momentum of the field in the Einstein equations. A complete theory would need *quantum gravity*.

## Connections

The page applies the idea of [field quanta](../../quantum-field-theory/canonical-quantization/free-scalar-field.md) to a varying [metric](../foundations-of-general-relativity/curved-spacetime.md). Near the horizon of a black hole the exponential relation between two times appears again, with the surface gravity in the place of $\alpha$: this is *Hawking radiation*. In cosmology, the same amplification during inflation is the standard explanation of the seeds of galaxies.
