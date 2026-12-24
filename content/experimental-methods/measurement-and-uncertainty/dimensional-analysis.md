---
id: experimental-methods/measurement-and-uncertainty/dimensional-analysis
title: Dimensional analysis
summary: "Using the dimensions of quantities to check equations and deduce relationships between variables."
prerequisites: [experimental-methods/measurement-and-uncertainty/si-units]
tags: [dimensional-analysis, units, buckingham-pi-theorem, scaling, dimensionless-numbers]
aliases: [analisi dimensionale, teorema di Buckingham, teorema pi greco]
references:
  - title: Dimensional analysis
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Dimensional_analysis
    license: CC-BY-SA-4.0
    note: Checked homogeneity, dimensionless arguments of functions, torque and energy as a limit of the method, and the roles of Fourier (1822) and Rayleigh (1877).
  - title: Buckingham π theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Buckingham_pi_theorem
    license: CC-BY-SA-4.0
    note: Checked the statement with n variables and rank k, the null space form, the pendulum example, and the history (Bertrand 1878, Vaschy 1892, Buckingham 1914).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Nobody can add three metres to two seconds. This plain remark is a powerful tool. If a formula is a true statement about the world, its two sides must be quantities of the same kind, and that requirement alone exposes many mistakes. It can do more: often it fixes the form of an unknown law, before any theory or experiment, up to a pure number. Dimensional analysis is the art of getting as much as possible out of the fact that nature does not know which units we use.

## The idea in words

Units are chosen by people. A length may be stated in metres or in feet, and the *number* changes, but the length does not. Suppose a law connects several quantities. If it is a real law, it must hold for the numbers in metres and seconds as well as for the numbers in feet and hours. Most formulas one could write down fail this test. Those that pass have a special structure: they can be written entirely in terms of combinations whose units cancel. Such combinations have the same value for everybody, and they are what a law is really about.

## Dimensions and their rules

The **dimension** of a quantity says what kind of quantity it is, whatever the unit. In mechanics three base dimensions are enough: length $[L]$, mass $[M]$ and time $[T]$. Thermal physics adds temperature $[\Theta]$, and electricity adds current $[I]$, following the base quantities of the [SI](si-units.md). Every other dimension is a product of powers of these. Square brackets around a quantity mean "the dimension of":

$$
[v] = [L][T]^{-1},\qquad [F] = [m][a] = [M][L][T]^{-2},\qquad [E] = [F][L] = [M][L]^2[T]^{-2}.
$$

A quantity whose exponents are all zero, such as an angle in radians or a ratio of two lengths, is **dimensionless**. It is a pure number, the same in every system of units.

The rules follow from the freedom to change units:

1. Only quantities of the same dimension can be added, subtracted, compared or equated. This is **dimensional homogeneity**.
2. Under multiplication and division, dimensions multiply and divide. A derivative $\dd y/\dd x$ has dimension $[y]/[x]$, an integral $\int y\,\dd x$ has $[y][x]$.
3. The arguments of $\sin$, $\exp$, $\ln$ and similar functions must be dimensionless. For example, $e^x = 1 + x + \tfrac12x^2 + \dots$ adds different powers of $x$, which is allowed only if $x$ is a pure number.

## Checking an equation

Suppose you remember the law of uniformly accelerated motion as $s = v_0t + \tfrac12at$. The terms have dimensions

$$
[s] = [L],\qquad [v_0t] = [L][T]^{-1}[T] = [L],\qquad [at] = [L][T]^{-2}[T] = [L][T]^{-1}.
$$

The last does not match, so the formula is wrong, and one more factor $t$ repairs it: $\tfrac12at^2$. The check does not see the factor $\tfrac12$, which is dimensionless. A formula that fails is certainly wrong; one that passes may still be wrong.

## Deducing a law: the pendulum

How does the period $T_p$ of a [simple pendulum](../../mechanics/oscillations/simple-pendulum.md) depend on its length $l$, the mass $m$ of the bob, the gravitational acceleration $g$ and the amplitude $\theta_0$ of the swing? The angle is dimensionless, so it may enter in any way. For the others try a product of powers:

$$
T_p = C(\theta_0)\;l^{\,a}\,m^{\,b}\,g^{\,c}.
$$

Homogeneity requires $[T] = [L]^a[M]^b\left([L][T]^{-2}\right)^c$. Compare the exponents of each base dimension:

$$
[M]:\ 0 = b,\qquad [L]:\ 0 = a + c,\qquad [T]:\ 1 = -2c .
$$

Hence $c = -\tfrac12$, $a = \tfrac12$, $b = 0$, and

$$
T_p = C(\theta_0)\sqrt{\frac{l}{g}} .
$$

Without solving any equation of motion we have learnt that the mass does not matter, and that a pendulum four times as long, swinging with the same amplitude, takes twice the time. What remains unknown is the function $C(\theta_0)$. Mechanics gives $C = 2\pi$ for small swings. A single set of measurements at different amplitudes, with *one* pendulum, gives $C$ for every pendulum on every planet.

![Left: exact period against amplitude for four pendulums of different length, on the Earth and on the Moon; each has its own curve. Right: the same points with the period multiplied by the square root of g/l. They all fall on one curve, which starts at 2π for small swings](../../../figures/experimental-methods/measurement-and-uncertainty/pendulum-data-collapse.svg)

## The Buckingham pi theorem

The pendulum shows a general pattern. Let a law connect $n$ quantities $q_1,\dots,q_n$, in a form that holds in every system of units:

$$
f(q_1, q_2, \dots, q_n) = 0 .
$$

Let $k$ be the largest number of these quantities whose dimensions are **independent**, meaning that no product of their powers is dimensionless except the trivial one with all exponents zero. Then the law can be written as a relation between $n - k$ independent dimensionless products:

$$
\Phi(\Pi_1, \Pi_2, \dots, \Pi_{n-k}) = 0 .
$$

If the exponents of the dimensions are placed in a table, one column for each quantity and one row for each base dimension, $k$ is the rank of this matrix. It is usually, but not always, equal to the number of base dimensions.

**Proof.** Take the quantities to be positive, and number them so that $q_1,\dots,q_k$ have independent dimensions. Since $k$ is the largest possible number, the dimension of every other $q_j$ is a product of powers of the dimensions of the first $k$. So there are exponents for which

$$
\Pi_j = \frac{q_j}{q_1^{\alpha_{j1}}\cdots q_k^{\alpha_{jk}}},\qquad j = k+1,\dots,n
$$

is dimensionless. Now change the units. If the base units are made smaller by factors $\lambda_1, \lambda_2,\dots$, the number that expresses $q_i$ is multiplied by a product of powers of the $\lambda$'s, with the exponents of $[q_i]$. Taking logarithms turns this into a linear system: we want $\lambda$'s that bring the numbers $q_1,\dots,q_k$ all to $1$. The $k$ equations have linearly independent rows, because the dimensions are independent, so a solution exists. In these special units $q_1 = \dots = q_k = 1$, and therefore $q_j = \Pi_j$ for the others. The law holds in all units, so it holds in these:

$$
f(1,\dots,1,\Pi_{k+1},\dots,\Pi_n) = 0 .
$$

The $\Pi_j$ have the same values in all units, so this relation between $n-k$ pure numbers is the law. $\blacksquare$

For the pendulum $n = 5$ ($T_p, l, m, g, \theta_0$) and $k = 3$, which leaves two groups, $T_p\sqrt{g/l}$ and $\theta_0$, as found.

## Worked example: the drag on a sphere

A sphere of diameter $d$ moves at speed $v$ through a fluid of density $\rho$ and viscosity $\mu$, with $[\mu] = [M][L]^{-1}[T]^{-1}$. What is the drag force $F$? There are $n = 5$ quantities. Choose $\rho, v, d$ as the independent ones, so $k = 3$ and there are two groups.

For the force we look for $\rho^av^bd^c$ with dimension $[M][L][T]^{-2}$. Mass gives $a = 1$, time gives $b = 2$, and length, $-3a + b + c = 1$, gives $c = 2$. For the viscosity, mass gives $a = 1$, time gives $b = 1$, and $-3 + 1 + c = -1$ gives $c = 1$. Hence

$$
\Pi_1 = \frac{F}{\rho v^2d^2},\qquad \Pi_2 = \frac{\mu}{\rho v d} = \frac{1}{\mathrm{Re}},\qquad F = \rho v^2d^2\,\varphi(\mathrm{Re}),
$$

where $\mathrm{Re} = \rho vd/\mu$ is the **Reynolds number**. A table of $F$ against four variables, with ten values each, would need $10^4$ measurements. The function $\varphi$ of one variable needs about ten.

The same reasoning, with $d$ any characteristic length, governs tests on models: if the shape and the Reynolds number are the same, so is $F/(\rho v^2d^2)$. To test a car that travels at $100\unit{km/h} = 27.8\unit{m/s}$ with a model on a scale of $1:5$ in the same air, the speed must be five times larger, $139\unit{m/s}$ or $500\unit{km/h}$. That is a sizeable fraction of the speed of sound, so a further group, $v$ divided by the speed of sound, would no longer be negligible. This is one reason why some wind tunnels are very large, or use compressed or cold gas.

## Checks

- **Units.** $\sqrt{l/g}$ is in $\sqrt{\mathrm{m/(m\,s^{-2})}} = \mathrm{s}$.
- **Numbers.** For $l = 1\unit{m}$, $2\pi\sqrt{l/g}$ is $2.01\unit{s}$ on the Earth ($g = 9.81\unit{m/s^2}$) and $4.94\unit{s}$ on the Moon ($1.62\unit{m/s^2}$). The ratio, $\sqrt{9.81/1.62} = 2.46$, follows from dimensions alone.
- **Extreme case $n = k + 1$.** There is only one group, so it must be a constant, and the law is known up to a number.

## Common mistakes and limits

- **Leaving out a variable that matters.** The method cannot tell you what the law depends on; that is physics. Forget $g$ in the pendulum, and no combination of $l$ and $m$ gives a time.
- **Expecting the numerical factors.** Factors such as $2\pi$ or $\tfrac12$ are invisible. They are often of order one, but nothing guarantees it.
- **Assuming a product of powers when there is more than one group.** With two groups there is an unknown *function*, not only an unknown constant.
- **Taking equal dimensions for equal meaning.** Torque and energy both have $[M][L]^2[T]^{-2}$, yet they are different quantities.
- **Mixing up dimensions and units.** Metres and feet are two units of one dimension. Homogeneity does not protect against using both in one calculation.

Fourier stated the principle of homogeneity in 1822, and Rayleigh made the "method of dimensions" popular from 1877. The theorem was proved for special cases by Bertrand in 1878 and generalized by Vaschy in 1892, but it bears the name of Buckingham, who presented it in 1914.

## Connections

The method rests on the separation between a quantity and its unit introduced with the [SI units](si-units.md). It is used all over this wiki: the "Dimensional check" on many pages is rule 1 at work. The mass-independence of the [simple pendulum](../../mechanics/oscillations/simple-pendulum.md) is derived there from mechanics, and the quadratic law of the [drag force](../../mechanics/newtonian-dynamics/drag-forces.md) has the form found here with $\varphi$ nearly constant. *Significant figures* completes the basic care of numbers: dimensions say whether a result makes sense, significant figures how far to trust its digits.
