---
id: probability-and-statistics/stochastic-processes/queueing-theory
title: Queueing theory
summary: Waiting lines with random arrivals and services, Little's law and why delays explode near full load.
prerequisites: [probability-and-statistics/stochastic-processes/poisson-process, probability-and-statistics/stochastic-processes/markov-chains]
tags: [stochastic-processes, queues, performance]
aliases: [teoria delle code, fila M/M/1, legge di Little]
references:
  - title: "Computer Networks: A Systems Approach, Issues in Resource Allocation"
    author: Larry Peterson, Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/congestion/issues.rst
    license: CC-BY-4.0
    note: Checked the meaning of M/M/1 and the trade-off between utilisation and queueing delay.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A cashier who can serve ten customers an hour receives eight an hour (numbers invented for this page). There is capacity to spare, and still a line forms. Customers do not arrive at even intervals and do not take equal times, so now and then several come together, and the idle minutes earlier cannot be stored to serve them. Queueing theory computes how long the line is. Its main lesson is that the delay does not grow in proportion to the load: it stays modest for a long while and then shoots up as the load approaches capacity.

## Vocabulary

Customers arrive at an average rate $\lambda$ and one busy server completes them at an average rate $\mu$, both per unit time, so the mean service time is $1/\mu$. The utilisation is

$$
\rho = \frac{\lambda}{\mu}
$$

a pure number. For one server in a stable system it is the long-run fraction of time the server is busy. Let $L$ be the long-run average number of customers in the system, including the one being served, and $W$ the average time a customer spends in it. $L_q$ and $W_q$ are the same averages for the waiting line alone, so $W = W_q + 1/\mu$.

The notation M/M/1 describes the simplest model: memoryless arrivals (a [Poisson process](poisson-process.md)), memoryless service (exponential times, independent of each other and of the arrivals) and one server. The waiting room is unlimited.

## Little's law

For a system in which the long-run averages exist and are finite,

$$
L = \lambda W
$$

The reason is a picture. Let $N(t)$ be the number present at time $t$ and consider a period $[0, \tau]$ that begins and ends with the system empty, in which $n$ customers pass through. The area under $N(t)$ can be counted in two ways. Slice by time and it is $\tau$ times the average number present. Slice by customer: each contributes height one for as long as they stay, so the area is the sum of the $n$ times spent in the system. Hence

$$
\tau L = nW \quad\Longrightarrow\quad L = \frac n\tau\,W
$$

with $n/\tau$ the observed arrival rate. If the period does not end with an empty system, the customers still inside cause an error at the edge, and it becomes negligible over a long time when the averages exist.

No distribution was mentioned, nor the order of service. The law also holds for any part of the system: applied to the waiting line it gives $L_q = \lambda W_q$, and applied to the server alone it says that the mean number in service is $\lambda \cdot 1/\mu = \rho$.

**By hand.** One server works in order of arrival. Four customers arrive at minutes $0, 1, 2, 6$ and need $2, 3, 1, 1$ minutes. They leave at $2, 5, 6, 7$ and spend $2, 4, 4, 1$ minutes in the system, a total of $11$. So $W = 11/4$, the arrival rate is $4/7$ per minute and $L = \tfrac47 \cdot \tfrac{11}{4} = \tfrac{11}{7}$. The area under the staircase in the figure is also $11$.

![Left, the number of customers present in the example with four arrivals: the area under the staircase, 11, equals the sum of the times the customers spend in the system. Right, the mean time in the system, in units of the mean service time, against utilisation for exponential and for constant service times: both curves rise steeply towards full load.](../../../figures/probability-and-statistics/stochastic-processes/queue-area-and-delay.svg)

## The M/M/1 queue

Let $\pi_n$ be the long-run probability of finding $n$ customers. The number present is a [Markov chain](markov-chains.md) in continuous time: it goes up at rate $\lambda$, and down at rate $\mu$ if it is not zero. In the long run, crossings from $n$ to $n+1$ and from $n+1$ to $n$ must be equally frequent, since the two alternate. This gives

$$
\lambda\,\pi_n = \mu\,\pi_{n+1} \quad\Longrightarrow\quad \pi_n = \rho^n\,\pi_0
$$

The probabilities must add up to one. For $\rho < 1$ the geometric series gives $\pi_0 = 1 - \rho$ and

$$
\pi_n = (1-\rho)\,\rho^n
$$

For $\rho \ge 1$ the sum diverges and there is no stationary distribution: the line has no steady length. With $\rho < 1$ the mean of this geometric distribution is

$$
L = \sum_{n\ge0} n(1-\rho)\rho^n = \frac{\rho}{1-\rho}
$$

using $\sum n\rho^n = \rho/(1-\rho)^2$. Little's law then gives the times:

$$
W = \frac L\lambda = \frac{1}{\mu - \lambda}, \qquad W_q = W - \frac1\mu = \frac{\rho}{\mu-\lambda}
$$

Both sides have the dimension of time, as they should. For $\lambda \to 0$ the time in the system tends to $1/\mu$, the bare service time.

## Worked example: the cashier

Take the invented figures of the introduction and assume an M/M/1 queue. With $\lambda = 8$ and $\mu = 10$ per hour, $\rho = 0.8$. The mean number present is $0.8/0.2 = 4$, the mean time in the system $1/2$ hour, and the mean wait before service $0.8/2 = 0.4$ hours, or $24$ minutes, for a service of $6$ minutes. The cashier is nevertheless idle $20\%$ of the time.

Let arrivals rise to $9$ per hour, an increase of an eighth. Then $W = 1$ hour: the time doubles. At $9.5$ per hour it is $2$ hours. Each time the spare capacity $\mu - \lambda$ is halved, the time in the system doubles.

The simulation below follows customers one at a time. If one customer waits $w$ and needs service $s$, and the next arrives $a$ later, the next one waits $\max(0, w + s - a)$.

```python
import random

def mean_wait(lam, service, n=1_000_000, seed=1):
    rng = random.Random(seed)
    w = total = 0.0
    for _ in range(n):
        total += w
        w = max(0.0, w + service(rng) - rng.expovariate(lam))
    return total / n

print(f"exponential: {mean_wait(8, lambda r: r.expovariate(10)):.2f} h")
print(f"constant:    {mean_wait(8, lambda r: 0.1):.2f} h")
```

```output
exponential: 0.40 h
constant:    0.20 h
```

## Variability matters as much as load

The second line of the output keeps the same mean service time but makes every service last exactly six minutes, and the wait is halved. For one server working in order of arrival, Poisson arrivals, $\rho < 1$, and service times that are independent of each other and of the arrivals and share any distribution of finite variance, the Pollaczek-Khinchine formula, quoted here without proof, states

$$
W_q = \frac{\rho}{1-\rho}\cdot\frac{1 + c^2}{2}\cdot\frac1\mu
$$

where $c$ is the standard deviation of the service time divided by its mean. Exponential service has $c = 1$ and recovers the M/M/1 result; constant service has $c = 0$ and half the wait. Even then the factor $1/(1-\rho)$ remains, because the arrivals are still random. A few very long jobs make $c$ large and slow everyone down.

Pooling helps as well. Compare two separate M/M/1 queues, each with $\lambda$ and $\mu$, with a single one receiving $2\lambda$ and served by one server of rate $2\mu$. The utilisation is equal, but the time in the system falls from $1/(\mu-\lambda)$ to $1/(2\mu - 2\lambda)$, half as much: the single queue is the same process run at twice the speed. If instead two servers of rate $\mu$ share one line, the gain is smaller, but there is still one, because a server no longer stands idle while customers wait in the other line.

## Common mistakes

Planning for full use of a server is the most costly one. With random arrivals or services, a target of $100\%$ utilisation means unbounded waits. How much slack is needed depends on the variability and on the delay that can be accepted.

Averages also hide the tail. In M/M/1 served in order of arrival the time in the system is itself exponential with mean $W$, so about $5\%$ of customers spend more than $3W$ in it, since $e^{-3} \approx 0.05$.

In Little's law $\lambda$ is the rate of customers who actually enter. If a full waiting room turns some away, use the accepted rate. The M/M/1 formulas, unlike Little's law, depend on their assumptions: arrivals that come in bursts give longer waits, and customers who give up change the model. Steady-state formulas say little about a short rush, when $\lambda$ may exceed $\mu$ for an hour and the line simply grows at about $\lambda - \mu$.

## Connections

The model joins the Poisson process and the exponential distribution to the stationary distribution of a Markov chain. In computing the customers are packets at a router, threads waiting for a processor or requests to a server. The same curve explains why network links and disks become slow well before they are full, and why load balancers and limits on queue length are worth having.
