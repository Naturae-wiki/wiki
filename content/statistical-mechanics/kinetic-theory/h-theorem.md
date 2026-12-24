---
id: statistical-mechanics/kinetic-theory/h-theorem
title: H-theorem
summary: Boltzmann's result that the H functional decreases in time, giving a microscopic arrow of time.
prerequisites: [statistical-mechanics/kinetic-theory/boltzmann-equation]
tags: [statistical-mechanics, kinetic-theory, entropy, irreversibility, arrow-of-time]
aliases: [teorema H, teorema H di Boltzmann]
references:
  - title: H-theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/H-theorem
    license: CC-BY-SA-4.0
    note: Checked the 1872 origin, the role of molecular chaos, the objections of Loschmidt and Zermelo (1896), the spin echo analogy and the link with entropy.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Newton's laws work equally well forwards and backwards in time. A film of two colliding molecules looks just as natural when run in reverse. A gas does not: hot and cold parts mix, streams slow down, and the reverse is never seen. In 1872 Boltzmann found a quantity, computed from the distribution of molecular velocities, that his equation can only make smaller. The H-theorem explains why a gas approaches the Maxwell-Boltzmann distribution, and gives entropy a meaning outside equilibrium. It also provoked objections that clarified what irreversibility is. This page proves the theorem, works out an example, and shows in a simulation where its limits lie.

## The idea in words

The velocities of a gas can be concentrated in a few regions of velocity space, as in two opposite beams, or spread out. Collisions scatter molecules from crowded velocities to empty ones more often than the other way round, simply because there are more molecules at the crowded velocities to be scattered. The distribution spreads until every type of collision is balanced by its inverse.

Boltzmann's $H$ measures how concentrated the distribution is. It is large for a sharply peaked distribution and small for a broad one. Since collisions conserve energy, the spreading cannot go on for ever. The broadest distribution with a given energy is the Maxwellian, where $H$ reaches its minimum and stays.

## Precise statement

Consider a dilute gas, uniform in space, of $N$ identical molecules of mass $m$ in a volume $V$, with no external force. Let $f(\vec v,t)$ be its distribution function, normalized to the number density $n = N/V = \int f\,\dd^3v$, and define

$$
H(t) = \int f\ln f\;\dd^3v
$$

The logarithm needs a pure number, so $f$ is understood to be divided by a fixed unit $f_0$. A different choice of $f_0$ adds a multiple of $n$, which is constant, to $H$. The dimensions of $H$ are those of $n$, $\mathrm{m^{-3}}$.

**H-theorem.** If $f$ obeys the [Boltzmann equation](boltzmann-equation.md), then

$$
\frac{\dd H}{\dd t}\le0
$$

with equality only when $f$ is a Maxwell-Boltzmann distribution, in general centred on a mean velocity $\vec u$.

For a uniform gas the quantity

$$
S = -k_\text{B}VH+\text{const}
$$

with $k_\text{B}$ the Boltzmann constant and a constant that depends only on $N$, equals the thermodynamic entropy in equilibrium and extends it to other distributions. The theorem then reads $\dd S/\dd t\ge0$.

## Proof

For a uniform gas the Boltzmann equation is $\partial f/\partial t = C[f]$, with the collision integral

$$
C[f] = \int\dd^3v_1\int\dd\Omega\;g\,\sigma\,(f'f_1'-ff_1)
$$

Here $\vec v,\vec v_1$ are the velocities of two partners before a collision and $\vec v',\vec v_1'$ after it, $g$ is their relative speed, $\sigma$ the differential cross-section, $\dd\Omega$ the element of solid angle, and $f_1' = f(\vec v_1',t)$ and so on. Differentiate $H$:

$$
\frac{\dd H}{\dd t} = \int(1+\ln f)\,\frac{\partial f}{\partial t}\,\dd^3v = \int(1+\ln f)\,C[f]\,\dd^3v
$$

The page on the Boltzmann equation shows that, for any function $\psi(\vec v)$, exchanging the two partners and exchanging each collision with its inverse gives

$$
\int\psi\,C[f]\,\dd^3v = \frac14\int\!\!\int\!\!\int(\psi+\psi_1-\psi'-\psi_1')(f'f_1'-ff_1)\,g\,\sigma\,\dd\Omega\,\dd^3v\,\dd^3v_1
$$

Set $\psi = 1+\ln f$. The ones cancel, and $\ln f+\ln f_1-\ln f'-\ln f_1' = -\ln(f'f_1'/ff_1)$. Therefore

$$
\frac{\dd H}{\dd t} = -\frac14\int\!\!\int\!\!\int(f'f_1'-ff_1)\,\ln\frac{f'f_1'}{ff_1}\;g\,\sigma\,\dd\Omega\,\dd^3v\,\dd^3v_1
$$

For positive numbers $a$ and $b$, the product $(a-b)\ln(a/b)$ is never negative: if $a>b$ both factors are positive, if $a<b$ both are negative, and it is zero only for $a=b$. The factor $g\sigma$ is not negative either. So $\dd H/\dd t\le0$.

**When equality holds.** The integral vanishes only if $f'f_1' = ff_1$ in all possible collisions, that is, if

$$
\ln f+\ln f_1 = \ln f'+\ln f_1'
$$

Then $\ln f$ is a quantity whose sum is conserved in every collision. For collisions that can deflect in any direction, the only such quantities are combinations of the number of molecules, momentum and kinetic energy. Hence $\ln f = A+\vec B\cdot\vec v-Dv^2$ with constants $A$, $\vec B$ and $D>0$. Completing the square gives $f\propto e^{-D|\vec v-\vec u|^2}$ with $\vec u = \vec B/2D$: a [Maxwell-Boltzmann distribution](maxwell-boltzmann-distribution.md) with $D = m/2k_\text{B}T$, whose density, mean velocity and temperature $T$ are fixed by the conserved totals. Since $H$ is bounded below at fixed density and energy, it settles at this minimum. (A rigorous proof that $f$ converges to the Maxwellian needs further conditions, which we do not discuss.)

## Entropy in equilibrium

Insert the Maxwellian with $\vec u = 0$. Then $\ln f = \ln[n(m/2\pi k_\text{B}T)^{3/2}]-mv^2/2k_\text{B}T$, and the mean of $mv^2/2$ is $\tfrac32k_\text{B}T$, so

$$
-k_\text{B}VH = Nk_\text{B}\left[\ln\frac VN+\frac32\ln\frac{2\pi k_\text{B}T}{m}+\frac32\right]
$$

This has the dependence on $V$ and $T$ of the [entropy of a monatomic ideal gas](../../thermodynamics/second-law/entropy-of-an-ideal-gas.md). The missing additive constant contains the Planck constant and cannot come from classical mechanics. The page on the [classical ideal gas](../canonical-and-grand-canonical-ensembles/classical-ideal-gas.md) gives it.

## Worked example: a gas hotter in one direction

One mole of argon is prepared with a Gaussian distribution whose spread along $x$ corresponds to $T_x = 600\unit K$ and that along $y$ and $z$ to $T_\perp = 150\unit K$. Collisions share the energy. The final temperature is $T = (T_x+2T_\perp)/3 = 300\unit K$.

For a product of three Gaussians, $\tfrac32\ln T$ in the formula above is replaced by $\tfrac12\ln T_x+\ln T_\perp$, and the average of the exponent is still $\tfrac32$. The entropy change is

$$
\frac{\Delta S}{Nk_\text{B}} = \frac32\ln T-\frac12\ln T_x-\ln T_\perp = \frac12\ln\frac{300}{600}+\ln\frac{300}{150} = \frac12\ln2 = 0.347
$$

With $Nk_\text{B} = 8.314\unit{J/K}$ for one mole, $\Delta S = 2.88\unit{J/K}$. The energy, and even the pressure averaged over directions, have not changed. Only the shape of the velocity distribution has.

## The arrow of time and its limits

How can a one-way result follow from two-way mechanics? It cannot, and Loschmidt objected to Boltzmann on this ground: reverse every velocity in a gas at some instant, and it retraces its history, with $H$ *increasing*. The figure carries out this experiment on a computer.

![Left: H per disk for 1500 hard disks that start with equal speeds v0, against time in mean free times τ. H falls towards its equilibrium value; after an exact velocity reversal at 2.5 τ it climbs back to its initial value (solid), but with random velocity errors of 0.1% it soon falls again (dashed). Right: shares of disks in bins of squared speed at the start (dashed box) and at 2.5 τ (bars), with the equilibrium shares (dots)](../../../figures/statistical-mechanics/kinetic-theory/h-and-velocity-reversal.svg)

Each of the 1500 disks moves by exact mechanics in two dimensions, and $H$ is computed from a histogram of $v^2$. At first $H$ falls, as the theorem predicts. After exact reversal it returns to its initial value, so the mechanics is indeed reversible. The arrow of time entered with **molecular chaos**, the assumption that molecules are uncorrelated *before* they collide. In the reversed gas it is false: the velocities carry precise correlations left by earlier collisions. Those correlations are fragile. Errors of only $0.1\%$ in the velocities grow with each collision, and $H$ soon turns down again.

The conclusion is statistical. States that evolve towards larger $H$ exist, but they are an extremely small fraction of the states that look the same from outside, when the gas is far from equilibrium. In this sense the theorem describes what almost always happens to a large gas that starts far from equilibrium. A second objection, by Zermelo in 1896, used the [Poincaré recurrence theorem](../../mechanics/hamiltonian-mechanics/poincare-recurrence-theorem.md): an isolated, bounded system eventually returns close to its initial state. The answer is that for a macroscopic gas the time required is unimaginably long.

## Checks

**Far from and near equilibrium.** Far from equilibrium $f'f_1'$ and $ff_1$ differ strongly and $H$ falls quickly; near equilibrium the integrand is quadratic in the small difference $f'f_1'-ff_1$, so $H$ becomes flat, as in the figure.

**No collisions.** For $\sigma = 0$, $\dd H/\dd t = 0$: free streaming alone produces no entropy.

**Sign in the example.** By the inequality between arithmetic and geometric means, $T = (T_x+2T_\perp)/3\ge(T_xT_\perp^2)^{1/3}$, so $\Delta S\ge0$ for every choice of temperatures.

## Common mistakes and limits

- **Confusing $H$ with the Hamiltonian.** The letter is the same, the quantity is unrelated.
- **Saying that the theorem derives the second law from mechanics alone.** It needs molecular chaos, a statement about probabilities, and an initial state away from equilibrium.
- **Confusing this entropy with that of the full phase-space density.** The integral of $\rho\ln\rho$ over the whole [phase space](../foundations/phase-space-statistics.md) is constant by Liouville's theorem. $H$ uses only the one-particle distribution and ignores correlations, so it can change.
- **Expecting a strictly smooth decrease.** In a real gas $H$ fluctuates; the theorem concerns the solution of the Boltzmann equation, accurate for many molecules.
- **Applying $S = -k_\text{B}VH$ to dense gases.** When interactions store appreciable energy, one-particle information is not enough.

## Connections

The theorem completes the [Boltzmann equation](boltzmann-equation.md) and gives a dynamical counterpart to the counting argument of [Boltzmann entropy](../foundations/boltzmann-entropy.md) and to the thermodynamic [principle of increase of entropy](../../thermodynamics/second-law/principle-of-increase-of-entropy.md). How fast the minimum is reached is the subject of *Relaxation time*, and where the correlations go is studied with the *BBGKY hierarchy*. The same expression with probabilities reappears in *Information theory and statistical mechanics*.
