---
id: quantum-field-theory/frontiers/string-theory
title: String theory
summary: Theory in which fundamental objects are one-dimensional strings, with particles as vibrational modes and gravity included.
prerequisites: [quantum-field-theory/frontiers/conformal-field-theory]
tags: [quantum-field-theory, string-theory, quantum-gravity, graviton, extra-dimensions]
aliases: [teoria delle stringhe, teoria delle corde]
references:
  - title: Introduction to String Theory
    author: Carlo Maccaferri, Fabio Marino, Beniamino Valsesia
    url: https://arxiv.org/abs/2311.18111
    license: CC-BY-4.0
    note: Checked the tension, the zero-point energy, the critical dimensions 26 and 10, the level counts, the tachyon, and the open status of the Standard Model.
  - title: Lectures on the string landscape and the Swampland
    author: Nathan Benjamin Agmon, Alek Bedroya, Monica Jinwoo Kang, Cumrun Vafa
    url: https://arxiv.org/abs/2212.06187
    license: CC-BY-4.0
    note: Checked the ten-dimensional theories, M-theory, compactification, and the conjectural status of statements about de Sitter space.
  - title: Search for high mass dijet resonances with a new background prediction method in proton-proton collisions at 13 TeV
    author: CMS Collaboration
    url: https://arxiv.org/abs/1911.03947
    license: CC-BY-4.0
    note: Source of the 7.9 TeV limit on string resonances.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In quantum field theory an elementary particle is a point. **String theory** replaces the point by a short, thin, elastic string. Seen from far away a string looks like a particle, and its state of vibration determines which particle: its mass and its spin. When this idea is combined with quantum mechanics and relativity, one of the vibrations is a massless particle of spin 2, which behaves as the quantum of gravity. This was not put in by hand, and it is the main reason for interest in the theory. String theory has not been confirmed by any experiment, and this page separates what is calculated from what is hoped.

## The idea in words

A [violin string](../../mechanics/mechanical-waves/normal-modes-of-a-string.md) has a fundamental note and overtones. In a relativistic string, the energy of the vibration is mass. A string at rest as a whole but vibrating in a higher mode is a heavier particle. If the string is about $10^{-34}\unit{m}$ long, all but the lowest modes are far too heavy to be produced, and the remaining ones form the list of light particles.

A string that moves sweeps out a two-dimensional surface, the **worldsheet**, as a particle sweeps out a line. The positions of the string in spacetime are fields on that surface, and they form a two-dimensional [conformal field theory](conformal-field-theory.md). Two strings interact by joining into one. On the worldsheet this is a smooth surface, like a pair of trousers, with no special point at which the interaction happens. The absence of such a point softens the behaviour at short distances.

## Precise statement

We use $\hbar=c=1$. The classical string moves so that the area of its worldsheet is stationary. The action is $-T$ times the area, where the **tension** $T$ is an energy per length. It is usual to write

$$
T=\frac1{2\pi\alpha'},
$$

where $\alpha'$ is a squared length and $\ell_\text s=\sqrt{\alpha'}$ is the **string length**. Strings can be closed loops, or open with two ends. The ends of open strings lie on surfaces called **D-branes**, which are dynamical objects in their own right. The strength of the joining process is the string coupling $g_\text s$. It is not a free constant but the value of a field, the *dilaton*.

**The meaning of $\alpha'$.** Take an open string of length $2R$ rotating rigidly with its ends at the speed of light. The point at radius $r$ has speed $r/R$. With $u=r/R$, energy and angular momentum are

$$
E=2TR\int_0^1\frac{\dd u}{\sqrt{1-u^2}}=\pi TR,\qquad J=2TR^2\int_0^1\frac{u^2\,\dd u}{\sqrt{1-u^2}}=\frac\pi2TR^2 .
$$

Eliminating $R$ gives $J=E^2/(2\pi T)=\alpha'E^2$. The slope of spin against squared mass is $\alpha'$.

## Deriving the spectrum

Consider a closed string in $D$ spacetime dimensions. Reparametrizing the worldsheet changes nothing physical, and this freedom removes two of the $D$ coordinates. The $D-2$ transverse coordinates remain, each a free massless scalar on a circle, which we take of circumference $2\pi$. Each has modes of frequency $n=1,2,3,\dots$ moving to the left and to the right. Let $N$ be the sum of the frequencies of all quanta moving one way and $\bar N$ the same for the other way. The choice of the starting point on the circle must not matter, which requires $N=\bar N$.

The page on conformal field theory gave the vacuum energy on a circle of length $L$ as $-\pi c/6L$. Here $L=2\pi$ and the central charge is $c=D-2$, so the worldsheet energy is $N+\bar N-(D-2)/12$. The constraint that fixes the mass states that this energy equals $\alpha'm^2/2$:

$$
m^2=\frac4{\alpha'}\left(N-\frac{D-2}{24}\right).
$$

**The first excited level.** For $N=1$ there is one quantum of frequency 1 in each direction. The polarizations $i$ and $j$ each take $D-2$ values, so there are $(D-2)^2$ states, which form a tensor under the rotations SO($D-2$). A massive particle at rest must have states that fill representations of the larger group SO($D-1$). These states alone cannot. They fit a *massless* particle, for which SO($D-2$) is the right group. Lorentz symmetry therefore requires $m^2=0$ at $N=1$, that is

$$
D=26 .
$$

The tensor splits into a symmetric traceless part, an antisymmetric part and a trace, with $299+276+1=576$ states. The first part has the two-index symmetric polarization of a **graviton**. A massless particle of this kind can interact consistently at low energy only as in general relativity. The same conclusion follows from the worldsheet: conformal invariance in a curved background holds, at lowest order in $\alpha'$, when the background satisfies Einstein's equations with the other massless fields as sources.

**The problem of the lowest level.** For $N=0$, $m^2=-4/\alpha'$. A negative squared mass, a **tachyon**, means that the state around which one expands is unstable. The simplest string also contains no fermions.

**Superstrings.** Both problems are solved by adding fermions on the worldsheet and keeping a consistent half of the states. The condition on the dimension becomes $D=10$, the tachyon is absent, and the spectrum has *supersymmetry* in spacetime. Five such theories exist, called type I, IIA, IIB and the heterotic theories with groups SO(32) and $E_8\times E_8$. A network of **dualities**, equivalences between seemingly different theories, suggests that they and an eleven-dimensional theory called M-theory are limits of one theory. Many consequences of this proposal have been checked, but it is not proved, and M-theory has no complete definition in general.

![Left: spin against squared mass for the mesons rho(770), a2(1320), rho3(1690) and a4(1970), with a fitted straight line of slope 0.92 per GeV squared. Right: mass levels of the closed bosonic string, α′m²/4 = N − 1, with the number of states: 1 tachyon (dashed), 576 massless states including the graviton, 104976 and 10240000 at the next levels](../../../figures/quantum-field-theory/frontiers/regge-line-and-string-levels.svg)

## Worked example: two very different strings

**A string of the strong interaction.** String theory began as a model of hadrons. The mesons $\rho(770)$, $a_2(1320)$, $\rho_3(1690)$ and $a_4(1970)$ have spins 1 to 4 and squared masses $0.601$, $1.738$, $2.852$ and $3.869\unit{GeV^2}$. A straight line fits them with slope $\alpha'=0.92\unit{GeV^{-2}}$. The tension is

$$
T=\frac1{2\pi\times0.915\unit{GeV^{-2}}}=0.174\unit{GeV^2}=0.88\unit{GeV/fm}=1.4\times10^5\unit{N}.
$$

The line meets zero mass at $J=0.43$ and not at $0$, so the classical formula describes its slope but not its position. The object behind the line is today understood as the tube of gluon field between two quarks, an effective string and not a fundamental one.

**A fundamental string.** Suppose instead that $1/\ell_\text s=10^{18}\unit{GeV}$, a value chosen here somewhat below the Planck energy $1.22\times10^{19}\unit{GeV}$. Then $\ell_\text s=1.97\times10^{-34}\unit{m}$ and $T=1.3\times10^{41}\unit{N}$. The first massive closed level lies at $2/\ell_\text s=2\times10^{18}\unit{GeV}$, about $1.5\times10^{14}$ times the $13\unit{TeV}$ of LHC proton collisions.

If the string scale were much lower, excited strings could appear as resonances in pairs of jets. The CMS experiment has excluded such resonances below $7.9\unit{TeV}$ within one class of models. The theory does not fix the scale, so this limit tests those models and not the general idea.

## From ten dimensions to four

Six dimensions must be hidden, for example curled up in a small compact space. Its shape determines the four-dimensional particles and couplings. The number of possible spaces and field configurations is very large. Models with the gauge group and families of quarks and leptons similar to the Standard Model have been built, but no solution is known that reproduces all measured masses and couplings.

## What is established and what is not

- **Calculated.** The free spectra and critical dimensions above. Many scattering amplitudes at low orders in $g_\text s$ are known, and the one-loop amplitude of closed superstrings has no short-distance divergence. That this holds at all orders is widely accepted; the complete proof is technical.
- **Calculated in special cases.** For certain supersymmetric black holes the number of string states reproduces the entropy given by the horizon area. For ordinary black holes, such as those of Schwarzschild, no equally controlled count is known.
- **Conjectured.** The dualities, the unity of the five theories, and the *AdS/CFT correspondence*. All have passed many tests.
- **Disputed.** Whether the theory has solutions with a long-lived positive vacuum energy, as the observed accelerated expansion suggests.
- **Untested.** No experiment has shown a string, an extra dimension or a superpartner.

## Checks

- **Dimensions.** $\alpha'$ is a squared length, equal to an inverse squared mass, so $\alpha'm^2$ and $\alpha'E^2$ are numbers, like $N$ and $J$.
- **Count of states.** For $D=26$ one direction contributes $1$, $24$ and $24+\frac{24\cdot25}2=324$ states at $N=0,1,2$. The last number is that of a symmetric traceless tensor of SO(25), $\frac{25\cdot26}2-1=324$, as a massive particle requires.
- **Point-particle limit.** In a superstring theory, for $\alpha'\to0$ the massive levels move to infinite mass, and gravity with the other massless fields remains.

## Common mistakes

- **"String theory predicts 26 dimensions."** That holds for the bosonic string in flat space without further background fields. Superstrings need ten.
- **"Each particle is a different string."** In one theory there is one kind of closed string; particles differ by its state.
- **"The string is made of smaller parts."** It has no constituents in the theory. Its tension does not follow a law like that of a rubber band: it is constant when the string is stretched.
- **"Having a graviton proves the theory."** Containing gravity is a necessary property of a theory of gravity, not a test of this one.

## Connections

The page uses the central charge and vacuum energy of [conformal field theory](conformal-field-theory.md). *Supersymmetry* makes the ten-dimensional theories stable. The *AdS/CFT correspondence* grew out of D-branes, and *loop quantum gravity* approaches quantum gravity without strings.
