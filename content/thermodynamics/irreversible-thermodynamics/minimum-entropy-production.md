---
id: thermodynamics/irreversible-thermodynamics/minimum-entropy-production
title: "Minimum entropy production"
summary: "Prigogine's principle for linear non-equilibrium steady states."
prerequisites: [thermodynamics/irreversible-thermodynamics/onsager-relations]
tags: [thermodynamics, non-equilibrium, steady-states]
references:
  - title: "Prigogine's theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Prigogine%27s_theorem"
    license: "CC-BY-SA-4.0"
    note: "Conditions: linear laws, Onsager relations, constant coefficients. It dates the proof to 1947; Prigogine's Nobel autobiography gives 1945."
aliases: [principio di minima produzione di entropia, teorema di Prigogine]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Leave an isolated body alone and it settles where its entropy is greatest. A body with its two ends held at different temperatures also settles, but not to equilibrium: heat keeps flowing, for ever, in a pattern that no longer changes. Is there a quantity that singles out this **steady state**, as entropy singles out equilibrium? In 1945 Ilya Prigogine gave an answer for systems close to equilibrium: it is the state that *produces the least entropy* compatible with what is imposed from outside. The principle is elegant and also narrow, and this page shows both where it holds and where it does not.

## Statement

Let $J_k$ be the fluxes and $X_k$ the conjugate [thermodynamic forces](fluxes-and-forces.md), so that the entropy production is $\sigma = \sum_kJ_kX_k$, in $\mathrm{W/(m^3\,K)}$ for fluxes per unit area and gradients. Some forces are held at fixed, non-zero values by the surroundings. The others are *free*: they adjust as matter, charge or heat accumulates. Suppose that

1. the linear laws $J_k = \sum_lL_{kl}X_l$ hold;
2. the coefficients $L_{kl}$ are constants;
3. they satisfy the [Onsager relations](onsager-relations.md) $L_{kl} = L_{lk}$.

Then, among all values of the free forces, those of the steady state make $\sigma$ a minimum.

In the steady state nothing accumulates any longer, so the flux conjugate to each free force is zero.

## Proof

Insert the linear laws: $\sigma = \sum_{kl}L_{kl}X_kX_l$. Differentiate with respect to a free force $X_m$, which appears once as $X_k$ and once as $X_l$:

$$
\frac{\partial\sigma}{\partial X_m} = \sum_lL_{ml}X_l + \sum_kL_{km}X_k = \sum_l(L_{ml} + L_{lm})X_l = 2\sum_lL_{ml}X_l = 2J_m .
$$

The third step used the symmetry of $L$, the last the linear law. So $\sigma$ is stationary with respect to the free forces exactly when their fluxes vanish, which is the steady state. The second law makes the [quadratic form](../../algebra/linear-algebra/quadratic-forms.md) $\sigma$ non-negative, and if it is strictly positive the stationary point is a minimum.

**Two forces, written out.** Fix $X_1$ and leave $X_2$ free. Completing the square,

$$
\sigma = \left(L_{11} - \frac{L_{12}^2}{L_{22}}\right)X_1^2 + L_{22}\left(X_2 + \frac{L_{12}}{L_{22}}X_1\right)^2 .
$$

The minimum is at $X_2 = -L_{12}X_1/L_{22}$, which is precisely where $J_2 = L_{12}X_1 + L_{22}X_2 = 0$. The remaining production is that of the imposed force alone.

*Thermal diffusion* is of this kind. A mixture stands between walls at different temperatures: $X_1$ is thermal and fixed. Heat flows and at first drags one species along, building a concentration gradient $X_2$. This grows until the diffusion it causes cancels the drag, and $J_2 = 0$.

**Limiting case.** If $X_1$ is released too, the minimum moves to $X_1 = X_2 = 0$ and $\sigma = 0$. That is equilibrium.

## Worked example: two resistors

Put $R_1 = 2\unit{\Omega}$ and $R_2 = 4\unit{\Omega}$ in series across $12\unit{V}$, both at the same temperature $T$. The free variable is the voltage $V$ of the point between them. While charge is still collecting there, $V$ can have any value, and the power dissipated is

$$
P(V) = \frac{(12 - V)^2}{R_1} + \frac{V^2}{R_2} ,
$$

with entropy produced at the rate $P/T$. Setting the derivative to zero,

$$
-\frac{2(12 - V)}{R_1} + \frac{2V}{R_2} = 0 \quad\Rightarrow\quad \frac{12 - V}{R_1} = \frac{V}{R_2} .
$$

This says that the current arriving equals the current leaving: charge conservation in the steady state. It gives $V = 8\unit{V}$, a current of $2\unit{A}$ and $P = 24\unit{W}$. At $V = 6\unit{V}$ the power would be $18 + 9 = 27\unit{W}$. The left-hand graph shows the whole curve. At $293\unit{K}$ the least production is $24/293 = 0.082\unit{W/K}$.

![Left: power dissipated by resistors of 2 and 4 ohm in series across 12 V, against the voltage of the point between them. The steady state, where the two currents match, is the minimum. Right: temperature along a bar with ends at 600 K and 300 K and constant conductivity. The true steady profile (solid) is straight, while the one that would minimize entropy production (dashed) sags below it.](../../../figures/thermodynamics/irreversible-thermodynamics/steady-state-minimum.svg)

## Stability

How does the system reach the minimum? In the two-force case, let the flux $J_2$ reduce its own force, as a flow of solute reduces the difference that drives it: $\dd X_2/\dd t = -gJ_2$, with $g > 0$. Then

$$
\frac{\dd\sigma}{\dd t} = \frac{\partial\sigma}{\partial X_2}\frac{\dd X_2}{\dd t} = 2J_2\,(-gJ_2) = -2gJ_2^2 \le 0 .
$$

The entropy production only falls, and stops falling when $J_2 = 0$. If a small disturbance shifts $X_2$, the system returns. A quantity that can only decrease towards its minimum is called a *Lyapunov function*, and its existence proves that the steady state is [stable](../../differential-equations/ordinary-differential-equations/stability-of-ode-solutions.md). Under the three conditions above, therefore, no oscillations or patterns can arise spontaneously.

## A closer look at the conditions

The demand that the coefficients be *constant* is stricter than it looks. Take the simplest case of all, a bar of length $\ell$ and section $A$ with ends at $T_h$ and $T_c$. For heat the force is $\nabla(1/T)$, and the coefficient is $L_{qq} = kT^2$. If the conductivity $k$ is constant, $L_{qq}$ is not.

The entropy produced is $\int_0^\ell kA\,(T'/T)^2\,\dd x$, where $T' = \dd T/\dd x$. With $y = \ln T$ this is $kA\int y'^2\,\dd x$, which is least when $y$ is a straight line. So the minimizing profile is $T = T_h(T_c/T_h)^{x/\ell}$, whereas [thermal conduction](../temperature-and-heat/thermal-conduction.md) with constant $k$ gives a $T$ that is itself a straight line. The entropy produced is

$$
\frac{kA}{\ell}\left(\ln\frac{T_h}{T_c}\right)^2 \ \text{(minimum)}, \qquad \frac{kA}{\ell}\,\frac{(T_h - T_c)^2}{T_hT_c} \ \text{(actual steady state)}.
$$

| $T_h$, $T_c$ | Minimum, in units of $kA/\ell$ | Actual | Excess |
|---|---|---|---|
| $350$, $300\unit{K}$ | $0.02376$ | $0.02381$ | $0.2\,\%$ |
| $600$, $300\unit{K}$ | $0.480$ | $0.500$ | $4.1\,\%$ |

The real bar does not quite minimize its entropy production, as the right-hand graph shows. For a small temperature difference the discrepancy fades, and the principle becomes exact in the limit $T_h \to T_c$.

The resistors give a similar warning, for a different reason: at unequal temperatures, fixing the total voltage no longer fixes the sum of the forces $V/T$. If $R_1$ is kept at $300\unit{K}$ and $R_2$ at $600\unit{K}$, the entropy production $P_1/300 + P_2/600$ is least at $V = 9.6\unit{V}$. But the steady state is still at $8\unit{V}$, where the currents match. Charge conservation decides, not the principle.

## Far from equilibrium

Beyond the linear regime there is no general principle of this kind, and steady states can lose their stability. A fluid heated strongly enough from below breaks into regular rolls ([convection](../temperature-and-heat/convection.md)). The Belousov–Zhabotinsky reaction oscillates between colours. Prigogine called such patterns, kept alive by a constant flow of energy or matter, **dissipative structures**, and received the 1977 Nobel Prize in Chemistry for his work on non-equilibrium thermodynamics.

## Common mistakes

- **Treating it as a law of nature on a par with the second law.** It is a theorem with three conditions, and fails when they do.
- **"Nature always minimizes entropy production."** An imposed force is needed, the regime must be linear and the coefficients constant.
- **Confusing the entropy with its rate of production.** The entropy of an isolated system tends to a maximum. Here it is the *production* that is a minimum, in a system that is not isolated.
- **Varying the fixed forces.** The minimum is taken only over the free ones.

## Connections

The page uses the quadratic form of $\sigma$ from [fluxes and forces](fluxes-and-forces.md) and the symmetry proved in [Onsager relations](onsager-relations.md). The entropy produced by a bar is computed in [entropy production](entropy-production.md).
