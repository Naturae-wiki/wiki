---
id: operating-systems/processes-and-scheduling/threads
title: Threads
summary: Several flows of execution in one process that share its memory, what each needs for itself, how they are implemented, and what they cost and gain.
prerequisites: [operating-systems/processes-and-scheduling/processes]
tags: [operating-systems, threads, parallelism]
aliases: [thread, flussi di esecuzione, multithreading]
references:
  - title: "Operating Systems and Middleware, chapter Threads"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/threads.tex
    license: CC-BY-SA-3.0
    note: Checked the pthread interface, responsiveness and resource use as reasons for threads, separate stacks and the thread control block.
  - title: "Operating Systems and Middleware, chapter Processes and Protection"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/processes.tex
    license: CC-BY-SA-3.0
    note: Checked kernel-supported against user-level threads and the mode switches each needs.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A [process](processes.md) combines two things that can be separated: a set of resources, above all its memory, and a flow of execution that works its way through the code. A **thread** is the second of these. Nothing prevents several flows from working within the same memory at the same time, as several cooks may work in one kitchen, each at a different step and all using the same ingredients. A web browser can thus go on answering the mouse in one thread while another is receiving a page, and a long calculation can be divided among the cores of the machine. The convenience and the danger have the same source: what one thread writes, all the others see.

## What is shared and what is not

The threads of a process share its code, its global variables, its heap, its open files and its identity towards the kernel. Each thread has for itself only what is needed to be at its own point in the program:

- the **registers**, including the program counter;
- a **stack**, with the local variables and return addresses of the functions it is executing;
- a small record in which its state (running, ready or blocked) and its registers are kept while it is not running, the **thread control block**.

Two threads cannot use a single stack. Suppose thread 1 calls a function, which pushes its return address, and then thread 2 calls another and pushes its own on top. If thread 1 returned first, it would find the address that belongs to thread 2. With separate stacks each sees its own calls in last-in, first-out order.

![Left, a process with a single thread. Right, a process with three: code, global variables, heap and open files exist once, while every thread has its own registers and its own stack.](../../../figures/operating-systems/processes-and-scheduling/thread-memory.svg)

The separation of stacks is a convention, not a protection. All the stacks lie in the same address space, so a thread that has a pointer to a local variable of another can use it.

## Creating threads and waiting for them

In C on Unix-like systems the usual interface is POSIX threads. The call `pthread_create` starts a thread that executes a given function with one argument, and `pthread_join` waits until a given thread has ended. The program below adds the numbers from 1 to 1000 with four threads, a quarter each.

```c
#include <pthread.h>
#include <stdio.h>
#define N 1000
#define K 4
int data[N];
struct part { int first, last; long sum; };
static void *work(void *arg) {
    struct part *p = arg;
    long s = 0;
    for (int i = p->first; i < p->last; i++) s += data[i];
    p->sum = s;
    return NULL;
}
int main(void) {
    pthread_t id[K]; struct part parts[K]; long total = 0;
    for (int i = 0; i < N; i++) data[i] = i + 1;
    for (int k = 0; k < K; k++) {
        parts[k] = (struct part){ k * N / K, (k + 1) * N / K, 0 };
        if (pthread_create(&id[k], NULL, work, &parts[k])) return 1;
    }
    for (int k = 0; k < K; k++) {
        pthread_join(id[k], NULL);
        printf("part %d: %ld\n", k, parts[k].sum);
        total += parts[k].sum;
    }
    printf("total:  %ld\n", total);
}
```

```output
part 0: 31375
part 1: 93875
part 2: 156375
part 3: 218875
total:  500500
```

The results can be checked: the first part is $1 + \dots + 250 = 250 \cdot 251/2 = 31375$, each following part exceeds the previous one by $250 \times 250 = 62500$, and the total is $1000 \cdot 1001/2$. Compare this with `fork`. A child process that filled in `parts[k].sum` would change its own copy, and the parent would find 0. Here the array is one and the same for all.

The program is written so that the threads cannot disturb each other. Each writes only its own `parts[k]`, and `main` reads that entry only after the join. The order in which the four threads execute is not defined, but the order of the printed lines is, since `main` does the printing. If all the threads added directly to `total`, updates could be lost; that problem is the subject of [race conditions](../concurrency/race-conditions-and-mutual-exclusion.md).

## What threads gain

**Use of several cores.** A process with one thread runs on one core at a time, however many there are. With four threads on four free cores the calculation above can take up to four times less time, though for a thousand additions the cost of creating the threads outweighs the gain. The part that stays serial limits the speed-up, as Amdahl's law describes.

**Overlap of computing and waiting.** Threads can help even on a single core. Let a server need $2\unit{ms}$ of computing and then $8\unit{ms}$ of waiting for the disc for each request, and let five requests be pending. A thread that waits is blocked, and the core is free for another. Assume that the disc can work on several requests at once and that switching takes no time.

![Five requests on one core. One thread serves them in turn and leaves the core idle during every wait. With two threads some waits overlap, and with five the core moves straight from one request to the next.](../../../figures/operating-systems/processes-and-scheduling/thread-server-timeline.svg)

One thread needs $5 \times 10 = 50\unit{ms}$, two need $30\unit{ms}$, and five need $5 \times 2 + 8 = 18\unit{ms}$. Under a steady load, $k$ threads complete at most $k$ requests every $10\unit{ms}$, and the core can compute at most 5 in that time. The maximum rate is thus $\min(k, 5)$ requests per $10\unit{ms}$: with this ratio of computing to waiting, more than five threads bring no more on one core.

**Responsiveness.** If one thread computes for seconds and another handles input, the scheduler can give the processor to the second as soon as a key is pressed. This makes the program pleasanter to use even if the total work takes no less time.

## What they cost

Creating a thread is usually much cheaper than creating a process, since no address space has to be set up. Switching between threads of the same process is cheaper too: registers and stack pointer change, but the address space stays, and the data in the caches may still be useful. It is not free, however. When the kernel does it, there is an entry into the kernel and a return.

Every thread also needs room for its stack. Linux systems commonly reserve $8\unit{MiB}$ for each, so a thousand threads claim about $7.8\unit{GiB}$ of address space. Physical memory is occupied only as the stacks are used, but it is still a reason not to have a thread for each of a hundred thousand connections. Servers often keep a **thread pool** instead: a fixed number of threads that take tasks from a queue, so that creation is paid once and the number stays bounded.

The largest cost is in correctness. Processes are protected from each other; threads are not. An invalid memory access in one thread normally ends the whole process, and a stray write can damage data used by another.

## Who does the switching

With **kernel-level threads** the kernel knows every thread and schedules each separately. One can block while the others go on, and several can run on different cores. This is the usual arrangement for POSIX threads on Linux.

With **user-level threads** a library inside the process switches between them, and the kernel sees only one thread. A switch needs no entry into the kernel, little more than saving and loading some registers. But if one of them makes a system call that blocks, all of them stop, because the kernel has suspended the only thread it knows; and they cannot use more than one core. Several language runtimes combine the two, distributing many light threads over a few kernel threads and replacing blocking calls with ones that let the library switch.

## Common mistakes

- **Passing the address of the loop variable.** With `&k` as the argument, all the threads would receive a pointer to the same variable, which changes while they start. In the program each gets the address of its own entry.
- **Returning a pointer to a local variable.** The thread's stack is gone after it ends. Results belong in memory supplied by the creator, or on the heap.
- **Returning from `main` too early.** This ends the process with all its threads, finished or not. Hence the joins.
- **Relying on the order of execution.** A program that gave the right answer a thousand times may only have had a scheduler that was kind to it.
- **Expecting speed from any thread.** In the standard build of CPython a global lock lets only one thread at a time execute Python code. Threads there help with waiting, not with computing.

## Connections

The scheduler treats kernel-level threads as it treated processes with a single flow, so all that the page on [CPU scheduling](cpu-scheduling.md) says applies to them. Threads communicate directly through shared memory but need discipline to do so safely; processes are safe by default and need the mechanisms of [interprocess communication](interprocess-communication.md). Many programs use both, for example several processes for isolation, each with several threads.
