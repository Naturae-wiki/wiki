---
id: optimisation/control-and-games/cooperative-games-and-shapley-value
title: "Cooperative games and the Shapley value"
summary: "Sharing the gains of a coalition fairly, from axioms to a formula."
prerequisites: [optimisation/control-and-games/nash-equilibrium, discrete-mathematics/combinatorics/permutations-and-combinations]
tags: [game-theory, shapley-value, fair-division]
aliases: [valore di Shapley, giochi cooperativi, giochi a utilità trasferibile]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Shapley value"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Shapley_value"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: four axioms, uniqueness theorem, average over orderings, glove game set-up, gain from positive synergy. Formulas derived on the page; core and runway not checked there."
---

Three people work together and earn more than they would separately. How should they divide the result? Paying each one what the group would lose without them sounds reasonable, but those amounts rarely add up to the total. The Shapley value repairs the idea. Imagine that the members arrive one at a time, in random order, and that each receives what their arrival adds. The average over all orders is the share. What makes this recipe more than a clever guess is a theorem: it is the one rule that satisfies four simple requirements of fairness.

## Coalitions and their worth

In a [non-cooperative game](nash-equilibrium.md) we list actions and look for stable choices. Here we suppose that agreements can be enforced and that the proceeds can be divided like money, and we record only what each group can achieve.

A **cooperative game** is a finite set of players $N = \{1, \dots, n\}$ with a function $v$ that assigns a real number $v(S)$ to every subset $S \subseteq N$, with $v(\varnothing) = 0$. A subset is called a coalition, and $v(S)$ is its worth. An allocation rule $\varphi$ assigns to each game $v$ on $N$ a vector $(\varphi_1(v), \dots, \varphi_n(v))$ of shares.

The **marginal contribution** of $i$ to a coalition $S$ not containing $i$ is $v(S \cup \{i\}) - v(S)$. We ask four things of a rule.

- **Efficiency:** $\sum_{i \in N} \varphi_i(v) = v(N)$.
- **Symmetry:** if $v(S \cup \{i\}) = v(S \cup \{j\})$ for every $S$ containing neither $i$ nor $j$, then $\varphi_i(v) = \varphi_j(v)$.
- **Null player:** if all marginal contributions of $i$ are zero, then $\varphi_i(v) = 0$.
- **Additivity:** $\varphi(v + w) = \varphi(v) + \varphi(w)$ for any two games on $N$.

## The formula

Let $\pi$ be an ordering of the players and $P_i(\pi)$ the set of those who come before $i$. The **Shapley value** is

$$
\varphi_i(v) = \frac{1}{n!} \sum_{\pi} \bigl[ v(P_i(\pi) \cup \{i\}) - v(P_i(\pi)) \bigr] .
$$

Many orderings give the same set $S = P_i(\pi)$. The members of $S$ can be arranged in $|S|!$ ways before $i$, and the others in $(n - |S| - 1)!$ ways after, by the usual count of [permutations](../../discrete-mathematics/combinatorics/permutations-and-combinations.md). Grouping the terms,

$$
\varphi_i(v) = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|!\,(n-|S|-1)!}{n!} \bigl[ v(S \cup \{i\}) - v(S) \bigr] .
$$

For three players the weights are $\tfrac13$ for the empty set, $\tfrac16$ for each single player and $\tfrac13$ for the pair.

## The theorem

**Theorem (Shapley).** For a fixed finite set $N$, the Shapley value satisfies efficiency, symmetry, the null player property and additivity, and it is the only rule on all games on $N$ that does.

*Proof that it satisfies them.* For one ordering $\pi$ the marginal contributions telescope: they add up to $v(N) - v(\varnothing) = v(N)$. Averaging gives efficiency. Additivity and the null player property can be read off the formula, which is linear in $v$ and contains only marginal contributions of $i$.

For symmetry, let $i$ and $j$ be interchangeable, and pair each ordering $\pi$ with the ordering $\pi'$ in which $i$ and $j$ trade places. If $i$ precedes $j$ in $\pi$, then $S = P_i(\pi) = P_j(\pi')$ contains neither, and $v(S \cup \{i\}) - v(S) = v(S \cup \{j\}) - v(S)$. If $j$ precedes $i$ in $\pi$, then $P_i(\pi) = S \cup \{j\}$ and $P_j(\pi') = S \cup \{i\}$ for some $S$ containing neither. The contributions are $v(S \cup \{i,j\}) - v(S \cup \{j\})$ and $v(S \cup \{i,j\}) - v(S \cup \{i\})$, which are equal. As $\pi$ runs over all orderings so does $\pi'$, hence $\varphi_i(v) = \varphi_j(v)$.

*Proof of uniqueness.* For each non-empty $T \subseteq N$ define the unanimity game $u_T$, with $u_T(S) = 1$ if $T \subseteq S$ and $u_T(S) = 0$ otherwise.

**These games form a basis.** Games on $N$ form a vector space of dimension $2^n - 1$, one coordinate for each non-empty coalition, and there are $2^n - 1$ unanimity games. Suppose that $\sum_T c_T u_T = 0$ with some coefficient not zero. Choose $T_0$ with $c_{T_0} \ne 0$ and as few elements as possible. Evaluating at $T_0$ leaves only the terms with $T \subseteq T_0$, and all of these except $T = T_0$ have $c_T = 0$. So $c_{T_0} = 0$, a contradiction. The games are independent, hence a basis.

**The axioms decide the rule on multiples of $u_T$.** In the game $c\,u_T$ a player outside $T$ is null and receives $0$. Two players in $T$ are interchangeable, since a coalition missing either of them is worth $0$, so they receive equal shares. By efficiency these add up to $c$, and each member of $T$ receives $c/|T|$.

**Additivity finishes.** Any game can be written $v = \sum_T c_T u_T$, so a rule with the four properties must give

$$
\varphi_i(v) = \sum_{T \ni i} \frac{c_T}{|T|} .
$$

At most one rule does this, and the Shapley value is one. $\blacksquare$

## Two worked examples

**Gloves.** Players 1 and 2 own a right glove each, player 3 a left glove, and a pair is worth $1$. So $v(S) = 1$ if $S$ contains player 3 and at least one of the others, and $0$ otherwise. Player 1 adds something only when arriving right after player 3 alone, in the order $3, 1, 2$; hence $\varphi_1 = \tfrac16$. By symmetry $\varphi_2 = \tfrac16$, and by efficiency $\varphi_3 = \tfrac23$. Directly, player 3 adds $1$ unless arriving first, which happens in $4$ of the $6$ orders, and $\tfrac46 = \tfrac23$.

**A shared runway.** Three aircraft need runways costing $6$, $10$ and $15$. One runway long enough for the largest serves all, so the cost of a coalition is the largest cost in it. The theorem applies to costs just as to gains. Split the runway into sections costing $6$, $4$ and $5$. Each section defines its own game: its cost is due if the coalition contains an aircraft that uses it. Within a section, non-users are null and users are interchangeable, so users share equally. Adding the sections,

$$
\varphi_1 = \tfrac63 = 2, \qquad \varphi_2 = 2 + \tfrac42 = 4, \qquad \varphi_3 = 4 + 5 = 9 ,
$$

and $2 + 4 + 9 = 15$. As a check with orderings, aircraft 1 adds $6$ when it comes first, in $2$ of the $6$ orders, and $0$ otherwise, so its average is $\tfrac{12}{6} = 2$.

![The runway example. Each section of the runway is divided equally among the aircraft that use it; the numbers in the blocks are the resulting charges, and row totals are the Shapley values.](../../../figures/optimisation/control-and-games/runway-cost-shares.svg)

## What happens without an axiom

Uniqueness needs the axioms together. Two examples on the glove game show it.

- **Without symmetry**, fix one ordering and pay each player the marginal contribution in it. This is efficient, additive and gives nothing to null players. The order $1, 2, 3$ yields $(0, 0, 1)$.
- **Without additivity**, divide $v(N)$ equally among the players who are not null. Interchangeable players are both null or both not null, so symmetry holds, as do the other two properties. The result is $(\tfrac13, \tfrac13, \tfrac13)$.

Additivity is the least obvious requirement as a matter of fairness, and the one to question if the result seems wrong for a particular application.

## Fairness and stability

A share can be fair in Shapley's sense and still give a group reason to leave. The **core** is the set of allocations with $\sum_{i\in N} x_i = v(N)$ and $\sum_{i \in S} x_i \ge v(S)$ for every coalition $S$. In the glove game we need $x_1 + x_3 \ge 1$ and $x_2 + x_3 \ge 1$ with total $1$, hence $x_2 \le 0$ and $x_1 \le 0$. As single players need $x_i \ge 0$, the core contains just $(0, 0, 1)$. The Shapley value $(\tfrac16, \tfrac16, \tfrac23)$ lies outside: players 1 and 3 together receive $\tfrac56$ but could earn $1$.

One stability property does hold in a wide class. Call $v$ **superadditive** if $v(S \cup T) \ge v(S) + v(T)$ for disjoint $S$ and $T$. Then every marginal contribution satisfies $v(S \cup \{i\}) - v(S) \ge v(\{i\})$, and so does their average: $\varphi_i(v) \ge v(\{i\})$. No single player loses by joining.

## Common mistakes and where it leads

- **Averaging over coalitions with equal weights.** The weights depend on the size of $S$. In the glove game, equal weights $\tfrac14$ would give $\tfrac14, \tfrac14, \tfrac34$, with sum $\tfrac54$ instead of $1$.
- **Calling players symmetric because they look alike.** What counts is their effect on every coalition.
- **Expecting a cheap computation.** The formula runs over $2^{n-1}$ coalitions for each player. For large $n$ one often averages over a random sample of orderings, which is justified by the [law of large numbers](../../probability-and-statistics/probability/law-of-large-numbers.md).

The glove game is also a voting game in which player 3 must be joined by at least one other member, and the same numbers then measure voting power. When players cannot bind themselves to agreements, one returns to equilibrium and, for opposed interests, to the [minimax theorem](minimax-theorem.md).
