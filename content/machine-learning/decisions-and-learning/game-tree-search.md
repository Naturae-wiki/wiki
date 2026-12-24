---
id: machine-learning/decisions-and-learning/game-tree-search
title: Game tree search
summary: Playing two-player games by looking ahead, with minimax, alpha-beta pruning and Monte Carlo tree search.
prerequisites: [algorithms-and-data-structures/graph-algorithms/depth-first-search, algorithms-and-data-structures/design-techniques/randomised-algorithms]
tags: [artificial-intelligence, search, games]
aliases: [minimax, potatura alfa-beta, ricerca su alberi di gioco]
references:
  - title: "Alpha-beta pruning"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning
    license: CC-BY-SA-4.0
    note: Checked the meaning of alpha and beta, the cutoff conditions, the worst case, the doubled depth with good ordering and iterative deepening. Does not cover Monte Carlo tree search.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

"If I go there, they will answer here, and then I can take the rook." A program for a board game does the same thing systematically. It explores the moves available, the replies to each, the replies to those, and works backwards from the ends of the game to the present position. The principle fits in one sentence: assume that the opponent answers as well as possible. The difficulty is the number of lines of play, which grows exponentially with the depth.

## Minimax

We consider games with two players who move in turn, with no hidden information and no dice, that end after finitely many moves, and in which one side's gain is the other's loss. Call the players MAX and MIN. Each final position $s$ has a value $u(s)$, the result for MAX; for MIN it is $-u(s)$.

The **game tree** has the current position at the root and an edge for each legal move. Define for each position

$$
v(s) = \begin{cases} u(s) & \text{if the game is over in } s, \\ \max_{s'} v(s') & \text{if MAX is to move}, \\ \min_{s'} v(s') & \text{if MIN is to move},\end{cases}
$$

where $s'$ runs over the positions reachable in one move.

**What the number means.** From $s$, MAX can make sure of at least $v(s)$ whatever MIN does, and MIN can hold MAX to at most $v(s)$. This follows by induction on the length of the longest game from $s$. In a final position there is nothing to prove. If MAX is to move, they pick a move to an $s'$ with $v(s') = v(s)$ and by induction secure that much. Whatever move MAX picks instead, it leads to some $s'$ with $v(s')\le v(s)$, and from there MIN can hold them to $v(s')$. The case of MIN is the mirror image. $\blacksquare$

The value is computed by [depth-first search](../../algorithms-and-data-structures/graph-algorithms/depth-first-search.md) of the tree. With $b$ moves in each position and depth $d$ there are $b^d$ leaves, while the memory only needs to hold the current path.

## Worked example with pruning

MAX has three moves A, B and C; MIN has three replies to each. The values of the nine final positions are $5, 8, 6$ after A, $3, 7, 9$ after B, and $6, 4, 2$ after C.

Minimax gives $\min(5,8,6) = 5$, $\min(3,7,9) = 3$ and $\min(6,4,2) = 2$, so MAX plays A and the value is $5$.

Now read the leaves from left to right and pay attention to what can still matter. After A we know that MAX can get $5$. The first reply to B gives $3$. So B is worth at most $3$, whatever the other two leaves are, and MAX will not choose it. They need not be looked at. After C the first leaf, $6$, leaves the question open; the second, $4$, settles that C is worth at most $4 < 5$. The last leaf is skipped. Six leaves were enough instead of nine.

![The example tree searched from left to right. After A has returned 5, a single reply is enough to reject B and two are enough to reject C, so three leaves are never visited. The values shown at B and C are upper bounds.](../../../figures/machine-learning/decisions-and-learning/alpha-beta-tree.svg)

## Alpha-beta pruning

The general method carries two numbers down the tree: $\alpha$, the best result that MAX can already secure elsewhere on the current path, and $\beta$, the best that MIN can. The search starts with $\alpha = -\infty$ and $\beta = +\infty$. At a MAX position each child's value may raise $\alpha$, at a MIN position it may lower $\beta$. As soon as $\alpha \ge \beta$ the remaining children are skipped.

**Why this is safe.** Suppose we are at a MIN position $s$ and some reply shows $v(s) \le \beta$, where now $\beta\le\alpha$. The number $\alpha$ comes from a MAX position higher up on the path, where another move already guarantees $\alpha$. If play went on to $s$, MAX would get at most $\beta \le \alpha$, so MAX loses nothing by avoiding that line. The exact value of $s$ cannot raise the value of that higher position, and therefore cannot change the value at the root. The case of a MAX position is symmetric. A cut-off position returns a bound and not its true value, as B and C do in the example.

**How much is saved.** The order of the moves decides. In the example the order $4, 6, 2$ after C would have saved one leaf more, for a total of $5$. In general, take a tree with $b$ moves everywhere and depth $d$. To prove that the root value is at least $v$, one needs a strategy for MAX: one move at each MAX position and *all* replies at each MIN position. If MAX moves first, this involves $b^{\lfloor d/2\rfloor}$ leaves, one factor $b$ for each move of MIN. To prove that it is at most $v$ one needs a strategy for MIN, with $b^{\lceil d/2\rceil}$ leaves. Playing the two strategies against each other leads to exactly one leaf, the only one they share. So, unless the value is known in advance to be the largest or smallest possible, as with a win in a game that has only wins, draws and losses, every method that finds it by looking at leaves must visit at least

$$
b^{\lceil d/2\rceil} + b^{\lfloor d/2\rfloor} - 1
$$

of them. Alpha-beta reaches this minimum when the best move is examined first at every position. For $b = 3$, $d = 2$ it is $3 + 3 - 1 = 5$, as found. For $b = 35$ and $d = 4$ it is $2449$ instead of $35^4 = 1\,500\,625$. The exponent is roughly halved, so in the same time one can look about twice as deep. In an unlucky order nothing at all is saved.

## Solving noughts and crosses

The program evaluates the empty board. It uses one function for both players: the value for the side to move is the largest of the *negated* values for the opponent.

```python
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]

def search(board, me, alpha, beta, order, prune):
    """Value for the side to move (1 win, 0 draw, -1 loss) and number of positions visited."""
    you = "O" if me == "X" else "X"
    if any(all(board[i] == you for i in line) for line in LINES):
        return -1, 1
    if " " not in board:
        return 0, 1
    best, visited = -2, 1
    for i in order:
        if board[i] == " ":
            v, n = search(board[:i] + me + board[i + 1:], you, -beta, -alpha, order, prune)
            best, visited = max(best, -v), visited + n
            alpha = max(alpha, best)
            if prune and alpha >= beta:
                break
    return best, visited

rows, centre = range(9), (4, 0, 2, 6, 8, 1, 3, 5, 7)
print("minimax            ", search(" " * 9, "X", -2, 2, rows, False))
print("alpha-beta, by rows", search(" " * 9, "X", -2, 2, rows, True))
print("alpha-beta, centre ", search(" " * 9, "X", -2, 2, centre, True))
```

```output
minimax             (0, 549946)
alpha-beta, by rows (0, 18297)
alpha-beta, centre  (0, 7275)
```

The value $0$ means a draw with best play. Pruning cuts $549\,946$ visits to $18\,297$, and trying the centre first, then the corners, to $7\,275$. The result is the same each time.

## When the end is too far

In chess the search cannot reach the ends of most games. One stops at a chosen depth and replaces $v(s)$ by an **evaluation** $\hat v(s)$, an estimate from material and position or from a neural network. The guarantee is lost: the search is exact for the shortened game with the estimated values, not for the real one. A loss just beyond the last level goes unnoticed, the so-called *horizon effect*, so programs extend the search in the middle of exchanges. They also store positions already evaluated, since the same position arises by different orders of moves, and search to depth $1, 2, 3, \dots$ in turn, using each result to order the moves of the next.

## Monte Carlo tree search

For the game of Go good evaluations were hard to write by hand, and there are hundreds of moves. **Monte Carlo tree search** estimates a position by playing from it many times, a use of [randomness](../../algorithms-and-data-structures/design-techniques/randomised-algorithms.md) to replace an exhaustive count. It stores a small tree with two numbers per position: $n$, the number of simulated games through it, and $w$, the points won there by the player who moved into it. It repeats four steps.

1. **Selection.** From the root, descend through the stored tree by choosing at each position the child with the largest

$$
\frac{w}{n} + c\sqrt{\frac{\ln N}{n}} ,
$$

   where $N$ is the number of visits of the parent.

2. **Expansion.** On reaching a position with untried moves, add one of its children.
3. **Simulation.** Play from there to the end, with random or quickly chosen moves.
4. **Update.** Add $1$ to $n$ along the path and the result to the $w$ of the player concerned.

The first term of the formula favours moves that have done well, the second those that have been tried little. With $c = \sqrt2$ let three moves have the records $4$ of $6$, $1$ of $3$ and $0$ of $1$, so $N = 10$. The scores are $0.667 + 0.876 = 1.543$, $0.333 + 1.239 = 1.572$ and $0 + 2.146 = 2.146$. The third move is tried next although it has lost its only game. At the end the program plays the move with the most visits.

Because better moves are simulated more often, the averages move from the results of random play towards those of good play, and the tree grows deepest along the promising lines. With this selection rule and enough simulations the choice is known to converge to a minimax move, which we quote without proof, but no useful time limit follows from this, and a narrow winning line among many losing ones can be missed for long. In strong modern programs a neural network suggests which moves to try and replaces the random games by an estimate of the value.

## Common mistakes

- **Treating a bound as a value.** A position cut off by alpha-beta returned only a bound; storing it as exact corrupts later searches.
- **Mixing up the point of view.** With the negated form, values, $\alpha$ and $\beta$ must all change sign and the last two swap places.
- **Assuming a weak opponent.** Minimax guards against the best reply. It may pass over a trap that would work against a weaker player.
- **Using it where it does not apply.** Hidden cards need mixed strategies, and dice add positions where an average over the throws is taken.

## Connections

Alpha-beta is a branch and bound method on a tree with two opposed goals. Where chance takes the place of the opponent, the minimum becomes an expectation and one is back at [Markov decision processes](markov-decision-processes.md). Learning evaluations from play belongs to [reinforcement learning](reinforcement-learning.md).
