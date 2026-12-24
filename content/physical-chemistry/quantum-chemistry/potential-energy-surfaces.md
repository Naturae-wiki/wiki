---
id: physical-chemistry/quantum-chemistry/potential-energy-surfaces
title: "Potential energy surfaces and reaction coordinates"
summary: "Minima, saddle points and reaction paths on the energy surface of the nuclei, and their link with structures and activation barriers."
prerequisites: [physical-chemistry/chemical-kinetics/arrhenius-equation, atomic-molecular-optical-physics/molecules/born-oppenheimer-approximation]
tags: [quantum-chemistry, potential-energy-surface, transition-state, reaction-coordinate, molecular-structure]
aliases: [superfici di energia potenziale, coordinata di reazione]
references:
  - title: "Potential energy surface"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Potential_energy_surface"
    license: "CC-BY-SA-4.0"
    note: "Minima as stable species, saddle points as transition states, Marcelin 1913, Eyring and Polanyi 1931 for H + H2, attractive and repulsive surfaces with K + Br2 and H + Cl2."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
What is a molecule, seen from its nuclei? It is a valley. The electrons create an energy landscape in which the nuclei move, and wherever the landscape has a hollow, the nuclei can stay together in a definite arrangement: a structure with bond lengths and angles. A chemical reaction is a journey from one valley to another. The easiest route goes over the lowest pass, and the height of the pass decides how hard the journey is.

This picture unites things that look separate. Molecular geometry, vibration frequencies, isomers, reaction energies and activation barriers are all features of one function, the energy of the molecule for every position of its nuclei. This page explains how to read them.

## The surface and its coordinates

In the [Born-Oppenheimer approximation](../../atomic-molecular-optical-physics/molecules/born-oppenheimer-approximation.md) the nuclei are held fixed, the electronic problem is solved, and the resulting energy, repulsion between nuclei included, is $U(\vec R)$. As a function of all nuclear positions it is the **potential energy surface** (PES) of that electronic state. Here it is written $V$ and given in $\mathrm{kJ/mol}$, with the zero placed at the separated reactants.

$N$ nuclei have $3N$ coordinates. Moving the whole molecule (three directions) or turning it (three angles) does not change its energy, so a non-linear molecule has

$$
3N-6
$$

internal coordinates that matter. At a linear arrangement there are only two rotations, and $3N-5$ vibrations. A diatomic molecule has one coordinate, and its surface is a curve. Water has three, benzene thirty. The word "surface" is borrowed from the case of two coordinates, the only one that can be drawn as a map.

The number of coordinates is also the practical difficulty. With only ten values for each, ethene ($N = 6$, twelve coordinates) would need $10^{12}$ separate electronic calculations. Nobody maps such a surface completely; one searches for its important points.

## Stationary points

Let $q_1,\dots,q_n$ be internal coordinates. The force along $q_i$ is $-\partial V/\partial q_i$. At a **stationary point** all these derivatives are zero. Close to it, with displacements $\Delta q_i$, the Taylor expansion begins with the second-order terms:

$$
V \approx V_0+\frac12\sum_{i,j}H_{ij}\,\Delta q_i\,\Delta q_j,\qquad H_{ij} = \frac{\partial^2V}{\partial q_i\,\partial q_j}
$$

The symmetric matrix $H$ is the **Hessian**. Its eigenvalues are the curvatures along independent directions, and their signs classify the point.

- **Minimum**: all curvatures positive. Every small displacement costs energy, so this is a structure in which the molecule can stay: a reactant, a product, an intermediate, a conformer. The lowest is the *global* minimum.
- **First-order saddle point**: exactly one negative curvature. The energy is a maximum along one direction and a minimum along all others, like a mountain pass. This is the **transition state** of an elementary step.
- **Higher-order saddle points**: two or more negative curvatures. A lower pass can as a rule be reached from such a point, so they are not taken as transition states.

The curvatures also give the vibrations. A positive curvature acts as a force constant $f$, with frequency $\nu = \frac1{2\pi}\sqrt{f/\mu}$ for the appropriate mass $\mu$. A negative one gives the square root of a negative number, an *imaginary frequency*. Programs of computational chemistry report it, and exactly one imaginary frequency is the signature by which a transition state is recognised.

## The reaction path

From the saddle point two valleys open. The path that descends along the steepest slope on each side, down to the two minima, is the **minimum energy path**. If the coordinates are first multiplied by the square roots of the masses, the path does not depend on the choice of coordinates and is called the *intrinsic reaction coordinate*. The distance along it, or any variable that grows steadily along it, serves as **reaction coordinate**. The familiar diagram of energy against reaction coordinate is a cut through the surface along this curved path.

The height of the pass above the reactant minimum is the **classical barrier** $V^\ddagger$. It is close to, but not the same as, the activation energy $E_a$ of the [Arrhenius equation](../chemical-kinetics/arrhenius-equation.md). $V^\ddagger$ is one number read from the surface. $E_a$ describes how a rate constant changes with temperature; it contains the thermal energy of the molecules, the *zero-point energies* of the vibrations, and any tunnelling. Differences of several $\mathrm{kJ/mol}$ are normal.

## Worked example: a hydrogen atom changes partner

The simplest exchange is $\mathrm{A + BC \rightarrow AB + C}$ with three hydrogen atoms. Henry Eyring and Michael Polanyi calculated a surface for it in 1931. If the atoms stay on a line, two distances, $x = r_\mathrm{AB}$ and $y = r_\mathrm{BC}$, describe everything.

The figure uses a formula of the type that grew out of their work. It combines the energy curves of the pairs AB, BC and AC, each built from the Morse curve of $\mathrm{H_2}$ (depth $4.75\unit{eV}$, minimum at $0.0741\unit{nm}$), and has one adjustable number. That number was chosen here to give a barrier of $40\unit{kJ/mol}$, near the results of accurate quantum calculations. The positions and curvatures below are results of the model.

![Left: contour map of the model energy of three hydrogen atoms in a line, with contours at 20, 40, 80, 160, 260 and 360 kJ/mol. Two valleys, one for each hydrogen molecule, are joined by the minimum energy path (dashed) over the saddle point (cross). Right: the energy along that path, with a maximum of 40 kJ/mol where the two distances are equal.](../../../figures/physical-chemistry/quantum-chemistry/hydrogen-exchange-energy-surface.svg)

**Valleys and plateau.** At the upper left $x$ is $0.074\unit{nm}$ and $y$ large: a molecule AB and a distant C. At the lower right the roles are exchanged, and this is where the reaction starts. The upper right corner rises towards a plateau of three separate atoms, at $4.75\unit{eV} = 458\unit{kJ/mol}$.

**The pass.** By symmetry it lies on the diagonal. The model puts it at $x = y = 0.093\unit{nm}$: both bonds are a quarter longer than in $\mathrm{H_2}$. The barrier is only $9\%$ of the energy needed to break the molecule first, because the new bond forms while the old one stretches. This is why reactions follow such concerted paths whenever they can.

**Curvatures at the pass.** Numerical derivatives give $\partial^2V/\partial x^2 = \partial^2V/\partial y^2 = 93\unit{N/m}$ and $\partial^2V/\partial x\,\partial y = 173\unit{N/m}$. For a symmetric matrix with equal diagonal elements the eigenvectors are the sum and the difference of the coordinates:

- $x$ and $y$ grow together: $93+173 = +266\unit{N/m}$. A valley, in which the complex vibrates.
- $x$ grows as $y$ shrinks: $93-173 = -80\unit{N/m}$. A hilltop: this is the motion that turns reactants into products.

One negative eigenvalue confirms a first-order saddle point.

**Frequencies.** In the first motion the central atom stands still and the outer ones move, $\omega^2 = 266/m$, with $m = 1.674\times10^{-27}\unit{kg}$ the mass of a hydrogen atom. This gives $\omega = 3.99\times10^{14}\unit{s^{-1}}$ or a wavenumber $\omega/2\pi c \approx 2100\unit{cm^{-1}}$, half that of $\mathrm{H_2}$ ($4401\unit{cm^{-1}}$). In the second the central atom moves against the outer two; the calculation gives $\omega^2 = 3\times(-80)/m$, an imaginary wavenumber of about $2000i\unit{cm^{-1}}$. The sharp, narrow barrier makes *tunnelling* of hydrogen likely.

**Units.** $\mathrm{N/m}$ divided by $\mathrm{kg}$ is $\mathrm{s^{-2}}$, as needed for $\omega^2$.

## The shape of the pass and the motion of the products

The map says more than the height. In an exothermic reaction the pass may lie early, while the reactants are still approaching, or late, when the products are already separating.

If the energy is released early (an *attractive* surface, as for $\mathrm{K + Br_2}$), the new bond forms with the energy still to be spent, and the product is born vibrating strongly. If it is released late (a *repulsive* surface, as for $\mathrm{H + Cl_2}$), the products are pushed apart and the energy goes mainly into their flight. By the same reasoning run backwards, vibration of the reactant helps to cross a late pass better than speed of approach does. A system that rushes into a curved valley does not follow the bottom of it: the minimum energy path is a feature of the map, not a trajectory.

## Limits and common mistakes

- **"Transition states can be isolated if one is quick."** There is no hollow at the pass. An *intermediate* is a minimum, even a shallow one; a transition state is not.
- **Taking the highest point of any guessed path for the barrier.** The pass is the *lowest* of the highest points of all possible paths. A guess gives an upper bound.
- **Confusing energy with Gibbs energy.** $V$ contains no entropy and does not depend on temperature. Rate theory adds both, as in *transition state theory*.
- **Expecting isotopes to change the surface.** Nuclear masses do not enter $V$. They change the vibrations and the motion on it, hence the *kinetic isotope effect*.
- **Forgetting the other surfaces.** Each electronic state has its own. Where two come close, the Born-Oppenheimer approximation fails and the system can hop between them; this is common in photochemistry.
- **Trusting the digits.** At $298\unit{K}$ an error of $5.7\unit{kJ/mol}$ in a barrier changes a computed rate by a factor of ten.

## Connections

The page takes the energy function provided by the [Born-Oppenheimer approximation](../../atomic-molecular-optical-physics/molecules/born-oppenheimer-approximation.md) and gives a microscopic meaning to the barrier in the [Arrhenius equation](../chemical-kinetics/arrhenius-equation.md). *Transition state theory* turns the properties of the saddle point into a rate constant. The energies themselves come from the *Hartree-Fock method* and *electron correlation methods*, and correlation matters particularly at the pass, where bonds are half broken. The same landscapes, with many shallow valleys, describe the *conformations of alkanes* and the folding of proteins.
