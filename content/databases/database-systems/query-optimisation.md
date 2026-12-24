---
id: databases/database-systems/query-optimisation
title: Query optimisation
summary: How a database chooses among equivalent plans, with join algorithms, size estimates from statistics, and dynamic programming over join orders.
prerequisites: [databases/database-systems/database-indexes, algorithms-and-data-structures/design-techniques/dynamic-programming]
tags: [databases, query-optimisation, joins, dynamic-programming]
aliases: [ottimizzazione delle query, ottimizzatore di interrogazioni, query optimization]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: 'Practical MCTS-based Query Optimization: A Reproducibility Study and new MCTS algorithm for complex queries'
    author: Vladimir Burlakov, Alena Rybakina, Sergey Kudashev, Konstantin Gilev, Alexander Demin, Denis Ponomaryov, Yuriy Dorn
    url: https://arxiv.org/abs/2603.16474
    license: CC-BY-4.0
    note: 'Section 2: (2n-2)!/(n-1)! bushy join trees, dynamic programming for join order, plans ranked by estimated cost, histograms, uniformity assumption.'
---

A SQL query says which rows are wanted and leaves the method open. For a query on four tables there are over a hundred ways to combine them two at a time, several algorithms for each join, and for each table a choice between scanning it and using an [index](database-indexes.md). All these plans return the same rows. Their running times can differ by factors of thousands.

The **query optimiser** is the part of the database that picks one. It cannot try the plans, since running even one bad plan would cost more than the optimisation saves. It predicts instead: from a few stored statistics it estimates how many rows each step will produce, turns these numbers into a cost, and searches for the plan with the lowest estimated cost. The result is as good as the estimates.

## Plans that mean the same

A query is first translated into an expression of [relational algebra](../relational-databases/relational-algebra.md), a tree with tables at the leaves and operations at the inner nodes. Algebraic laws then change the tree without changing the result. Two of them do most of the work.

**Selections can move below joins.** If the condition $p$ mentions only columns of $R$, then

$$
\sigma_p(R \bowtie S) = \sigma_p(R) \bowtie S .
$$

A pair $(r, s)$ is on the left when it satisfies the join condition and $r$ satisfies $p$. It is on the right under the same two requirements, checked in the other order. Filtering first makes the input of the join smaller. The law needs care with outer joins, where a filter applied before padding with nulls differs from one applied after.

**Inner joins can be reordered.** Apart from the order of the columns, $R \bowtie S = S \bowtie R$ and $(R \bowtie S) \bowtie T = R \bowtie (S \bowtie T)$, provided each condition is applied as soon as the tables it mentions are present. If two tables share no condition, their join is the full Cartesian product.

## Three ways to join two tables

The same join can be carried out by different algorithms. Take $R$ = student, with 10,000 rows in 100 pages, and $S$ = exam, with 50,000 rows in 500 pages, joined on the student's number. All these sizes are invented. Memory has room for 12 pages, and the cost is the number of pages read and written, not counting the output.

A **nested loop** compares every row of $R$ with every row of $S$. Rereading $S$ for each single row of $R$ would cost $100 + 10\,000 \times 500$, about five million pages. The block version loads 10 pages of $R$ at a time and scans $S$ once per load: $100 + 10 \times 500 = 5100$. If $S$ has an index on the join column, the inner scan becomes a lookup, which is excellent when $R$ contributes few rows.

A **hash join** serves equality conditions. It distributes both tables into 10 partitions by a hash of the join column, so that matching rows are in partitions with the same number. Each partition of $R$ has about 10 pages, if the hash spreads the rows evenly, and fits in memory as a hash table; the partner from $S$ is then streamed past it. Every page is read, written in a partition and read again: $3 \times (100 + 500) = 1800$. If the smaller input fits in memory at the start, no partitions are needed and the cost falls to $100 + 500 = 600$.

A **merge join** walks through two inputs sorted by the join column, as merge sort does. If they are already sorted, for instance because both are clustered on that column, each is read once when the join column is a key of one of them: 600 pages. Otherwise the cost of sorting is added.

Which one wins depends on the sizes. Suppose we want only the students from one city, estimated at 200 rows. Selecting them requires a scan of the 100 pages of $R$. With an index on the student column of exam, each student costs about one leaf and 5 scattered rows, so the index nested loop costs $100 + 200 \times 6 = 1300$. The 200 rows fit in 2 pages, so the hash join in memory costs 600 and is better. For 20 students the index would cost $100 + 20 \times 6 = 220$, and it would win.

## Estimating how many rows come out

For each table the database stores the number of rows and, for each column, the number of distinct values, written $V$, often with the most common values and a histogram. They are computed from a sample and refreshed from time to time.

If the values of column $a$ are equally frequent, a condition $a = \text{constant}$ keeps a fraction $1/V(a)$ of the rows. With 50 cities, one city keeps $10\,000/50 = 200$ students.

For a join on $R.a = S.b$, assume that both columns are uniform and that every value of the column with fewer distinct values also occurs in the other. If $V(S.b) \ge V(R.a)$, a row of $R$ has its value present in $S$, on $|S|/V(S.b)$ rows. The other case is symmetrical, so

$$
|R \bowtie S| \approx \frac{|R|\,|S|}{\max\left(V(R.a),\, V(S.b)\right)} .
$$

As a check, let $a$ be the key of $R$ and $b$ a foreign key without nulls. Then $V(R.a) = |R| \ge V(S.b)$ and the formula gives $|S|$. That is exact: each row of $S$ has one partner.

## Choosing the order by dynamic programming

The query asks for the grades of students from one city in courses of one department, with the name of the teacher. After the local conditions there are 200 students ($S$), 50,000 exams ($E$), 20 courses ($C$) and 40 teachers ($T$). The join conditions keep a fraction $1/10\,000$ of the pairs of student and exam, $1/200$ of course and exam, and $1/40$ of course and teacher.

To compare orders, use a simple cost: the total number of rows produced by all the joins. With $n$ tables, the number of binary trees with labelled leaves, left and right distinguished, is $(2n-2)!/(n-1)!$. That is 120 for $n = 4$ and over 17 billion for $n = 10$.

The remedy is [dynamic programming](../../algorithms-and-data-structures/design-techniques/dynamic-programming.md) over *sets* of tables. The estimated size of a joined set does not depend on the order in which it was joined. If the last join of the best plan for a set combines the parts $L$ and $R$, each part must therefore be done by a best plan of its own; replacing it by a cheaper one would lower the total. So

$$
\text{best}(X) = |X| + \min_{L \cup R = X,\; L \cap R = \emptyset} \left(\text{best}(L) + \text{best}(R)\right),
$$

with $L$ and $R$ not empty and cost 0 for a single table.

```python
from itertools import combinations
from fractions import Fraction

rows = {"S": 200, "E": 50_000, "C": 20, "T": 40}
keep = {("E", "S"): Fraction(1, 10_000), ("C", "E"): Fraction(1, 200), ("C", "T"): Fraction(1, 40)}

def size(tables):
    n = Fraction(1)
    for t in tables:
        n *= rows[t]
    for (a, b), fraction in keep.items():
        if a in tables and b in tables:
            n *= fraction
    return int(n)

best = {frozenset(t): (0, t) for t in rows}
for k in range(2, len(rows) + 1):
    for tables in map(frozenset, combinations(sorted(rows), k)):
        options = []
        for i in range(1, k):
            for left in map(frozenset, combinations(sorted(tables), i)):
                (cost1, plan1), (cost2, plan2) = best[left], best[tables - left]
                options.append((cost1 + cost2 + size(tables), f"({plan1} {plan2})"))
        best[tables] = min(options)
        print("".join(sorted(tables)), size(tables), *best[tables])
```

```output
CE 5000 5000 (C E)
CS 4000 4000 (C S)
CT 20 20 (C T)
ES 1000 1000 (E S)
ET 2000000 2000000 (E T)
ST 8000 8000 (S T)
CES 100 1100 ((E S) C)
CET 5000 5020 ((C T) E)
CST 4000 4020 ((C T) S)
EST 40000 41000 ((E S) T)
CEST 100 1120 ((C T) (E S))
```

Each line shows a set, its estimated size, the best cost and the plan. Check the last one by hand: $C \bowtie T$ gives 20 rows, $E \bowtie S$ gives $200 \times 50\,000/10\,000 = 1000$, and the final join 100, a total of 1120. Splitting off $T$ instead gives $1100 + 0 + 100 = 1200$, and splitting off $S$ gives $5020 + 0 + 100 = 5120$.

![The cheapest plan for the example and a worse one, with the estimated number of rows leaving each step. Both end with the same 100 rows, but the second carries 5,000 rows through the middle because it uses the city condition last.](../../../figures/databases/database-systems/join-order-plans.svg)

In the best plan both inputs of the last join are themselves joins; such a tree is called **bushy**. Some optimisers consider only **left-deep** trees, in which the right input of every join is a base table. The space is smaller, $n!$ orders, and rows can flow from one join to the next without being stored. Here the best left-deep plan costs 1200, slightly more.

Considering all splits takes time proportional to $3^n$, up to polynomial factors, because each table is in the left part, in the right part or outside the set. For $n = 10$ that is 59,049 cases instead of 17 billion trees. For many more tables even this is too much, and systems turn to heuristics or random search.

Real optimisers keep more than one plan per set. A plan that delivers rows sorted by a useful column may be dearer now and save a sort later, so the cheapest plan is kept for each such **interesting order**.

## When the estimates are wrong

The formulas multiply fractions, which assumes that conditions are independent. Suppose a query asks for `city = 'Pisa' AND region = 'Tuscany'`, with 50 equally common cities and 10 equally common regions. Independence predicts $10\,000 \times \frac1{50} \times \frac1{10} = 20$ students. But everyone in Pisa is in Tuscany, so there are 200. The optimiser expects 220 pages from the index nested loop and prefers it to the hash join at 600; the plan actually costs 1300.

Here the error is a factor of 10. If each of three joined tables contributes such an error in the same direction, the product is wrong by a factor of 1000. That is why a query that was fast can become slow without any change in its text: the data grew or the statistics became stale, and another plan now looks cheaper.

## Common mistakes

**Tuning by rearranging the text.** For inner joins, the order in `FROM` usually makes no difference to an optimiser that searches all the orders. It can matter with more tables than the system's limit for a full search.

**Trusting the estimated cost.** Most systems can show the plan with estimated and actual row counts side by side. A large gap between the two at the lowest step where it appears points to the cause, often stale statistics or correlated columns.

**Reading "optimal" literally.** The plan minimises an estimated cost within the plans considered. The aim in practice is to avoid the terrible ones.
