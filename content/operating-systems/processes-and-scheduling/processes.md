---
id: operating-systems/processes-and-scheduling/processes
title: Processes
summary: A running program with its own memory and state, what the kernel records about it, how the processor is switched between processes, and how they are created, replaced and ended.
prerequisites: [operating-systems/processes-and-scheduling/operating-system-kernel]
tags: [operating-systems, processes, context-switch, unix]
aliases: [processi, cambio di contesto, stati di un processo]
references:
  - title: "Operating Systems and Middleware, chapter Processes and Protection"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/processes.tex
    license: CC-BY-SA-3.0
    note: Checked fork, copy on write, the exec family, waitpid, zombies and inherited capabilities.
  - title: "Operating Systems and Middleware, chapter Scheduling"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/scheduling.tex
    license: CC-BY-SA-3.0
    note: Checked the run queue, wait queues, busy waiting and the states running, runnable and waiting.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A program is a file: a list of instructions that can lie on a disc for years without doing anything. A **process** is that program in the course of being carried out, with its variables, its position in the code and its open files. The difference is that between a recipe and a meal being cooked. Two people can cook from the same recipe at once, at different stages; two processes can run the same program in the same way.

The process is the main illusion that the [kernel](operating-system-kernel.md) maintains. Each process seems to have a processor that executes only its instructions and a memory that holds only its data. In fact there may be hundreds of processes and a handful of processors.

## What a process consists of

A process has three groups of state.

- **Its memory**, called the address space. It contains the machine code, the global variables, the **heap** for data allocated while running, and the **stack** with the local variables and return addresses of the functions in progress.
- **The processor registers**, including the program counter, which says where execution has arrived.
- **What the kernel keeps on its behalf**: an identifying number (PID), the user it acts for, its open files, its parent, and its state.

The kernel gathers the last group, together with a place to save the registers, in a record usually called the **process control block**. The memory is private: address 5000 in one process and address 5000 in another normally refer to different places, and neither process can even name the other's data. How this is arranged is the subject of the later page on virtual memory. A process may also have several flows of execution, each with its own registers and stack; that is the subject of the page on threads. Here every process has one.

## States

A process that has asked for data from a disc has nothing useful to do until they arrive. If it kept the processor and checked again and again, that time would be lost to the others. The kernel therefore distinguishes three basic states.

- **Running**: its instructions are being executed by a processor.
- **Ready**: it could run, but no processor has been given to it.
- **Blocked**: it is waiting for an event, such as the end of a disc transfer.

Four transitions connect them. The scheduler *dispatches* a ready process, which becomes running. A timer interrupt can *preempt* a running process, which goes back to ready. A running process that requests something not yet available *blocks*. When the event occurs, the blocked process becomes ready. It does not become running directly, since the processor may be busy with another; and a ready process does not block, because a process must execute an instruction to ask for something.

## The context switch

Suppose A is running and the kernel decides to continue B. The exchange takes place inside the kernel, after a trap.

1. The trap handler has saved A's registers, among them the address at which A was interrupted.
2. The kernel sets A's state to ready or blocked and puts it in the corresponding queue.
3. It selects B, marks it as running and makes B's address space the active one.
4. It restores B's saved registers and returns to user mode, at the point where B had stopped.

B cannot tell that it was suspended, except by looking at a clock. The registers must be saved because there is only one set per processor. The contents of memory need not be copied, since each process's data stay where they are while others run.

The direct cost is typically a few microseconds or less. There is also an indirect cost: the fast memories in the processor are full of A's data, and B runs slowly until its own have been loaded. No useful work of any process is done during a switch, so switching too often wastes the machine.

## Why switching pays

Let A be a process that three times computes for $2\unit{ms}$ and then waits $8\unit{ms}$ for a disc. Let B need $20\unit{ms}$ of pure computation. On one processor, running A to the end and then B takes $3 \times 10 + 20 = 50\unit{ms}$, during which the processor works for $6 + 20 = 26\unit{ms}$, or $52\%$ of the time.

Now let the kernel run B whenever A is blocked, and give the processor back to A as soon as its data arrive. Neglecting the cost of the switches, B computes from 2 to 10, from 12 to 20 and from 22 to 26 ms. A finishes at $30\unit{ms}$, exactly when it would have finished alone. Everything is done in $30$ instead of $50\unit{ms}$, and the processor is busy for $26/30 \approx 87\%$ of the time.

![Left, the three states and the four transitions between them. Right, the example computed step by step: B uses the time that A spends blocked, so both are finished after 30 ms. A dotted stretch is time spent ready but without the processor.](../../../figures/operating-systems/processes-and-scheduling/process-states.svg)

There were five switches up to the end of B: at 2, 10, 12, 20 and 22 ms. At $5\unit{\mu s}$ each they would cost $25\unit{\mu s}$, which is negligible here. The gain depends on the waiting. Two processes that only compute finish no earlier for being interleaved on one processor; there the reason to switch is responsiveness, because neither has to wait for the whole of the other.

## Creation: fork, exec, wait

In Unix systems creation is divided into two operations. The call `fork` makes a copy of the calling process. The copy, the **child**, has the same memory contents, the same open files and the same position in the code, but its own PID. Both processes then return from the same call, and only the returned value distinguishes them: 0 in the child, the child's PID in the parent, and a negative number if no child could be created.

```c
#include <stdio.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    int x = 10, status;
    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }
    if (pid == 0) {                 /* only the child comes here */
        x = x + 5;
        printf("child:  x = %d\n", x);
        return 7;                   /* ends the child */
    }
    waitpid(pid, &status, 0);       /* the parent blocks until then */
    printf("parent: x = %d, child returned %d\n", x, WEXITSTATUS(status));
    return 0;
}
```

```output
child:  x = 15
parent: x = 10, child returned 7
```

The child changed its own `x`, and the parent's is still 10. Copying a large memory for every `fork` would be slow, so the kernel lets the two share the physical memory as long as they only read it and copies a piece when either one writes to it (**copy on write**).

The second operation, `exec`, replaces the program inside the calling process: new code, new data, a fresh stack, but the same PID and, by default, the same open files. On success it does not return, since the code that called it is gone. A command shell combines the pieces. It forks; the child calls `exec` with the requested program; the parent calls `waitpid` and then shows its prompt again. The gap between `fork` and `exec` is useful: there the child can, for example, connect its output to a file before starting a program that knows nothing about it.

Consecutive forks multiply. After `fork(); fork();` there are four processes, not three, because the second call is executed by both processes that exist after the first. In general $n$ calls in a row produce $2^n$ processes, if none fails, of which $2^n - 1$ are new.

![The tree of processes after two consecutive calls of fork. Every process existing at a call is duplicated, so the counts are 1, 2 and 4; arrows lead from each parent to the child it creates.](../../../figures/operating-systems/processes-and-scheduling/fork-tree.svg)

## The end of a process

A process ends by returning from `main`, by calling `exit`, or because it is terminated from outside, by another process with the right to do so or by the kernel after an error. The kernel then frees its memory and closes its files.

One thing remains. The parent may ask for the exit status, so the kernel keeps a small record with the PID and that number until the parent collects them with `waitpid`. In the meantime the ended process is called a **zombie**. It uses no processor time and almost no memory, but it occupies an entry in the process table. A server that creates children and never waits for them can fill the table, after which `fork` fails. If the parent ends first, its children are handed to another process, traditionally the first one of the system, which waits for them.

## Common mistakes

The order of parent and child after `fork` is not defined. In the program above the output is certain because the parent waits. Without `waitpid` either line could come first.

A variable changed in the child is not a way to send a result to the parent. The exit status carries only a small number, 8 bits with `waitpid`; anything larger needs the methods of interprocess communication, treated on a later page.

Text waiting in a library buffer is copied by `fork` along with the rest of memory, and may then be printed twice. Emptying the buffer with `fflush` before the call prevents it.

A blocked process is not using up the processor, however long it stays blocked. A thousand of them cost memory, but the scheduler does not consider them. How the scheduler chooses among those that are ready is the question of the page on CPU scheduling.
