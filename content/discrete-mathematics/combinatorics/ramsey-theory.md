---
id: discrete-mathematics/combinatorics/ramsey-theory
title: Ramsey theory
summary: Large enough structures contain order, shown by the party problem and its bounds.
prerequisites: [discrete-mathematics/combinatorics/inclusion-exclusion-and-pigeonhole, discrete-mathematics/graph-theory/graph-colouring]
tags: [combinatorics, graph-theory, probabilistic-method]
aliases: [teoria di Ramsey, teorema di Ramsey, numeri di Ramsey]
references:
  - title: "Ramsey's theorem"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ramsey%27s_theorem
    license: CC-BY-SA-4.0
    note: Checked the two-colour statement, the recursive bound and its parity improvement, the small known values and the range for R(5,5).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Invite six people to a party. Whoever they are, there will be three who all know each other or three who are all strangers to each other. With five people this can fail. The example is the smallest interesting case of a general fact: in a structure that is large enough, some regular part must appear, however hard one tries to avoid it. Ramsey theory studies such facts and asks how large is large enough. The existence proofs are often short. The sizes are often unknown.

## The party problem

Draw a point for each person and join every two points, by a red line if the two know each other and a blue line if they do not. The result is the complete graph $K_6$ with its edges in two colours. This is a colouring of edges, unlike the vertex [colourings](../graph-theory/graph-colouring.md) used for timetables, and neighbouring edges may share a colour. The claim is that there is a triangle with three edges of one colour, called a monochromatic triangle.

Pick any vertex $v$. Five edges leave it, in two colours, so by the [pigeonhole principle](inclusion-exclusion-and-pigeonhole.md) at least $\lceil 5/2 \rceil = 3$ of them have the same colour, say red. Let them go to $a$, $b$, $c$. If any of the edges $ab$, $bc$, $ca$ is red, it forms a red triangle with $v$. If none is, all three are blue and $abc$ is a blue triangle. If the three edges at $v$ are blue, the same argument holds with the colours exchanged.

Five people are not enough. Place them on a circle, join neighbours in red and the others in blue. The red edges form a cycle of length 5, which has no triangle, and so do the blue ones.

![Left: the edges of the complete graph on five vertices, with sides of the pentagon solid red and diagonals dashed blue; neither colour contains a triangle. Right: the argument for six. Vertex v has three solid red edges to a, b and c; if one of the dotted edges among a, b, c were red there would be a red triangle with v, and otherwise a, b, c form a blue triangle.](../../../figures/discrete-mathematics/combinatorics/party-problem.svg)

There are only $2^{15} = 32{,}768$ colourings of $K_6$, so a program can check them all.

```python
from itertools import combinations, product

def fewest_triangles(n):
    """Smallest number of monochromatic triangles, and how many colourings attain it."""
    edges = list(combinations(range(n), 2))
    place = {e: i for i, e in enumerate(edges)}
    triangles = [(place[a, b], place[a, c], place[b, c])
                 for a, b, c in combinations(range(n), 3)]
    counts = [sum(col[i] == col[j] == col[k] for i, j, k in triangles)
              for col in product((0, 1), repeat=len(edges))]
    return min(counts), counts.count(min(counts))

print(fewest_triangles(5))
print(fewest_triangles(6))
```
```output
(0, 12)
(2, 1760)
```

For five vertices 12 colourings avoid monochromatic triangles. They are the 12 ways to choose a red cycle through five numbered vertices, since there are $4!/2 = 12$ such cycles. For six vertices the program shows more than was proved: there are always at least two monochromatic triangles.

## Ramsey's theorem for two colours

For integers $r, s \ge 1$, let $R(r, s)$ be the least $n$ such that every colouring of the edges of $K_n$ in red and blue contains a red $K_r$ (a set of $r$ vertices with all edges between them red) or a blue $K_s$. The party problem says $R(3,3) = 6$. If the property holds for some $n$, it holds for every larger number, because one can look at $n$ of the vertices only.

That such a number exists for all $r$ and $s$ is Ramsey's theorem. It follows from the inequality

$$
R(r, s) \le R(r-1, s) + R(r, s-1), \qquad r, s \ge 2 .
$$

The proof repeats the argument for six. Let $n = p + q$ with $p = R(r-1, s)$ and $q = R(r, s-1)$, and pick a vertex $v$ of $K_n$. It has $p + q - 1$ edges. Either at least $p$ are red or at least $q$ are blue, since otherwise there would be at most $p + q - 2$. Suppose at least $p$ are red, and look at the vertices at their other ends. Among them there is a blue $K_s$, and we are done, or a red $K_{r-1}$, which together with $v$ is a red $K_r$. The other case is the same with the roles exchanged.

The starting values are $R(1, s) = R(r, 1) = 1$, since a single vertex has no edges to spoil. Also $R(2, s) = s$: unless some edge is red, all edges are blue. Induction on $r + s$ then shows that every $R(r,s)$ is finite. The inequality has the same shape as Pascal's rule, and it gives

$$
R(r, s) \le \binom{r+s-2}{r-1} .
$$

For $r = 1$ or $s = 1$ both sides are 1, and the inductive step is the identity $\binom{r+s-3}{r-2} + \binom{r+s-3}{r-1} = \binom{r+s-2}{r-1}$. For $r = s = 3$ the bound is $\binom42 = 6$, which is exact.

## A parity trick

For $R(3, 4)$ the inequality gives $R(2,4) + R(3,3) = 4 + 6 = 10$. This can be lowered by one. Suppose a colouring of $K_9$ had no red triangle and no blue $K_4$. By the argument above, no vertex can have 4 red edges or 6 blue ones. Every vertex has 8 edges, so it must have exactly 3 red and 5 blue. The red edges would then form a graph with 9 vertices of degree 3, and the sum of the degrees would be 27. In any graph this sum is twice the number of edges, hence even. So no such colouring exists and $R(3,4) \le 9$. The same step works whenever $R(r-1,s)$ and $R(r,s-1)$ are both even.

It follows that $R(4,4) \le R(3,4) + R(4,3) \le 18$. Both bounds are attained: $R(3,4) = 9$ and $R(4,4) = 18$. For the next diagonal case only a range is known, $43 \le R(5,5) \le 46$. Exhaustive search is out of the question, because $K_{43}$ has 903 edges and so $2^{903}$ colourings.

## A lower bound from chance

To show that $R(k,k)$ is large one needs a colouring without a monochromatic $K_k$. Erdős proved that one exists without describing it. Colour each edge of $K_n$ by an independent toss of a fair coin. A given set of $k$ vertices has $\binom k2$ edges, and they are all red or all blue with probability $2 \cdot 2^{-\binom k2}$. The probability that at least one set is monochromatic is at most the sum over all sets. Therefore, if

$$
\binom nk\, 2^{\,1 - \binom k2} < 1,
$$

the probability is below 1, some colouring has no monochromatic $K_k$, and $R(k,k) > n$.

For $k = 4$ the condition reads $\binom n4 < 32$. It holds for $n = 6$, where the binomial is 15, and fails for $n = 7$, where it is 35. So the method gives $R(4,4) > 6$, a long way below 18. Its strength is in large cases. Since $\binom nk \le n^k/k!$, taking $n = \lfloor 2^{k/2} \rfloor$ makes the left side at most $2^{1 + k/2}/k!$, which is below 1 for $k \ge 3$. Hence

$$
2^{k/2} < R(k,k) \le \binom{2k-2}{k-1} < 4^{k-1}, \qquad k \ge 3 ,
$$

where the last step holds because $\binom{2m}{m}$ is one of several positive terms with sum $4^m$. Both bounds grow exponentially, but with very different bases. (The strict inequality on the left is $R(k,k) > \lfloor 2^{k/2} \rfloor$, which for an integer means $R(k,k) > 2^{k/2}$.)

## Several colours

With more colours the theorem still holds. For three, regard blue and green as one colour: a large enough $K_n$ contains a red $K_r$ or a big complete graph in blue and green only, to which the two-colour theorem applies. For triangles one gets a good bound directly. In $K_{17}$ each vertex has 16 edges, so 6 of them share a colour, say red. If the six vertices at their ends have a red edge among them, there is a red triangle; otherwise they carry only two colours, and $R(3,3) = 6$ provides a triangle. Thus 17 vertices are enough for three colours, and it is known that 16 are not.

## Common mistakes

The theorem promises a red $K_r$ or a blue $K_s$, not a choice of which. Six people need not include three who know each other. It is also not a statement about typical cases: that 18 vertices force a monochromatic $K_4$ holds for every colouring, while many colourings with far fewer vertices contain one too.

A single colouring proves a lower bound, and an argument covering all colourings is needed for an upper bound. Mixing the two leads to off-by-one errors: a good colouring of $K_5$ shows $R(3,3) > 5$, that is, at least 6.

The method of the lower bound, proving existence by showing that a random choice succeeds with positive probability, is called the probabilistic method. It is used far beyond this problem, for instance to show that good error-correcting codes exist.
