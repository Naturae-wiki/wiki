---
id: condensed-matter-physics/topological-phases/anyons
title: Anyons
summary: Quasiparticles in two dimensions with exchange statistics beyond bosons and fermions, abelian or non-abelian.
prerequisites:
  - condensed-matter-physics/topological-phases/topological-order
tags: [condensed-matter, anyons, braid-group, fractional-statistics, non-abelian-anyons]
aliases: [anyoni, statistica frazionaria]
references:
  - title: Anyon
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Anyon
    license: CC-BY-SA-4.0
    note: Checked Leinaas and Myrheim 1977, Wilczek 1982, Arovas, Schrieffer and Wilczek 1984, the abelian and non-abelian classes, and the experiments of 2020, 2022 and 2023.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Every elementary particle known is a boson or a fermion. Exchange two identical ones and the wave function is multiplied by $+1$ or by $-1$. The rule is so general that it looks like a law of logic. It is in fact a property of three-dimensional space. In two dimensions there is room for a whole range of intermediate possibilities, and the excitations of a topologically ordered layer make use of them. Particles of this kind are called **anyons**, because the phase they acquire can be any.

## The idea in words

Exchange two particles by moving them around each other, half a turn each. Do it twice in the same sense. The result is the same as leaving one at rest and carrying the other in a full circle around it.

In three dimensions such a circle can be lifted off the plane, passed over the particle at rest and shrunk to nothing. A full circle is therefore equivalent to no motion at all, two exchanges must give $1$, and one exchange gives $+1$ or $-1$.

In two dimensions there is no way over. The loop is caught on the particle inside it, like a rubber band around a post. The number of turns is a definite integer, and nothing forces a full turn to have the effect of doing nothing. The history of the particles, seen as strands in space and time, forms a braid that cannot be undone.

## Precise statement

Move identical particles slowly along paths that return them to the same set of positions. Apart from the phase $-E_0t/\hbar$ from the energy and a phase that depends on the shape of the path, the state changes by a factor that depends only on how the paths wind around each other.

- **Abelian anyons.** A counterclockwise exchange multiplies the state by $e^{\mathrm i\theta}$. The number $\theta$, defined up to multiples of $2\pi$, is the **statistical angle**: $0$ for bosons and $\pi$ for fermions. A clockwise exchange gives $e^{-\mathrm i\theta}$. A full circle of one particle around another gives $e^{2\mathrm i\theta}$.
- **Non-abelian anyons.** With the particles held at fixed positions there are several states with the same energy. An exchange multiplies the vector of their amplitudes by a unitary matrix. Matrices for different exchanges need not commute, so the final state depends on the order in which the exchanges are made.

The exchanges $\sigma_i$ of neighbours $i$ and $i+1$ generate the **braid group**. They obey

$$
\sigma_i\sigma_{i+1}\sigma_i = \sigma_{i+1}\sigma_i\sigma_{i+1},\qquad \sigma_i\sigma_j = \sigma_j\sigma_i\ \ (|i-j|\ge2) .
$$

In three dimensions one has the additional rule $\sigma_i^2 = 1$, which reduces braids to permutations. For a one-component state the first relation says that all the $\sigma_i$ have the same phase, and puts no limit on its value.

## The angle of Laughlin's quasiholes

Let us derive $\theta$ for the liquid at filling $1/q$ of the [fractional quantum Hall effect](fractional-quantum-hall-effect.md). The argument was given by Daniel Arovas, Robert Schrieffer and Frank Wilczek in 1984. Lengths are in units of $\ell_B$. A quasihole at $\eta$ is created by the factor $\prod_i(\eta-z_i)$.

Carry the quasihole once around a circle, $\eta = Re^{\mathrm i\varphi}$. A state that follows slowly acquires the Berry phase $\gamma = \mathrm i\oint\langle\Psi|\partial_\varphi\Psi\rangle\,\dd\varphi$, where $\Psi$ is normalized. The norm depends on $R$ alone, so the derivative acts on the product:

$$
\partial_\varphi\Psi = \mathrm i\eta\sum_i\frac1{\eta-z_i}\,\Psi
\quad\Longrightarrow\quad
\gamma = -\int_0^{2\pi}\Big\langle\sum_i\frac{\eta}{\eta-z_i}\Big\rangle\,\dd\varphi .
$$

Average over a density with circular symmetry about the origin. An electron at distance less than $R$ contributes $1$ and one farther away contributes $0$, by expanding the fraction in powers of $z_i/\eta$ or of $\eta/z_i$ and averaging over the angle. The dip around the quasihole itself is symmetric about $\eta$ and does not alter this result. Hence

$$
\gamma = -2\pi\langle n\rangle ,
$$

with $\langle n\rangle$ the mean number of electrons inside the circle. In a uniform liquid $\langle n\rangle = R^2/2q$. This is the Aharonov-Bohm phase of a particle of charge $e/q$ in the magnetic field.

Now place a second quasihole inside the circle. It lacks $1/q$ of an electron, so $\langle n\rangle$ falls by $1/q$, and the phase changes by $2\pi/q$. This part does not depend on the shape of the path. It is the phase of a full circle, $2\theta$, therefore

$$
|\theta| = \frac\pi q .
$$

The sign depends on the direction of the field. For $q = 1$ we get $\pi$: a hole in a full level is a fermion, as it must be. For $q = 3$ the angle is $\pi/3$, or $60$ degrees.

**Numerical test.** The derivation assumes well separated quasiholes. We computed the exchange phase of two of them at $\pm\eta$ by random sampling of the wave function of $40$ electrons, subtracting the phase of each one alone. The right panel shows the result. When the distance is $8$ or more magnetic lengths, all values for $q = 3$ lie within $0.007$ of $\theta/\pi = 1/3$. At $2$ magnetic lengths the two holes overlap and the value is $0.25$: there the angle has no precise meaning.

![Left: relative energy of two anyons in a harmonic trap against the statistical angle. The lowest level rises in a straight line from 1 for bosons to 2 for fermions; solid levels rise and the dashed one falls. Right: exchange phase of two quasiholes against distance. Circles, filling one third, settle at one third; squares, a full level, settle at one](../../../figures/condensed-matter-physics/topological-phases/anyon-spectrum-and-exchange.svg)

## Worked example: two anyons in a trap

What would one measure on particles with such statistics? Take two identical particles of mass $m$ in a circular harmonic trap of frequency $\omega$. The centre of mass moves as an ordinary oscillator, with lowest energy $\hbar\omega$. The statistics concerns the relative coordinate $(r,\varphi)$, with $\varphi$ the angle of the line that joins them.

An exchange is $\varphi\to\varphi+\pi$. The wave function must be multiplied by $e^{\mathrm i\theta}$, so its angular part is $e^{\mathrm i\mu\varphi}$ with

$$
e^{\mathrm i\mu\pi} = e^{\mathrm i\theta}\quad\Longrightarrow\quad \mu = l+\frac\theta\pi,\qquad l = 0,\pm2,\pm4,\dots
$$

The radial equation is that of a two-dimensional oscillator with angular momentum $\hbar\mu$, which need not be an integer multiple of $\hbar$. Its levels are

$$
E_\text{rel} = \hbar\omega\,(2n+1+|\mu|),\qquad n = 0,1,2,\dots
$$

For $0\le\theta\le\pi$ the lowest has $l = 0$, and the total ground-state energy is $\hbar\omega(2+\theta/\pi)$.

- For $\theta = \pi/3$ it is $2.33\,\hbar\omega$. The first excited relative level comes from $l = -2$, at $1+5/3 = 2.67$, against $1.33$ for the lowest.
- **Limits.** Bosons have $2\hbar\omega$, both particles in the lowest orbital. Fermions have $3\hbar\omega$, one in the lowest orbital and one in the next. Both are correct.

Unless $\theta = 0$, the centrifugal term with $\mu\neq0$ keeps the particles apart. An exclusion principle switches on gradually with $\theta$. The total for three or more anyons is not a sum of one-particle energies, and no simple general solution is known.

## Several kinds, and fusion

A phase may contain several species. In the toric code of [topological order](topological-order.md) a violated vertex $e$ and a violated square $m$ are each bosons, but carrying $e$ around $m$ gives $-1$, which is a **mutual statistics**. The pair $em$ behaves as a fermion.

Two anyons close together act as one, and the possible outcomes are the **fusion rules**. If $k$ identical abelian anyons of angle $\theta$ are brought together, exchanging two such groups makes $k^2$ exchanges, so the composite has angle $k^2\theta$. With $\theta = \pi/q$ and $k = q$ this is $q\pi$. Since $q$ is odd, the result is a fermion, as expected of an object with the charge of a whole hole.

For non-abelian anyons the outcome is not unique. In the *Ising* type, two particles $\sigma$ fuse either to nothing, $1$, or to a fermion $\psi$:

$$
\sigma\times\sigma = 1+\psi,\qquad \sigma\times\psi = \sigma .
$$

Fuse a row of $\sigma$ one at a time. The result alternates between $\sigma$ and a choice of two, so $2p$ of them have $2^p$ states, or $2^{p-1}$ if the total outcome is fixed. Each particle contributes a factor $\sqrt2$, its **quantum dimension**. That the factor is not an integer shows that the states do not belong to the single particles. Far apart, no local measurement tells them apart. Eight particles with trivial total have $2^3 = 8$ states, the space of three qubits. Exchanges act on it as matrices, which is the idea behind topological quantum computation. The state at filling $5/2$ is thought to host excitations of this type.

## Common mistakes

- **Expecting anyons among elementary particles.** They are excitations of a layer. The electrons that form it remain fermions.
- **Identifying statistics with fractional charge.** The two are related in Laughlin's liquid, but the $e$ and $m$ of the toric code have no electric charge.
- **Reading $\theta$ from a full circle.** That gives $2\theta$, so $\theta$ and $\theta+\pi$ are not distinguished. For $q = 3$ the phase is $2\pi/3$.
- **Forgetting the ordinary phase.** A charged quasiparticle also acquires an Aharonov-Bohm phase proportional to the enclosed area, usually much larger. The statistical part is what changes when the number of enclosed quasiparticles changes by one.

## Evidence and connections

Jon Magne Leinaas and Jan Myrheim showed in 1977 that two dimensions admit intermediate statistics, and Wilczek gave anyons their name in 1982. In 2020 two experiments at filling $1/3$ found results that agree with $\theta = \pi/3$: one made dilute beams of quasiparticles meet at a partition, the other saw jumps of $2\pi/3$ in an interferometer. In 2022 and 2023 groups working with quantum processors reported non-abelian exchange. There the anyons are patterns in a state prepared gate by gate, not excitations of a material. For the state at $5/2$ the evidence is still debated.

The page builds on [topological order](topological-order.md): creating a pair of anyons, carrying one of them around a torus and annihilating the pair takes one ground state into another, so their statistics and the degeneracy are two sides of the same structure.
