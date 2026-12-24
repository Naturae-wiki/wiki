---
id: quantum-mechanics/approximation-methods/degenerate-perturbation-theory
title: Degenerate perturbation theory
summary: Perturbative treatment when levels are degenerate, requiring diagonalization of the perturbation within the subspace.
prerequisites:
  - quantum-mechanics/approximation-methods/time-independent-perturbation-theory
tags: [quantum-mechanics, perturbation-theory, degeneracy, level-splitting]
aliases: [teoria delle perturbazioni per livelli degeneri, teoria perturbativa degenere]
references:
  - title: Perturbation theory (quantum mechanics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Perturbation_theory_(quantum_mechanics)
    license: CC-BY-SA-4.0
    note: "Checked the diagonalization of V inside the degenerate subspace, the treatment of states outside it, and the need for the same method with nearly degenerate levels."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An energy level is degenerate when several independent states share it. This is common, because symmetric systems have many equivalent states. A small perturbation usually breaks the symmetry and splits the level into several nearby ones. The formulas of [time-independent perturbation theory](time-independent-perturbation-theory.md) fail here, since they divide by the energy difference between two states and that difference is now zero. The cure is short: before applying the perturbation, choose the right states inside the level. They are found by diagonalizing a small matrix.

## The idea in words

Think of a perfectly round bowl with a ball at the bottom of a circular groove. Every point of the groove has the same height, so the ball has no preferred place. Tilt the bowl by a tiny amount and the ball goes to one particular point. The tilt is small but its effect on the position is large, because nothing was opposing it.

A degenerate level is similar. Any combination of its states has the same energy, so the unperturbed problem does not tell us which combinations to use. The perturbation decides, however weak it is. As its strength goes to zero, the true states tend to definite combinations called **adapted** or "good" zeroth-order states. If we start from other combinations, the change of state is not small, and an expansion in small corrections makes no sense.

## Precise statement

Let $H = H_0+\lambda V$, where $\lambda$ is a dimensionless parameter that counts orders and $V$ is self-adjoint. Suppose that the unperturbed level $E^{(0)}$ has $g$ orthonormal states $|1\rangle,\dots,|g\rangle$, with $g>1$. They span the **degenerate subspace** $D$. All other unperturbed states $|k\rangle$ have energies $E_k^{(0)}\neq E^{(0)}$.

Form the $g\times g$ Hermitian matrix of the perturbation inside $D$,
$$
W_{ab} = \langle a|V|b\rangle,\qquad a,b = 1,\dots,g
$$
Then the first-order energy corrections are the eigenvalues of $W$. They are the $g$ solutions $E^{(1)}$ of the **secular equation**
$$
\det\big(W-E^{(1)}\,\mathbb 1\big) = 0
$$
The eigenvectors $c_a$ of $W$ give the adapted states $|\alpha\rangle = \sum_ac_a|a\rangle$. If the eigenvalues are all different, the degeneracy is completely removed, and the second-order correction of each new level is the usual sum, restricted to states outside $D$:
$$
E_\alpha^{(2)} = \sum_{k\notin D}\frac{|\langle k|V|\alpha\rangle|^2}{E^{(0)}-E_k^{(0)}}
$$

## Derivation

Take a perturbed state and let $\lambda\to0$. Its limit must be an eigenstate of $H_0$ with energy $E^{(0)}$, so it lies in $D$. Call it $|\alpha\rangle = \sum_bc_b|b\rangle$, with coefficients still unknown. Expand
$$
|\psi\rangle = |\alpha\rangle+\lambda|\alpha^{(1)}\rangle+\lambda^2|\alpha^{(2)}\rangle+\dots,\qquad E = E^{(0)}+\lambda E^{(1)}+\lambda^2E^{(2)}+\dots
$$
The terms of first order in $\lambda$ in $H|\psi\rangle = E|\psi\rangle$ are
$$
(H_0-E^{(0)})|\alpha^{(1)}\rangle = (E^{(1)}-V)|\alpha\rangle
$$
Apply the bra $\langle a|$ of a state in $D$. On the left, $\langle a|H_0 = E^{(0)}\langle a|$, so the result is zero. On the right we find
$$
\sum_{b=1}^gW_{ab}\,c_b = E^{(1)}c_a
$$
This is the eigenvalue equation of $W$. It has a nonzero solution only if the determinant above vanishes. In the non-degenerate case there was one equation, which fixed the energy. Here there are $g$ equations, and they fix the energies and the starting states together.

**Second order.** Applying $\langle k|$ with $k\notin D$ to the same equation gives $\langle k|\alpha^{(1)}\rangle = \langle k|V|\alpha\rangle/(E^{(0)}-E_k^{(0)})$, as before. The second-order terms are $(H_0-E^{(0)})|\alpha^{(2)}\rangle = (E^{(1)}-V)|\alpha^{(1)}\rangle+E^{(2)}|\alpha\rangle$. Apply $\langle\alpha|$. The left side vanishes. We choose $|\alpha^{(1)}\rangle$ orthogonal to $|\alpha\rangle$, as in the non-degenerate case, so $E^{(2)} = \langle\alpha|V|\alpha^{(1)}\rangle$. Now insert a complete set of states. Other adapted states $|\beta\rangle$ in $D$ do not contribute, because $\langle\alpha|V|\beta\rangle = 0$ after the diagonalization. This is what makes the dangerous denominators harmless: their numerators are zero too. Only states outside $D$ remain.

## A shortcut from symmetry

Often the matrix need not be diagonalized by hand. Suppose that an observable $A$ commutes with both $H_0$ and $V$, and choose states of $D$ with definite values of $A$: $A|a\rangle = a|a\rangle$ and $A|b\rangle = b|b\rangle$. Then
$$
0 = \langle a|(AV-VA)|b\rangle = (a-b)\langle a|V|b\rangle
$$
so $V$ has no matrix element between states with different values of $A$. If all the values are different, these states are already adapted, and the energy shifts are the plain averages $\langle a|V|a\rangle$.

## Worked example: an electron in a square box

An electron moves in a square of side $L = 1\unit{nm}$ with impenetrable walls. The wave function is a product of two one-dimensional well states, $\phi_p(x)\phi_q(y)$ with $\phi_p(x) = \sqrt{2/L}\sin(p\pi x/L)$, and the energy is $(p^2+q^2)E_1$, where $E_1 = \pi^2\hbar^2/2mL^2 = 0.3760\unit{eV}$. The state with $p = 1$, $q = 2$, written $|12\rangle$, and the state $|21\rangle$ both have energy $5E_1 = 1.880\unit{eV}$. No other state has this energy, so $g = 2$.

Add the perturbation
$$
V = v\Big(\frac xL-\frac12\Big)\Big(\frac yL-\frac12\Big)
$$
with $v$ an energy, which raises the potential near two opposite corners and lowers it near the other two.

**The matrix.** The one-dimensional integrals are $\langle1|\tfrac xL-\tfrac12|1\rangle = \langle2|\tfrac xL-\tfrac12|2\rangle = 0$ by symmetry about the centre, and $\langle1|\tfrac xL-\tfrac12|2\rangle = -16/9\pi^2 = -0.1801$. The integral over the square is a product of two of them:
$$
W = v\begin{pmatrix}0 & w\\ w & 0\end{pmatrix},\qquad w = \Big(\frac{16}{9\pi^2}\Big)^2 = 0.03245
$$

**The result.** The secular equation $(E^{(1)})^2 = (vw)^2$ gives $E^{(1)} = \pm vw$, with adapted states $|\pm\rangle = (|12\rangle\pm|21\rangle)/\sqrt2$. For $v = 1\unit{eV}$ the level splits into two, shifted by $\pm32.4\unit{meV}$. The second-order correction is $-0.41\unit{meV}$ for both states, so the predicted shifts are $+32.0$ and $-32.9\unit{meV}$. Diagonalizing the full Hamiltonian in $196$ box states gives $+32.0$ and $-32.9\unit{meV}$.

**The picture.** Using $\sin2u = 2\sin u\cos u$, the wave function of $|\pm\rangle$ is proportional to $\sin\frac{\pi x}L\sin\frac{\pi y}L\big(\cos\frac{\pi y}L\pm\cos\frac{\pi x}L\big)$. The state $|+\rangle$ vanishes on the line $x+y = L$ and is concentrated where $V>0$. The state $|-\rangle$ vanishes on $x = y$ and is concentrated where $V<0$.

![Left: a level of an electron in a square box, degenerate at zero perturbation strength v, splits linearly into a rising and a falling level; dashed first-order lines stay close to the solid diagonalization. Right: probability densities of the two adapted states, each with two maxima on one diagonal of the square and a dashed nodal line along the other](../../../figures/quantum-mechanics/approximation-methods/square-box-splitting.svg)

**The shortcut.** $H_0$ and $V$ are unchanged by exchanging $x$ and $y$. The exchange operator sends $|12\rangle$ to $|21\rangle$, so $|\pm\rangle$ have exchange values $\pm1$. They had to be the adapted states.

## A second example: hydrogen in an electric field

The $n=2$ level of hydrogen, with spin ignored, has four states: $2s$ and the three $2p$ states with magnetic quantum number $m_\ell = 0,\pm1$. A field $F$ along $z$ adds $V = eFz$. Since $V$ commutes with $L_z$ and is odd under reflection through the origin, its only nonzero element inside the level, with the usual choice of phases, is $\langle2s|V|2p,0\rangle = -3ea_0F$, where $a_0 = 0.0529\unit{nm}$ is the Bohr radius. The shifts are therefore $+3ea_0F$, $-3ea_0F$ and $0$ twice. In a field of $10^7\unit{V/m}$ they are $\pm1.59\unit{meV}$. The splitting is *linear* in the field, whereas a non-degenerate state with a definite parity shifts only in second order. This is the linear **Stark effect**.

## Checks

**Trace.** The sum of the first-order shifts equals the trace of $W$, which is the same in every basis. In both examples it is zero.

**Nearly degenerate levels.** Real levels may be separated by a small gap $\delta$. Diagonalizing the two-state matrix with diagonal energies $\pm\delta/2$ and coupling $W_{12}$ gives $\pm\sqrt{\delta^2/4+|W_{12}|^2}$. For $\delta\ll|W_{12}|$ this tends to $\pm|W_{12}|$, the degenerate result. For $\delta\gg|W_{12}|$ it tends to $\pm(\delta/2+|W_{12}|^2/\delta)$, the ordinary second-order shift. One formula joins the two regimes, and it shows that "degenerate" in practice means a gap small compared with the coupling.

## Common mistakes and limits

- **Using $\langle a|V|a\rangle$ with arbitrary states.** In the square box $\langle12|V|12\rangle = 0$ would suggest that nothing happens at first order.
- **Diagonalizing the whole of $V$.** Only the block inside the degenerate level matters at first order.
- **Including states of $D$ in the second-order sum.** They are excluded.
- **Assuming that every degeneracy is removed.** If $W$ has equal eigenvalues, as for the two hydrogen states with $m_\ell = \pm1$, those states remain degenerate at first order. The second-order formula above then has to be replaced by a matrix, $\sum_{k\notin D}\langle\alpha|V|k\rangle\langle k|V|\beta\rangle/(E^{(0)}-E_k^{(0)})$, diagonalized among the states that are still degenerate.
- **Ignoring nearby levels.** The hydrogen result holds when $3ea_0F$ is large compared with the [fine-structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md) splitting of the level, about $0.045\unit{meV}$, and small compared with the distance to the other levels.

## Connections

This page extends [time-independent perturbation theory](time-independent-perturbation-theory.md) and uses the [diagonalization](../../algebra/linear-algebra/diagonalization.md) of Hermitian matrices. The link between symmetry and the number of equal energies is the subject of *Degeneracy and symmetry*. The same small matrices describe the fine and hyperfine structure of atoms, the Zeeman effect, and the opening of energy gaps for electrons in a weak *periodic potential*.
