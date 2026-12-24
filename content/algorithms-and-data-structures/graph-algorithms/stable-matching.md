---
id: algorithms-and-data-structures/graph-algorithms/stable-matching
title: Stable matching
summary: Pairing two groups by their preferences so that no pair would rather leave, by the algorithm of Gale and Shapley.
prerequisites: [discrete-mathematics/graph-theory/matchings-in-graphs, algorithms-and-data-structures/foundations/loop-invariants-and-correctness]
tags: [graphs, algorithms, matching]
aliases: [matching stabile, problema dei matrimoni stabili, stable marriage problem]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Disjoint Stable Matchings in Linear Time
    author: Aadityan Ganesh, Vishwa Prakash HV, Prajakta Nimbhorkar, Geevarghese Philip
    url: https://arxiv.org/abs/2011.13248
    license: CC-BY-SA-4.0
    note: 'Introduction and the recall of Gale-Shapley: blocking pairs, existence, deferred acceptance, result optimal for the proposing side.'
---

Suppose that students are to be assigned to laboratories, one to each, and that both sides have opinions. An assignment can be complete and still fall apart: if a student prefers another laboratory to the assigned one, and that laboratory prefers this student to the one it received, the two will make a private arrangement. A matching is stable when no two participants have such a reason to leave. What is asked for is not the greatest total satisfaction but the absence of temptation. It is not obvious that a stable matching always exists. Gale and Shapley proved that it does by giving a procedure that finds one, in which one side makes offers and the other keeps the best offer so far.

## The problem

There are $n$ **proposers** and $n$ **receivers**. Each participant ranks all $n$ members of the other side in strict order, without ties. A perfect [matching](../../discrete-mathematics/graph-theory/matchings-in-graphs.md) $M$ gives every participant exactly one partner.

A proposer $p$ and a receiver $r$ who are not partners in $M$ form a **blocking pair** if $p$ prefers $r$ to its partner in $M$ and $r$ prefers $p$ to its partner in $M$. The matching is **stable** if it has no blocking pair. Both conditions matter: a wish on one side only blocks nothing.

The example of this page has proposers $A, B, C$ and receivers $X, Y, Z$, with invented preferences, best first:

| Proposer | Ranking | Receiver | Ranking |
|---|---|---|---|
| $A$ | $X, Y, Z$ | $X$ | $B, A, C$ |
| $B$ | $Y, X, Z$ | $Y$ | $A, B, C$ |
| $C$ | $X, Z, Y$ | $Z$ | $A, B, C$ |

The matching $AX, BZ, CY$ is not stable. $B$ prefers $X$ to its partner $Z$, and $X$ ranks $B$ above $A$, so $BX$ is a blocking pair.

## The algorithm

At the start everybody is free. While some proposer is free, take one, and let it propose to the highest receiver on its list to whom it has not yet proposed. A free receiver accepts provisionally. A receiver who already holds a proposal compares the two, keeps the one it prefers and rejects the other, whose sender becomes free again. When no proposer is free, the provisional pairs become the matching. Because acceptance is only provisional, the method is also called **deferred acceptance**.

```python
def stable_matching(proposers, receivers):
    rank = {r: {p: i for i, p in enumerate(order)}
            for r, order in receivers.items()}
    next_choice = dict.fromkeys(proposers, 0)
    holds = {}                                   # receiver -> proposer
    free = list(proposers)
    while free:
        p = free.pop()
        r = proposers[p][next_choice[p]]
        next_choice[p] += 1
        old = holds.get(r)
        if old is None:
            holds[r] = p
            print(p, "to", r, "accepted")
        elif rank[r][p] < rank[r][old]:
            holds[r] = p
            free.append(old)
            print(p, "to", r, "accepted,", old, "is free")
        else:
            free.append(p)
            print(p, "to", r, "rejected")
    return sorted(p + r for r, p in holds.items())

left = {"A": "XYZ", "B": "YXZ", "C": "XZY"}
right = {"X": "BAC", "Y": "ABC", "Z": "ABC"}
print(stable_matching(left, right))
print("receivers propose")
print(stable_matching(right, left))
```

```output
C to X accepted
B to Y accepted
A to X accepted, C is free
C to Z accepted
['AX', 'BY', 'CZ']
receivers propose
Z to A accepted
Y to A accepted, Z is free
Z to B accepted
X to B accepted, Z is free
Z to C accepted
['XB', 'YA', 'ZC']
```

![The four proposals of the first run, from left to right. A solid line is a pair held at that moment, thick if it was just made; the dashed line is the pair CX, broken when X receives the better offer from A. After the fourth proposal nobody is free.](../../../figures/algorithms-and-data-structures/graph-algorithms/stable-matching-steps.svg)

## Why it ends with a stable matching

Three facts hold throughout the run and act as [invariants](../foundations/loop-invariants-and-correctness.md). A proposer goes down its list, never proposing twice to the same receiver. A receiver who has once been proposed to is never free again. And each new partner of a receiver is better, in that receiver's ranking, than the one before.

**It terminates.** There are $n^2$ pairs of a proposer and a receiver, and each is used for at most one proposal. So there are at most $n^2$ rounds of the loop.

**Nobody is left out.** Could a free proposer have exhausted its list? Then it has proposed to all $n$ receivers, so all of them hold somebody. The $n$ receivers hold $n$ different proposers, which are all the proposers there are, so none is free, a contradiction. Hence the loop can always take its next step, and it ends only when all are matched.

**The result is stable.** Let $p$ prefer $r$ to its final partner. Since $p$ proposes in order of preference, it proposed to $r$ earlier and was rejected, at once or later. At the moment of rejection $r$ held a proposer it liked better than $p$, and afterwards its partner could only improve. So $r$ prefers its final partner to $p$, and $pr$ is not a blocking pair. As $p$ and $r$ were arbitrary, there is none.

The existence theorem follows: for all strict and complete rankings of two groups of equal size, at least one stable matching exists.

With the rank table of the code, each round takes constant time, so the total is $O(n^2)$. Building the table takes $O(n^2)$ too, which is proportional to the length of the input, since the rankings contain $2n^2$ entries.

## Which stable matching

The example has two stable matchings. With the proposers on the left active, the result is $AX, BY, CZ$, in which $A$ and $B$ have their first choice. With the receivers active it is $BX, AY, CZ$, in which $X$ and $Y$ have theirs. The other four perfect matchings all have a blocking pair, as can be checked by listing them.

This reflects a general rule. Call $r$ **attainable** for $p$ if some stable matching joins them. *The algorithm gives every proposer its best attainable receiver*, whatever the order in which free proposers are taken.

To prove it, suppose that some proposer is rejected by an attainable receiver, and look at the first time this happens: $r$ rejects $p$ in favour of $q$. Let $M$ be a stable matching that contains $pr$, and let $r'$ be the partner of $q$ in $M$. Since no attainable receiver had rejected anybody before, $q$ has not been rejected by $r'$. But $q$ has proposed to $r$, so $r$ stands above $r'$ on its list. Then $q$ prefers $r$ to $r'$, and $r$ prefers $q$ to $p$, so $qr$ blocks $M$, a contradiction. No proposer is therefore ever rejected by an attainable receiver, and each ends with the best one.

For receivers the outcome is the reverse: each gets its worst attainable proposer. Suppose $pr$ is in the computed matching and a stable matching $M$ joins $r$ to some $q$ that it likes less than $p$. In $M$ the proposer $p$ has a different partner, which it likes less than $r$, because $r$ is its best attainable one. So $pr$ blocks $M$, a contradiction. Here it pays to be the side that asks.

## Limiting cases

If all proposers have the same ranking and all receivers have the same ranking, the best proposer and the best receiver must be together, since otherwise they would block. Removing them and repeating the argument shows that there is exactly one stable matching, first with first, second with second, and so on. The proposer of rank $i$ makes $i$ proposals in total, so the algorithm makes $n(n+1)/2$, whatever the order.

If there is only one group, in which anyone may be paired with anyone, a stable matching may fail to exist. Take four people $a, b, c, d$ where $a$ likes $b$ best, $b$ likes $c$ best, $c$ likes $a$ best, and all three put $d$ last. Whoever is paired with $d$ prefers anybody else, and is the first choice of one of the other two, so there is always a blocking pair. The division into two sides is essential to the theorem.

## Common mistakes

Stability is not the same as optimality for everybody: $C$ and $Z$ remain together in both stable matchings above, although $C$ would prefer $X$. Nor is a rejected proposer entitled to a second attempt with the same receiver; it would be refused again, because the partner of that receiver can only have improved.

It is also wrong to make the first acceptance final. If $X$ had been bound to $C$ after the first proposal, $A$ and $X$ would have become a blocking pair.

## Connections

A [maximum flow](maximum-flow.md) computation finds a matching with as many pairs as possible in a bipartite graph, but ignores preferences. Stable matching supposes that every pair is acceptable and asks for quality of a different kind. The algorithm extends to receivers with several places, as in school admissions, by letting each hold as many proposals as it has places. A [greedy](../design-techniques/greedy-algorithms.md) algorithm normally never revises a choice; here the proposers move greedily, while the receivers may change their minds.
