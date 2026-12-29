---
id: optimisation/control-and-games/minimax-theorem
title: "Minimax theorem"
summary: "In a zero-sum game both players can guarantee the same value, proved through duality."
prerequisites: [optimisation/control-and-games/nash-equilibrium, optimisation/convex-optimisation/duality-in-optimisation]
tags: [game-theory, zero-sum-games, linear-programming]
aliases: [teorema del minimax, teorema di von Neumann, giochi a somma zero]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Minimax theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Minimax_theorem"
    license: "CC-BY-SA-4.0"
    note: "Checked von Neumann's theorem for bilinear functions on simplices, the max-min inequality, Sion's extension and the mention of linear programming duality, in words."
---

Two players share nothing: whatever one wins, the other loses. A cautious player may ask, "what can I be sure of, even if my opponent guesses my plan?" Each player has an answer to that question, and it looks as if a gap should remain between the two answers, since announcing a plan is a handicap. The minimax theorem says that the gap closes once players may choose at random. There is one number, the value of the game, that the first player can be sure to get on average and the second can be sure not to exceed. Revealing the probabilities, though not the outcome of the draw, costs nothing.

## Zero-sum games and the two guarantees

A zero-sum game with finitely many actions is a real $m \times n$ matrix $A$. The row player picks a row $i$, the column player picks a column $j$ at the same time, and the column player pays $a_{ij}$ to the row player. Mixed strategies are vectors in the simplices

$$
\Delta_m = \{x \in \mathbb{R}^m : x_i \ge 0,\ \textstyle\sum_i x_i = 1\}, \qquad \Delta_n = \{y \in \mathbb{R}^n : y_j \ge 0,\ \textstyle\sum_j y_j = 1\},
$$

and the expected payment is $x^{\mathsf T} A y$. The row player wants it large, the column player small.

If the row player commits to $x$, the worst case is $\min_y x^{\mathsf T} A y$. This is a weighted average of the entries of $A^{\mathsf T}x$, so its minimum over $y$ is the smallest entry, reached by a pure column. The best guarantees of the two players are

$$
\underline v = \max_{x \in \Delta_m} \min_{y \in \Delta_n} x^{\mathsf T} A y, \qquad \overline v = \min_{y \in \Delta_n} \max_{x \in \Delta_m} x^{\mathsf T} A y .
$$

The maximum and minimum exist because the simplices are compact and the inner functions are continuous. One inequality is always true. For all $x$ and $y$,

$$
\min_{y'} x^{\mathsf T} A y' \le x^{\mathsf T} A y \le \max_{x'} x'^{\mathsf T} A y ,
$$

and taking the maximum over $x$ on the left and the minimum over $y$ on the right gives $\underline v \le \overline v$.

## The theorem and its proof

**Theorem (von Neumann).** For every real $m \times n$ matrix $A$ we have $\underline v = \overline v$. In other words, there are a number $v$ and strategies $x^* \in \Delta_m$, $y^* \in \Delta_n$ with

$$
(A^{\mathsf T} x^*)_j \ge v \ \text{ for all } j, \qquad (A y^*)_i \le v \ \text{ for all } i .
$$

*Proof.* We use strong [duality](../convex-optimisation/duality-in-optimisation.md) for linear programs: if a linear program and its dual both have feasible points, both have optimal solutions, with equal optimal values.

**Step 1: positive entries.** Adding a constant $c$ to every entry of $A$ adds $c$ to $x^{\mathsf T}Ay$ for all mixed strategies, because the weights add up to one. Both guarantees shift by $c$ and the good strategies stay the same. So we may assume that every $a_{ij} > 0$.

**Step 2: two linear programs.** Consider

$$
\text{(P)} \quad \min \sum_i \xi_i \ \text{ with } A^{\mathsf T} \xi \ge \mathbf 1,\ \xi \ge 0, \qquad
\text{(D)} \quad \max \sum_j \eta_j \ \text{ with } A \eta \le \mathbf 1,\ \eta \ge 0,
$$

where $\mathbf 1$ is a vector of ones. They are dual to each other. Program (D) is feasible, since $\eta = 0$ works. Program (P) is feasible, since the entries of $A$ are positive and a vector $\xi$ with large equal entries works. By strong duality there are optimal $\xi^*$ and $\eta^*$ with a common value $s = \sum_i \xi^*_i = \sum_j \eta^*_j$.

**Step 3: rescaling.** The value $s$ is positive, because $\xi = 0$ violates $A^{\mathsf T}\xi \ge \mathbf 1$. Put

$$
v = \frac1s, \qquad x^* = \frac{\xi^*}{s}, \qquad y^* = \frac{\eta^*}{s} .
$$

Both vectors are non-negative with sum one, so they are mixed strategies. Dividing the constraints by $s$ gives $A^{\mathsf T} x^* \ge v\mathbf 1$ and $A y^* \le v \mathbf 1$.

**Step 4: conclusion.** The first inequality shows $\underline v \ge v$, the second $\overline v \le v$. With $\underline v \le \overline v$ all three numbers are equal. $\blacksquare$

What is used without proof here is strong duality itself. The argument also shows how to compute a solution: any method for [linear programming](../../algorithms-and-data-structures/design-techniques/linear-programming.md), such as the [simplex method](../convex-optimisation/simplex-method.md), solves a matrix game.

## A worked example

Let

$$
A = \begin{pmatrix} 3 & -1 \\ -2 & 1 \end{pmatrix} .
$$

With pure strategies the row player can guarantee $\max(-1, -2) = -1$, and the column player can hold the loss to $\min(3, 1) = 1$. There is a gap of $2$.

Now let the row player use row 1 with probability $p$. The payment is $3p - 2(1-p) = 5p - 2$ against column 1, and $-p + (1-p) = 1 - 2p$ against column 2. The guarantee is the smaller of the two. One line rises and the other falls, so the smaller is largest where they cross: $5p - 2 = 1 - 2p$ gives $p = \tfrac37$ and the value $v = \tfrac17$.

![Expected payment against each column as the row player varies p. The guarantee is the lower of the two lines, drawn thick; its highest point gives p = 3/7 and the value 1/7.](../../../figures/optimisation/control-and-games/matrix-game-lower-envelope.svg)

For the column player, let $q$ be the probability of column 1. The rows pay $4q - 1$ and $1 - 3q$, which are equal at $q = \tfrac27$, again with value $\tfrac17$.

The linear programs give the same answer. Add $3$ to all entries, obtaining rows $(6, 2)$ and $(1, 4)$. With both constraints tight, $6\xi_1 + \xi_2 = 1$ and $2\xi_1 + 4\xi_2 = 1$ give $\xi = (\tfrac{3}{22}, \tfrac{4}{22})$. Likewise $\eta = (\tfrac{2}{22}, \tfrac{5}{22})$. Both sums are $s = \tfrac{7}{22}$, which confirms optimality, and $v = \tfrac{22}{7} - 3 = \tfrac17$.

## Link with Nash equilibrium

Regard the matrix as a game with payoffs $x^{\mathsf T}Ay$ and $-x^{\mathsf T}Ay$. Then $(x^*, y^*)$ is a [Nash equilibrium](nash-equilibrium.md) if and only if $x^*$ attains $\underline v$ and $y^*$ attains $\overline v$.

*Proof.* Suppose that both are optimal, with common value $v$. Then $x^{*\mathsf T} A y \ge v$ for all $y$ and $x^{\mathsf T} A y^* \le v$ for all $x$. Hence $x^{*\mathsf T}Ay^* = v$, and neither player gains by deviating. Conversely, at an equilibrium

$$
\overline v \le \max_x x^{\mathsf T}Ay^* = x^{*\mathsf T}Ay^* = \min_y x^{*\mathsf T}Ay \le \underline v \le \overline v ,
$$

so equality holds throughout and both strategies are optimal. $\blacksquare$

It follows that all equilibria of a zero-sum game have the same payoff, and that equilibrium strategies can be combined freely: an optimal $x$ from one equilibrium and an optimal $y$ from another form a third. Neither property holds for general games, as the stag hunt on the page about equilibrium shows. Nash's existence theorem therefore gives a second proof of the minimax theorem.

## Where the hypotheses matter

The payment $x^{\mathsf T}Ay$ is linear in each variable, and the strategy sets are convex and compact. Both features are important.

- **Without the right shape.** Let $f(x,y) = (x-y)^2$ on $[0,1]\times[0,1]$, where $x$ maximises. Knowing $x$, the minimiser takes $y = x$, so $\max_x\min_y f = 0$. Knowing $y$, the maximiser moves to the farther end point, and the best $y = \tfrac12$ gives $\min_y\max_x f = \tfrac14$. The function is convex in $x$, where concavity would be needed.
- **Without compactness.** If two players name positive integers and the larger receives $1$ from the smaller, with $0$ for a tie, each player can be beaten with probability close to $1$ whatever mixed strategy is used. The lower guarantee is $-1$ and the upper one is $1$.

An extension due to Sion, not proved here, replaces the simplices by convex subsets of topological vector spaces, at least one of them compact, and the bilinear function by one that is quasi-concave and upper semicontinuous in $x$, and quasi-convex and lower semicontinuous in $y$, with a supremum or infimum where the extreme need not be attained.

## Common mistakes

- **Using the crossing point blindly.** If one row or column dominates, the lines may cross outside $[0,1]$, or both may rise. The rule is to maximise the lower envelope, not to equalise.
- **Forgetting the average.** The value is an expected payment. In the example a single round pays $3$, $-1$, $-2$ or $1$, and never $\tfrac17$.
- **Taking an optimal strategy as the best reply to everyone.** It protects against the worst case. Against an opponent who plays badly, another strategy may earn more.
- **Applying the theorem to games that are not zero-sum.** There, guaranteed payoffs and equilibrium payoffs can differ.

## Where it leads

Minimax reasoning applied move by move is the basis of [game tree search](../../machine-learning/decisions-and-learning/game-tree-search.md). When players can gain by joining forces, the subject becomes that of [cooperative games](cooperative-games-and-shapley-value.md).
