---
id: databases/relational-databases/relational-algebra
title: Relational algebra
summary: Selection, projection, join and set operations, the language into which queries are translated.
prerequisites: [databases/relational-databases/relational-model]
tags: [databases, relations, query-languages]
aliases: [algebra relazionale, giunzione naturale, natural join]
references:
  - title: "Relational algebra"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Relational_algebra
    license: CC-BY-SA-4.0
    note: Checked selection, projection, rename, product and set operations, the rewriting rules for selections, outer joins, multisets and the limit on transitive closure.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Arithmetic lets us combine numbers into expressions, evaluate them, and replace one expression by another that is easier to compute: $7 \times 98 + 7 \times 2$ becomes $7 \times 100$. Relational algebra does the same with tables. Its operations take relations and return relations, so the result of one can be the input of the next, and a question about a database becomes an expression. Because the operations obey laws, a database can rewrite the expression into a cheaper one with the same answer.

This page uses the three relations of the [relational model](relational-model.md) page: *Member*(member, name, city), *Book*(book, title, shelf) and *Loan*(member, book, day).

| member | name | city |
|---|---|---|
| 1 | Ada | Turin |
| 2 | Bruno | Pisa |
| 3 | Carla | Turin |

| book | title | shelf |
|---|---|---|
| B1 | Emma | N2 |
| B2 | Dracula | N1 |
| B3 | Ulysses | N2 |

| member | book | day |
|---|---|---|
| 1 | B1 | 3 |
| 1 | B2 | 3 |
| 2 | B1 | 9 |
| 3 | B2 | 9 |

## The basic operations

Let $R$ and $S$ be relations.

**Selection** $\sigma_\theta(R)$ keeps the tuples of $R$ that satisfy the condition $\theta$. The heading does not change. For example $\sigma_{\text{day} = 9}(\textit{Loan})$ has two tuples.

**Projection** $\pi_X(R)$ keeps only the attributes in $X$. Since the result is a set, tuples that become equal count once: $\pi_{\text{city}}(\textit{Member}) = \{\text{Turin}, \text{Pisa}\}$ has two tuples, although *Member* has three.

**Union** $R \cup S$, **difference** $R - S$ and **intersection** $R \cap S$ are the usual set operations. They require the same heading on both sides.

**Product** $R \times S$ pairs every tuple of $R$ with every tuple of $S$ and merges each pair into one longer tuple. The headings must have no attribute in common, and $|R \times S| = |R|\,|S|$.

**Renaming** $\rho_{a \to b}(R)$ calls the attribute $a$ by the name $b$. It is needed, for instance, to combine a relation with a copy of itself.

Intersection is not independent, as $R \cap S = R - (R - S)$. The other six operations (selection, projection, union, difference, product, renaming) form a usual minimal choice.

## Joins

A product is rarely wanted by itself. Pairing members with loans makes sense only when the member numbers agree. The **natural join** $R \bowtie S$ does this: it contains every merged tuple $r \cup s$ for which $r \in R$ and $s \in S$ have equal values on *all* the attributes the headings share.

It can be built from the basic operations. With $c$ as the only common attribute, rename it in $S$, take the product, keep the tuples where the two copies agree, and drop the extra copy:

$$
R \bowtie S = \pi_{\text{all but } c'}\bigl(\sigma_{c = c'}(R \times \rho_{c \to c'}(S))\bigr).
$$

*Member* $\bowtie$ *Loan* has 4 tuples: every loan finds exactly one member, since `member` is a key of *Member* and a foreign key in *Loan*. The full product would have $3 \times 4 = 12$. Two limiting cases follow from the definition. If the headings share no attribute, there is nothing to agree on and the join is the product. If the headings are identical, it is the intersection.

A **theta join** $R \bowtie_\theta S = \sigma_\theta(R \times S)$ allows any condition, such as an inequality. A tuple without a partner disappears from either kind: "Ulysses" is absent from *Loan* $\bowtie$ *Book*. An *outer* join keeps such tuples and fills the missing values with nulls.

The definitions fit in a few lines of code, with each tuple as a frozen set of (attribute, value) pairs.

```python
def rel(names, *rows):
    return {frozenset(zip(names.split(), r)) for r in rows}

def select(r, cond):
    return {t for t in r if cond(dict(t))}

def project(r, names):
    return {frozenset(p for p in t if p[0] in names.split()) for t in r}

def join(r, s):
    def agree(t, u):
        t, u = dict(t), dict(u)
        return all(t[a] == u[a] for a in t.keys() & u.keys())
    return {t | u for t in r for u in s if agree(t, u)}

member = rel("member name city", (1, "Ada", "Turin"), (2, "Bruno", "Pisa"), (3, "Carla", "Turin"))
book = rel("book title shelf", ("B1", "Emma", "N2"), ("B2", "Dracula", "N1"), ("B3", "Ulysses", "N2"))
loan = rel("member book day", (1, "B1", 3), (1, "B2", 3), (2, "B1", 9), (3, "B2", 9))

everything = join(join(member, loan), book)
answer = project(select(everything, lambda t: t["city"] == "Turin" and t["title"] == "Emma"), "name")
print(len(join(member, loan)), len(everything), [dict(t) for t in answer])
```

```output
4 4 [{'name': 'Ada'}]
```

## A query and its rewriting

The code asks for the names of members from Turin who have borrowed "Emma":

$$
\pi_{\text{name}}\bigl(\sigma_{\text{city} = \text{Turin}\,\wedge\,\text{title} = \text{Emma}}(\textit{Member} \bowtie \textit{Loan} \bowtie \textit{Book})\bigr).
$$

By hand: the joins give four tuples, one per loan. Two are loans of "Emma", by Ada and Bruno, and only Ada lives in Turin.

This joins everything and then throws most of it away. A better plan rests on three laws. Joins may be regrouped, $(R \bowtie S) \bowtie T = R \bowtie (S \bowtie T)$, because both sides contain the merged tuples $r \cup s \cup t$ whose parts agree on all shared attributes. A selection with "and" can be split, $\sigma_{\theta \wedge \varphi}(R) = \sigma_\theta(\sigma_\varphi(R))$. And a selection can be **pushed** through a join: if $\theta$ mentions only attributes of $R$, then

$$
\sigma_\theta(R \bowtie S) = \sigma_\theta(R) \bowtie S .
$$

To prove the last one, take a merged tuple $t = r \cup s$. It has the same values as $r$ on the attributes of $R$, so $t$ satisfies $\theta$ exactly when $r$ does. Both sides therefore contain the merged tuples whose parts agree and whose part $r$ satisfies $\theta$. The hypothesis matters: a condition that compares an attribute found only in $R$ with one found only in $S$ cannot be moved to either side.

![Two expression trees for the same query, with the number of tuples passed along each edge. Selecting the city and the title before the joins makes the intermediate results smaller, and the answer is the same single tuple.](../../../figures/databases/relational-databases/algebra-trees.svg)

The plan on the right joins *Loan* with the selected book first. Its joins receive 1 book and 2 members instead of 3 and 3, and the results of the joins have 2 tuples and 1 tuple instead of 4 and 4. In a library with a hundred thousand loans the same step avoids building a hundred thousand merged tuples to find a handful.

## Questions with "never" and "every"

Selections and joins find things that are present. For absences we need difference. The books never lent are

$$
\pi_{\text{book}}(\textit{Book}) - \pi_{\text{book}}(\textit{Loan}) = \{\text{B1}, \text{B2}, \text{B3}\} - \{\text{B1}, \text{B2}\} = \{\text{B3}\}.
$$

Difference cannot be replaced by the other operations. Selection, projection, union, product and renaming are all *monotone*: adding tuples to their inputs never removes tuples from the output, provided the selection conditions look only at the tuple itself. A combination of monotone operations is monotone. But if someone borrows "Ulysses" tomorrow, B3 leaves the answer above, so no such combination computes it.

"Every" is a double "never". Which members have borrowed every book that was ever lent? Let $T = \pi_{\text{member},\,\text{book}}(\textit{Loan})$, $P = \pi_{\text{member}}(\textit{Loan})$ and $Q = \pi_{\text{book}}(\textit{Loan})$. The product $P \times Q$ lists the 6 pairs that ought to occur. Subtracting $T$ leaves the missing pairs, $(2, \text{B2})$ and $(3, \text{B1})$. The members with nothing missing are

$$
P - \pi_{\text{member}}\bigl((P \times Q) - T\bigr) = \{1,2,3\} - \{2,3\} = \{1\},
$$

that is, Ada. This combination is called **division**, $T \div Q$.

## Common mistakes and limits

- **Projecting too early.** $\pi_{\text{name}}(\textit{Member}) \bowtie \textit{Loan}$ is legal, but `member` is gone, no attribute is shared, and the "join" is a product of 12 tuples.
- **Common attributes with different meanings.** If both *Member* and *Book* had an attribute `name`, the natural join would demand that the person and the book have equal names. Rename first.
- **Saying "not" with a selection.** $\sigma_{\text{book} \ne \text{B1}}(\textit{Loan})$ gives loans of other books. Its members include Ada, who has borrowed B1 as well. "Never borrowed B1" needs a difference.
- **Forgetting that SQL keeps duplicates.** SQL tables are multisets, and a projection there repeats values unless told otherwise. Some laws of sets, such as $R \cup R = R$, fail for multisets.

The algebra has a boundary. No single expression finds everyone reachable through a chain of referrals of *any* length, since an expression contains a fixed number of joins; SQL adds recursion for this. Counting and sums need further operators too.

[SQL](sql.md) lets a user describe the result without choosing an order of operations; the database translates the text into an expression like those above. Choosing the best among equivalent expressions is the task of query optimisation.
