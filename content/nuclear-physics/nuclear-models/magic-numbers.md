---
id: nuclear-physics/nuclear-models/magic-numbers
title: Magic numbers
summary: Proton or neutron counts at closed shells give enhanced stability.
prerequisites:
  - nuclear-physics/nuclear-models/nuclear-shell-model
tags: [nuclear-physics, magic-numbers, shell-closure, separation-energy, exotic-nuclei]
aliases: [numeri magici, nuclei magici]
references:
  - title: Magic number (physics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Magic_number_(physics)
    license: CC-BY-SA-4.0
    note: Checked the list of magic numbers, 126 being known for neutrons only, the doubly magic nuclei, Goeppert Mayer's 1948 paper, Wigner as author of the name, and the predictions 114 and 184.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Nuclei with $2, 8, 20, 28, 50, 82$ or $126$ protons or neutrons stand out from their neighbours. They are more tightly bound, their last nucleon is harder to remove, and it takes more energy to excite them. These counts are the **magic numbers**. They are the nuclear counterpart of the electron numbers $2, 10, 18, 36, 54$ and $86$ of the noble gases. The [nuclear shell model](nuclear-shell-model.md) explains them as filled groups of levels. This page shows how they are recognized in data, how the size of a shell gap is measured, and why the list is not the same for every nucleus.

## The idea in words

Picture the levels of the shell model as seats in rows, with a tall step after certain rows. Nucleons take the lowest free seats. As long as a row has space, each new nucleon is bound about as strongly as the last one. When the row is full, the next nucleon has to climb the step and is bound much less.

So a magic number is not a mysterious property of a number. It is a place where the next free level is far above the last filled one. Three consequences follow. Removing a nucleon from a closed shell is expensive. Adding one gains little. Exciting the nucleus requires lifting a nucleon across the step.

Protons and neutrons fill separate levels, so each kind has its own closures. A nucleus is **magic** if one of the two counts is magic, and **doubly magic** if both are.

## Precise statement

Let $B(Z,N)$ be the binding energy of the nucleus with $Z$ protons and $N$ neutrons, the energy needed to separate it into free nucleons. The **neutron separation energy** and the **two-neutron separation energy** are

$$
S_n(Z,N) = B(Z,N)-B(Z,N-1),\qquad S_{2n}(Z,N) = B(Z,N)-B(Z,N-2).
$$

They are the costs of removing one neutron and two neutrons, usually quoted in MeV. In terms of masses, with $M$ the atomic mass, $m_n$ the neutron mass and $c$ the speed of light, $S_{2n}(Z,N) = [M(Z,N-2)+2m_n-M(Z,N)]c^2$. The analogous quantities for protons are $S_p$ and $S_{2p}$.

A neutron number $N_0$ is magic when $S_{2n}$ falls sharply just after it, that is, when the difference

$$
\delta_{2n}(Z,N_0) = S_{2n}(Z,N_0)-S_{2n}(Z,N_0+2)
$$

is much larger than for neighbouring even $N$. Near stability this happens at $20, 28, 50, 82$ and $126$. For protons the known list ends at $82$, since no nucleus with $126$ protons has been observed.

## Where the drop comes from

Let the last filled level have energy $e_-<0$ and the first empty level $e_+>e_-$, both measured from the energy of a free nucleon at rest. Assume that adding or removing a neutron does not disturb the other nucleons, and leave pairing aside at first.

**One neutron.** Start from a closed shell with $N_0$ neutrons. Removing one takes $S_n(N_0) = -e_-$. In the nucleus with one more neutron, the last one sits in the upper level, so $S_n(N_0+1) = -e_+$. The difference is the **shell gap**

$$
\Delta = e_+-e_- = S_n(Z,N_0)-S_n(Z,N_0+1).
$$

**Why two neutrons are used for the search.** Away from closures two neutrons in the same level gain an extra pairing energy $P$. Suppose the level has energy $e$. A neutron that completes a pair is bound by $-e+P$, and the next one, unpaired, by $-e$. Hence $S_n(N)-S_n(N+1) = P$ for every even $N$ even where there is no gap at all. For two neutrons, $S_{2n} = -2e+P$ both at $N$ and at $N+2$, so the difference $\delta_{2n}$ is zero within a level. Across a gap it is $2(e_+-e_-)+P_--P_+$, where $P_-$ and $P_+$ are the pairing energies in the lower and upper level. Pairing also enters the one-neutron formula, which with this refinement gives $e_+-e_-+P_-$. By convention the measured difference is still called the shell gap.

In real nuclei $S_{2n}$ also falls slowly and steadily as neutrons are added, by about half an MeV per pair in lead. The closure is a cliff on top of this slope.

![Left: measured two-neutron separation energies of calcium, tin and lead isotopes, which drop sharply after N = 20 and 28, after 82 and after 126. Right: energy released in the alpha decay of polonium isotopes, which jumps from 5.4 to 9.0 MeV when the neutron number goes from 126 to 128](../../../figures/nuclear-physics/nuclear-models/two-neutron-separation-and-alpha-energy.svg)

## Worked example: the gap of lead-208

The atomic masses in units of $\mathrm u$ are $206.975897$ for lead-207, $207.976652$ for lead-208 and $208.981090$ for lead-209. The neutron has $1.008665$, and $1\unit{u}\,c^2 = 931.494\unit{MeV}$. Then

$$
S_n(^{208}\mathrm{Pb}) = (206.975897+1.008665-207.976652)\times931.494 = 7.37\unit{MeV},
$$

$$
S_n(^{209}\mathrm{Pb}) = (207.976652+1.008665-208.981090)\times931.494 = 3.94\unit{MeV}.
$$

The gap at $N = 126$ is $7.37-3.94 = 3.43\unit{MeV}$. The levels computed on the shell model page give $3.59\unit{MeV}$.

The same steps, applied to other nuclei, separate gaps from pairing:

| Nucleus | $N$ | $S_n(N)-S_n(N+1)$ | $\delta_{2n}$ |
|---|---|---|---|
| calcium-48 | $28$ | $4.81\unit{MeV}$ | $5.72\unit{MeV}$ |
| tin-120 | $70$ | $2.93\unit{MeV}$ | $0.60\unit{MeV}$ |
| tin-132 | $82$ | $4.95\unit{MeV}$ | $6.53\unit{MeV}$ |
| lead-206 | $124$ | $1.35\unit{MeV}$ | $0.71\unit{MeV}$ |
| lead-208 | $126$ | $3.43\unit{MeV}$ | $4.98\unit{MeV}$ |

Tin-120 has a sizeable one-neutron difference, but a small $\delta_{2n}$: what is seen there is pairing. Its number $70$, magic for a pure oscillator, is not magic in real nuclei.

## Other evidence

- **Number of stable species.** Tin, with $Z = 50$, has ten stable or nearly stable isotopes, more than any other element. Its neighbours indium and antimony have two each. Among neutron numbers, $N = 82$ has seven naturally occurring nuclides, more than any other.
- **Alpha decay.** An alpha particle is a helium-4 nucleus. Polonium-212 has $N = 128$, and its decay leads to the closed shells of lead-208, releasing $8.95\unit{MeV}$. Polonium-210, with $N = 126$, has to break the closed neutron shell and releases only $5.41\unit{MeV}$.
- **Excitation.** Even-even nuclei far from closures often have excited states well below $1\unit{MeV}$. In lead-208 the lowest excited state lies above $2.6\unit{MeV}$.
- **Neutron capture.** Nuclei with a closed neutron shell absorb slow neutrons reluctantly, since the extra neutron gains little energy. Heavy elements formed by successive captures in stars therefore pile up at these nuclei.
- **Shape.** Nuclei close to double closures are spherical, with small electric quadrupole moments.

The doubly magic nuclei among the stable ones are helium-4, oxygen-16, calcium-40 and lead-208. Calcium-48 decays so slowly that it is still found in nature. Tin-132, nickel-78 and tin-100 are unstable, but more strongly bound than the surrounding trend.

## Magic numbers can change

The gaps depend on the average potential, which depends on how many protons and neutrons are present. Far from stability they move.

**A closure that vanishes.** At $N = 20$, $\delta_{2n}$ is $9.1\unit{MeV}$ in calcium-40. In magnesium-32, which has the same $N$ but only $12$ protons, it is $8.09-6.99 = 1.1\unit{MeV}$. The cliff has disappeared, and the nucleus is deformed.

**A closure that appears.** In oxygen-24, with $N = 16$, the last neutron is bound by $4.20\unit{MeV}$, while oxygen-25 is unbound by $0.76\unit{MeV}$. The one-neutron difference is $4.96\unit{MeV}$, as large as in tin-132. Pairing alone does not explain it, because $\delta_{2n}$ is also large, $6.9\unit{MeV}$. Here $16$ acts as a magic number.

For superheavy nuclei most calculations with a spherical well predict a neutron closure at $184$, with proton closures at $114$ or higher. This is the basis for the expected *island of stability*, not yet reached.

## Checks

**Limiting case.** If the gap closes, $e_+\to e_-$, both $\Delta$ and the shell part of $\delta_{2n}$ vanish, leaving only the smooth trend.

**Sum rule.** $S_{2n}(N) = S_n(N)+S_n(N-1)$. For lead-208, $S_n(^{207}\mathrm{Pb}) = 6.74\unit{MeV}$, and $7.37+6.74 = 14.11\unit{MeV}$, the value in the figure.

**Dimensions.** Every quantity is a difference of energies.

## Common mistakes and limits

- **Equating magic with stable.** A closure increases binding relative to neighbours. It does not prevent beta decay: tin-132 is doubly magic and lives for less than a minute.
- **Looking for magic mass numbers.** Closures concern $Z$ and $N$ separately, never $A$.
- **Calling 40 or 70 universally magic** because the oscillator gives them. The spin-orbit coupling removes most of those gaps.
- **Taking a drop in $S_n$ as proof.** Every even $N$ shows one, because of pairing.
- **Reading $\delta_{2n}$ as exactly twice the gap.** In lead-208 it is $4.98\unit{MeV}$, not $2\times3.43 = 6.86$. The difference, $1.88\unit{MeV}$, is the sum of the pairing energies on the two sides, $P_- = 7.37-6.74 = 0.63\unit{MeV}$ and $P_+ = S_n(^{210}\mathrm{Pb})-S_n(^{209}\mathrm{Pb}) = 1.25\unit{MeV}$.

## Connections

Maria Goeppert Mayer collected the evidence for closed shells in 1948, before the spin-orbit explanation was found; the name is attributed to Eugene Wigner. The page rests on the [nuclear shell model](nuclear-shell-model.md) and on the ground-state rules of [nuclear spin](../nuclear-properties/nuclear-spin.md), which work best near closures. The *semi-empirical mass formula* shows the same closures as peaks in its errors. Between them, nuclei are described by the *Collective model*. Magic neutron numbers shape the element abundances discussed in *r and s processes*, and the energies used in *Alpha decay*.
