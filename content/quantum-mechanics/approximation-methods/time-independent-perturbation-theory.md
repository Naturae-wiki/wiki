---
id: quantum-mechanics/approximation-methods/time-independent-perturbation-theory
title: Time-independent perturbation theory
summary: Series corrections to energies and states of a Hamiltonian that is a small perturbation of a solvable one.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/schrodinger-equation
tags: [quantum-mechanics, perturbation-theory, approximation-methods, energy-levels]
aliases: [teoria delle perturbazioni indipendenti dal tempo, teoria perturbativa stazionaria]
references:
  - title: Perturbation theory (quantum mechanics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Perturbation_theory_(quantum_mechanics)
    license: CC-BY-SA-4.0
    note: "Checked in words the first-order energy shift and state mixing, the validity condition on matrix elements, and that the series is usually asymptotic. Formulas were derived here."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Few Hamiltonians have energies that can be written down exactly. Many real ones, however, differ only a little from one that does: an atom in a weak electric field, a vibrating molecule whose spring is not quite linear. Perturbation theory starts from the solved problem and computes the effect of the small difference as a series of corrections. This page treats a constant perturbation acting on an energy level that belongs to a single state. Levels shared by several states need the extra step described in *Degenerate perturbation theory*.

## The idea in words

Suppose that every energy and stationary state of a system is known, and that a weak extra interaction is switched on. Two things happen.

First, the energy changes even if the state does not, because the extra interaction has some average value in that state. This average is the first-order correction to the energy.

Second, the state itself adjusts. It acquires small admixtures of the other stationary states. An admixture is large when the interaction connects the two states strongly and small when their energies are far apart. The adjustment changes the energy again, by an amount of second order in the interaction. A useful picture is a spring: a constant force displaces it in proportion to the force, and the energy gained is proportional to the square of the force.

## Precise statement

Let the Hamiltonian be
$$
H = H_0+\lambda V
$$
Here $H_0$ is the unperturbed Hamiltonian, $V$ is a self-adjoint operator called the **perturbation**, in joules, and $\lambda$ is a dimensionless number that counts orders and is set to $1$ at the end. The solutions of the unperturbed problem are known:
$$
H_0|n\rangle = E_n^{(0)}|n\rangle,\qquad \langle m|n\rangle = \delta_{mn}
$$
We assume that the level $E_n^{(0)}$ is discrete and **non-degenerate**, meaning that $|n\rangle$ is the only state with that energy. Write $V_{kn} = \langle k|V|n\rangle$ for the matrix elements. Then, with $\lambda = 1$,
$$
E_n = E_n^{(0)}+V_{nn}+\sum_{k\neq n}\frac{|V_{kn}|^2}{E_n^{(0)}-E_k^{(0)}}+\dots
$$
$$
|\psi_n\rangle = |n\rangle+\sum_{k\neq n}\frac{V_{kn}}{E_n^{(0)}-E_k^{(0)}}\,|k\rangle+\dots
$$
If $H_0$ also has a continuous spectrum, an integral over it is added to the sums.

## Derivation

Look for solutions of the stationary [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md) $H|\psi_n\rangle = E_n|\psi_n\rangle$ as power series in $\lambda$:
$$
E_n = E_n^{(0)}+\lambda E_n^{(1)}+\lambda^2E_n^{(2)}+\dots,\qquad |\psi_n\rangle = |n\rangle+\lambda|n^{(1)}\rangle+\lambda^2|n^{(2)}\rangle+\dots
$$
The length of $|\psi_n\rangle$ is free, so we fix it by the convenient choice $\langle n|\psi_n\rangle = 1$. Every correction is then orthogonal to $|n\rangle$. The ket can be normalized at the end.

Substitute the series and collect equal powers of $\lambda$. Order zero is the unperturbed equation. The next two orders give
$$
(H_0-E_n^{(0)})|n^{(1)}\rangle = (E_n^{(1)}-V)|n\rangle
$$
$$
(H_0-E_n^{(0)})|n^{(2)}\rangle = (E_n^{(1)}-V)|n^{(1)}\rangle+E_n^{(2)}|n\rangle
$$

**First-order energy.** Apply $\langle n|$ to the first equation. Since $\langle n|H_0 = E_n^{(0)}\langle n|$, the left side vanishes, and what remains is $E_n^{(1)} = \langle n|V|n\rangle = V_{nn}$.

**First-order state.** Apply $\langle k|$ with $k\neq n$ to the same equation. The left side becomes $(E_k^{(0)}-E_n^{(0)})\langle k|n^{(1)}\rangle$ and the right side $-V_{kn}$, because $\langle k|n\rangle = 0$. The level is non-degenerate, so we may divide:
$$
\langle k|n^{(1)}\rangle = \frac{V_{kn}}{E_n^{(0)}-E_k^{(0)}}
$$
These are the components of $|n^{(1)}\rangle$ in the unperturbed basis; the component along $|n\rangle$ is zero by our choice.

**Second-order energy.** Apply $\langle n|$ to the second equation. The left side vanishes again, and $\langle n|n^{(1)}\rangle = 0$, so $E_n^{(2)} = \langle n|V|n^{(1)}\rangle$. Inserting the components and using $V_{nk} = V_{kn}^*$ gives the sum of $|V_{kn}|^2/(E_n^{(0)}-E_k^{(0)})$.

Knowing the state to first order was enough to find the energy to second order.

Each term of the sum has a clear sign. States above $E_n^{(0)}$ push the level down and states below push it up: two coupled levels **repel** each other. For the ground state all other levels lie above, so its second-order correction is never positive.

## Worked example: an electron in a well with an electric field

An electron of mass $m$ and charge $-e$ is confined between walls at $x=0$ and $x=L = 1\unit{nm}$. Without a field the states are $\phi_n(x) = \sqrt{2/L}\,\sin(n\pi x/L)$ with $E_n^{(0)} = n^2E_1^{(0)}$ and $E_1^{(0)} = \pi^2\hbar^2/2mL^2 = 0.3760\unit{eV}$. A uniform electric field $F$ along $x$ adds the potential energy
$$
V = eF\Big(x-\frac L2\Big)
$$
measured from the centre of the well.

**Matrix elements.** The product $2\sin(k\pi x/L)\sin(n\pi x/L)$ is a difference of two cosines. Integrating by parts gives
$$
V_{kn} = -\frac{8kn}{\pi^2(k^2-n^2)^2}\,eFL\quad(k+n\text{ odd}),\qquad V_{kn} = 0\quad(k+n\text{ even})
$$
In particular $V_{nn} = 0$: the electron is as likely to be on one side as on the other, so the first-order shift vanishes.

**Second order.** For the ground state every even $k$ contributes, but the term $k=2$ gives $99.9\%$ of the sum. With $V_{21} = -0.1801\,eFL$ and $E_1^{(0)}-E_2^{(0)} = -3E_1^{(0)}$,
$$
E_1^{(2)} = -0.01083\,\frac{(eFL)^2}{E_1^{(0)}}
$$
Take a very strong field, $F = 5\times10^8\unit{V/m}$, for which $eFL = 0.5\unit{eV}$. The shift is $-7.20\unit{meV}$. Diagonalizing the Hamiltonian numerically in a basis of $60$ well states gives $-7.18\unit{meV}$.

**The state.** The admixture of $\phi_2$ is $V_{21}/(E_1^{(0)}-E_2^{(0)}) = (-0.0901\unit{eV})/(-1.128\unit{eV}) = 0.080$. It is positive and $\phi_2$ is positive in the left half, so the density moves to the left, towards lower potential energy. The mean position shifts by $-0.029\unit{nm}$, both in first order and numerically.

![Left: energy shifts of the two lowest levels of an electron in a 1 nm well against field strength. The ground level goes down and the second level goes up; second-order curves (dashed) follow the diagonalization (solid) up to about 1 eV and then overshoot. Right: ground-state density at eFL = 2 eV, displaced to the left with respect to the symmetric density without field](../../../figures/quantum-mechanics/approximation-methods/well-in-electric-field.svg)

The second level rises instead, by $+0.00323\,(eFL)^2/E_1^{(0)}$, because the ground level below pushes it up more than the levels above push it down.

## Checks

**Dimensions.** $V_{kn}$ is an energy, so $|V_{kn}|^2$ divided by an energy difference is an energy, and the admixture is a pure number.

**A solvable case.** Take two states with gap $\Delta = E_2^{(0)}-E_1^{(0)}>0$, $V_{11} = V_{22} = 0$ and coupling $V_{21} = W$. The lower eigenvalue of the $2\times2$ matrix is
$$
E = \frac{E_1^{(0)}+E_2^{(0)}}2-\sqrt{\frac{\Delta^2}4+|W|^2} = E_1^{(0)}-\frac{|W|^2}{\Delta}+\frac{|W|^4}{\Delta^3}-\dots
$$
The second-order term agrees with the general formula. The next one shows that the error is relatively of order $|W|^2/\Delta^2$, which is why the dashed curve in the figure goes too low at strong field.

**Shifting the origin.** With $V = eFx$ the first-order energy would be $eFL/2$ for every level and nothing else would change. This is a constant added to $H$, and it has no physical effect.

## Common mistakes and limits

- **Asking only that $V$ be small.** Small compared with what? The admixtures must be small: $|V_{kn}|\ll|E_n^{(0)}-E_k^{(0)}|$. A weak perturbation between two very close levels can mix them completely.
- **Using these formulas on a degenerate level.** The denominators vanish. The unperturbed states must first be chosen correctly inside the degenerate level.
- **Reversing the denominator.** It is the energy of the level being corrected minus the energy of the other. For the ground state it is negative.
- **Forgetting the continuum or the higher levels.** The first admixture is not always dominant as it is here; the sum runs over all states.
- **Assuming that the series converges.** Often it does not. For a harmonic oscillator with an added $x^4$ term the coefficients grow so fast that the series diverges for every strength. The first terms are still an excellent approximation, in the sense of [asymptotic expansions](../../analysis/variational-and-asymptotic-methods/asymptotic-expansions.md): one stops before the terms begin to grow.
- **Expecting to see everything.** A state that is not a power series in $\lambda$, for instance a bound state that does not exist at $\lambda = 0$, is missed at every order.

## Connections

The method uses only the stationary [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md) and the expansion in a complete basis, written in [Dirac notation](../postulates-and-formalism/dirac-notation.md). *Degenerate perturbation theory* removes the restriction to single states. The *Variational method* gives an upper bound on the ground energy without needing a small parameter. When the perturbation changes with time, levels no longer simply shift and the system can jump between them, as described in *Time-dependent perturbation theory*. A classic use is the [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md) of hydrogen, where the small terms come from relativity and spin.
