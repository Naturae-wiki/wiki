---
id: algorithms-and-data-structures/graph-algorithms/pagerank
title: PageRank
summary: Ranking pages by the long-run behaviour of a random surfer, computed by repeated multiplication.
prerequisites: [discrete-mathematics/graph-theory/graphs, probability-and-statistics/stochastic-processes/markov-chains]
tags: [graphs, algorithms, markov-chains]
aliases: [algoritmo PageRank, ordinamento delle pagine web]
references:
  - title: "Dive into Deep Learning, Introduction"
    author: Zhang, Lipton, Li, Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_introduction/index.md
    license: CC-BY-SA-4.0
    note: Checked only the origin at Google and that the score does not depend on the query, being combined with a relevance filter.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many pages may contain the words of a search, and some are more trustworthy than others. A first idea is to count the links that arrive at each page, taking a link as a recommendation. But a hundred links from pages that nobody reads should weigh less than one link from a page that everybody visits. The importance of a page should depend on the importance of those that point to it, and this sounds circular. PageRank, the score behind the early Google search engine, resolves the circle with a picture: a surfer who clicks on links at random for ever. The important pages are those where the surfer spends the most time.

## The random surfer

Let the web be a directed [graph](../../discrete-mathematics/graph-theory/graphs.md) with $n$ pages as vertices and links as edges, and let $\ell(u)$ be the number of links leaving page $u$. For the moment assume $\ell(u) \ge 1$ for every page. Fix a number $d$ with $0 < d < 1$, the **damping factor**; a common choice is $0.85$. At each step the surfer does one of two things. With probability $d$ it follows one of the links of the current page, chosen uniformly. With probability $1 - d$ it jumps to a page chosen uniformly among all $n$.

The sequence of visited pages is a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md), because the next page depends only on the current one. The **PageRank** vector $r$ is its stationary distribution. Balancing the probability of being at $v$ before and after a step gives

$$
r(v) = \frac{1-d}{n} + d \sum_{u \to v} \frac{r(u)}{\ell(u)}, \qquad \sum_v r(v) = 1 ,
$$

where the first sum runs over the pages $u$ that link to $v$. A page divides its rank equally among its links, so a link from a page with few links is worth more than one from an equally ranked page with many. Every page has rank at least $(1-d)/n$, even if nothing points to it.

## Why the jump is needed

Without the jump the equation may have several solutions, or none that is useful. If two groups of pages have no links between them, a surfer stays in the group where it starts, and the equation without the jump cannot compare the groups. If two pages link only to each other and other pages lead into the pair, the surfer enters and never leaves, and the pair ends up with all the rank.

The jump removes both problems, and it does more: it makes the computation converge from any starting point, at a rate that does not depend on the size of the graph. Let $F$ be the map that takes a distribution $x$ to the distribution one step later,

$$
F(x)(v) = \frac{1-d}{n} + d \sum_{u \to v} \frac{x(u)}{\ell(u)} .
$$

Take two distributions $x$ and $y$ and measure their distance by $\|x - y\|_1 = \sum_v |x(v) - y(v)|$. The constant terms cancel in $F(x) - F(y)$, and by the triangle inequality

$$
\|F(x) - F(y)\|_1 \le d \sum_v \sum_{u \to v} \frac{|x(u) - y(u)|}{\ell(u)}
= d \sum_u |x(u) - y(u)| = d\, \|x - y\|_1 .
$$

The first equality holds because each $u$ appears once for each of its $\ell(u)$ links. So $F$ shrinks distances by the factor $d$ or better. Two stationary distributions $r$ and $r'$ would satisfy $\|r - r'\|_1 \le d \|r - r'\|_1$, which forces $r = r'$. And if $x_k$ is the result of $k$ steps from any distribution $x_0$, then

$$
\|x_k - r\|_1 \le d^k \|x_0 - r\|_1 \le 2 d^k .
$$

A stationary distribution exists because the chain is finite, so it is unique and is the limit of the iteration.

## Computing it on four pages

The equations could be solved by elimination, but a graph with billions of pages rules that out. Applying $F$ repeatedly, a form of **power iteration**, costs $O(n + m)$ per step for $m$ links, since each link is used once, and does not need the matrix to be written down.

Take four pages with the links $A \to B$, $A \to C$, $B \to C$, $C \to A$ and $D \to C$, and $d = 0.85$. The constant term is $0.15/4 = 0.0375$.

```python
links = {"A": "BC", "B": "C", "C": "A", "D": "C"}

def step(r, d=0.85):
    new = dict.fromkeys(r, (1 - d) / len(r))
    for u, targets in links.items():
        for v in targets:
            new[v] += d * r[u] / len(targets)
    return new

r = dict.fromkeys(links, 1 / len(links))
for k in range(1, 41):
    r = step(r)
    if k in (1, 2, 40):
        print(k, {v: round(x, 4) for v, x in r.items()})
```

```output
1 {'A': 0.25, 'B': 0.1437, 'C': 0.5687, 'D': 0.0375}
2 {'A': 0.5209, 'B': 0.1437, 'C': 0.2978, 'D': 0.0375}
40 {'A': 0.3725, 'B': 0.1958, 'C': 0.3941, 'D': 0.0375}
```

In the first step $C$ receives $0.0375 + 0.85\,(0.125 + 0.25 + 0.25) = 0.56875$, half the rank of $A$ and all the rank of $B$ and $D$. In the second step that large value passes to $A$.

The limit can be checked by hand. Nothing links to $D$, so $r(D) = 0.0375$. Next, $r(B) = 0.0375 + 0.425\, r(A)$, and substituting into the equation for $C$ gives $r(C) = 0.10125 + 0.78625\, r(A)$. Then $r(A) = 0.0375 + 0.85\, r(C)$ becomes $0.3316875\, r(A) = 0.1235625$, so $r(A) = 0.3725$, $r(B) = 0.1958$ and $r(C) = 0.3941$. The four ranks add up to 1 after rounding error is allowed for.

![Left: the four pages, with the area of each circle proportional to its PageRank. Right: the distance between the iterate and the limit, on a logarithmic scale; the computed points start on the dashed line of the guaranteed bound and then stay below it; the bound falls by the factor 0.85 at each step.](../../../figures/algorithms-and-data-structures/graph-algorithms/pagerank-four-pages.svg)

The comparison between $A$ and $B$ shows what the method adds to counting. Each has a single incoming link. But $A$ is recommended by $C$, the page with the highest rank and only one outgoing link, while $B$ gets half the vote of $A$. Its rank is nearly twice that of $B$.

## The damping factor and the number of steps

To guarantee an error below $10^{-6}$ it is enough that $2 \cdot 0.85^k \le 10^{-6}$, that is $k \ge \ln(2 \cdot 10^6) / \ln(1/0.85) \approx 89.3$, so 90 steps suffice for any graph. With $d = 0.99$ the same bound asks for 1,444. The guarantee is often pessimistic: in the example the error falls faster than the bound, as the figure shows.

The two extremes explain the choice. As $d \to 0$ all pages tend to the same rank $1/n$, and the links are ignored. As $d \to 1$ the links decide everything, but the bound on the convergence becomes useless and the problems of isolated groups return. A value such as $0.85$ is a compromise, not a constant with a derivation.

## Pages without links

A page with no outgoing links, called **dangling**, breaks the assumption $\ell(u) \ge 1$. With the formula as written its rank is not passed on, and the total falls below 1 at each step. The usual repair is to let the surfer jump uniformly from such a page. In code, add up the rank of the dangling pages and give each page an extra $d/n$ times that sum. This keeps the cost at $O(n + m)$; adding explicit links from a dangling page to all the others would give $n$ more edges for each one.

## Common mistakes

Dividing by the wrong degree is the most frequent error. The vote of $u$ is divided by the links that leave $u$, not by those that enter $v$. Another is to update the ranks in place while the loop is running, so that later pages see a mixture of old and new values; that is a different iteration, and the sum of its iterates need not be 1. Some texts use the constant $1 - d$ without dividing by $n$; the ranks then add up to $n$, and the order of the pages is the same.

PageRank measures the position of a page in the graph and knows nothing about a query. A search engine has to combine it with a measure of relevance. The score can also be manipulated by creating pages whose purpose is to link to one another.

## Connections

The rank vector is an eigenvector: written as a matrix, $F$ acts on distributions as a stochastic matrix, and $r$ belongs to its eigenvalue 1. The same idea applies to other directed graphs, such as citations between articles. If the jump goes to a chosen set of pages rather than to all, the result is a personalised ranking, measuring importance as seen from that set. The surfer, unlike a [breadth-first search](breadth-first-search.md), does not aim to visit each page once: what counts is how often it returns.
