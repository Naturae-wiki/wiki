---
id: discrete-mathematics/combinatorics/combinatorial-games-and-nim
title: Combinatorial games and Nim
summary: Games without chance or hidden information, winning positions and the theory of Sprague and Grundy.
prerequisites: [discrete-mathematics/logic-and-proof/mathematical-induction, computer-architecture/digital-logic/binary-and-hexadecimal-numbers]
tags: [combinatorics, game-theory, algorithms]
aliases: [giochi combinatori, gioco del Nim, teorema di Sprague-Grundy]
references:
  - title: "Sprague-Grundy theorem. Nim"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/game_theory/sprague-grundy-nim.md
    license: CC-BY-SA-4.0
    note: Checked the assumptions on the games, the solution of Nim, the misère rule, the mex rule and the attributions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two players take turns removing counters from piles, and whoever takes the last one wins. Nothing is hidden and nothing is random, so in principle the outcome is settled before the first move: one of the two can force a win. The question is which one, and how. For the game of Nim the answer is a one-line calculation on binary numbers. More surprisingly, every game of the kind studied here behaves, for the purpose of winning, like a single pile of Nim.

## Which games

We consider games for two players who move alternately, with four conditions. Both players see the whole position. There is no chance. Both have the same moves available from each position; such games are called impartial, and chess is not one, since each player moves pieces of one colour. Finally, the game always ends, and a position allows finitely many moves. A player who has no move loses. This is normal play, and it agrees with "whoever takes the last counter wins".

Call a position losing if the player about to move loses against best play, and winning otherwise. The two classes are determined by two rules:

- a position is winning if at least one move leads to a losing position;
- a position is losing if every move leads to a winning position.

A position with no moves is losing, because the second rule is then satisfied with nothing to check. Every other position is classified after all the positions that can be reached from it. By [induction](../logic-and-proof/mathematical-induction.md) on the greatest possible number of remaining moves, each position belongs to exactly one class.

For example, let a move take 1, 2 or 3 counters from a single pile. Pile 0 is losing; 1, 2, 3 are winning, since they can move to 0; 4 is losing, since its moves lead to 3, 2, 1. The pattern repeats: the losing piles are the multiples of 4. The strategy is to answer a move of $m$ counters with $4 - m$.

## Nim

In Nim there are several piles, and a move takes any positive number of counters from one pile. Write the pile sizes in [binary](../../computer-architecture/digital-logic/binary-and-hexadecimal-numbers.md), one below the other, and in each column write 1 if the number of ones is odd and 0 if it is even. The result is the bitwise exclusive or of the sizes, called the nim-sum and written $a \oplus b \oplus \cdots$. It is addition in base two without carries. It is commutative and associative, and $a \oplus b = 0$ exactly when $a = b$.

**Theorem (Bouton).** The player about to move loses if the nim-sum of the piles is 0, and can win if it is not.

The proof checks the two rules above. With no counters left the nim-sum is 0, as it should be for a losing position.

*From nim-sum 0, every move leads to a non-zero nim-sum.* A move changes a pile $x$ into $y < x$, so the nim-sum changes from 0 to $0 \oplus x \oplus y$, and this is not 0 because $x \ne y$.

*From nim-sum $s \ne 0$, some move leads to 0.* Let $d$ be the position of the highest 1 in $s$. The column $d$ has an odd number of ones, so some pile $x$ has a 1 there. Replace it by $y = x \oplus s$. Above column $d$ nothing changes, and in column $d$ a 1 becomes 0, so $y < x$ and the move is legal. The new nim-sum is $s \oplus x \oplus y = s \oplus s = 0$.

## Worked example: piles 3, 4 and 5

In binary the piles are 011, 100 and 101. The units column contains two ones, the twos column one and the fours column two, so the nim-sum is 010, which is 2. It is not zero, and the player about to move can win. The highest 1 of the nim-sum is in the twos column, and only the pile of 3 has a 1 there. It must become $3 \oplus 2 = 1$: take 2 counters from it. The piles are now 1, 4, 5, with nim-sum $001 \oplus 100 \oplus 101 = 0$.

![Left: the piles 3, 4 and 5 in binary with the parity of each column below; the only odd column is the twos. Right: after taking 2 counters from the pile of 3 every column has an even number of ones, and the opponent is in a losing position.](../../../figures/discrete-mathematics/combinatorics/nim-columns.svg)

With two piles the theorem says that the second player wins exactly when the piles are equal. The strategy is then plain without binary numbers: whatever the opponent does to one pile, do the same to the other.

## Grundy values

Winning and losing is too little information when a game consists of several independent parts and each move is made in one of them. Such a combination is called a sum of games. Two losing parts give a losing sum, but two winning parts may give either result, as two piles of Nim show. A number does better than a yes or no.

For a set $S$ of non-negative integers, let $\operatorname{mex} S$ (minimum excluded value) be the smallest non-negative integer that is not in $S$. The Grundy value of a position $P$ is

$$
g(P) = \operatorname{mex}\{\, g(P') : P' \text{ can be reached from } P \text{ in one move} \,\}.
$$

A position without moves has value $\operatorname{mex}\varnothing = 0$. A position is losing exactly when its value is 0. Indeed, if $g(P) = 0$ no move leads to value 0, and if $g(P) > 0$ some move does, which are again the two rules. A Nim pile of $n$ counters has value $n$, by induction: its moves lead to the values $0, \dots, n-1$.

**Theorem (Sprague, Grundy).** The Grundy value of a sum is the nim-sum of the values of its parts.

*Proof for two parts* $P$ and $Q$, by induction on the greatest number of moves left; more parts follow by adding them one at a time. Let $a = g(P)$, $b = g(Q)$ and $s = a \oplus b$. We must show that the values reachable from the sum do not include $s$ but include every $t < s$.

A move in $P$ leads to a value $a' \ne a$, since $a$ is not among the values reachable from $P$. By the induction hypothesis the sum gets the value $a' \oplus b$, and this differs from $s$. The same is true of a move in $Q$. So $s$ is not reached.

Now let $t < s$ and $u = s \oplus t$. The highest 1 of $u$ is in a column where $s$ has 1 and $t$ has 0, because $t < s$. As $s = a \oplus b$, exactly one of $a$ and $b$ has a 1 in that column; say $a$. Then $a \oplus u < a$ as in the proof for Nim, and by the definition of mex some move in $P$ reaches the value $a \oplus u$. The sum then has value $a \oplus u \oplus b = s \oplus u = t$.

## Computing with the theorem

Let a move take 1, 3 or 4 counters from one pile. The rule turns directly into code.

```python
def mex(values):
    m = 0
    while m in values:
        m += 1
    return m

def grundy(limit, takes):
    g = []
    for n in range(limit + 1):
        g.append(mex({g[n - t] for t in takes if t <= n}))
    return g

g = grundy(15, (1, 3, 4))
print(g)

piles = (5, 10)
print(g[5] ^ g[10])
print([(i, t) for i, n in enumerate(piles) for t in (1, 3, 4)
       if t <= n and g[n - t] ^ g[piles[1 - i]] == 0])
```
```output
[0, 1, 0, 1, 2, 3, 2, 0, 1, 0, 1, 2, 3, 2, 0, 1]
2
[(0, 4)]
```

By hand, pile 4 can go to 3, 1 and 0 with values 1, 1 and 0, so its value is 2. The values repeat with period 7. This continues for ever, because each value depends only on the four before it, and the four values 0, 1, 0, 1 return at 7 to 10.

With piles of 5 and 10 the values are 3 and 1, the nim-sum is 2, and the player about to move wins. The program finds a single winning move: take 4 from the pile of 5. That leaves a pile of 1, with value 1, against a pile of value 1. Listing the outcomes of all pairs of piles would give the same answer with much more work.

## Common mistakes

The values are combined by exclusive or, not by addition: two piles of value 1 make a losing position, although $1 + 1 = 2$. A move may also raise the Grundy value of a part. The opponent can reverse such a move, returning the part to its earlier value, so it does not disturb the theory.

The theorem requires normal play. When the player who takes the last counter loses, called misère play, Nim needs a different ending: play as usual until a move would leave only piles of size 1 or 0, and then leave an odd number of ones instead of an even number. For other games misère play can be much more complicated.

Finally, a theory is not always a fast algorithm. The rule needs the values of all reachable positions, and for a game with a very large number of positions that is too many to list unless a pattern is found. For games that are not impartial, or that allow draws, programs use the search methods of artificial intelligence, such as minimax.
