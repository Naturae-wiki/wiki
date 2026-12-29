---
id: optimisation/control-and-games/nash-equilibrium
title: "Games and Nash equilibrium"
summary: "Strategies from which no player gains by deviating alone, dominated strategies, and mixed strategies."
prerequisites: [probability-and-statistics/probability/random-variables]
tags: [game-theory, nash-equilibrium, mixed-strategies]
aliases: [equilibrio di Nash, teoria dei giochi, strategie miste]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Nash equilibrium"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nash_equilibrium"
    license: "CC-BY-SA-4.0"
    note: "Checked the definition, the existence theorem for finite games, the use of Brouwer's theorem and the indifference condition; not the numerical examples."
---

In an ordinary optimisation problem the world does not answer back. In a game it does: the result of my choice depends on what others choose, and they are reasoning in the same way about me. There may then be no choice that is best in itself. What can still be asked is whether a combination of choices is stable. A Nash equilibrium is a combination in which each player, looking at what the others are doing, has no reason to change alone. It is a statement about stability, and it promises neither fairness nor a good result for the group.

## Games, best responses and equilibrium

A finite game has players $1, \dots, n$. Player $i$ has a finite non-empty set $A_i$ of actions, also called pure strategies, and a payoff $u_i(a_1, \dots, a_n) \in \mathbb{R}$ that the player wants to be large. All players choose without seeing the choices of the others. We write $a_{-i}$ for the actions of everybody except $i$.

An action $a_i$ is a best response to $a_{-i}$ if $u_i(a_i, a_{-i}) \ge u_i(b, a_{-i})$ for every $b \in A_i$. A profile $a = (a_1, \dots, a_n)$ is a **pure Nash equilibrium** if every $a_i$ is a best response to $a_{-i}$.

An action $a$ of player $i$ is **strictly dominated** by $b$ if $u_i(b, a_{-i}) > u_i(a, a_{-i})$ for every $a_{-i}$. Such an action is never a best response, so it appears in no pure equilibrium. The standard example is the prisoner's dilemma, where the first number in each cell is the payoff of the row player:

| | silent | confess |
|---|---|---|
| **silent** | $-1,\ -1$ | $-3,\ 0$ |
| **confess** | $0,\ -3$ | $-2,\ -2$ |

Confessing dominates silence for the row player, since $0 > -1$ and $-2 > -3$, and by symmetry for the column player. The one equilibrium is (confess, confess), although both would prefer (silent, silent). Individual stability and collective benefit are different things.

## Mixed strategies

Some games have no pure equilibrium, so we let players choose at random. A **mixed strategy** $\sigma_i$ is a probability distribution on $A_i$. The players draw independently, the payoff becomes a [random variable](../../probability-and-statistics/probability/random-variables.md), and each player maximises its expectation

$$
u_i(\sigma) = \sum_{a} \sigma_1(a_1) \cdots \sigma_n(a_n)\, u_i(a_1, \dots, a_n) .
$$

A profile $\sigma$ is a **Nash equilibrium** if $u_i(\sigma_i, \sigma_{-i}) \ge u_i(\tau_i, \sigma_{-i})$ for every player $i$ and every mixed strategy $\tau_i$ of that player.

**Indifference principle.** The profile $\sigma$ is an equilibrium if and only if, for each player $i$, every action with $\sigma_i(a) > 0$ attains the maximum $M_i = \max_{b \in A_i} u_i(b, \sigma_{-i})$.

*Proof.* The expected payoff is a weighted average of the payoffs of pure actions:

$$
u_i(\tau_i, \sigma_{-i}) = \sum_{a \in A_i} \tau_i(a)\, u_i(a, \sigma_{-i}) \le M_i ,
$$

with equality exactly when $\tau_i$ puts all its weight on actions that attain $M_i$. The value $M_i$ is reached by a pure action, so $\sigma_i$ is a best response if and only if $u_i(\sigma) = M_i$, which is the stated condition. $\blacksquare$

Two consequences follow. It is enough to test deviations to pure actions, and a strictly dominated action has probability zero in every equilibrium.

## Two worked examples

**An inspection game.** An inspector chooses whether to inspect, at cost $1$. A worker chooses to work, with payoff $0$, or to shirk, which brings $1$ if unseen and $-3$ if caught. Undetected shirking costs the inspector $5$. The inspector's payoff comes first:

| | work | shirk |
|---|---|---|
| **inspect** | $-1,\ 0$ | $-1,\ -3$ |
| **do not** | $0,\ 0$ | $-5,\ 1$ |

In every cell someone wants to move, so there is no pure equilibrium. If one player used a pure action, the other would have a single best response, and we would be back to a pure profile; so both must mix. Let $q$ be the probability of inspection and $s$ that of shirking. The worker is indifferent when $0 = -3q + (1-q)$, so $q = \tfrac14$. The inspector is indifferent when $-1 = -5s$, so $s = \tfrac15$.

Now raise the penalty from $3$ to $9$. The worker's equation gives $q = \tfrac1{10}$, but $s$ stays at $\tfrac15$. When both players mix in a game with two actions each, as here, a player's probabilities are fixed by the payoffs of the *opponent*, which often surprises people at first sight.

**A game with three equilibria.** Two hunters each choose stag or hare. Hunting stag together pays $4$ each, hunting stag alone pays $0$, and hare pays $3$ whatever the other does. If the other hunts stag with probability $q$, stag pays $4q$ and hare pays $3$. The best response is stag for $q > \tfrac34$, hare for $q < \tfrac34$, and anything at $q = \tfrac34$. The two best-response graphs meet at three points: both stag, both hare, and both mixing with probability $\tfrac34$, which pays $3$ each.

![Best responses in the stag hunt: p and q are the probabilities that players 1 and 2 hunt stag. The three intersections, marked with dots, are the Nash equilibria.](../../../figures/optimisation/control-and-games/stag-hunt-best-responses.svg)

## Nash's existence theorem

**Theorem.** Every finite game has at least one Nash equilibrium, possibly in mixed strategies.

*Proof.* Let $\Sigma$ be the set of all mixed profiles. It is a product of simplices, hence a non-empty compact convex set in a Euclidean space. For a profile $\sigma$, a player $i$ and an action $a \in A_i$, let

$$
g_{i,a}(\sigma) = \max\{0,\ u_i(a, \sigma_{-i}) - u_i(\sigma)\}
$$

be the gain from switching to $a$. Define a new profile $F(\sigma)$ by shifting weight towards the profitable actions:

$$
F(\sigma)_i(a) = \frac{\sigma_i(a) + g_{i,a}(\sigma)}{1 + \sum_{b \in A_i} g_{i,b}(\sigma)} .
$$

The numerators are non-negative and add up to the denominator, so $F(\sigma) \in \Sigma$. The map $F$ is continuous, being built from polynomials, maxima and a division by a number that is at least $1$. By [Brouwer's fixed point theorem](../../topology/algebraic-topology/brouwer-fixed-point-theorem.md) there is a $\sigma$ with $F(\sigma) = \sigma$.

We show that this $\sigma$ is an equilibrium. Fix a player $i$. Since $u_i(\sigma)$ is the average of the numbers $u_i(a, \sigma_{-i})$ with weights $\sigma_i(a)$, some action $a$ with $\sigma_i(a) > 0$ satisfies $u_i(a, \sigma_{-i}) \le u_i(\sigma)$. For it $g_{i,a}(\sigma) = 0$, and the fixed point equation reads

$$
\sigma_i(a) = \frac{\sigma_i(a)}{1 + \sum_b g_{i,b}(\sigma)} .
$$

As $\sigma_i(a) > 0$, the sum is zero, so every $g_{i,b}(\sigma)$ is zero. No pure action improves on $u_i(\sigma)$, and by averaging no mixed one does. This holds for each $i$. $\blacksquare$

**Finiteness matters.** Let two players each name a positive integer; the larger wins $1$, and the other player, or both in a tie, get $0$. Against any mixed strategy, a large enough integer wins with probability as close to $1$ as we like. In an equilibrium both players would therefore have expected payoff $1$, but the two payoffs never add up to more than $1$. So this game has no equilibrium, even a mixed one.

## Common mistakes

- **Reading equilibrium as optimum.** In the prisoner's dilemma the equilibrium is worse for both players than another outcome.
- **Checking joint deviations.** The definition tests one player at a time. In the stag hunt (hare, hare) is an equilibrium, though both would gain by moving together.
- **Solving the indifference equations and stopping.** They cover the actions in use. One must also check that the probabilities lie in $[0,1]$ and that unused actions pay no more.
- **Deleting weakly dominated actions freely.** If $b$ is at least as good as $a$ in all cases and better in some, removing $a$ can remove an equilibrium. Strictly dominated actions carry no such risk.
- **Speaking of "the" equilibrium.** There may be several, and the definition does not say which will be played.

## Where it leads

When the interests of two players are exactly opposed, all equilibria give the same payoffs: this is the [minimax theorem](minimax-theorem.md). If players can sign agreements and divide the proceeds, the questions change, as in [cooperative games](cooperative-games-and-shapley-value.md). Games in which players move in turn with full information are treated in [game tree search](../../machine-learning/decisions-and-learning/game-tree-search.md) and in [combinatorial games](../../discrete-mathematics/combinatorics/combinatorial-games-and-nim.md).
