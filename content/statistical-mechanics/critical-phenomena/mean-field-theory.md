---
id: statistical-mechanics/critical-phenomena/mean-field-theory
title: Mean-field theory
summary: Approximation replacing interactions by an average field, giving a self-consistent description of ordering.
prerequisites: [statistical-mechanics/critical-phenomena/ising-model]
tags: [statistical-mechanics, mean-field-theory, phase-transitions, variational-methods, magnetism]
aliases: [teoria di campo medio, approssimazione di campo medio]
references:
  - title: Mean-field theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Mean-field_theory
    license: CC-BY-SA-4.0
    note: Checked the origin (Curie, Weiss 1907), the variational basis (Bogoliubov inequality), the Ising solution pattern and the better accuracy in high dimension.
  - title: Curie temperature
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Curie_temperature
    license: CC-BY-SA-4.0
    note: Checked the Curie temperature of iron, 1043 K, and that the Curie-Weiss law fails close to the Curie point.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most models of interacting particles cannot be solved exactly. The [Ising model](ising-model.md) resists even in three dimensions, and it is about as simple as an interacting model can be. Mean-field theory is the first approximation to try. It turns a problem of $N$ interacting units into a problem of one unit in a field, and asks that the field be consistent with the behaviour of the units that produce it.

## The idea in words

Look at one spin in a magnet. Its neighbours push it up or down with a force that fluctuates as they flip. Replace this fluctuating push by its average. The spin then sits in a steady effective field, and its mean alignment follows from the elementary statistics of a single two-level system.

But the neighbours are spins like any other, so their average alignment must equal the one just calculated. This condition is called **self-consistency**. It is a feedback loop: alignment produces a field, and the field produces alignment. If the loop gain is below one, any alignment dies out. If it exceeds one, a small alignment grows until it saturates, and the system orders by itself.

Pierre Weiss used this idea in 1907 to explain ferromagnetism, calling the average push the *molecular field*.

## Precise statement

Consider $N$ Ising spins $s_i=\pm1$ with ferromagnetic coupling $J>0$ and field $h$, both in joules, on a lattice where each site has $z$ nearest neighbours. The number $z$ is the **coordination number**: $2$ for a chain, $4$ for a square lattice, $6$ for a simple cubic one. The energy is $E = -J\sum_{\langle ij\rangle}s_is_j - h\sum_is_i$. Mean-field theory states that each spin feels the effective field

$$
h_\text{eff} = zJm + h
$$

where $m = \langle s_i\rangle$ is the magnetization per spin, a pure number. It must satisfy the **self-consistency equation**

$$
m = \tanh\!\left(\frac{zJm+h}{k_\text{B}T}\right)
$$

At $h=0$ a solution with $m\neq0$ exists only below the mean-field critical temperature

$$
T_\text{c} = \frac{zJ}{k_\text{B}}
$$

## Derivation by neglecting fluctuations

Write each spin as its mean plus a deviation, $s_i = m+\delta_i$. Then

$$
s_is_j = m^2 + m(\delta_i+\delta_j) + \delta_i\delta_j = -m^2 + m(s_i+s_j)+\delta_i\delta_j
$$

The approximation consists of dropping the last term, the product of two deviations. There are $zN/2$ bonds and each spin belongs to $z$ of them, so summing over bonds gives

$$
E_\text{MF} = \tfrac12NzJm^2 - (zJm+h)\sum_is_i
$$

The spins are now independent. A single spin with energy $-h_\text{eff}s$ has [partition function](../canonical-and-grand-canonical-ensembles/partition-function.md) $2\cosh\beta h_\text{eff}$, with $\beta = 1/k_\text{B}T$, and mean value $\tanh\beta h_\text{eff}$. Requiring this to equal $m$ gives the self-consistency equation.

## Derivation from a variational principle

The same result follows from a bound, which also tells us which solution to choose. Let $P_0$ be any trial probability distribution of the configurations and write $\langle\cdot\rangle_0$ for averages over it. The exact partition function is

$$
Z = \sum e^{-\beta E} = \sum P_0\,e^{-\beta E-\ln P_0} = \big\langle e^{-\beta E-\ln P_0}\big\rangle_0 \ge e^{-\beta\langle E\rangle_0-\langle\ln P_0\rangle_0}
$$

The last step holds because the exponential is convex: the average of $e^x$ is never smaller than $e$ raised to the average of $x$. Taking logarithms, with $S_0 = -k_\text{B}\langle\ln P_0\rangle_0$ the entropy of the trial distribution,

$$
F \le \langle E\rangle_0 - TS_0
$$

This is the **Gibbs–Bogoliubov inequality**. Now choose the best distribution of *independent* spins, each up with probability $(1+m)/2$ and down with probability $(1-m)/2$. Independence gives $\langle s_is_j\rangle_0 = m^2$, so the bound per spin is

$$
f(m) = -\tfrac12zJm^2 - hm + k_\text{B}T\left[\frac{1+m}{2}\ln\frac{1+m}{2}+\frac{1-m}{2}\ln\frac{1-m}{2}\right]
$$

Its derivative is $f'(m) = -zJm - h + \tfrac12k_\text{B}T\ln\frac{1+m}{1-m}$. The last logarithm, with its factor $\tfrac12$, is the inverse hyperbolic tangent of $m$, so $f'=0$ is again the self-consistency equation. The physical solution is the one with the lowest $f$.

## Solving the equation

At $h=0$ the solutions are the intersections of the straight line $m$ with the curve $\tanh(T_\text{c}m/T)$, whose slope at the origin is $T_\text{c}/T$. Above $T_\text{c}$ the curve starts below the line and, being concave for $m>0$, never meets it again: only $m=0$ is left. Below $T_\text{c}$ it starts above the line and must cross it, because it cannot exceed $1$. Two further solutions $\pm m_0$ appear, as in a [pitchfork bifurcation](../../mechanics/nonlinear-dynamics-and-chaos/bifurcations.md). At $m=0$ the second derivative is $f'' = k_\text{B}(T-T_\text{c})$, negative below $T_\text{c}$. There the state $m=0$ is a maximum of $f$ and is unstable.

![Left: graphical solution of the self-consistency equation without field; at 0.5 Tc (solid) the tanh curve crosses the straight line at m = 0.96, at Tc (dashed) and 1.5 Tc (dotted) it meets it only at the origin. Right: mean-field magnetization for z = 4 (solid), which vanishes at T = 4 J/k, and the exact square-lattice result (dashed), which vanishes at 2.27 J/k](../../../figures/statistical-mechanics/critical-phenomena/mean-field-magnetization.svg)

**Magnetization near $T_\text{c}$.** For small argument $\tanh x\approx x-x^3/3$. With $\tau = T/T_\text{c}$ the equation becomes $1 = 1/\tau - m^2/(3\tau^3)$, so $m^2 = 3\tau^2(1-\tau)$ and, to leading order,

$$
m\approx\sqrt{3\left(1-\frac{T}{T_\text{c}}\right)}
$$

**Susceptibility.** Define $\chi = \partial m/\partial h$ at $h=0$, in $\mathrm{J^{-1}}$. Differentiating the self-consistency equation gives $\chi = \beta(1-m^2)(zJ\chi+1)$. Above $T_\text{c}$, where $m=0$, this yields the **Curie–Weiss law**

$$
\chi = \frac{1}{k_\text{B}(T-T_\text{c})}
$$

An independent spin would have $1/(k_\text{B}T)$. The feedback amplifies the response by $T/(T-T_\text{c})$, a factor of $11$ at $T = 1.1\,T_\text{c}$.

**Heat capacity.** The energy per spin at $h=0$ is $-\tfrac12zJm^2$. It is zero above $T_\text{c}$ and about $-\tfrac32zJ(1-T/T_\text{c})$ just below. The heat capacity per spin therefore jumps from $\tfrac32k_\text{B}$ to $0$ as the temperature rises through $T_\text{c}$.

## Worked example

**Square lattice, $z=4$.** At $T = 2J/k_\text{B}$ the equation is $m=\tanh2m$. Starting from $m=1$ and iterating gives $0.9640$, $0.9586$, $0.9577$, and finally $0.9575$. The exact value is $0.9113$, so the error is about $5\%$. At $T = 3J/k_\text{B}$ the theory gives $m = 0.776$, while the exact answer is zero, because the true transition lies at $2.269\,J/k_\text{B}$.

**The bound.** At $T = 2J/k_\text{B}$ the mean-field free energy is $f = -2.0393\,J$ per spin and Onsager's exact value is $-2.0516\,J$. The approximation lies above, as the inequality demands, by only $0.6\%$. A good free energy does not guarantee a good $T_\text{c}$.

**Iron.** The molecular field needed to order a moment $\mu$ at $T_\text{c}$ is about $B = k_\text{B}T_\text{c}/\mu$. With $T_\text{c}=1043\unit K$ and a moment of $2.2$ Bohr magnetons, $B\approx7\times10^2\unit T$. No magnetic interaction between atoms is this strong. The effective field is a way of describing the quantum exchange interaction, which is electrostatic in origin.

## Checks

**Dimensions.** $zJm$ and $h$ are energies, so the argument of $\tanh$ is a pure number and $zJ/k_\text{B}$ is a temperature.

**No coupling.** For $J=0$ the equation gives $m = \tanh\beta h$, the exact result for independent spins.

**Dependence on dimension.** The neglected term matters less when a spin averages over many neighbours:

| Lattice | $z$ | $k_\text{B}T_\text{c}/J$, mean field | $k_\text{B}T_\text{c}/J$, actual | ratio |
|---|---|---|---|---|
| chain | 2 | 2 | 0 | none |
| square | 4 | 4 | 2.269 | 1.76 |
| simple cubic | 6 | 6 | 4.51 | 1.33 |

If every spin interacts equally with all others, with coupling $J_0/N$, the relative fluctuations of the total field vanish as $N\to\infty$ and mean-field theory becomes exact.

## Common mistakes

- **Trusting it in one dimension.** It predicts order in a chain, where none exists above $T=0$.
- **Forgetting the constant $\tfrac12NzJm^2$.** Without it every bond is counted twice in the energy, and thermodynamic quantities come out wrong although $m$ is right.
- **Taking $m=0$ below $T_\text{c}$.** It solves the equation but maximizes $f$.
- **Saying that spins do not interact.** They interact through $m$. What is missing is the correlation between the deviations of neighbours.
- **Expecting accuracy close to $T_\text{c}$.** There correlated regions grow large, which is exactly what the approximation ignores. The value of $T_\text{c}$ and the power laws near it are both affected.

## Connections

The [van der Waals equation](../../thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation.md) is a mean-field theory of a fluid: the attraction of all other molecules enters through the average density. Expanding $f(m)$ in powers of $m$ leads to *Landau theory*, which keeps the results above and drops the microscopic details. The power laws found here are the mean-field values of the *critical exponents*. The same strategy of a self-consistent average is used for electrons in atoms and solids, and for superconductors.
