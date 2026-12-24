---
id: algorithms-and-data-structures/design-techniques/online-algorithms
title: Online algorithms
summary: Deciding without knowing the future, and measuring the loss against the best decision in hindsight, with the ski rental problem and paging as examples.
prerequisites: [algorithms-and-data-structures/foundations/analysis-of-algorithms, operating-systems/memory-and-storage/page-replacement-algorithms]
tags: [algorithms, competitive-analysis]
aliases: [algoritmi online, analisi competitiva, rapporto di competitività]
references:
  - title: "Competitive analysis (online algorithm)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Competitive_analysis_(online_algorithm)
    license: CC-BY-SA-4.0
    note: Checked the competitive ratio, the oblivious and adaptive adversaries and the factor 2 of move-to-front. The proofs on ski rental and paging are worked out in the page.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

You are learning to ski and do not know whether you will like it. Each day you can rent skis, or buy them once and for all. If you knew how many days you would ski, the choice would be trivial. You do not, and every day you must decide with what you know so far. Many programs are in this position: a cache must discard something without knowing what will be requested next, a server must assign a job before seeing the following ones. The question is no longer how fast the algorithm computes, but how much it loses by not knowing the future, compared with someone who decides after the fact.

## Competitive ratio

An **online algorithm** receives its input one piece at a time and must act on each piece before seeing the next; what it has done cannot be undone, or can be undone only at a cost. An **offline** algorithm sees the whole input first. For an input $\sigma$ let $\mathrm{ALG}(\sigma)$ be the cost paid by the online algorithm and $\mathrm{OPT}(\sigma)$ the smallest cost any offline algorithm can achieve.

The algorithm is **$c$-competitive** if there is a constant $b$, independent of the input, such that for every input

$$
\mathrm{ALG}(\sigma) \le c \cdot \mathrm{OPT}(\sigma) + b .
$$

The smallest such $c$ (more precisely, the greatest lower bound of the possible values) is the **competitive ratio**. The constant $b$ absorbs the costs of starting, such as filling an empty cache, and matters less and less on long inputs. When $b = 0$ the ratio is called strict.

This is a worst-case guarantee, like the bounds in the [analysis of algorithms](../foundations/analysis-of-algorithms.md), but relative: on an input that is expensive for everyone, a high cost is forgiven. It is useful to imagine an **adversary** who knows the algorithm and builds the input so as to make the ratio as large as possible. No probability distribution on the inputs is assumed.

## Renting or buying skis

Renting costs 1 a day and buying costs $B$, an integer greater than 1. If skiing lasts $D$ days, hindsight gives $\mathrm{OPT} = \min(D, B)$. Two obvious strategies fail. Buying on the first day costs $B$ even if $D = 1$, a ratio of $B$. Always renting costs $D$, and the ratio $D/B$ has no bound.

The **break-even** strategy rents for $B - 1$ days and buys on day $B$ if it comes. If $D < B$, it pays $D$, which is optimal. If $D \ge B$, it pays $(B-1) + B = 2B - 1$ against $B$. So the strict ratio is

$$
\frac{2B-1}{B} = 2 - \frac1B .
$$

**No deterministic strategy does better.** A deterministic strategy that is not always renting is described by the day $t$ on which it buys if skiing has not ended. The adversary ends skiing on that very day, $D = t$. The strategy pays $(t-1) + B$. If $t \le B$, the optimum is $t$ and the ratio is

$$
\frac{t - 1 + B}{t} = 1 + \frac{B-1}{t} \ge 1 + \frac{B-1}{B} = 2 - \frac1B .
$$

If $t > B$, the optimum is $B$ and the ratio is $(t-1+B)/B \ge 2$. In both cases it is at least $2 - 1/B$. $\blacksquare$

With $B = 10$, someone who skis 4 days pays 4, the optimum. Someone who skis 10 days or more pays $9 + 10 = 19$ instead of 10, and the ratio is $1.9$. Buying on day 5 would cost $4 + 10 = 14$ to someone who stops on day 5, against 5: a ratio of $2.8$. The break-even day is where the money already spent on renting is about to equal the price, and this is the general idea: accept a cost when the losses from not accepting it have reached the same size.

![Cost against the number of days for B = 10. The break-even strategy follows the optimum up to day 9 and then stays at 19, against an optimum of 10. Buying at once is ten times too dear for one day, and renting without end grows without limit.](../../../figures/algorithms-and-data-structures/design-techniques/ski-rental-costs.svg)

## Paging

A cache holds $k$ pages. A request for a page in the cache is free; a request for any other page is a fault, costs 1, and requires evicting a page if the cache is full. The optimal offline rule evicts the page whose next request is farthest away, as shown in [page replacement algorithms](../../operating-systems/memory-and-storage/page-replacement-algorithms.md). LRU evicts the page used least recently. We take both caches empty at the start.

**LRU is $k$-competitive.** Divide the requests into consecutive blocks, each ending with the $k$-th fault of LRU since the previous block ended; the last may be incomplete. We show that the optimal rule has at least one fault in every complete block. In the first block this is clear, as its cache is empty. For a later block, let $q$ be the last page requested before it.

The block contains requests for at least $k$ distinct pages other than $q$. If LRU's $k$ faults are on distinct pages, none of them $q$, this is immediate. If LRU faults on $q$, then $q$ was evicted after its last use, and this happens only after requests for $k$ distinct other pages. If LRU faults twice on the same page $p$, then between the two faults $p$ was evicted, so again $k$ distinct pages other than $p$ were requested in between; together with $p$ they are $k+1$, and at least $k$ of them are not $q$.

When the block begins, the optimal cache contains $q$, hence at most $k-1$ other pages. It cannot already hold all $k$ pages about to be requested, so it has a fault. With $m$ complete blocks, LRU has fewer than $(m+1)k$ faults and the optimum at least $m$, so $\mathrm{LRU} \le k\cdot\mathrm{OPT} + k$. $\blacksquare$

**No deterministic algorithm has a ratio below $k$.** Use only $k+1$ different pages. Once the cache is full exactly one is missing, and the adversary always requests that one, so the algorithm faults on every request. The offline rule does much better: when it evicts the page requested farthest in the future, all the $k-1$ others it kept are requested before the next fault. So after the cache is full, it has at most one fault in every $k$ requests.

Here is the bad case for LRU with $k = 3$: four pages requested in a cycle.

```python
def lru(requests, k):
    cache, faults = [], 0            # least recently used first
    for page in requests:
        if page in cache:
            cache.remove(page)
        else:
            faults += 1
            if len(cache) == k:
                cache.pop(0)
        cache.append(page)
    return faults

def farthest(requests, k):
    cache, faults = set(), 0
    for i, page in enumerate(requests):
        if page not in cache:
            faults += 1
            if len(cache) == k:
                rest = requests[i + 1:]
                cache.remove(max(cache, key=lambda p: rest.index(p)
                                 if p in rest else len(rest)))
            cache.add(page)
    return faults

for cycles in (3, 30, 300):
    r = [1, 2, 3, 4] * cycles
    print(len(r), lru(r, 3), farthest(r, 3))
```

```output
12 12 6
120 120 42
1200 1200 402
```

In the first line the optimum has faults on requests 1, 2, 3, 4, 7 and 10. The ratio is 2 there and approaches $k = 3$ on longer inputs, where the initial faults no longer count.

## Randomness against the adversary

The lower bounds above use the fact that the adversary can predict the algorithm. If the algorithm draws random numbers and the adversary must fix the input without seeing them (an **oblivious** adversary), the prediction fails, and the expected cost can have a better ratio.

Take ski rental with $B = 2$, where the best deterministic ratio is $1.5$. Buy on day 1 with probability $p$ and otherwise on day 2. If $D = 1$ the expected cost is $2p + (1-p) = 1 + p$, against 1. If $D \ge 2$ it is $2p + 3(1-p) = 3 - p$, against 2. The two ratios are equal when $1 + p = (3-p)/2$, that is $p = \tfrac13$, and both are then $\tfrac43 < \tfrac32$. The same balancing for large $B$ gives a ratio that tends to $e/(e-1) \approx 1.58$ instead of 2.

An **adaptive** adversary, who sees the choices as they are made, takes much of this advantage away. Which model is reasonable depends on whether the requests can react to the algorithm's behaviour.

## Common mistakes

A competitive ratio is not a typical performance. A ratio of $k$ for a cache with thousands of pages looks useless, and FIFO, which in practice often faults more than LRU, has the same ratio. Real requests are concentrated on few pages at a time, and the adversary's sequence ignores this. The ratio separates algorithms with a guarantee from those without one, and finer comparisons need assumptions on the input.

The comparison is with the best offline *result* for the same input, not with the best online algorithm. Even the best online algorithm for a problem usually has a ratio above 1.

It is also wrong to conclude from a high ratio that the algorithm is badly designed: for paging, the lower bound shows that every deterministic algorithm is in the same situation. Finally, "online" has nothing to do with networks here. Insertion sort is online in this sense, because it keeps the items received so far in order.

## Where this leads

Competitive analysis has the same form as the guarantee of [approximation algorithms](approximation-algorithms.md), a cost compared with the optimum, but the obstacle is different: there it is computing time, here it is missing information. It is applied to lists that reorganise themselves, where moving each requested item to the front costs at most twice the optimum (in the usual model, in which bringing the requested item forward is free), to the assignment of jobs to machines, and to deciding when a waiting thread should stop spinning and sleep, which is the ski rental problem again.
