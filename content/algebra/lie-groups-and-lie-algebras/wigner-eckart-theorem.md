---
id: algebra/lie-groups-and-lie-algebras/wigner-eckart-theorem
title: Wigner-Eckart theorem
summary: Matrix elements of tensor operators factor into a reduced element and a Clebsch-Gordan coefficient.
prerequisites: [algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients]
tags: [tensor-operators, selection-rules, angular-momentum]
aliases: [teorema di Wigner-Eckart, operatori tensoriali sferici, elemento di matrice ridotto]
references:
  - title: "Wigner–Eckart theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Wigner%E2%80%93Eckart_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement in the 3j-symbol (Racah-Wigner) form, the existence of several conventions for the reduced matrix element, and the names of Eugene Wigner and Carl Eckart."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Wigner-Eckart theorem, named after the physicists Eugene Wigner and Carl Eckart, separates the geometry of rotations from the physics of an operator. Take any operator that has a definite behaviour under rotations, such as a position, a dipole moment or a quadrupole moment, and sandwich it between angular momentum states. The resulting table of numbers depends on the magnetic quantum numbers $m$, $m'$ and on the component $q$ of the operator, and in principle each entry is a separate integral. The theorem says that all of this dependence is fixed by symmetry alone, through a [Clebsch-Gordan coefficient](clebsch-gordan-coefficients.md), and that the dynamics enters through a single number per pair of multiplets, the *reduced matrix element*. The picture to keep in mind is a lamp shining in different directions: the brightness of the lamp is the reduced element, while the direction it is viewed from only changes a geometric factor that can be looked up in a table. The theorem yields selection rules, ratios of transition rates and the projection theorem with no detailed calculation.

## Spherical tensor operators

A spherical tensor operator of rank $k$ is a set of $2k+1$ operators $T^k_q$, $q=-k,\dots,k$, that transforms under rotations like the states $|k,q\rangle$: if $U(R)$ represents a rotation $R$, then $U T^k_q U^\dagger=\sum_{q'}T^k_{q'}D^{k}_{q'q}(R)$, with $D^k$ the rotation matrices of spin $k$. For infinitesimal rotations this is equivalent to commutation relations with the angular momentum operators,

$$
[J_z,T^k_q]=\hbar q\,T^k_q,\qquad [J_\pm,T^k_q]=\hbar\sqrt{(k\mp q)(k\pm q+1)}\;T^k_{q\pm1},
$$

which are the ladder relations of a spin-$k$ multiplet with the state replaced by the operator and the action replaced by a commutator. A scalar has $k=0$ and commutes with $\vec J$. The components of a vector $\vec V$ give a $k=1$ tensor with $T^1_{0}=V_z$ and $T^1_{\pm1}=\mp(V_x\pm\mathrm iV_y)/\sqrt2$. The five independent components of a symmetric traceless Cartesian tensor, such as a quadrupole moment, give $k=2$. A Cartesian tensor that is not of this form is first split into its irreducible pieces, exactly as a product of states is split by Clebsch-Gordan coefficients.

## Statement

For states $|\alpha jm\rangle$, where $\alpha$ collects all other quantum numbers (energy, radial quantum number, and so on), one has

$$
\langle\alpha'j'm'|T^k_q|\alpha jm\rangle=\langle j\,m;k\,q|j'm'\rangle\,\frac{\langle\alpha'j'\|T^k\|\alpha j\rangle}{\sqrt{2j'+1}} .
$$

The reduced matrix element $\langle\alpha'j'\|T^k\|\alpha j\rangle$ does not depend on $m$, $m'$ or $q$. In terms of Wigner $3j$ symbols the same formula reads $\langle\alpha'j'm'|T^k_q|\alpha jm\rangle=(-1)^{j'-m'}\begin{pmatrix}j'&k&j\\-m'&q&m\end{pmatrix}\langle\alpha'j'\|T^k\|\alpha j\rangle$; the two forms agree exactly, which is why the factor $1/\sqrt{2j'+1}$ is used here. Other books divide by $\sqrt{2j+1}$ of the initial state, or put no factor at all, so a reduced element taken from a table must always be used with the convention of that table. Because the Clebsch-Gordan factor vanishes outside its selection rules, the matrix element vanishes unless

- $m'=m+q$;
- $|j-k|\le j'\le j+k$, the triangle rule.

## Why it holds

The proof is the Clebsch-Gordan construction applied to the states $T^k_q|\alpha jm\rangle$. By the commutation relations, these $(2k+1)(2j+1)$ states transform under rotations exactly like the product states $|kq\rangle|jm\rangle$. So the combinations

$$
|\tau;JM\rangle=\sum_{q,m}\langle j\,m;k\,q|JM\rangle\,T^k_q|\alpha jm\rangle
$$

obey the ladder relations of a multiplet of angular momentum $J$ (they need not be normalised; $\tau$ is a label). Two facts finish the argument.

1. States of different $J$ or $M$ are orthogonal, since they are eigenvectors of the Hermitian operators $\vec J^{\,2}$ and $J_z$ with different eigenvalues. So $\langle\alpha'j'm'|\tau;JM\rangle=0$ unless $J=j'$ and $M=m'$.
2. The overlap does not depend on $M$. If $|a\rangle$ and $|b\rangle$ are two sets of states that both obey the ladder relations of the same $j$, then with $c=\hbar\sqrt{(j-m)(j+m+1)}$ one has $|a,m+1\rangle=J_+|a,m\rangle/c$, so $\langle a,m+1|b,m+1\rangle=\langle a,m|J_-J_+|b,m\rangle/c^2$. Since $J_-J_+=\vec J^{\,2}-J_z^2-\hbar J_z$ acts on both as $c^2$, the overlap at $m+1$ equals the overlap at $m$.

Hence $\langle\alpha'j'm'|\tau;JM\rangle=\delta_{Jj'}\delta_{Mm'}\,A$ with $A$ independent of $m'$. Inverting the Clebsch-Gordan expansion, using the orthogonality of the coefficients, expresses each $T^k_q|\alpha jm\rangle$ as a sum of $|\tau;JM\rangle$ weighted by $\langle j\,m;k\,q|JM\rangle$; projecting on $\langle\alpha'j'm'|$ gives the theorem, with the reduced element proportional to $A$.

## Worked example: the sublevels of a d → p transition

Electric dipole radiation is driven by the position operator, a vector ($k=1$). Consider a hydrogen-like transition from a $d$ level ($l=2$) to a $p$ level ($l'=1$), ignoring spin. The triangle rule allows it ($1\le 1\le 3$), and only components with $q=m'-m\in\{-1,0,1\}$ contribute. The rate of each line is proportional to the squared matrix element, so relative strengths are the squares $|\langle 2\,m;1\,q|1\,m'\rangle|^2$. Computing them gives

- from $m=\pm2$: one line, strength $\tfrac35$;
- from $m=\pm1$: two lines, $\tfrac{3}{10}$ each;
- from $m=0$: three lines, $\tfrac1{10}$, $\tfrac25$, $\tfrac1{10}$.

![Sublevels of a d level (l = 2) above a p level (l = 1), with the nine allowed dipole lines and their relative strengths from Clebsch-Gordan coefficients; Δm = 0 lines are solid, Δm = ±1 lines dashed](../../../figures/algebra/lie-groups-and-lie-algebras/wigner-eckart-d-to-p-strengths.svg)

The figure shows the nine lines. The striking result is in the totals: from every upper sublevel the strengths add up to $\tfrac35$, so all five $d$ sublevels decay at the same total rate and the lifetime does not depend on $m$, as rotational symmetry demands. Into every lower sublevel the strengths add up to $1$. Only one radial integral, hidden in the reduced element, is needed to get all nine absolute rates. As a cross-check, the explicit angular integrals $\int Y_{1m'}^*\,Y_{1q}\,Y_{2m}\,\dd\Omega$ were computed for all nine lines and divided by the corresponding Clebsch-Gordan coefficient: the ratio is the same number, $-1/\sqrt{2\pi}$, every time, which is the theorem at work.

## Second example: the projection theorem and the Landé factor

When $j'=j$ and the operator is a vector $\vec V$, the theorem compares $\vec V$ with $\vec J$ itself, which is also a vector with the same Clebsch-Gordan factor. Within one multiplet the two must therefore be proportional, and taking the scalar product with $\vec J$ fixes the constant:

$$
\langle\alpha jm'|\vec V|\alpha jm\rangle=\frac{\langle\vec J\cdot\vec V\rangle}{j(j+1)\hbar^2}\,\langle\alpha jm'|\vec J|\alpha jm\rangle .
$$

For an atom with orbital $L$ and spin $S$, the magnetic moment is proportional to $\vec L+2\vec S$ (taking the electron spin factor as $2$). Using $\vec L\cdot\vec J$ and $\vec S\cdot\vec J$ written through $\vec J^{\,2}$, $\vec L^{\,2}$, $\vec S^{\,2}$ gives the Landé factor

$$
g_J=1+\frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)} .
$$

For the $^2P_{3/2}$ level ($L=1$, $S=\tfrac12$, $J=\tfrac32$): $g_J=1+\frac{15/4+3/4-2}{15/2}=\tfrac43$; for $^2P_{1/2}$: $g_J=1+\frac{3/4+3/4-2}{3/2}=\tfrac23$. Restricting the matrix of $L_z+2S_z$ on the six states of $1\otimes\tfrac12$ to the states of definite $J$ gives the same two values. In a field $B$ the sublevels shift by $g_J\mu_B Bm_J$; with $\mu_B=5.788\times10^{-5}\unit{eV/T}$ and $B=1\unit{T}$, the $m_J=\tfrac32$ sublevel of $^2P_{3/2}$ moves by $\tfrac43\cdot\tfrac32\cdot5.788\times10^{-5}\unit{eV}\approx1.16\times10^{-4}\unit{eV}$.

## Checks

- **Dimensions.** Clebsch-Gordan coefficients are pure numbers, so the reduced element has the dimensions of the operator: a length for the position, an energy for a Hamiltonian term.
- **Scalar limit.** For $k=0$ the coefficient is $\langle j\,m;0\,0|j'm'\rangle=\delta_{jj'}\delta_{mm'}$: a rotationally invariant operator cannot change $j$ or $m$ and has the same value in every sublevel, which is the content of Schur's lemma.
- **Sum rule.** By orthogonality of the coefficients, $\sum_{q,m'}|\langle j\,m;k\,q|j'm'\rangle|^2=(2j'+1)/(2j+1)$ for every $m$; above, $3/5$. For a $p\to s$ transition ($j=1$, $j'=0$) the sum is $1/3$, carried by a single line from each of the three $p$ sublevels, each with $|\langle 1\,m;1\,{-m}|0\,0\rangle|^2=\tfrac13$: again all sublevels decay at the same rate.

## Common mistakes

- **Mixing conventions** for the reduced element: a value computed with $1/\sqrt{2j+1}$ and used with $1/\sqrt{2j'+1}$ is off by $\sqrt{(2j+1)/(2j'+1)}$.
- **Applying it to operators that are not irreducible tensors.** A product like $x^2$ must first be split into rank $0$ and rank $2$ parts.
- **Reading a nonzero Clebsch-Gordan factor as a nonzero element.** The reduced element can vanish for other reasons, for example parity: the dipole operator is odd, so it connects only states of opposite parity, which together with the triangle rule gives $\Delta l=\pm1$ for one electron.

## Connections

The theorem is built on [Clebsch-Gordan coefficients](clebsch-gordan-coefficients.md) and the representation theory of [SU(2)](su2-group.md), and it generalises to any compact group, with the group's own coupling coefficients and, where a representation occurs more than once in a product, one reduced element for each occurrence; for [SU(3)](su3-group.md) flavour it relates hadron masses and decay amplitudes within a multiplet. The projection theorem is the tool behind the Zeeman effect and the magnetic moments of atoms and nuclei, and the operator $\vec J\cdot\vec V$ used there is related to the [Casimir operators](casimir-operators.md) of the rotation group. Selection rules from this theorem decide which lines appear in the [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md) spectrum of hydrogen.
