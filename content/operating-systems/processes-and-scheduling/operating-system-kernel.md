---
id: operating-systems/processes-and-scheduling/operating-system-kernel
title: Operating system kernel
summary: The privileged program that shares the processor, memory and devices among other programs, the hardware support that lets it stay in control, and the system calls, exceptions and interrupts through which it is entered.
prerequisites: [computer-architecture/processors/von-neumann-architecture]
tags: [operating-systems, kernel, system-calls, interrupts]
aliases: [nucleo del sistema operativo, kernel, chiamate di sistema]
references:
  - title: "Operating Systems and Middleware, chapter Processes and Protection"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/processes.tex
    license: CC-BY-SA-3.0
    note: Checked kernel and user mode, traps, system calls, designated entry points and the protection of kernel memory.
  - title: "Operating Systems and Middleware, chapter Threads"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/threads.tex
    license: CC-BY-SA-3.0
    note: Checked interrupt handlers, saving of registers and preemption by a timer.
  - title: "The RISC-V Instruction Set Manual, Volume II, Supervisor-Level ISA"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/priv/supervisor.adoc
    license: CC-BY-4.0
    note: Checked stvec, sepc, scause, the SPP bit, exception codes and the effect of SRET.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A computer runs dozens of programs on a few processors, and none of them can be trusted: each may contain errors, and some may be hostile. If any program could write anywhere in memory or command the disc directly, one faulty pointer could ruin everything. The solution is to give one program powers that the others lack, and to make the others ask it. That program is the **kernel**, the core of the operating system. It is loaded when the machine starts and remains in memory until it is switched off.

The kernel is not a supervisor that watches the others run. On a machine with one processor, while an ordinary program executes, the kernel executes nothing at all. It is better pictured as a collection of routines that the hardware jumps to when something calls for them. The interesting questions are what makes that jump happen, and why no program can prevent it or abuse it.

## Two modes

The [processor](../../computer-architecture/processors/von-neumann-architecture.md) has a small piece of state, its **mode**. In **kernel mode** (also called supervisor mode) every instruction the operating system needs is allowed. In **user mode** some are forbidden: those that command devices, change which memory is accessible, or switch interrupts off. A program in user mode that tries one does not simply fail to have its effect; the processor abandons the instruction and jumps into the kernel, which normally ends the program.

Three hardware features together keep the kernel in charge, and no two of them are enough without the third.

- **Privileged instructions.** Without them a program could reprogram the disc controller and read every file.
- **Memory protection.** Each access is checked against permissions that only the kernel can change. Without it a program could overwrite the kernel's own instructions.
- **A timer** that interrupts the processor after a set time. Without it a program containing an endless loop would never give the processor back, and the kernel, not being executed, could do nothing about it.

## The three ways in

Every entry to the kernel from user mode is a **trap**: a jump forced by the hardware that also raises the mode. (Terminology varies; some books keep the word trap for the first two rows.)

| Entry | Cause | Example | Related to the current instruction? |
|---|---|---|---|
| System call | The program executes a special instruction | Read from a file | Yes, intentionally |
| Exception | An instruction cannot complete | Access to forbidden memory | Yes, often by mistake |
| Interrupt | A device or the timer needs attention | A disc transfer has finished | No |

Raising the mode without control over the destination would be useless as protection, because a program could jump into the kernel just after a permission check. So the program does not choose the address. The kernel, while starting the machine, stores the address of its trap handler in a privileged register, and all traps lead there or to other fixed entry points of its choosing.

## One system call, step by step

RISC-V makes the sequence visible, since the hardware does very little of it. Suppose a program wants to write 5 bytes to its output. By the convention of Linux on RISC-V it puts the arguments in registers `a0`, `a1`, `a2` and the number of the requested service, 64 for `write`, in `a7`. Then it executes `ecall`.

On a system set up, as is usual, to handle such calls in supervisor mode, the processor performs these actions as part of the trap:

1. it stores the address of the `ecall` in the register `sepc`;
2. it stores the cause, code 8 for a call from user mode, in `scause`;
3. it records the previous mode and the interrupt setting, and disables interrupts in kernel mode;
4. it enters supervisor mode and jumps to the address in `stvec`.

The rest is software. The handler saves the program's other registers in the kernel's memory, reads `scause`, finds a system call, and uses the number 64 as an index into a table of functions. The chosen function checks the arguments: is 5 a sensible length, does this program have the right to write to this output, and do the 5 bytes lie in memory that the program itself may read? Only then does it act. The result goes into the saved copy of `a0`.

To return, the handler adds 4 to the saved address, because `sepc` points to the `ecall` itself and that instruction is 4 bytes long; without the addition the program would make the same call for ever. It restores the registers and executes `sret`, which puts `sepc` into the program counter and returns to the previous mode in one step. The two effects must be joined. If the mode changed first, the following kernel instruction would run in user mode; if the jump came first, the program would run with full powers.

![Time runs to the right on one processor. Program A computes, asks for a write and continues after the kernel has served it; later the timer interrupts A although A asked for nothing, and the kernel resumes program B instead. The kernel runs only between an entry and a return.](../../../figures/operating-systems/processes-and-scheduling/kernel-entries.svg)

## Interrupts and preemption

An interrupt takes the same path, but the interrupted program has no part in it. It may be stopped between any two instructions, and must continue later as if nothing had happened. This is why the handler has to save every register it might change.

Interrupts spare the processor from repeatedly asking a slow device whether it has finished. They are also how the kernel divides the processor. At a timer interrupt it can decide that program A has run long enough, keep A's saved registers, load those of program B, and return into B. Such a forced change is **preemption**. The details of what has to be exchanged belong to the page on processes.

## The kernel does not trust its caller

The check of the arguments can be observed. This C program for Linux asks the kernel to write 5 bytes from address 16, which does not belong to it.

```c
#include <errno.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

int main(void) {
    const char *volatile bad = (const char *)16;
    ssize_t n = write(1, bad, 5);
    printf("write returned %zd: %s\n", n, strerror(errno));
    return 0;
}
```

```output
write returned -1: Bad address
```

The program survives because the kernel detected the bad address while serving the call and reported an error. Had the program read address 16 itself, the access would have caused an exception, and the default response is to end the process (the familiar "segmentation fault"). A kernel that used the address without checking could be made to reveal its own memory.

## The price of a crossing

Saving registers, checking and returning cost time, typically much more than an ordinary function call. Assume $0.2\unit{\mu s}$ per crossing for illustration. A program that writes $1\,000\,000$ bytes one at a time spends $10^6 \times 0.2\unit{\mu s} = 0.2\unit{s}$ on crossings alone. If it first collects them in a buffer of 4,096 bytes, it needs $\lceil 10^6/4096 \rceil = 245$ calls and $49\unit{\mu s}$. This is why standard libraries buffer: `printf` often only adds characters to an array, and `write` is called when the array is full or, on a terminal, at the end of a line.

The timer is cheaper than it looks. With 1,000 interrupts per second at $2\unit{\mu s}$ each, again an assumed figure, the overhead is $2\unit{ms}$ per second, or $0.2\%$. At $500\,000$ interrupts per second the same cost would fill the whole second, leaving nothing for programs. Some fast network drivers therefore switch from interrupts to polling under heavy load.

## How much belongs in the kernel

A **monolithic** kernel such as Linux runs file systems, network protocols and device drivers in kernel mode. Its parts call each other directly, but an error in one driver can bring down the machine. A **microkernel** keeps only the basic mechanisms (address spaces, scheduling, message passing) and runs the rest as ordinary programs. A failed driver can then perhaps be restarted, at the cost of more crossings for each request. Many systems lie in between.

## Common mistakes

A library function is not a system call, though the two look alike in a program. `strlen` makes no system call, `write` is a thin wrapper round a system call, and `printf` makes one now and then.

The administrator's account does not run in kernel mode. Programs started by `root` are in user mode like all others; the kernel grants their requests more readily.

The desktop, the command shell and the file manager are not parts of the kernel, even when they come in the same package. They are ordinary programs that make system calls.

Finally, an entry to the kernel does not imply a change of program. Most system calls return to their caller. The kernel's main product, the running program with a memory and processor apparently its own, is the subject of the next page, on processes.
