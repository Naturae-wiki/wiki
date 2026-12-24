---
id: quantum-field-theory/interactions/interaction-picture-in-qft
title: Interaction picture in field theory
summary: Time evolution of interacting fields written in terms of free fields and a time-ordered exponential of the interaction.
prerequisites: [quantum-field-theory/canonical-quantization/feynman-propagator]
tags: [quantum-field-theory, interactions, interaction-picture, dyson-series, perturbation-theory]
aliases: [rappresentazione di interazione, rappresentazione di Dirac, serie di Dyson]
references:
  - title: Dyson series
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Dyson_series
    license: CC-BY-SA-4.0
    note: "Iteration of the integral equation, time ordering and equal sub-regions of the integral, the series as an asymptotic expansion."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [free scalar field](../canonical-quantization/free-scalar-field.md) can be solved exactly because its modes never influence each other. Add a term such as $\phi^4$ to the Lagrangian and the modes are coupled: the field equation becomes nonlinear, and no exact solution is known in four dimensions. If the coupling is weak, however, the field does over short times almost what a free field would do. The **interaction picture** makes this usable. It lets the operators move exactly as free fields, whose mode expansion we know, and puts the whole effect of the interaction into a separate operator $U$, which is then expanded in powers of the coupling. A useful image is a clock carried on a moving train: one first subtracts the known motion of the train, and only the small irregularities of the clock remain to be studied.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used throughout.

## Setting

The running example is **$\phi^4$ theory**,

$$
\mathcal L = \tfrac12\,\partial_\mu\phi\,\partial^\mu\phi - \tfrac12m^2\phi^2 - \frac{\lambda}{4!}\phi^4 ,
$$

where the coupling $\lambda \ge 0$ is a pure number and the $4! = 24$ is a convention that simplifies later formulas. The interaction contains no time derivatives, so the conjugate momentum is still $\pi = \partial_t\phi$, and the Hamiltonian is

$$
H = H_0 + H_\text{int}, \qquad H_\text{int} = \int\dd^3x\,\frac{\lambda}{4!}\,\phi^4 ,
$$

with $H_0$ the free Hamiltonian. The sign is opposite to that in $\mathcal L$. For $\lambda \ge 0$ the energy density is positive.

Let $\phi(t, \vec x) = e^{iH(t-t_0)}\phi(t_0, \vec x)e^{-iH(t-t_0)}$ be the Heisenberg field of the full theory, and $t_0$ a reference time. The **interaction-picture field** starts from the same operator at $t_0$ but evolves with $H_0$ alone:

$$
\phi_\text{I}(t, \vec x) = e^{iH_0(t-t_0)}\,\phi(t_0, \vec x)\,e^{-iH_0(t-t_0)} .
$$

At $t_0$ the field and its momentum obey the canonical commutation relations, whatever the interaction. So $\phi_\text{I}$ is precisely a free field: it obeys the Klein–Gordon equation and has the mode expansion with $a_{\vec p}$ and $a_{\vec p}^\dagger$.

## Statement

The two fields are connected by the unitary operator $U(t, t_0) = e^{iH_0(t-t_0)}e^{-iH(t-t_0)}$:

$$
\phi(t, \vec x) = U^\dagger(t, t_0)\,\phi_\text{I}(t, \vec x)\,U(t, t_0) .
$$

The evolution operator between any two times is $U(t, t') = U(t, t_0)\,U^\dagger(t', t_0)$, so that $U(t_1, t_2)U(t_2, t_3) = U(t_1, t_3)$. For $t > t'$ it is the **time-ordered exponential**, or **Dyson series**,

$$
U(t, t') = T\exp\left[-i\int_{t'}^t\dd t_1\,H_\text{I}(t_1)\right], \qquad H_\text{I}(t) = \int\dd^3x\,\frac{\lambda}{4!}\,\phi_\text{I}^4(t, \vec x) .
$$

The symbol $T$ orders the operators in each term of the expansion with later times to the left, as in the [Feynman propagator](../canonical-quantization/feynman-propagator.md). Correlation functions in the true ground state $|\Omega\rangle$ of $H$ follow from the free vacuum $|0\rangle$:

$$
\langle\Omega|T\,\phi(x)\phi(y)|\Omega\rangle = \lim_{\mathcal T\to\infty(1-i\epsilon)}\frac{\langle0|T\,\phi_\text{I}(x)\phi_\text{I}(y)\exp\left[-i\int_{-\mathcal T}^{\mathcal T}\dd t\,H_\text{I}(t)\right]|0\rangle}{\langle0|T\exp\left[-i\int_{-\mathcal T}^{\mathcal T}\dd t\,H_\text{I}(t)\right]|0\rangle} .
$$

This is the **Gell-Mann–Low formula**. Its right side contains only free fields. The same formula holds with more fields inserted.

## Derivation

**Equation of motion.** Differentiate $U(t, t_0)$. Since $H_0$ commutes with $e^{iH_0(t-t_0)}$,

$$
i\,\frac{\partial U}{\partial t} = e^{iH_0(t-t_0)}(H - H_0)\,e^{-iH(t-t_0)} = e^{iH_0(t-t_0)}H_\text{int}\,e^{-iH_0(t-t_0)}\,U = H_\text{I}(t)\,U .
$$

The operator $U(t, t')$ obeys the same equation in $t$, because the factor $U^\dagger(t', t_0)$ does not depend on $t$.

The free Hamiltonian has cancelled, and $H_\text{I}$ is $H_\text{int}$ written with $\phi_\text{I}$, because $e^{iH_0t}\phi^4e^{-iH_0t} = (e^{iH_0t}\phi e^{-iH_0t})^4$.

**Iteration.** With $U(t', t') = 1$, integration gives $U(t, t') = 1 - i\int_{t'}^t\dd t_1\,H_\text{I}(t_1)U(t_1, t')$. Substituting this equation into its own right side repeatedly produces

$$
U(t, t') = 1 - i\int_{t'}^t\dd t_1H_\text{I}(t_1) + (-i)^2\int_{t'}^t\dd t_1\int_{t'}^{t_1}\dd t_2\,H_\text{I}(t_1)H_\text{I}(t_2) + \cdots
$$

In each term the later operator stands on the left automatically.

**Why the factorials.** The second-order integral covers the triangle $t_1 > t_2$. Exchanging the names of the variables shows that the integral of $H_\text{I}(t_2)H_\text{I}(t_1)$ over the other triangle, $t_2 > t_1$, is equal. The time-ordered product equals the first integrand on one triangle and the second on the other, so its integral over the whole square is twice what we need. At order $n$ there are $n!$ orderings of the times, all equal, hence

$$
U(t, t') = \sum_{n=0}^\infty\frac{(-i)^n}{n!}\int_{t'}^t\dd t_1\cdots\int_{t'}^t\dd t_n\;T\,H_\text{I}(t_1)\cdots H_\text{I}(t_n) ,
$$

which is what the time-ordered exponential means.

![Left: the square of times t₁ and t₂; time ordering gives the two triangles equal integrals, which explains the factor 1/2!. Right: probability that the vacuum of a single mode with a quartic interaction contains two quanta after a given time, exact (solid) and from the Dyson series to first order (dashed) and to second order (dotted)](../../../figures/quantum-field-theory/interactions/dyson-series-orders.svg)

**The true vacuum.** Choose the constant in $H_0$ so that $H_0|0\rangle = 0$. Let $E_\Omega$ be the lowest eigenvalue of $H$, and expand $|0\rangle$ in eigenstates $|n\rangle$ of $H$, with energies $E_n$:

$$
e^{-iH\mathcal T}|0\rangle = e^{-iE_\Omega\mathcal T}|\Omega\rangle\langle\Omega|0\rangle + \sum_{n\neq\Omega}e^{-iE_n\mathcal T}|n\rangle\langle n|0\rangle .
$$

If $\mathcal T$ has a small negative imaginary part, each term is damped at a rate that grows with its energy, and for $\mathcal T\to\infty$ only the ground state remains, provided $\langle\Omega|0\rangle \ne 0$. Because $H_0|0\rangle = 0$, the left side with $\mathcal T$ replaced by $t_0 + \mathcal T$ is $U(t_0, -\mathcal T)|0\rangle$. So $|\Omega\rangle$ is proportional to $U(t_0, -\mathcal T)|0\rangle$, and likewise $\langle\Omega|$ to $\langle0|U(\mathcal T, t_0)$. For $x^0 > y^0$, inserting these and $\phi = U^\dagger\phi_\text{I}U$, and combining the operators $U$ that stand next to each other, gives in the numerator

$$
\langle0|U(\mathcal T, x^0)\,\phi_\text{I}(x)\,U(x^0, y^0)\,\phi_\text{I}(y)\,U(y^0, -\mathcal T)|0\rangle .
$$

All operators are already in time order, so they can be collected under one $T$. The unknown proportionality constants cancel when we divide by $\langle\Omega|\Omega\rangle = 1$ written in the same way, which is the denominator.

## Worked example: the zero mode in a box

Put the field in a cube of side $L$ and keep only the mode $\vec p = 0$, so that $\phi = q/L^{3/2}$ is uniform. This truncation is a toy model, but it can be solved numerically. The Hamiltonian becomes

$$
H = \tfrac12\pi_q^2 + \tfrac12m^2q^2 + \frac{g}{4!}\,q^4, \qquad g = \frac{\lambda}{L^3} .
$$

Take $\lambda = 0.4$ and $L = 1/m$, so $g = 0.4\,m^3$. For a field with $m = 135.0\unit{MeV}$ this is a box of $1.46\unit{fm}$.

**Pair creation.** The free vacuum is not an eigenstate of $H$. Writing $q = (b + b^\dagger)/\sqrt{2m}$ with $[b, b^\dagger] = 1$, one finds $\langle2|q^4|0\rangle = 3\sqrt2/(2m^2)$, and therefore $\langle2|H_\text{int}|0\rangle = \sqrt2\,g/(16m^2) = 0.0354\,m$. In the interaction picture this element carries the phase $e^{2imt}$, and the first-order amplitude is $-i\int_0^t0.0354\,m\,e^{2imt_1}\dd t_1$, with squared modulus

$$
P_2(t) \approx (0.0354)^2\sin^2(mt) .
$$

At $mt = 1.5$, or $7.3\times10^{-24}\unit{s}$, this is $1.24\times10^{-3}$. Diagonalizing the truncated Hamiltonian numerically gives $0.98\times10^{-3}$, and adding the second-order term of the series gives $0.97\times10^{-3}$. The figure shows the comparison at other times: at later times the second-order curve drifts away, because terms growing like powers of $t$ appear at each order.

**Ground-state energy.** To first order $\langle0|U(t, 0)|0\rangle \approx 1 - i\,t\,\langle0|H_\text{int}|0\rangle$, which is the start of $e^{-i\Delta E\,t}$. Since $\langle0|q^4|0\rangle = 3/(4m^2)$, we get $\Delta E = g/(32m^2) = 0.0125\,m = 1.69\unit{MeV}$. The exact value is $0.01185\,m = 1.60\unit{MeV}$.

## Checks

- **Dimensions.** $\phi$ has mass dimension 1, so $\phi^4$ has dimension 4, that of an energy density, and $\lambda$ is dimensionless. $H_\text{I}\,\dd t$ is then a pure number, as an exponent must be.
- **Free limit.** For $\lambda\to0$, $U = 1$, $|\Omega\rangle = |0\rangle$, and the Gell-Mann–Low formula reduces to the definition of the Feynman propagator.
- **Lorentz invariance.** The exponent is $-i\int\dd^4x\,\frac{\lambda}{4!}\phi_\text{I}^4 = i\int\dd^4x\,\mathcal L_\text{int}$, a scalar. The time ordering is also invariant, because interaction densities at spacelike separation commute ([microcausality](../canonical-quantization/causality-and-microcausality.md)).

## Common mistakes and limits

- **Dropping the $T$.** $H_\text{I}(t_1)$ and $H_\text{I}(t_2)$ do not commute in general, so $U$ is not the ordinary exponential of the integral.
- **Confusing $|0\rangle$ with $|\Omega\rangle$.** The free vacuum is an eigenstate of $H_0$ only. The denominator of the Gell-Mann–Low formula corrects for the difference.
- **Expecting the series to converge.** For $\phi^4$ theory it is believed to be asymptotic: the first terms approach the answer when $\lambda$ is small, but adding terms without end makes the result worse.
- **Taking the construction as a rigorous theorem.** In infinite volume, Haag's theorem says that no unitary operator connects the free and interacting fields as assumed here. The derivation makes sense with a finite volume and a short-distance cutoff, which are removed at the end, after *renormalization*.
- **Using $H_\text{int} = -L_\text{int}$ blindly.** This holds when the interaction contains no time derivatives.

## Connections

The method is the quantum-mechanical *interaction picture* applied to a system with infinitely many degrees of freedom, and the states it acts on live in [Fock space](../canonical-quantization/fock-space.md). It reduces the interacting theory to vacuum expectation values of time-ordered products of free fields. *Wick's theorem* evaluates these products, *Feynman diagrams* organize the result, and the *LSZ reduction formula* turns the correlation functions into scattering amplitudes.
