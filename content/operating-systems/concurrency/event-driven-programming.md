---
id: operating-systems/concurrency/event-driven-programming
title: Event-driven programming and asynchronous input/output
summary: Serving many slow tasks with one thread that waits for whichever is ready next and reacts to it.
prerequisites: [operating-systems/processes-and-scheduling/threads, operating-systems/processes-and-scheduling/operating-system-kernel]
tags: [concurrency, input-output, event-loop]
aliases: [programmazione a eventi, input/output asincrono, event loop]
references:
  - title: "Event loop"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Event_loop
    license: CC-BY-SA-4.0
    note: Checked the definition of the event loop, blocking on the event provider, and select and poll on file descriptors.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A server that talks to a thousand clients spends most of its time waiting: for a request to arrive, for a disk, for another server. One solution gives each client its own thread and lets the thread sleep while it waits. The event-driven solution keeps a single thread and turns the waiting around. The thread asks the kernel one question, "which of these thousand connections has something for me?", sleeps until the answer is not empty, does the small amount of work that is now possible, and asks again. A cook who watches ten pots works in the same way: nobody hires one cook per pot, because the pots need attention only now and then.

## Blocking and non-blocking calls

A normal `read` on a network connection is **blocking**: if no data has arrived, the kernel suspends the calling [thread](../processes-and-scheduling/threads.md) and wakes it when data comes. With a single thread, one silent client would then stop the service for everybody.

A descriptor can be put in **non-blocking** mode. A `read` that finds nothing returns at once with an error code meaning "try again later". On its own this would force the program to try each connection in turn, burning processor time. The missing piece is a system call that waits for many descriptors at once. The older Unix versions are `select` and `poll`; Linux has `epoll` and the BSD systems have `kqueue`, which are designed for large sets because the kernel remembers the set between calls. Each returns the descriptors that are **ready**, that is, on which an operation would not block at this moment.

## The event loop

The program is built around a loop with three steps: wait for events, look up the function registered for each one, and call it. That function is a **callback** or handler. It must do its work without blocking and return, giving control back to the loop.

The example uses pairs of connected sockets inside one process, so that it can be run anywhere. Each time, one peer sends a message, and the loop discovers which connection it belongs to.

```python
import selectors, socket

sel = selectors.DefaultSelector()
peers = {}

def on_message(name, conn):
    print(name, "received", conn.recv(100).decode())

for name in ("a", "b", "c"):
    ours, theirs = socket.socketpair()
    ours.setblocking(False)
    peers[name] = theirs
    sel.register(ours, selectors.EVENT_READ, (on_message, name))

for name, text in [("c", "hello"), ("a", "one"), ("c", "bye")]:
    peers[name].send(text.encode())          # done by a client in real life
    for key, _ in sel.select():              # sleeps until something is ready
        callback, who = key.data
        callback(who, key.fileobj)
```
```output
c received hello
a received one
c received bye
```

Connection `b` never sends anything and never delays the others. It costs an entry in the selector and a socket, not a sleeping thread with its stack.

## A schedule by hand

Three requests reach a server at time 0. Each needs 1 ms of computation, then a reply from a database, then 1 ms of computation to finish. The database takes 10 ms for request 1, 4 ms for request 2 and 7 ms for request 3, and can work on all three together. These times are invented for the illustration.

A single thread with blocking calls handles the requests one after another, taking $(1+10+1) + (1+4+1) + (1+7+1) = 27$ ms. An event loop starts request 1 in the interval 0 to 1, request 2 from 1 to 2, and request 3 from 2 to 3. The replies are due at $1+10=11$, $2+4=6$ and $3+7=10$. The loop sleeps from 3 to 6, finishes request 2 at 7, sleeps, finishes request 3 at 11, and finds the reply to request 1 ready, finishing at 12. The total falls from 27 to 12 ms although no more than one instruction stream was ever active, and the processor was busy for 6 ms in both cases.

![Timeline of the example: with blocking calls the three requests follow one another and end at 27 ms, while the event loop overlaps the three database waits and ends at 12 ms. Solid blocks are computation, dashed blocks are waiting.](../../../figures/operating-systems/concurrency/event-loop-timeline.svg)

The gain comes entirely from overlapping the waits. If the requests consisted of computation alone, 12 ms each, the loop would need 36 ms, as would blocking code on one core.

## Callbacks, coroutines and completion

With callbacks, a task that waits three times is cut into four functions, and its local variables have to be passed from one to the next. **Coroutines** hide this cut. In Python, an `async` function can pause at an `await`; the language saves its local state, control returns to the loop, and the function continues from the same point when the awaited result is available.

```python
import asyncio

async def request(name, wait):
    await asyncio.sleep(wait)      # stands for a slow reply
    print("finished", name)

async def main():
    await asyncio.gather(request(1, 0.30), request(2, 0.10), request(3, 0.20))

asyncio.run(main())
```
```output
finished 2
finished 3
finished 1
```

There are two styles of interface below the loop. In the **readiness** style of `select` and `epoll`, the kernel says when an operation can be performed, and the program then performs it. In the **completion** style, often called asynchronous input/output in the strict sense, the program submits the operation together with a buffer, and the kernel reports when it is finished; until then the program must leave the buffer alone. Linux's `io_uring` and Windows' completion ports work in this way. The difference matters for ordinary disk files, which `select` and `poll` always report as ready although reading them may have to wait for the disk.

## Why a handler must be short

While a handler runs, no other event is served. If one handler computes for 200 ms, each event that arrives in that interval waits for the rest of it, whichever client it belongs to. The [kernel](../processes-and-scheduling/operating-system-kernel.md) can still preempt the thread in favour of other programs, but it cannot switch between handlers, of which it knows nothing. Scheduling inside the loop is cooperative. Long computations and calls that can only block are therefore handed to a pool of worker threads, whose completion comes back to the loop as another event.

In return, a handler that contains no pause cannot be interleaved with another handler of the same loop, so many small updates of shared data need no lock. This does not abolish [race conditions](race-conditions-and-mutual-exclusion.md). A coroutine that reads a balance, awaits something, and then writes the balance back can overwrite a change made during the pause. Each `await` is a point at which the world may change.

## Common mistakes

A single blocking call hidden in a library, such as a synchronous name lookup, stops the whole loop. A second mistake is to treat one readable event as one message: TCP delivers a stream of bytes, so a read may return half a message or several, and the handler has to collect bytes until a message is complete. The same holds for writing, since a non-blocking `send` may accept only part of the data; the rest must be kept and sent when the descriptor is reported writable.

Concurrency is also confused with parallelism. One loop makes progress on many tasks but uses at most one core for its handlers. To use several cores, servers commonly run several loops, one per thread or process.

## Threads or events

Threads keep the code of each task in one piece and let the kernel share the processor fairly, at the cost of a stack for each task, switches through the kernel, and locks. An event loop suits many connections that are mostly idle and need little computation. Graphical interfaces use the same structure for another reason: input arrives in an unpredictable order, and the program's work is to react to it. A frozen window is often a handler that ran for too long.
