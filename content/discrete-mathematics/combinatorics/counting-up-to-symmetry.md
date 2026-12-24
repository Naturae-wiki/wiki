---
id: discrete-mathematics/combinatorics/counting-up-to-symmetry
title: Counting up to symmetry
summary: Counting colourings that differ after rotation or reflection, with Burnside's lemma.
prerequisites: [discrete-mathematics/combinatorics/permutations-and-combinations, algebra/group-theory/finite-groups]
tags: [combinatorics, group-actions, symmetry]
aliases: [lemma di Burnside, conteggio a meno di simmetrie, formula di Cauchy-Frobenius]
references:
  - title: "Burnside's lemma / Pólya enumeration theorem"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/combinatorics/burnside.md
    license: CC-BY-SA-4.0
    note: Checked the statement of the lemma, the cycle-counting form for colourings and the earlier work of Cauchy and Frobenius.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

How many different necklaces can be made from four beads, each black or white? There are $2^4 = 16$ ways to colour four numbered positions, but a necklace can be turned, and a turned necklace is the same necklace. Dividing by the 4 rotations gives 4, which is wrong: the all-black colouring has not been counted four times but once. Counting up to symmetry needs a correction for the colourings that are themselves symmetric. Burnside's lemma makes that correction in a simple way: the answer is the average, over all symmetries, of the number of colourings each symmetry leaves unchanged.

## Orbits and stabilisers

Let $X$ be a finite set, here the colourings, and let $G$ be a [finite group](../../algebra/group-theory/finite-groups.md) acting on it. This means that each $g \in G$ sends each $x \in X$ to an element $gx \in X$, with $ex = x$ for the identity $e$ and $g(hx) = (gh)x$. Two colourings count as the same when some $g$ carries one to the other. This is an equivalence relation: the identity makes it reflexive, inverses make it symmetric, and products make it transitive. Its classes are called orbits, and the task is to count them.

For $x \in X$ the stabiliser $G_x$ is the set of $g$ with $gx = x$. It is a subgroup of $G$. The size of the orbit and the size of the stabiliser are linked by

$$
|\text{orbit of } x| \cdot |G_x| = |G| .
$$

To see this, sort the elements of $G$ according to where they send $x$. There is one class for each element $y$ of the orbit. If $h$ is one element that sends $x$ to $y$, then $gx = y$ holds exactly when $h^{-1}gx = x$, that is, when $g = hs$ with $s \in G_x$. Different $s$ give different $hs$, so every class has $|G_x|$ members.

A colouring without symmetry thus has a full orbit of $|G|$ elements, and a symmetric one has a smaller orbit.

## Burnside's lemma

For $g \in G$ let $\operatorname{Fix}(g)$ be the set of $x \in X$ with $gx = x$. Then

$$
\text{number of orbits} = \frac{1}{|G|} \sum_{g \in G} |\operatorname{Fix}(g)| .
$$

The proof counts in two ways the pairs $(g, x)$ with $gx = x$. Grouped by $g$, there are $\sum_g |\operatorname{Fix}(g)|$ of them. Grouped by $x$, there are $\sum_x |G_x|$. In the second sum replace $|G_x|$ by $|G|$ divided by the size of the orbit of $x$. An orbit with $m$ elements contributes $m$ terms equal to $|G|/m$, in total $|G|$, whatever $m$ is. So the second sum is $|G|$ times the number of orbits, and dividing by $|G|$ gives the lemma.

Each orbit, large or small, contributes the same amount to the sum. This is precisely the correction that plain division misses.

## Worked example: necklaces with four beads

Number the positions 0 to 3 around the circle. The group has the four rotations. A colouring is unchanged by a rotation when every position has the same colour as the position it is moved to.

- The identity fixes all 16 colourings.
- A quarter turn moves $0 \to 1 \to 2 \to 3 \to 0$, so all four colours must agree: 2 colourings. The same holds for the three-quarter turn.
- The half turn exchanges 0 with 2 and 1 with 3. Each pair can have either colour: $2^2 = 4$ colourings.

The number of necklaces is $(16 + 2 + 4 + 2)/4 = 24/4 = 6$. The figure lists them.

![The 16 black and white colourings of four positions on a circle, one orbit in each row. Turning a colouring by a quarter circle gives the next one in its row. Orbits of size 1, 2 and 4 belong to colourings fixed by 4, 2 and 1 rotations, and in every row the size times the number of these rotations is 4.](../../../figures/discrete-mathematics/combinatorics/necklace-orbits.svg)

## Colourings and cycles

The pattern in the example is general. Suppose $G$ permutes $n$ positions and each position receives one of $k$ colours. A colouring is fixed by $g$ exactly when it is constant on each cycle of the permutation $g$: following a cycle, every position must have the colour of the next. One colour can be chosen freely per cycle, so if $c(g)$ is the number of cycles, counting the fixed points as cycles of length 1, then

$$
|\operatorname{Fix}(g)| = k^{c(g)}, \qquad \text{number of orbits} = \frac1{|G|}\sum_{g\in G} k^{c(g)} .
$$

This is a special case of Pólya's enumeration theorem, whose full form also records how many times each colour is used.

For necklaces of $n$ beads, rotation by $r$ positions sends $i$ to $i + r$ modulo $n$. Starting anywhere, one returns after $n/\gcd(n, r)$ steps, so all cycles have that length and there are $\gcd(n, r)$ of them. The number of necklaces is $\frac1n\sum_{r=0}^{n-1} k^{\gcd(n,r)}$, with $\gcd(n, 0) = n$. If $n$ is a prime $p$, only $r = 0$ has more than one cycle, and the count is $(k^p + (p-1)k)/p$. That this is an integer gives another proof that $p$ divides $k^p - k$, which is Fermat's little theorem.

## Allowing reflections

A real necklace can also be lifted and turned over. The group is then the dihedral group with 8 elements: the four rotations and four reflections. Two of the reflections have an axis through two opposite beads; they fix these beads and exchange the other two, so they have 3 cycles. The other two have an axis between beads and exchange them in two pairs, so they have 2 cycles. With $k$ colours the count is

$$
\frac{k^4 + k^2 + 2k + 2k^3 + 2k^2}{8} = \frac{k^4 + 2k^3 + 3k^2 + 2k}{8} .
$$

For $k = 2$ this is $(16 + 16 + 12 + 4)/8 = 6$, the same as before, so with two colours no pair of distinct necklaces is related only by a reflection. With $k = 3$ rotations give $(81 + 3 + 9 + 3)/4 = 24$, and reflections reduce this to $(81 + 54 + 27 + 6)/8 = 21$. There are three pairs of mirror images, such as the necklaces that read 0, 0, 1, 2 and 0, 0, 2, 1.

A short program can confirm such counts by building the orbits directly.

```python
from itertools import product

def orbits(n, k, reflections=False):
    moves = [[(i + r) % n for i in range(n)] for r in range(n)]
    if reflections:
        moves += [[(r - i) % n for i in range(n)] for r in range(n)]
    seen, count = set(), 0
    for x in product(range(k), repeat=n):
        if x not in seen:
            count += 1
            seen |= {tuple(x[i] for i in m) for m in moves}
    return count

print(orbits(4, 2), orbits(4, 2, True))
print(orbits(4, 3), orbits(4, 3, True))
print(orbits(6, 2), orbits(6, 2, True))
```
```output
6 6
24 21
14 13
```

For large $n$ the listing is hopeless, since it visits $k^n$ colourings, while the formula needs one term per symmetry.

## A solid example: the faces of a cube

The rotations of a cube form a group of 24 elements. Acting on the six faces, they have the following cycles.

| Rotation | How many | Cycles on the faces | Fixed with 2 colours |
|---|---|---|---|
| identity | 1 | 6 | 64 |
| quarter turn, axis through two faces | 6 | 3 | 8 |
| half turn, axis through two faces | 3 | 4 | 16 |
| third of a turn, axis through two corners | 8 | 2 | 4 |
| half turn, axis through two edges | 6 | 3 | 8 |

The sum is $64 + 48 + 48 + 32 + 48 = 240$, so there are $240/24 = 10$ cubes with faces in two colours. A direct count agrees: with 0, 1, 2 and 3 black faces there are 1, 1, 2 and 2 cubes, and exchanging the colours gives $2, 1, 1$ for 4, 5 and 6, in all 10.

## Common mistakes

The sum runs over all elements of the group, including the identity, and not over types of symmetry: a type with 8 rotations counts 8 times. The set of symmetries must be a group. If rotations by 0 and 90 degrees are used without the others, the lemma does not apply.

The answer depends on which symmetries are admitted, and that is a decision about the problem. Beads on a table that may be turned but not flipped need rotations only.

Plain division by $|G|$ is right when no symmetry but the identity fixes anything. Seating $n$ different people at a round table is such a case, for $n \ge 1$: every rotation other than the identity moves everybody, so there are $n!/n = (n-1)!$ seatings up to rotation. In general division gives a lower bound, because the other terms of the sum are not negative. When $k$ is large, the identity's term $k^n$ dominates and the bound is close, provided no other element of the group fixes all the positions.
