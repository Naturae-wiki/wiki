---
id: operating-systems/concurrency/semaphores-and-monitors
title: Semaphores and monitors
summary: Tools that let threads wait for a condition and signal it to each other, shown on the producer and consumer problem with a bounded buffer.
prerequisites: [operating-systems/concurrency/race-conditions-and-mutual-exclusion]
tags: [operating-systems, concurrency, synchronisation, semaphores]
aliases: [semafori, monitor, produttore-consumatore]
references:
  - title: "Operating Systems and Middleware, chapter Synchronization and Deadlocks"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/synchronization.tex
    license: CC-BY-SA-3.0
    note: Checked semaphore operations, the bounded buffer with both tools, condition variables, waiting in a loop, and Hoare's variant of notify.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A car park with 50 places has a barrier and a display showing how many are free. A car that arrives when the display says 0 stops at the barrier; when another leaves, the number goes up and a waiting car can enter. Nobody drives around looking for a gap. The display is a **semaphore**: a number that counts available things and makes those who find none wait.

A [mutex](race-conditions-and-mutual-exclusion.md) keeps threads from being in the same place at once. Often that is not enough. A thread that prints results has to wait until there is a result, and the thread that computes them has to stop if too many are piling up. They need a way to wait for a *condition*, and a way to announce that it has come true, without polling.

## The producer and consumer problem

One or more **producers** create items and put them in a buffer with $N$ places; one or more **consumers** take them out. The requirements are:

- a producer waits while the buffer is full;
- a consumer waits while it is empty;
- updates to the buffer itself do not overlap.

The arrangement appears wherever two activities have different rhythms: a network card and the program reading its data, a [pipe](../processes-and-scheduling/interprocess-communication.md) between two processes, a server that hands requests to a group of threads.

## Semaphores

A semaphore holds an integer that is never negative. After it has been initialised, it is used through two operations, each of them atomic.

- `acquire` (also called *P*, *down* or *wait*): if the value is positive, subtract 1; if it is 0, block until it is positive, then subtract 1.
- `release` (also *V*, *up* or *signal*): add 1; if threads are blocked, one of them can proceed.

If the initial value is $v_0$ and $a$ and $r$ count the completed operations of the two kinds, then the value is $v_0 + r - a$. As it cannot be negative,

$$
a \le v_0 + r
$$

at every moment. This inequality is all that a semaphore guarantees, and its uses follow from it. With $v_0 = 1$, and each release paired with an earlier acquire by the same thread, at most one thread is between the two operations: the semaphore serves as a mutex. With $v_0 = 0$ it orders events: a thread that acquires cannot pass until another has released, however the scheduler runs them.

A release is not lost when nobody is waiting. It stays in the number, and a later `acquire` finds it.

## The bounded buffer with semaphores

Two semaphores count what each side needs: `free`, initially $N$, and `items`, initially 0. A mutex protects the buffer.

```python
import threading

class Buffer:
    def __init__(self, n):
        self.slots, self.n = [None] * n, n
        self.head = self.tail = 0                # next to take, next to fill
        self.free = threading.Semaphore(n)
        self.items = threading.Semaphore(0)
        self.mutex = threading.Lock()

    def put(self, x):
        self.free.acquire()
        with self.mutex:                         # lock here, unlock at the end
            self.slots[self.tail] = x
            self.tail = (self.tail + 1) % self.n
        self.items.release()

    def get(self):
        self.items.acquire()
        with self.mutex:
            x = self.slots[self.head]
            self.head = (self.head + 1) % self.n
        self.free.release()
        return x

def run(buffer, count):
    def produce():
        for k in range(1, count + 1):
            buffer.put(k)
    producer = threading.Thread(target=produce)
    producer.start()
    taken = [buffer.get() for _ in range(count)]
    producer.join()
    return taken

print(run(Buffer(2), 6))
```

```output
[1, 2, 3, 4, 5, 6]
```

Follow the numbers for $N = 2$. The producer puts 1 and 2, and `free` drops to 0. On its third attempt it blocks. When the consumer takes 1, it releases `free`, and the producer can go on.

![One possible order of events for a buffer with two places, computed by simulation. In the shaded steps a thread finds its semaphore at 0 and waits; nothing changes until the other side releases. In every row the two numbers add up to 2.](../../../figures/operating-systems/concurrency/bounded-buffer.svg)

The buffer never overflows. An item is inserted after an acquire of `free`, and `free` is released after a removal. So the insertions number at most $a$ and the removals at least $r$, where $a$ and $r$ are the operations completed on `free`. The number of items present is therefore at most $a - r \le N$. The same argument on `items`, with $v_0 = 0$, shows that removals never exceed insertions, so a consumer never takes from an empty buffer.

Nor can both sides be stuck. When no operation is halfway through, `free` and `items` add up to $N$. For $N \ge 1$ they are not both 0, so either producers or consumers can proceed.

The order of the two acquisitions matters. If `put` locked the mutex *before* acquiring `free`, a producer facing a full buffer would go to sleep holding the mutex. The consumer could then never enter to make room, and both would wait for ever.

## Monitors and condition variables

Semaphores scatter the logic: the condition for waiting is encoded in a counter, and one misplaced `release` breaks the scheme far from where the fault shows. A **monitor** gathers it. It is an object whose data can be reached only through its operations, and whose operations exclude one another by means of a lock taken on entry and released on exit. Inside, the code can simply inspect the data.

What if the data are not as desired? The thread cannot wait with the lock held, because nobody could change them. A **condition variable**, associated with the lock, solves this.

- `wait` releases the lock and puts the thread to sleep, as one indivisible step. When awakened, the thread takes the lock again before `wait` returns.
- `notify` wakes one sleeping thread, if there is one. `notify_all` wakes them all.

The indivisibility matters. If a consumer saw an empty buffer, released the lock, and only then went to sleep, a producer could insert an item and notify in between. The notification would find no sleeper, and the consumer would sleep although there was something to take. This is a *lost wake-up*.

```python
class MonitorBuffer:
    def __init__(self, n):
        self.data, self.n = [], n
        lock = threading.Lock()
        self.not_full = threading.Condition(lock)
        self.not_empty = threading.Condition(lock)    # the same lock

    def put(self, x):
        with self.not_full:                           # takes the lock
            while len(self.data) == self.n:
                self.not_full.wait()
            self.data.append(x)
            self.not_empty.notify()

    def get(self):
        with self.not_empty:
            while not self.data:
                self.not_empty.wait()
            x = self.data.pop(0)
            self.not_full.notify()
            return x

print(run(MonitorBuffer(2), 6))
```

```output
[1, 2, 3, 4, 5, 6]
```

Here the conditions appear in the code as they would be said aloud: while the buffer is full, wait.

## Why the test is a loop

The `while` looks as if an `if` would do. Suppose it were an `if`, with an empty buffer, two consumers and one producer.

1. Consumer 1 finds the buffer empty and waits.
2. The producer inserts an item and notifies. Consumer 1 is awake but must first take the lock again.
3. Consumer 2 arrives, gets the lock first, and takes the item.
4. Consumer 1 obtains the lock and removes from an empty buffer.

A notification says that the condition *was* true; it does not promise that it still is. With `while`, consumer 1 looks again and returns to waiting. In the variant described by Hoare in the 1970s the lock passes directly from the notifier to the awakened thread, and this particular failure disappears. Java, Python and POSIX threads use the version in which the notifier keeps the lock. POSIX also permits a wait to return without any notification, which is one more reason for the loop.

## Choosing between them

The two tools have the same power. A semaphore is a small monitor:

```python
class MySemaphore:
    def __init__(self, value):
        self.value, self.positive = value, threading.Condition()

    def acquire(self):
        with self.positive:
            while self.value == 0:
                self.positive.wait()
            self.value -= 1

    def release(self):
        with self.positive:
            self.value += 1
            self.positive.notify()
```

Conversely, monitors can be built from semaphores, with more effort. Semaphores are concise when the thing waited for is a count. Conditions such as "no writer is active and at most three readers are" are easier to state in a monitor.

## Common mistakes

- **Treating a condition variable as a semaphore.** `notify` leaves no trace if nobody is waiting. The state must live in the data, which the waiting thread tests before it sleeps.
- **Notifying one thread when several kinds wait on the same condition variable.** The one awakened may be of the wrong kind and go back to sleep, while the thread that could have proceeded is not told. Separate variables, as above, or `notify_all` avoid this.
- **Expecting a semaphore to know its owner.** Any thread may call `release`, which is what makes signalling possible. The price is that a surplus release goes unnoticed and lets two threads into a section meant for one.

Waiting for others is now easy to express, and so is waiting in a circle; the page on [deadlock](deadlock.md) examines that case.
