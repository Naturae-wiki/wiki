---
id: nuclear-physics/nuclear-force/three-nucleon-forces
title: Three-nucleon forces
summary: Interactions among three nucleons that cannot be reduced to pairwise forces, needed for accurate nuclear binding.
prerequisites: [nuclear-physics/nuclear-force/yukawa-potential]
tags: [nuclear-physics, three-nucleon-force, pion-exchange, delta-resonance, few-body-systems]
aliases: [forze a tre nucleoni, forza a tre corpi]
references:
  - title: Three-body forces and Efimov physics in nuclei and atoms
    author: S. Endo, E. Epelbaum, P. Naidon, Y. Nishida, K. Sekiguchi, Y. Takahashi
    url: https://arxiv.org/abs/2405.09807
    license: CC-BY-4.0
    note: Checked the Fujita-Miyazawa mechanism and its date, the underbinding of the three-nucleon nuclei with pair forces, and the role of three-nucleon forces in nuclei and neutron stars.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The force between two nucleons can be measured by scattering one from another. One might hope that a nucleus is then a problem of calculation only: add the force over all pairs and solve the equations of motion. When this is done for the simplest case, hydrogen-3, the nucleus comes out with too little binding. Something is missing that no experiment with two nucleons can show. It is an additional energy that exists only when three nucleons are close together, called a **three-nucleon force**.

## The idea in words

Electric charges obey superposition: the force between two of them is not changed by a third. Compound objects are different. Bring an atom near a charge and its electron cloud shifts. A second charge then interacts with an atom that the first one has already changed. The energy of the three is not the sum of the energies of the pairs.

A nucleon is also compound. It is made of quarks and can be excited. The lowest excitation is the **delta** ($\Delta$), a state of spin $\tfrac32$ and isospin $\tfrac32$, about $293\unit{MeV}$ heavier than the nucleon. When a nucleon receives a pion from one neighbour, it may become a $\Delta$ for a very short time, and return to its normal state by sending a pion to another neighbour. If we describe the nucleus with nucleons only, and leave the $\Delta$ out of the list of particles, its effect remains as an energy that depends on three nucleons at once.

So a three-nucleon force is not a new fundamental interaction. It is the price of treating a structured object as a point.

## Precise statement

For $A$ nucleons with kinetic energies $T_i$, the Hamiltonian is

$$
H=\sum_iT_i+\sum_{i<j}V_{ij}+\sum_{i<j<k}V_{ijk}+\dots
$$

The pair potential $V_{ij}$ is fixed by the [scattering of two nucleons](nucleon-nucleon-scattering.md) and by the [deuteron](deuteron.md). The three-nucleon potential $V_{ijk}$, also an energy, is what is left of the interaction of three nucleons after the three pair energies have been subtracted. By this definition it vanishes when any one of the three is taken far away. The dots stand for forces among four or more nucleons, which are expected to be weaker still.

## A classical model

Place a neutral atom of polarizability $\alpha$ in the field of two fixed charges, which produce the fields $\vec E_1$ and $\vec E_3$ at its position. The induced dipole is $\alpha(\vec E_1+\vec E_3)$, and the energy of the atom is

$$
U=-\tfrac12\alpha\,|\vec E_1+\vec E_3|^2=-\tfrac12\alpha E_1^2-\tfrac12\alpha E_3^2-\alpha\,\vec E_1\cdot\vec E_3 .
$$

The first two terms are pair energies: each involves one charge and the atom. The last involves all three objects and vanishes if either charge is removed. It is a three-body energy. It also depends on the shape of the triangle, through the angle between the two fields. The nuclear case has both features.

## Derivation: two pions and a delta

This process was proposed by Jun-ichi Fujita and Hironari Miyazawa in 1957. The page on the [Yukawa potential](yukawa-potential.md) gives the one-pion exchange between nucleons 1 and 2, which we write as

$$
V_\pi=\frac{f^2mc^2}{3}\,(\vec\tau_1\cdot\vec\tau_2)\,X_{12},\qquad
X_{12}=\left[\vec\sigma_1\cdot\vec\sigma_2+S_{12}\left(1+\frac3x+\frac3{x^2}\right)\right]\frac{e^{-x}}x ,
$$

with $x=r_{12}\,mc/\hbar$, $m$ the average pion mass ($138\unit{MeV}/c^2$), $f^2\approx0.075$, $\vec\sigma$ and $\vec\tau$ the Pauli operators of spin and isospin, and $S_{12}$ the tensor operator.

**Step 1: isolate nucleon 2.** The operator $X_{12}$ is linear in $\vec\sigma_2$, so $X_{12}=\vec a\cdot\vec\sigma_2$, where $\vec a$ contains only nucleon 1 and the distance. Likewise $X_{23}=\vec b\cdot\vec\sigma_2$, where $\vec b$ contains only nucleon 3.

**Step 2: allow the excitation.** To turn nucleon 2 into a $\Delta$, replace $\vec\sigma_2$ by a *transition spin* $\vec S^\dagger$, which takes spin $\tfrac12$ to spin $\tfrac32$; $\vec S$ brings it back. Do the same with the isospin, and replace $f^2$ by $ff_\Delta$, where $f_\Delta^2\approx0.30$ is known from the scattering of pions on nucleons.

**Step 3: second-order energy.** The intermediate state lies higher by $\Delta E=293\unit{MeV}$. Neglecting the motion of the particles during the process, second-order perturbation theory gives minus the product of the two amplitudes, divided by $\Delta E$, summed over the two orders (pion from 1 first, or from 3 first).

**Step 4: remove the delta.** The product of transition spins is the projector onto spin $\tfrac32$, that is $S_iS_j^\dagger=\delta_{ij}-\tfrac13\sigma_i\sigma_j$. For the order "1 first" this gives

$$
(\vec b\cdot\vec S)(\vec a\cdot\vec S^\dagger)=\vec a\cdot\vec b-\tfrac13X_{23}X_{12}=\tfrac13\{X_{12},X_{23}\}+\tfrac16[X_{12},X_{23}],
$$

because $\vec a\cdot\vec b=\tfrac12\{X_{12},X_{23}\}$, where $\{A,B\}=AB+BA$ and $[A,B]=AB-BA$. The isospin factor has the same form, with $\vec\tau_1\cdot\vec\tau_2$ and $\vec\tau_2\cdot\vec\tau_3$ in place of $X_{12}$ and $X_{23}$. In the other order both commutators change sign, so the mixed products cancel in the sum:

$$
V_{123}=A_{2\pi}\left(\{X_{12},X_{23}\}\{\vec\tau_1\cdot\vec\tau_2,\vec\tau_2\cdot\vec\tau_3\}+\tfrac14[X_{12},X_{23}][\vec\tau_1\cdot\vec\tau_2,\vec\tau_2\cdot\vec\tau_3]\right)+\text{cyclic},
$$

$$
A_{2\pi}=-\frac29\cdot\frac{f^2mc^2}{3}\cdot\frac{f_\Delta^2mc^2}{3}\cdot\frac1{\Delta E}.
$$

"Cyclic" stands for the two terms in which nucleon 3 or nucleon 1 is the one excited. The factor $\tfrac14$ is a direct consequence of the spin and isospin $\tfrac32$ of the $\Delta$.

## Worked example: strength and shape

**Strength.** $f^2mc^2/3=3.45\unit{MeV}$ and $f_\Delta^2mc^2/3=13.8\unit{MeV}$, so

$$
A_{2\pi}=-\frac29\times\frac{3.45\times13.8}{293}\unit{MeV}=-0.036\unit{MeV}.
$$

A widely used force, *Urbana IX*, has the same operators with a strength *fitted* to nuclear data: $-0.029\unit{MeV}$. The estimate has the right sign and size.

**Shape.** The number is small, but the operators are large at short distance. Put the three nucleons at the corners of an isosceles triangle with two sides of $1.5\unit{fm}$, in the spin and isospin state that hydrogen-3 has when all orbital motion is in S waves. Because the point-particle formula grows too fast at small distance, the functions of $x$ are multiplied by the usual cutoff $1-e^{-cr^2}$, with $c=2.1\unit{fm^{-2}}$ (twice in the tensor term). The matrix element, computed numerically, is $-2.3\unit{MeV}$ for the equilateral triangle and $+7.1\unit{MeV}$ for three nucleons in line. For comparison, one-pion exchange between the three pairs gives $-10.3\unit{MeV}$ in the equilateral case. With sides of $2\unit{fm}$ the three-nucleon energy falls to $-0.33\unit{MeV}$.

![Left: nucleon 1 sends a pion to nucleon 2, which becomes a delta and returns to a nucleon by sending a pion to nucleon 3. Right: the resulting energy for two sides of 1.5 fm against the angle between them. It is attractive for compact triangles, including the equilateral one, changes sign near 117 degrees and is repulsive for three nucleons in line](../../../figures/nuclear-physics/nuclear-force/fujita-miyazawa-and-triangle-energy.svg)

## Evidence: hydrogen-3 and helium-4

For three and four nucleons the Schrödinger equation can be solved numerically with very small errors, so a disagreement with experiment points to the forces. Here are results with the pair potential AV18, which reproduces the scattering data:

| Binding energy | AV18 alone | AV18 with Urbana IX | measured |
|---|---|---|---|
| hydrogen-3 | $7.63\unit{MeV}$ | $8.48\unit{MeV}$ | $8.48\unit{MeV}$ |
| helium-4 | $24.25\unit{MeV}$ | $28.50\unit{MeV}$ | $28.30\unit{MeV}$ |

The missing energy is $0.85\unit{MeV}$ in hydrogen-3 and $4.05\unit{MeV}$ in helium-4. The increase is reasonable: three nucleons form one triple, four nucleons form $4\cdot3\cdot2/6=4$, and helium-4 is more compact. The hydrogen value was used in the fit, but helium-4 is a prediction, and most of its deficit disappears.

![Calculated binding energy of helium-4 against that of hydrogen-3. Open circles, pair forces only, lie on a dashed straight line well below the measured point, the star. Filled squares, with a three-nucleon force adjusted to hydrogen-3, lie close to the star](../../../figures/nuclear-physics/nuclear-force/tjon-line.svg)

All calculations lie near one line, the *Tjon line*. Pair forces that agree equally well with scattering data give different binding energies, but once the three-nucleon force is adjusted to hydrogen-3, helium-4 comes out nearly right with any of them.

## Checks

- **Dimensions.** The $X_{ij}$ are pure numbers. $A_{2\pi}$ is an energy squared divided by an energy.
- **Removing a nucleon.** If nucleon 3 goes to infinity, $X_{23}$ and $X_{31}$ vanish exponentially. Every term contains at least one of them, so $V_{123}\to0$.
- **Rigid nucleons.** If $\Delta E\to\infty$ the nucleon cannot be excited and $A_{2\pi}\to0$, like an atom with $\alpha=0$.
- **Size.** In helium-4 with these forces the three-nucleon energy averages $-5.9\unit{MeV}$ against $-135.8\unit{MeV}$ for the pairs, only $4\%$. It matters because binding is the small difference between large kinetic and potential energies.

## Common mistakes and limits

- **Calling any effect in a three-body system a three-body force.** Three particles with pair forces alone already move in a complicated way. The term is reserved for an energy that is not a sum over pairs.
- **Thinking it always attracts.** The two-pion part does in light nuclei. At high density a short-range repulsive part, included in Urbana IX, becomes important; without it nuclear matter would be too dense.
- **Regarding $V_{ijk}$ as measurable by itself.** Pair potentials with identical scattering predictions may differ in ways that only a third nucleon reveals. The three-nucleon force always belongs to a chosen pair force.
- **Trusting the $\Delta$ estimate in detail.** It neglects the kinetic energy in the intermediate state and other ways of scattering a pion. The modern approach, *chiral effective field theory*, derives two-, three- and four-nucleon forces together, in order of decreasing importance.

## Connections

The page builds on the pion exchange of the [Yukawa potential](yukawa-potential.md). In heavier nuclei, three-nucleon forces help to decide how many neutrons an isotope can hold, and their repulsion at high density helps neutron stars to support masses of about two solar masses. The smooth average of all these effects is contained in the coefficients of the *semi-empirical mass formula*.
