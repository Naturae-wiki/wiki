---
id: operating-systems/processes-and-scheduling/cpu-scheduling
title: CPU scheduling
summary: "Choosing which process runs next: first come first served, shortest job, round robin and priorities, compared by waiting and response time."
prerequisites: [operating-systems/processes-and-scheduling/processes, algorithms-and-data-structures/data-structures/stacks-and-queues]
tags: [operating-systems, scheduling, processes]
aliases: [scheduling della CPU, schedulazione dei processi, process scheduling]
references:
  - title: "Operating Systems and Middleware, chapter Scheduling"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/scheduling.tex
    license: CC-BY-SA-3.0
    note: Checked throughput and response time, shortest job first, time slices, fixed priorities, decay usage and multilevel feedback queues.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A supermarket has one open till. A customer with a full trolley is about to unload it, and behind them stands someone with a carton of milk. Letting the milk go first delays the trolley by half a minute and spares the other customer ten minutes. Nothing has been made faster, since the cashier does the same work, yet the average wait has dropped.

The scheduler of an operating system faces that queue many times a second. Several [processes](processes.md) are ready and a processor can run one of them at a time. The rule for choosing the next one is the **scheduling policy**. It cannot shorten the work; it decides who waits for it.

## What is measured

A process alternates between computing and waiting for devices. Each uninterrupted need for the processor is a **burst**, and as far as the scheduler is concerned each burst is a separate job. A job $i$ is described by the time $a_i$ at which it becomes ready and the length $b_i$ of its burst. Suppose it first gets the processor at $s_i$ and completes the burst at $c_i$. Then

$$
\begin{aligned}
\text{turnaround time} &= c_i - a_i \\
\text{waiting time} &= c_i - a_i - b_i \\
\text{response time} &= s_i - a_i
\end{aligned}
$$

The waiting time is everything spent in the ready queue, including the pauses after the first run. The response time defined here stops at the first run. It suits a program that shows something as soon as it starts; some books use the same name for the delay until the complete answer. A further measure is **throughput**, the number of jobs completed per unit of time.

A policy is **preemptive** if it can take the processor away from a running process before the burst is over. Otherwise the process keeps it until it blocks or ends.

## The same jobs under four policies

Take four jobs on one processor, with times in milliseconds, and neglect the cost of switching.

| Job | Ready at | Burst |
|---|---|---|
| A | 0 | 7 |
| B | 1 | 4 |
| C | 2 | 1 |
| D | 3 | 3 |

**First come, first served** (FCFS) keeps the ready processes in a [queue](../../algorithms-and-data-structures/data-structures/stacks-and-queues.md) and does not preempt. The order is A, B, C, D, with completions at 7, 11, 12 and 15. The waits are 0, 6, 9 and 9, on average 6 ms. Job C needs 1 ms and waits 9. Short jobs held up behind a long one are called the *convoy effect*.

**Shortest job first** (SJF) picks the ready job with the smallest burst, also without preemption. Only A is ready at time 0, so A runs until 7. Then come C, D and B. The waits of A, B, C, D are 0, 10, 5 and 5, on average 5 ms.

**Shortest remaining time first** (SRTF) is the preemptive version: whenever a job arrives or ends, the ready one with least work left gets the processor, and in a tie the running one keeps it. A yields to B at time 1, since B needs 4 and A still needs 6. B yields to C at 2, and at 3 it ties with D and goes first. The waits are 8, 1, 0 and 3, on average 3 ms.

**Round robin** gives each job at most a fixed **time slice**, here 2 ms, then moves it to the back of the queue. If a job arrives at the instant a slice ends, let it enter the queue before the job that was interrupted. The waits are 8, 6, 2 and 8, on average 6 ms.

![The four schedules on a common time axis, computed by simulation. The last job always ends at 15 ms; what changes is who waits. The columns on the right give the mean waiting and response times in ms.](../../../figures/operating-systems/processes-and-scheduling/scheduling-policies.svg)

Round robin has the same mean wait as FCFS here, but the mean response time falls from 6 to 1.75 ms. It does not help everyone finish sooner; it lets everyone start soon, without knowing any burst length. The simulation needs only a queue:

```python
from collections import deque

def round_robin(jobs, slice_):
    """jobs: (name, arrival, burst) sorted by arrival. Returns the completion times."""
    left = {name: burst for name, _, burst in jobs}
    new, ready, t, done = deque(jobs), deque(), 0, {}
    while new or ready:
        if not ready:                          # idle until the next arrival
            t = max(t, new[0][1])
        while new and new[0][1] <= t:
            ready.append(new.popleft()[0])
        name = ready.popleft()
        run = min(slice_, left[name])
        t += run
        left[name] -= run
        while new and new[0][1] <= t:
            ready.append(new.popleft()[0])
        if left[name]:
            ready.append(name)
        else:
            done[name] = t
    return done

jobs = [("A", 0, 7), ("B", 1, 4), ("C", 2, 1), ("D", 3, 3)]
print(round_robin(jobs, 2))
print(round_robin(jobs, 100))
```

```output
{'C': 5, 'B': 11, 'D': 14, 'A': 15}
{'A': 7, 'B': 11, 'C': 12, 'D': 15}
```

The second line is a limiting case. A slice longer than every burst never expires, and round robin becomes FCFS.

## Why shortest remaining time is optimal

On one processor, with free switches and known bursts, no policy has a smaller mean waiting time than SRTF. Since the bursts are fixed, minimising the mean wait is the same as minimising the sum of the completion times.

Leaving the processor idle while a job is ready only delays completions, so consider a schedule that never does. Suppose that at time $t$ it runs job $j$ although job $i$, also ready, has less work left: $r_i < r_j$. Collect all the intervals after $t$ in which the schedule runs $i$ or $j$. Their total length is $r_i + r_j$. Refill them, giving $i$ the earliest ones and $j$ the rest. This is allowed, because both jobs are already ready at $t$, and no other job is moved.

The last of these intervals ends when the later of the two jobs is complete, before the change and after it. The earlier of the two completions cannot occur before $r_i$ units of these intervals have been used, because either job needs at least that much. After the refill it occurs exactly then. So one completion time is unchanged and the other has not increased, and neither has the sum. Repeating the exchange at each departure from the rule, from the earliest onwards, leads to an SRTF schedule whose sum is no larger than that of the initial one.

If all the jobs are ready at the start, SRTF has no reason to interrupt anything: the running job was the shortest and has only become shorter. It then coincides with SJF, which is therefore optimal too in that case. With later arrivals SJF without preemption is not, as the 5 ms against 3 ms of the example show.

## Guessing the length of a burst

The kernel does not know how long the next burst will be. It can estimate it from the past ones, for instance with a weighted average in which old measurements fade. If $\tau$ was the last estimate and $b$ the burst actually measured, the new estimate is

$$
\tau' = \alpha\, b + (1 - \alpha)\, \tau, \qquad 0 \le \alpha \le 1
$$

With $\alpha = \tfrac12$, an estimate of 10 ms followed by bursts of 2, 2 and 2 ms becomes 6, 4 and 3 ms. With $\alpha = 0$ the measurements are ignored; with $\alpha = 1$ only the last one counts.

## The length of the slice

Every change of process costs a time $s$ during which no job advances. If slices of length $q$ are used in full and each is followed by a switch, the useful fraction of the processor's time is

$$
\frac{q}{q+s}
$$

With $s = 5\unit{\mu s}$, a slice of $10\unit{ms}$ gives $99.95\%$ and one of $20\unit{\mu s}$ gives $80\%$. The slower memory accesses after a switch make the true loss larger. In the other direction, a job that joins a queue behind $n-1$ others may have to wait up to $(n-1)(q+s)$ before it runs, which is about $1\unit{s}$ for $n = 101$ and $q = 10\unit{ms}$. The slice is chosen between the two losses, commonly in the range of milliseconds to some tens of milliseconds.

## Priorities and feedback

In **priority scheduling** each process has a number and the ready process with the best one runs. SJF is a special case, where the priority is the predicted burst. If processes of high priority keep arriving, one of low priority may wait without limit. This is **starvation**, and SRTF is exposed to it too: a steady stream of short jobs keeps a long one out. The usual remedy is **ageing**, which raises the priority of a process as it waits.

General-purpose systems often combine these ideas in a **multilevel feedback queue**. There is one queue per priority level, with round robin within a level. A process that uses up its slice drifts to a lower level; one that has been waiting for a device or for the user moves up. Programs that respond to a keyboard have short bursts, so they stay near the top and are served quickly, while long computations share what is left. The behaviour resembles SRTF, without anybody declaring a burst length.

## Common mistakes

- **Counting the wait only up to the first run.** Under preemption a job waits several times. In the round robin example A starts at once, so its response time is 0, but its waiting time is 8.
- **Expecting round robin to reduce the mean wait.** For two jobs of 10 ms that arrive together, FCFS gives completions at 10 and 20, while round robin with a 1 ms slice gives 19 and 20.
- **Reading priority numbers without their convention.** In some systems a smaller number means a more favoured process.
- **Forgetting blocked processes.** They are not in the ready queue, and no policy can choose them.

The page on race conditions shows what can go wrong when a preemption arrives at an awkward moment between cooperating threads. Priorities also interact with locks, because a favoured process may need something held by one that the scheduler keeps ignoring.
