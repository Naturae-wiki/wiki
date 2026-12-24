---
id: probability-and-statistics/stochastic-processes/poisson-process
title: Poisson process
summary: Events that happen independently at a constant average rate, counted, timed, merged and thinned.
prerequisites: [probability-and-statistics/probability/exponential-and-gamma-distributions, probability-and-statistics/probability/binomial-and-poisson-distributions]
tags: [stochastic-processes, probability, counting]
aliases: [processo di Poisson, processo di conteggio di Poisson]
references:
  - title: "OpenIntro Statistics: Distributions of random variables"
    author: David Diez, Mine Cetinkaya-Rundel, Christopher Barr
    url: https://github.com/OpenIntroStat/openintro-statistics/blob/master/ch_distributions/TeX/ch_distributions.tex
    license: CC-BY-SA-3.0
    note: Checked the Poisson probabilities, their mean and standard deviation, and the role of independence.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Calls reach a switchboard, a detector clicks, requests hit a server. If the events come from many independent sources, each acting rarely, there is a natural model for the pattern they make on the time axis: scatter points so that no moment is favoured and what happens in one interval says nothing about another. That is the Poisson process. It can be described by counting the events in an interval, which gives Poisson distributed numbers, or by timing the gaps between them, which gives exponential distributed waits. The two descriptions are the same object seen from two sides.

## Definition

Let $N(t)$ be the number of events in the time interval $(0, t]$, with $N(0) = 0$. It is a Poisson process with rate $\lambda > 0$, measured in events per unit time, if

1. the numbers of events in disjoint intervals are independent;
2. the number in an interval depends, in distribution, on its length and not on its position;
3. in a short interval of length $h$ there is one event with probability $\lambda h + o(h)$ and more than one with probability $o(h)$.

The symbol $o(h)$ stands for something that becomes negligible compared with $h$ as $h \to 0$. The third condition says that events come one at a time.

## Counting: why the Poisson distribution appears

Split $(0, t]$ into $n$ equal pieces of length $h = t/n$. The probability that some piece contains two or more events is at most $n \cdot o(t/n)$, which tends to zero as $n$ grows. Apart from that vanishing possibility, each piece holds one event with probability close to $\lambda t/n$ or none, independently of the other pieces. The count is then a sum of $n$ independent trials, and the [binomial distribution](../probability/binomial-and-poisson-distributions.md) with small success probability $\lambda t/n$ and fixed mean $\lambda t$ converges to the Poisson distribution:

$$
P(N(t) = k) = \frac{(\lambda t)^k}{k!}\,e^{-\lambda t}, \qquad k = 0, 1, 2, \dots
$$

Mean and variance both equal $\lambda t$. The relative fluctuation $\sqrt{\lambda t}/(\lambda t) = 1/\sqrt{\lambda t}$ shrinks as more events are counted, which is why a longer count gives a more precise rate. The product $\lambda t$ has no units, as the argument of an exponential must.

## Timing: why the gaps are exponential

Let $T_1$ be the time of the first event. The statement $T_1 > t$ means exactly that no event falls in $(0,t]$, so

$$
P(T_1 > t) = P(N(t) = 0) = e^{-\lambda t}
$$

This is the [exponential distribution](../probability/exponential-and-gamma-distributions.md) with mean $1/\lambda$. After an event the process starts afresh, because later intervals are independent of what came before. The gaps between successive events are therefore independent exponential variables with the same rate. The time $T_k$ of the $k$-th event is a sum of $k$ of them and has a gamma distribution with shape $k$ and rate $\lambda$.

The link between the two views is the identity $\{T_k \le t\} = \{N(t) \ge k\}$: the $k$-th event has happened by time $t$ exactly when at least $k$ events have.

It also gives a recipe for simulation: draw exponential gaps and add them up.

## Merging and thinning

**Merging.** If two independent Poisson processes with rates $\lambda_1$ and $\lambda_2$ are laid on the same axis, the result is a Poisson process with rate $\lambda_1 + \lambda_2$. The independence conditions carry over, and in a short interval the chance of one event is $\lambda_1 h + \lambda_2 h + o(h)$, while the chance of one from each is of order $h^2$. An event of the merged process comes from the first source with probability $\lambda_1/(\lambda_1+\lambda_2)$, independently of the other events and of the times.

**Thinning.** In the other direction, keep each event of a process of rate $\lambda$ with probability $p$, deciding independently each time. The kept events form a Poisson process of rate $p\lambda$, the discarded ones a process of rate $(1-p)\lambda$, and the two are independent of each other. The independence is surprising, so here is the calculation. Write $m = \lambda t$. To keep $j$ and discard $k$ events there must be $j + k$ in total, of which $j$ are kept:

$$
\frac{m^{j+k}e^{-m}}{(j+k)!}\binom{j+k}{j}p^j(1-p)^k
= \frac{(pm)^j e^{-pm}}{j!}\cdot\frac{((1-p)m)^k e^{-(1-p)m}}{k!}
$$

The factorial $(j+k)!$ cancels and $e^{-m}$ splits into two factors. The joint probability is a product of two Poisson probabilities, so the two counts in the interval are independent. Counts in disjoint intervals are independent as well, because the events and the decisions there are, and so the statement extends from one interval to the whole processes.

![A Poisson process of rate 6 per hour over three hours on the top line, simulated by adding exponential gaps. Each event is sent at random to one of two lower lines, with probability one third to the middle line and two thirds to the bottom one. Read downwards the picture shows thinning, read upwards it shows merging.](../../../figures/probability-and-statistics/stochastic-processes/poisson-merging-thinning.svg)

## Worked example: a help desk

Suppose, as an invented example, that messages arrive as a Poisson process at $6$ per hour, and that each is urgent with probability $1/3$ independently of the rest.

In ten minutes the expected number is $6 \cdot \tfrac16 = 1$. The probability of silence is $e^{-1} \approx 0.368$, of exactly one message also $e^{-1} \approx 0.368$, and of two or more $1 - 2e^{-1} \approx 0.264$.

The mean gap is $1/6$ hour, or ten minutes. The chance of waiting more than half an hour for the next message is $e^{-3} \approx 0.050$. If twenty minutes have already passed in silence, the chance of at least thirty more is still $e^{-3}$, since the exponential distribution has no memory.

Urgent messages form a process of rate $2$ per hour. The chance of none in an hour is $e^{-2} \approx 0.135$. Learning that ten non-urgent messages arrived in that hour does not alter it.

## Where the events fall, given their number

Suppose we are told that one event occurred in $(0, t]$. The probability that it fell in $(0, s]$ is

$$
\frac{P(N(s) = 1)\,P(N(t) - N(s) = 0)}{P(N(t) = 1)}
= \frac{\lambda s\,e^{-\lambda s}\,e^{-\lambda(t-s)}}{\lambda t\,e^{-\lambda t}} = \frac st
$$

So it is uniformly placed, and the rate has dropped out. More generally, given $n$ events, their unordered times are distributed like $n$ independent uniform points on the interval. A first check on real data follows: if the event times cluster more than uniform points would, the model is in doubt.

## Common mistakes

Random does not mean evenly spaced. The most likely gaps are the short ones, since the exponential density is largest at zero, so clusters and long silences are normal and need no special cause.

A constant rate is an assumption. Arrivals over a whole day usually have busy and quiet hours. If the rate is a known function $\lambda(t)$ and the independence conditions still hold, the count in an interval is Poisson with mean $\int \lambda(t)\,\dd t$, but the gaps are no longer identically distributed exponentials.

Independence can fail too. One failure may trigger others, a queue may turn customers away, a detector may be blind for a moment after each click. Then the variance of the counts usually differs from their mean, and comparing the two is a useful test. A count larger than its mean is not in itself evidence of failure; it takes repeated counts to estimate the variance.

Finally, someone who arrives at a random time does not land in a typical gap. Long gaps cover more of the axis and are hit more often. In a process that has been running for a long time, the gap containing a fixed moment has mean length close to $2/\lambda$: the wait forward has mean $1/\lambda$, by lack of memory, and so, away from the start, has the time back to the previous event.

## Connections

The Poisson process is a [stochastic process](stochastic-processes.md) in continuous time, with $N(t)$ climbing by one at random moments. As a Markov process it is about the simplest there is, since from each state it can move just to the next. Queueing theory takes it as the standard model of arrivals, with a second random mechanism removing customers as they are served.
