---
id: particle-physics/symmetries/charge-conjugation
title: "Charge conjugation"
summary: "The transformation that exchanges every particle with its antiparticle, and its eigenvalue C, the C-parity of neutral states such as the photon, the neutral pion and positronium."
prerequisites: [particle-physics/overview/particles-and-interactions]
tags: [particle-physics, symmetry, charge-conjugation, c-parity, positronium, discrete-symmetries]
aliases: [coniugazione di carica, parità di carica, C-parità]
references:
  - title: "C-symmetry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/C-symmetry"
    license: "CC-BY-SA-4.0"
    note: "Charge conjugation swaps particles and antiparticles; maximal C violation in the weak interaction (left-handed antineutrino does not interact); CP violation in kaons and B mesons."
  - title: "C parity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/C_parity"
    license: "CC-BY-SA-4.0"
    note: "C flips additive charges but not mass, momentum, spin; eigenvalues plus or minus 1; photon C = -1; neutral pion C = +1; particle-antiparticle states (-1)^(L+S); positronium 2 or 3 photons."
  - title: "Positronium"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Positronium"
    license: "CC-BY-SA-4.0"
    note: "Para-positronium lifetime 0.12 ns, two 511 keV photons, any even number; ortho-positronium lifetime 142.05 ns, three photons; four-photon branching ratio 1.4e-6."
  - title: "Pion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pion"
    license: "CC-BY-SA-4.0"
    note: "Neutral pion: mass 134.98 MeV, lifetime 8.5e-17 s, branching fractions 0.98823 to two photons and 0.01174 to a photon and an electron pair; charged pion to muon and neutrino 0.999877."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Every particle in [particles and interactions](../overview/particles-and-interactions.md) has an antiparticle with the same mass and spin and opposite charges. **Charge conjugation**, written $C$, is the operation that replaces every particle in a process by its antiparticle and leaves everything else alone: positions, momenta and spins stay as they were. If the laws of physics are unchanged by this swap, then a world made of antimatter would behave exactly like ours. Electromagnetism and the strong interaction pass this test; the weak interaction fails it badly. Where $C$ is a symmetry it gives a conserved quantum number, the **C-parity**, for those few states that are their own antiparticle. That number explains why a neutral pion decays into two photons and never three, and why one form of positronium lives a thousand times longer than the other.

## Definition

Acting on a one-particle state of momentum $\vec p$ and spin component $s$,

$$
C\,|a;\vec p, s\rangle = |\bar a;\vec p, s\rangle ,
$$

where $\bar a$ is the antiparticle of $a$. All additive quantum numbers change sign: electric charge $Q$, baryon number $B$, lepton number, strangeness and the other flavour numbers. Mass, momentum, energy and spin do not.

Applying $C$ twice gives back the original particle, so $C^2 = 1$ and any eigenvalue $\eta_C$ of $C$ satisfies $\eta_C^2 = 1$:

$$
\eta_C = \pm1 .
$$

A state can be an eigenstate only if $C$ maps it to itself, which means that **all** its additive quantum numbers are zero. The photon, the $\pi^0$, the $\eta$, the $\rho^0$, the $J/\psi$ and positronium qualify. The $\pi^+$ does not, since $C$ turns it into the $\pi^-$; nor do the neutron, which has $B = 1$, or the $K^0$, which carries strangeness. Being electrically neutral is not enough.

The quantum number $\eta_C$ is multiplicative: for a state of several eigenstates, the C-parity is the product of theirs.

## The photon is odd

The photon couples to the electric current $j^\mu$, the current of charge, through the interaction term $-j_\mu A^\mu$. Charge conjugation turns every charge into its opposite, so $j^\mu\to -j^\mu$. Maxwell's equations, $\partial_\mu F^{\mu\nu} = \mu_0 j^\nu$, keep their form only if the potential also changes sign, $A^\mu\to -A^\mu$. The photon is a quantum of $A^\mu$, so

$$
\eta_C(\gamma) = -1, \qquad \eta_C(n\,\gamma) = (-1)^n .
$$

A state of $n$ photons has C-parity $(-1)^n$, whatever their momenta and polarizations.

## Particle–antiparticle pairs

The most useful eigenstates are a fermion and its own antifermion bound together, such as $e^+e^-$ in positronium or $q\bar q$ in a neutral meson. Let the pair have relative orbital angular momentum $L$ and total spin $S$.

**Step 1.** Charge conjugation turns the fermion into the antifermion and vice versa, but leaves their positions and spins in place. The result is the same kind of state with the two particles' roles interchanged.

**Step 2.** To compare it with the original, exchange the two particles back: swap their positions and their spins. Swapping positions multiplies the spatial wave function, a [spherical harmonic](../../differential-equations/special-functions/spherical-harmonics.md) of order $L$, by $(-1)^L$. Swapping spins multiplies the spin state by $(-1)^{S+1}$: the triplet $S = 1$ is symmetric, the singlet $S = 0$ antisymmetric, as [Clebsch-Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md) for two spins one half show.

**Step 3.** Interchanging two fermion fields gives one more factor $-1$, from their anticommutation.

The product is

$$
\eta_C(f\bar f) = (-1)^L\,(-1)^{S+1}\,(-1) = (-1)^{L+S}.
$$

For a boson and its antiboson of spin zero, such as $\pi^+\pi^-$, the last two factors are absent and $\eta_C = (-1)^L$.

## Worked example 1: positronium

Positronium in its ground state has $L = 0$. Python gives the two cases at once:

| State | $S$ | $\eta_C = (-1)^{L+S}$ | Allowed photon numbers | Measured lifetime |
|---|---|---|---|---|
| para, $^1S_0$ | 0 | $+1$ | 2, 4, 6, ... | $0.12\unit{ns}$ |
| ortho, $^3S_1$ | 1 | $-1$ | 3, 5, ... | $142.05\unit{ns}$ |

Electromagnetism conserves $C$, so para-positronium can only decay into an even number of photons and ortho-positronium only into an odd number. A single photon is excluded for both by energy and momentum conservation, since a free photon cannot carry away the rest energy of a body at rest. Para-positronium therefore decays mainly to two photons of $511\unit{keV}$ each, and ortho-positronium mainly to three. Each extra photon costs a factor of order the fine-structure constant $\alpha\approx1/137$ in the rate, and the lifetimes indeed differ by a ratio of

$$
\frac{142.05\unit{ns}}{0.12\unit{ns}}\approx 1.2\times10^{3},
$$

between eight and nine times $1/\alpha$. The rest comes from the numerical factors of the full calculation, including the small phase space available to three photons: to lowest order the ratio is $9\pi/[4(\pi^2-9)\,\alpha]\approx1.1\times10^{3}$. The higher modes are rarer still: the four-photon decay of para-positronium has a branching ratio of about $1.4\times10^{-6}$.

## Worked example 2: the neutral pion

The $\pi^0$, mass $134.98\unit{MeV}$, decays electromagnetically with branching fraction $0.98823$ into two photons. The final state has $\eta_C = (-1)^2 = +1$, so $\eta_C(\pi^0) = +1$, as the quark model also gives: the $\pi^0$ is a $q\bar q$ state with $L = 0$, $S = 0$, so $(-1)^{0+0} = +1$. Three photons would have $\eta_C = -1$, and $\pi^0\to3\gamma$ is forbidden; searches have never seen it.

The second decay, $\pi^0\to\gamma\,e^+e^-$ with branching fraction $0.01174$, is no exception. The pair comes from a second, virtual photon, so the process is two photons at heart. The two fractions add up to $0.99997$, leaving room only for very rare modes.

The same bookkeeping explains other decays. The $\rho^0$ has $J = 1$ and decays to $\pi^+\pi^-$ with $L = 1$, which gives $\eta_C = (-1)^1 = -1$, matching the $\rho^0$'s C-parity. The $\omega$, also $C = -1$, decays to $\pi^0\gamma$, whose C-parity is $(+1)(-1) = -1$. A neutral meson labelled $J^{PC}$ lists its spin, its parity (see *intrinsic parity of particles*) and its C-parity.

![Grid of quark-antiquark states for orbital angular momentum L from 0 to 2 and spin S equal to 0 or 1, giving the spectroscopic terms and the values of J, P and C for each; solid blue frames for C = +1, dashed red for C = −1. The bottom line lists 0+−, 0−−, 1−+ and 2+−, the combinations with J up to 2 that no quark-antiquark pair can have.](../../../figures/particle-physics/symmetries/meson-jpc-states.svg)

The figure combines $P = (-1)^{L+1}$ with $C = (-1)^{L+S}$ for every $L$ and $S$. Some combinations never appear. Observing a meson with, for example, $J^{PC} = 1^{-+}$ would show that it is not a simple quark–antiquark pair.

## Checks

- **Consistency with $C^2 = 1$.** The eigenvalue $(-1)^{L+S}$ squares to 1 for every $L$ and $S$, and $(-1)^n$ for photons squares to 1 for every $n$.
- **Two routes agree.** For the $\pi^0$, the decay to two photons and the quark-model formula give the same $+1$; for the $\rho^0$ the decay into two pions and the formula with $L = 0$, $S = 1$ both give $-1$.
- **Charged states.** Applying the formula blindly to $\pi^+$ would be meaningless; the definition requires every additive charge to vanish, and the $\pi^+$ has $Q = 1$.

## Weak interactions violate C

In the weak interaction neutrinos appear only left-handed, with spin pointing opposite to their motion, and antineutrinos only right-handed. Charge conjugation leaves spin and momentum alone, so it turns a left-handed neutrino into a left-handed antineutrino, a particle that does not take part in the weak interaction at all. The decay $\pi^+\to\mu^+\nu_\mu$, which has branching fraction $0.999877$, maps under $C$ to $\pi^-\to\mu^-\bar\nu_\mu$ with a left-handed antineutrino, which never happens: the real decay of the $\pi^-$ produces a right-handed one. This is the "maximal" violation of $C$. Applying parity as well flips the spin back, and the combined operation $CP$ maps the real $\pi^+$ decay onto the real $\pi^-$ decay.

## Common mistakes

- **"Neutral means C eigenstate."** The neutron and the $K^0$ are neutral but have antiparticles distinct from themselves.
- **"C reverses momentum or spin."** It changes only the identity of the particles; reversing momenta is parity and time reversal.
- **Dropping the fermion sign.** Without the factor $-1$ from step 3, positronium would come out with the opposite assignments, and para-positronium would decay into three photons.
- **Treating the Dalitz decay as C violation.** In $\pi^0\to\gamma e^+e^-$ the lepton pair replaces a photon; counting final particles is not the same as counting photons.
- **Assuming C is exact.** It holds in electromagnetic and strong processes, but not in weak decays.

## Connections

Charge conjugation is one of three discrete symmetries, with parity (*intrinsic parity of particles*) and time reversal. The *CPT theorem* states that their combination is exact in any local relativistic quantum field theory, which forces every particle and antiparticle to have the same mass and lifetime. The combination $CP$ rescues much of what the weak interaction breaks, and its small failure in kaon and $B$-meson decays is the subject of *CP violation*. A related multiplicative number for charged pions, G-parity, combines $C$ with a rotation in isospin space; see *isospin of hadrons*.
