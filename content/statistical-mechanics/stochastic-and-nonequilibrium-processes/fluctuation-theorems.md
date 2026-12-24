---
id: statistical-mechanics/stochastic-and-nonequilibrium-processes/fluctuation-theorems
title: Fluctuation theorems
summary: Exact relations such as Jarzynski and Crooks for work and entropy production in nonequilibrium processes.
prerequisites:
- statistical-mechanics/stochastic-and-nonequilibrium-processes/fokker-planck-equation
- statistical-mechanics/foundations/boltzmann-entropy
tags: [statistical-mechanics, fluctuation-theorems, jarzynski-equality, crooks-theorem, stochastic-thermodynamics]
aliases: [teoremi di fluttuazione, uguaglianza di Jarzynski, teorema di Crooks]
references:
  - title: Jarzynski equality
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Jarzynski_equality
    license: CC-BY-SA-4.0
    note: Checked the meaning of the work, the assumption of initial equilibrium, the link with the second law, the 1996 derivation, Crooks's 1999 paper and the 2002 experiment.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The second law says that moving a system from one equilibrium state to another at constant temperature costs, on average, at least the free-energy difference. For a gas in a cylinder the words *on average* are superfluous, because the work is practically the same every time. For a single molecule pulled by a laser trap they are essential: the work changes from one repetition to the next, and now and then it is smaller than the free-energy difference. The fluctuation theorems are exact equations that govern these variations. They hold however fast the process is, and they contain the second law as a consequence.

## The idea in words

Suppose that a small system is driven by an external agent, for instance by moving a trap, while a fluid keeps it at temperature $T$. Film the process many times. Then run the opposite protocol, starting from the other end, and film that too. If the process is slow, a film played backwards cannot be told from a film of the reverse process. If it is fast, most films look odd when played backwards, because friction has turned work into heat, and the reversed film shows heat turning into work.

Odd does not mean impossible. The microscopic laws allow each motion and its reverse. The theorems say precisely how much rarer the reversed one is: its probability is smaller by the exponential of the dissipated work divided by $k_\text{B}T$. A dissipation of $2\,k_\text{B}T$ makes it about seven times rarer. A dissipation of $100\,k_\text{B}T$ makes it unobservable.

## Precise statement

A system in contact with a heat bath at temperature $T$ has the energy $U(x,\lambda)$, where $x$ is its state and $\lambda$ a parameter that we control, such as the stiffness of a trap. The system starts in equilibrium at $\lambda = \lambda_0$. Then $\lambda$ follows a fixed schedule and ends at $\lambda_N$. The **work** done on the system in one repetition is the energy change caused directly by the change of $\lambda$:

$$
W = \int\frac{\partial U}{\partial\lambda}\,\dot\lambda\,\dd t
$$

The rest of the energy change is the **heat** $Q$ absorbed from the bath, so $\Delta U = W+Q$. Let $\beta = 1/(k_\text{B}T)$, with $k_\text{B}$ the Boltzmann constant. The equilibrium free energy is $F(\lambda) = -k_\text{B}T\ln Z(\lambda)$ with $Z = \int e^{-\beta U(x,\lambda)}\,\dd x$, up to a constant that does not depend on $\lambda$, and $\Delta F = F(\lambda_N)-F(\lambda_0)$. All these are energies, in joules.

**Jarzynski equality** (published in 1997): the average over many repetitions satisfies

$$
\langle e^{-\beta W}\rangle = e^{-\beta\Delta F}
$$

**Crooks relation** (1999): let $P_\text{F}(W)$ be the probability density of the work in the forward process. Let $P_\text{R}(W)$ be that of the reverse process, which starts in equilibrium at $\lambda_N$ and runs the schedule backwards. Then

$$
\frac{P_\text{F}(W)}{P_\text{R}(-W)} = e^{\beta(W-\Delta F)}
$$

The final state of either process need not be in equilibrium. Neither the speed nor the friction appears in the formulas.

## Derivation

**Step 1: detailed balance.** Keep $\lambda$ fixed and let $K(x\to x')$ be the probability density of being at $x'$ a time $\Delta t$ after being at $x$. For overdamped motion $K$ is the solution of the [Fokker-Planck equation](fokker-planck-equation.md). Write that solution as $P = P_\text{eq}\,g$, where $P_\text{eq}\propto e^{-\beta U}$. The equation becomes

$$
P_\text{eq}\,\frac{\partial g}{\partial t} = D\,\frac{\partial}{\partial x}\left(P_\text{eq}\,\frac{\partial g}{\partial x}\right)
$$

with $D$ the diffusion coefficient. The operator on the right is symmetric: multiplying by another function $h$ and integrating by parts gives $-D\int P_\text{eq}\,h'g'\,\dd x$, in which $g$ and $h$ play the same role. The evolution is therefore symmetric too, which means $P_\text{eq}(x)K(x\to x') = P_\text{eq}(x')K(x'\to x)$, or

$$
\frac{K(x\to x')}{K(x'\to x)} = e^{-\beta[U(x')-U(x)]}
$$

At fixed $\lambda$ the energy change is heat, so the exponent is $-\beta Q$.

**Step 2: divide the process into small steps.** In step $i$, first change $\lambda_{i-1}$ to $\lambda_i$ with the system frozen at $x_{i-1}$. The energy change is work. Then keep $\lambda_i$ and let the system move from $x_{i-1}$ to $x_i$. The energy change is heat. With many small steps this reproduces a continuous schedule. The probability density of a trajectory $x_0,x_1,\dots,x_N$ is

$$
\mathcal P_\text{F} = \frac{e^{-\beta U(x_0,\lambda_0)}}{Z_0}\prod_{i=1}^NK_i(x_{i-1}\to x_i)
$$

The reverse process starts at $x_N$ in equilibrium at $\lambda_N$ and undoes each step in the opposite order, so $\mathcal P_\text{R}$ has the factor $e^{-\beta U(x_N,\lambda_N)}/Z_N$ and the kernels $K_i(x_i\to x_{i-1})$.

**Step 3: take the ratio.** By Step 1 the kernels contribute $e^{-\beta Q}$, with $Q$ the total heat. The initial factors contribute $(Z_N/Z_0)\,e^{\beta\Delta U}$. Since $Z_N/Z_0 = e^{-\beta\Delta F}$ and $\Delta U-Q = W$,

$$
\frac{\mathcal P_\text{F}}{\mathcal P_\text{R}} = e^{\beta(W-\Delta F)}
$$

for each single trajectory. The reversed trajectory has work $-W$. Adding up all trajectories with the same $W$, for which the right side is the same number, gives the Crooks relation.

**Step 4: Jarzynski.** Multiply the Crooks relation by $P_\text{R}(-W)\,e^{-\beta W}$ and integrate over $W$. On the right, $\int P_\text{R}(-W)\,\dd W = 1$, which leaves $\langle e^{-\beta W}\rangle = e^{-\beta\Delta F}$.

## Entropy and the second law

The bath receives the heat $-Q$, so its [entropy](../foundations/boltzmann-entropy.md) changes by $-Q/T$. By Boltzmann's formula, $e^{-Q/k_\text{B}T}$ is the factor by which the number of microstates of the bath has grown. This is the meaning of the ratio in Step 1: a move is more likely than its reverse in proportion to the number of microstates it leads to.

The quantity $W-\Delta F$ is called the **dissipated work**. Once the system has settled in its final equilibrium, the entropy of system and bath together has grown on average by $\Delta S_\text{tot} = (\langle W\rangle-\Delta F)/T$. Using $e^y\ge1+y$ with $y = -\beta(W-\Delta F)$ and averaging,

$$
1 = \langle e^{-\beta(W-\Delta F)}\rangle\ge1-\beta\left(\langle W\rangle-\Delta F\right)
$$

so $\langle W\rangle\ge\Delta F$. The second law follows as an inequality for the average. The equality is stronger, and it also limits the exceptions. The average of a positive quantity that equals $1$ cannot often be large, so the probability of finding $W<\Delta F-\zeta$ is at most $e^{-\zeta/k_\text{B}T}$ for any $\zeta>0$.

## Worked examples

**Dragging a trap.** A bead in water has friction coefficient $\gamma = 8.39\times10^{-9}\unit{kg/s}$, at $T = 298\unit K$, in a harmonic trap of stiffness $\kappa = 1.0\times10^{-5}\unit{N/m}$. Its relaxation time is $\tau_\text{r} = \gamma/\kappa = 0.84\unit{ms}$. The trap moves with speed $u = 15\unit{\mu m/s}$ for $t = 5.0\unit{ms}$, a distance of $75\unit{nm}$. The shape of the trap does not change, so $\Delta F = 0$.

On average the bead lags behind the centre by $u\tau_\text{r}(1-e^{-t/\tau_\text{r}})$. The trap pulls with the force $\kappa\times\text{lag}$ and does work at the rate $\kappa u\times\text{lag}$. Integrating,

$$
\langle W\rangle = \gamma u^2\left[t-\tau_\text{r}\left(1-e^{-t/\tau_\text{r}}\right)\right] = 7.9\times10^{-21}\unit J = 1.91\,k_\text{B}T
$$

The motion is linear in the Gaussian noise, so $W$ is Gaussian. For a Gaussian with variance $\sigma_W^2$, $\langle e^{-\beta W}\rangle = e^{-\beta\langle W\rangle+\beta^2\sigma_W^2/2}$. Jarzynski's equality requires this to be $1$, hence $\sigma_W^2 = 2k_\text{B}T\langle W\rangle$ and $\sigma_W = 1.95\,k_\text{B}T$. The probability of negative work is then $16\%$. In one repetition out of six the fluid pushes the bead forward and the bead pulls the trap.

**Stiffening a trap.** Raise the stiffness linearly from $\kappa$ to $4\kappa$ in a time $\tau_\text{r}$. For a harmonic trap $Z\propto\kappa^{-1/2}$, so $\Delta F = \tfrac12k_\text{B}T\ln4 = 0.693\,k_\text{B}T$. In $400{,}000$ simulated repetitions, the mean work is $0.934\,k_\text{B}T$, larger than $\Delta F$. Yet $54\%$ of the repetitions need less than $\Delta F$. The exponential average gives $-k_\text{B}T\ln\langle e^{-\beta W}\rangle = 0.692\,k_\text{B}T$, in agreement with the exact value.

![Left: simulated distributions of the work W when a trap is stiffened four times (solid) and of minus the work in the reverse process (dashed), in units of the thermal energy kT with k the Boltzmann constant; the two curves cross at the free-energy difference, 0.693 kT. Right: the logarithm of their ratio (circles) follows the straight line predicted by the Crooks relation](../../../figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/crooks-stiffened-trap.svg)

The curves cross where $W = \Delta F$. This gives a practical method: measure the work in both directions, and read the equilibrium free energy from the crossing. Liphardt and coworkers tested the Jarzynski equality in 2002 by stretching single RNA molecules, and in 2005 Collin and coworkers used the Crooks relation to obtain RNA folding free energies.

## Checks

**Sudden change.** If the stiffness jumps, the bead has no time to move and $W = \tfrac12(4\kappa-\kappa)x^2 = \tfrac32\kappa x^2$, with $x$ from the initial equilibrium. Then $\langle W\rangle = 1.5\,k_\text{B}T$. The exponential average is $\langle e^{-3\beta\kappa x^2/2}\rangle = 1/\sqrt{1+3} = \tfrac12$, which equals $e^{-\beta\Delta F}$ although the process is as far from slow as possible.

**Slow change.** The work becomes the same in every repetition, and $W = \Delta F$.

**Weak driving.** The relation $\sigma_W^2 = 2k_\text{B}T\langle W\rangle$ found for the dragged bead links the fluctuations of the work to its dissipation, as the *fluctuation-dissipation theorem* does near equilibrium.

## Common mistakes and limits

- **Saying that the second law is violated.** It concerns the average, which always obeys $\langle W\rangle\ge\Delta F$. Single repetitions with $W<\Delta F$ are allowed.
- **Averaging $W$ and not the exponential.** The quantity $e^{-\beta\langle W\rangle}$ is not $\langle e^{-\beta W}\rangle$.
- **Trusting the exponential average with few data.** It is dominated by rare repetitions with small work. If the dissipated work is $10\,k_\text{B}T$, one needs of the order of $e^{10}\approx2\times10^4$ repetitions or more.
- **Forgetting the initial condition.** Each repetition must start in equilibrium at the temperature $T$. Only the end is free.
- **Using the wrong work.** $W$ is the integral of $\partial U/\partial\lambda$, which differs from force times displacement of the bead.

## Connections

The derivation rests on the [Fokker-Planck equation](fokker-planck-equation.md) and its equilibrium. The same argument works for the jumps of a *master equation* with detailed balance, and Jarzynski's original one used Hamiltonian mechanics for the system and its environment. The macroscopic counterpart of $\langle W\rangle\ge\Delta F$ is the maximum-work property of the [Helmholtz free energy](../../thermodynamics/thermodynamic-potentials/helmholtz-free-energy.md).
