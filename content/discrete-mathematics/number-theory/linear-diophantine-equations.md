---
id: discrete-mathematics/number-theory/linear-diophantine-equations
title: Linear Diophantine equations
summary: Integer solutions of linear equations, when they exist and how to list them all.
prerequisites: [discrete-mathematics/number-theory/euclidean-algorithm]
tags: [number-theory, integers, algorithms]
aliases: [equazioni diofantee lineari]
references:
  - title: "Linear Diophantine Equation"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/linear-diophantine-equation.md
    license: CC-BY-SA-4.0
    note: Checked the solvability condition, the particular solution from the extended Euclidean algorithm and the general solution.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A shop sells pens in boxes of 12 and boxes of 21, and you want exactly 150 pens. Over the real numbers the equation $12x + 21y = 150$ is a line, and every point of the line is a solution. Boxes cannot be cut, though, so only the points of the line whose two coordinates are both integers matter. An equation whose unknowns must be integers is called Diophantine, and it raises questions that real equations do not: is there any solution at all, and if there is one, where are the others? For linear equations both questions have complete answers, and the [Euclidean algorithm](euclidean-algorithm.md) computes them.

## When a solution exists

Let $a$, $b$, $c$ be integers with $a$ and $b$ not both zero, and let $g = \gcd(a, b)$. The equation

$$
ax + by = c
$$

has a solution in integers $x$, $y$ if and only if $g$ divides $c$.

One direction is a divisibility argument. If $x$ and $y$ are integers, then $g$ divides $a$ and $b$, hence it divides $ax$, $by$ and their sum. A sum that equals $c$ therefore forces $g \mid c$.

The other direction is constructive. The extended Euclidean algorithm returns integers $u$ and $v$ with $au + bv = g$ (Bézout's identity). If $c = kg$ for an integer $k$, multiplying the identity by $k$ gives $a(ku) + b(kv) = c$, so

$$
x_0 = \frac{c}{g}\,u, \qquad y_0 = \frac{c}{g}\,v
$$

is a solution. For instance $6x + 10y = 7$ has none, because the left side is even whatever the integers are, while $6x + 10y = 8$ has some.

The excluded case $a = b = 0$ is trivial: the equation reads $0 = c$, which holds for every pair or for no pair.

## All the solutions

Suppose from now on that $a$ and $b$ are both non-zero, and that $(x_0, y_0)$ is one solution. Then the complete set of solutions is

$$
x = x_0 + \frac{b}{g}\,t, \qquad y = y_0 - \frac{a}{g}\,t, \qquad t \in \mathbb{Z}.
$$

Each of these pairs works, because the two changes cancel: $a \cdot \frac{b}{g}t - b \cdot \frac{a}{g}t = 0$.

There are no others. Let $(x, y)$ be any solution. Subtracting $ax_0 + by_0 = c$ from $ax + by = c$ and dividing by $g$ gives

$$
\frac{a}{g}(x - x_0) = -\frac{b}{g}(y - y_0).
$$

So $b/g$ divides the product $\frac{a}{g}(x - x_0)$. The integers $a/g$ and $b/g$ are coprime, since a common factor $d > 1$ would make $dg$ a common divisor of $a$ and $b$ larger than $g$. A number that divides a product and is coprime to one factor divides the other factor, hence $x - x_0 = \frac{b}{g}t$ for some integer $t$. Substituting this and dividing by $b/g$, which is not zero, gives $y - y_0 = -\frac{a}{g}t$.

Geometrically, the solutions are equally spaced points on a line. The step from one to the next is the vector $(b/g, -a/g)$, and it does not depend on $c$: changing $c$ to another multiple of $g$ slides the line but keeps the spacing.

## Worked example: the boxes of pens

Take $12x + 21y = 150$. The Euclidean algorithm on 21 and 12 gives

$$
21 = 1\cdot 12 + 9, \qquad 12 = 1\cdot 9 + 3, \qquad 9 = 3\cdot 3 + 0,
$$

so $g = 3$. Since $150 = 50 \cdot 3$, solutions exist. Working backwards,

$$
3 = 12 - 9 = 12 - (21 - 12) = 2\cdot 12 - 1\cdot 21,
$$

so $u = 2$ and $v = -1$. Multiplying by 50 gives the particular solution $x_0 = 100$, $y_0 = -50$, and indeed $1200 - 1050 = 150$. With $b/g = 7$ and $a/g = 4$, all solutions are

$$
x = 100 + 7t, \qquad y = -50 - 4t.
$$

A shop cannot sell $-50$ boxes, so we also need $x \ge 0$ and $y \ge 0$. The first condition says $t \ge -100/7$, that is $t \ge -14$ for an integer; the second says $t \le -12.5$, that is $t \le -13$. Two values remain. For $t = -14$ we get $(2, 6)$, and for $t = -13$ we get $(9, 2)$. Check: $24 + 126 = 150$ and $108 + 42 = 150$.

![Integer points on the line 12x + 21y = 150. Consecutive solutions differ by 7 in x and by 4 in y in the opposite direction; two of them, (2, 6) and (9, 2), have both coordinates non-negative (filled circles).](../../../figures/discrete-mathematics/number-theory/linear-diophantine-equations.svg)

The number of admissible solutions could have been estimated beforehand. The part of the line with both coordinates non-negative runs from $x = 0$ to $x = 150/12 = 12.5$, and solutions come every 7 units of $x$. An interval of length 12.5 contains either one or two points of such a sequence, whatever the offset. When $c$ is a multiple of $g$ and the segment is at least one step long, that is $c/a \ge b/g$, at least one non-negative solution is certain.

The same steps in code, with the constraint that both unknowns are non-negative (here $a$ and $b$ are assumed positive):

```python
def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    g, u, v = extended_gcd(b, a % b)
    return g, v, u - (a // b) * v

def non_negative_solutions(a, b, c):
    g, u, _ = extended_gcd(a, b)
    if c % g:
        return []
    step = b // g
    x = (u * (c // g)) % step          # smallest x >= 0
    return [(s, (c - a * s) // b) for s in range(x, c // a + 1, step)]

print(non_negative_solutions(12, 21, 150))
print(non_negative_solutions(12, 21, 100))
```

```output
[(2, 6), (9, 2)]
[]
```

## Which amounts can be paid without change

With non-negative unknowns, divisibility by $g$ is no longer enough. Coins of 4 and 7 have greatest common divisor 1, yet they cannot pay 1, 2 or 3. For positive coprime $a$ and $b$ the exact limit is known: every $c > ab - a - b$ can be written as $ax + by$ with $x, y \ge 0$, and $c = ab - a - b$ cannot.

To see why, note that among all solutions the values of $x$ are spaced by $b$, so exactly one solution has $0 \le x \le b - 1$. Any other solution with $x \ge 0$ has a larger $x$ and so a smaller $y$. A non-negative solution therefore exists exactly when this particular one has $y \ge 0$. If $c > ab - a - b$, then

$$
by = c - ax \ge c - a(b-1) > -b,
$$

so $y > -1$, and being an integer $y \ge 0$. If $c = ab - a - b$, the special solution is $x = b - 1$, $y = -1$, which is not allowed.

For 4 and 7 the bound is $28 - 11 = 17$. The amount 17 is impossible, since $17$, $13$, $9$, $5$, $1$ (after removing zero to four 4s) are not multiples of 7, while $18 = 4 + 14$, $19 = 12 + 7$, $20 = 5\cdot 4$ and $21 = 3 \cdot 7$; four consecutive amounts are enough, because adding 4s reaches all the later ones.

## More unknowns, and a link to congruences

The criterion extends to any number of unknowns, with coefficients not all zero: $a_1x_1 + \dots + a_nx_n = c$ has integer solutions if and only if the greatest common divisor of all the coefficients divides $c$. The proof merges two terms at a time, because the values taken by $a_1x_1 + a_2x_2$ are exactly the multiples of $\gcd(a_1, a_2)$. For $6x + 10y + 15z = 1$, replace $6x + 10y$ by $2w$ and solve $2w + 15z = 1$ with $w = -7$, $z = 1$. Then $6x + 10y = -14$ has the solution $x = 1$, $y = -2$, and $6 - 20 + 15 = 1$. No two of the three coefficients are coprime, but together they have no common factor.

The equation $ax + by = c$ with $b \neq 0$ also says that $ax$ and $c$ differ by a multiple of $b$. In the language of [modular arithmetic](modular-arithmetic.md) this is the congruence $ax \equiv c \pmod b$, with $y$ hidden. The case $c = 1$ finds the inverse of $a$ modulo $b$, and combining two congruences, as in the [Chinese remainder theorem](chinese-remainder-theorem.md), comes down to one linear Diophantine equation.

## Common mistakes

The step between solutions is $(b/g, -a/g)$, not $(b, -a)$. In the example, moving by $(21, -12)$ from $(2, 6)$ gives true solutions but skips $(9, 2)$. A related slip is to forget the factor $c/g$: the pair $(u, v)$ solves the equation with right side $g$, not $c$. The factor multiplies the particular solution only, never the step.

Finally, "no solution" and "no non-negative solution" are different statements. The equation $4x + 7y = 17$ has infinitely many integer solutions, for example $(6, -1)$, although 17 cannot be paid in coins of 4 and 7. Linear equations are also the friendly case. No algorithm can decide solvability in integers for every polynomial equation in several unknowns.
