---
id: operating-systems/protection/real-time-systems
title: Real-time systems
summary: Systems in which a late answer is a wrong one, and tests made in advance that every deadline will be met.
prerequisites: [operating-systems/processes-and-scheduling/cpu-scheduling]
tags: [scheduling, real-time, embedded-systems]
aliases: [sistemi in tempo reale, sistemi real-time]
references:
  - title: "Operating Systems and Middleware: Supporting Controlled Interaction, chapter on scheduling"
    author: Max Hailperin
    url: https://github.com/Max-Hailperin/Operating-Systems-and-Middleware--Supporting-Controlled-Interaction/blob/master/scheduling.tex
    license: CC-BY-SA-3.0
    note: Checked rate-monotonic and earliest-deadline-first scheduling, their optimality and the example with periods 4 and 6.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In most computing, a slow answer is an annoyance. In the controller of an airbag or of an industrial robot, an answer that arrives too late is as useless as a wrong one. A **real-time system** is one whose correctness depends on when results are produced as well as on what they are. This does not mean that it is fast. A controller that must react within 100 ms and provably does so is a sound real-time system; one that reacts in 1 ms on average and now and then in 500 ms is not. The central quality is predictability, and the central question is asked before the system runs: will every deadline be met in the worst case?

## Hard and soft deadlines

In a **hard** real-time system a missed deadline counts as a failure of the system. In a **soft** one it lowers the quality: a video player that misses the moment for one frame drops it and goes on. Hard systems need a proof, based on worst-case figures. Soft systems can be designed around typical behaviour with some margin.

## The periodic task model

Control programs repeat: read a sensor, compute, set an actuator. This is captured by a set of $n$ **periodic tasks**. Task $i$ releases a new job every $T_i$ units of time, its **period**, and each job needs at most $C_i$ units of processor time, its **worst-case execution time**. In the simplest model, used here, the deadline of a job is the release of the next one, the tasks are independent, there is one processor, a job can be preempted at any moment, and the cost of switching is included in $C_i$.

Task $i$ needs the fraction $C_i/T_i$ of the processor. The sum is the **utilisation**

$$
U = \sum_{i=1}^{n} \frac{C_i}{T_i}
$$

If $U > 1$, no method can succeed: over a long time $L$ the tasks ask for about $UL$ units of work and only $L$ are available, so the backlog grows without limit. The condition $U \le 1$ is thus necessary. Whether it is enough depends on the [scheduling](../processes-and-scheduling/cpu-scheduling.md) rule.

## Rate-monotonic scheduling

The simplest rule gives each task a fixed priority. **Rate-monotonic** scheduling gives a higher priority to a shorter period. Liu and Layland proved that within this model it is optimal among fixed priorities: if some assignment of fixed priorities meets all deadlines, this one does too.

They also showed that the worst moment for a task is the one at which it is released together with all tasks of higher priority, because it then suffers the greatest interference. If the first job of every task survives a common release at time 0, all later jobs survive as well. This makes an exact test possible. Let $R_i$ be the time at which the first job of task $i$ finishes. In that time the processor must do the $C_i$ units of the job itself and, for each task $j$ of higher priority, all jobs released before $R_i$, of which there are $\lceil R_i/T_j \rceil$:

$$
R_i = C_i + \sum_{j\ \text{higher}} \left\lceil \frac{R_i}{T_j} \right\rceil C_j
$$

$R_i$ appears on both sides, so the equation is solved by iteration: start with $R = C_i$, insert it on the right, and repeat until the value stays the same or passes the deadline. The right-hand side never decreases as $R$ grows, so the values rise step by step to the smallest solution.

**Example.** Take $(C, T) = (1, 4)$, $(2, 6)$ and $(3, 12)$, with $U = 0.25 + 0.333 + 0.25 = 0.833$. For the third task, start with $R = 3$:

$$
3 \to 3 + 1\cdot1 + 1\cdot2 = 6 \to 3 + 2\cdot1 + 1\cdot2 = 7 \to 3 + 2\cdot1 + 2\cdot2 = 9 \to 3 + 3\cdot1 + 2\cdot2 = 10 \to 10
$$

The response time is 10, within the deadline of 12. For the second task, $2 \to 2 + 1 = 3 \to 3$, within 6. The first is never interrupted and finishes at 1. All deadlines are met for ever.

There is a quicker test that uses $U$ alone. It is also due to Liu and Layland and is given here without proof: rate-monotonic scheduling succeeds if

$$
U \le n\,(2^{1/n} - 1)
$$

The bound is 0.828 for two tasks, 0.780 for three, and falls towards $\ln 2 \approx 0.693$ for many. It is sufficient, not necessary. The example has $U = 0.833 > 0.780$, so the quick test is silent, while the exact test shows that it works.

## Earliest deadline first

Fixed priorities can fail although the processor has enough time. Take two tasks, $(2, 4)$ and $(3, 6)$, with $U = 0.5 + 0.5 = 1$. Under rate-monotonic scheduling the first task runs from 0 to 2 and again from 4 to 6, which leaves the second only the interval from 2 to 4. At time 6 it has received 2 units of the 3 it needs, and the deadline is missed. Giving the second task the higher priority is worse: it runs from 0 to 3, and the first cannot finish 2 units by time 4.

**Earliest deadline first** (EDF) lets the priority follow the job: at each moment the ready job with the nearest deadline runs. At time 4 the second task's job has its deadline at 6 and the new job of the first task has its deadline at 8, so the second task continues and finishes at 5.

![The tasks with execution times 2 and 3 and periods 4 and 6 under both rules. Rate-monotonic scheduling leaves the second task one unit short at time 6; earliest deadline first meets all deadlines up to time 12, when the pattern repeats.](../../../figures/operating-systems/protection/rate-monotonic-and-edf.svg)

In this model EDF meets all deadlines if and only if $U \le 1$. Here is why the condition suffices. Suppose that a deadline is missed for the first time, at time $d$. Look back to the last moment $s$ before $d$ at which no job released earlier with a deadline up to $d$ was still unfinished. From $s$ to $d$ the processor was never idle and worked only on jobs released at or after $s$ with deadlines up to $d$, since EDF prefers them to all others. Task $i$ has at most $\lfloor (d-s)/T_i \rfloor$ such jobs, so the total demand is at most $\sum_i \frac{d-s}{T_i} C_i = U(d-s)$. A miss means that the demand exceeded the available time $d - s$, hence $U > 1$. If $U \le 1$, no deadline is missed.

Fixed priorities remain in wide use all the same. They are simple to implement, and in an overload it is the tasks of low priority that suffer, whereas under EDF it is hard to foretell which deadlines will go.

## When tasks share resources

The model assumed independent tasks. Suppose that a low-priority task holds a lock needed by a high-priority one, and a task of middle priority, which needs no lock, becomes ready. It preempts the low task, so the high task waits for the middle one, for as long as that runs. This is **priority inversion**. The usual cure is **priority inheritance**: while a task holds a lock, it runs at the highest priority among its own and those of the tasks waiting for the lock, so the middle task can no longer interfere. The time spent blocked, now bounded by the length of critical sections when locks cannot deadlock, is added to the response-time equation.

## Common mistakes

Averages prove nothing about deadlines. The value $C_i$ must bound every execution, and measured times give only a lower limit for the worst case, since the worst input or the worst state of the caches may not have been seen. This is why hard real-time designs often avoid features with irregular timing, such as paging from disk during critical work.

A utilisation above the rate-monotonic bound is not a proof of failure, unless it also exceeds 1; between the two, the response times decide. And the tests are as good as their assumptions. With deadlines shorter than periods the two utilisation tests no longer guarantee success, and with several processors or jobs that suspend themselves the response-time equation needs to be changed as well. General-purpose schedulers, which aim at fairness and good average response, give no such guarantees by default, although many offer a separate class of fixed-priority threads for tasks of this kind.
