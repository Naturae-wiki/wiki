---
id: computer-architecture/processors/interrupts-and-input-output
title: Interrupts and input/output
summary: How devices get a processor's attention and move data without its help.
prerequisites: [computer-architecture/processors/instruction-sets-and-assembly-language]
tags: [computer-architecture, interrupts, input-output]
aliases: [interruzioni, gestione dell'input/output, accesso diretto alla memoria]
references:
  - title: "The RISC-V Instruction Set Manual: Machine-Level ISA"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/priv/machine.adoc
    license: CC-BY-4.0
    note: Checked mstatus.MIE and MPIE, the direct and vectored modes of mtvec, the interrupt bit of mcause and the mret instruction.
  - title: "Computer Networks: A Systems Approach, Implementation"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/internetworking/impl.rst
    license: CC-BY-4.0
    note: Checked that a network card copies packets to and from main memory by DMA while the processor reads the headers.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A processor executes one instruction after another, and nothing in that picture tells it that a key was pressed or that a packet arrived. Devices work at their own pace, which from the processor's side is usually slow and unpredictable. Two problems follow. The processor has to learn that something happened, and the data has to travel between the device and memory. For each there is a simple solution in which the program does the work, and a better one for busy systems in which the hardware helps: interrupts for the first problem, direct memory access for the second.

## Device registers

A device controller offers a few registers: typically a **status** register that says whether data is ready, a **control** register that accepts commands, and a **data** register. With **memory-mapped** input/output these registers have addresses, like memory cells, and ordinary load and store instructions reach them. RISC-V works in this way. Some architectures, such as x86, also have separate instructions for a separate space of input/output addresses.

The resemblance to memory is only in the address. Reading a data register may remove a byte from the device, so two reads return two different values, and writing to a control register may start a motor. Such addresses must therefore not be cached, and the compiler must not remove or repeat the accesses. In C this is one of the purposes of `volatile`:

```text
#define STATUS (*(volatile unsigned *)0x10000000)   /* addresses invented */
#define DATA   (*(volatile unsigned *)0x10000004)

unsigned read_word(void) {
    while ((STATUS & 1) == 0) { }   /* wait until bit 0 says "ready" */
    return DATA;
}
```

This loop is **polling**: the program asks again and again. It is simple and reacts quickly, but the processor does nothing else while it waits.

## What happens at an interrupt

An **interrupt** reverses the roles. The device raises a signal, and the processor looks at that signal between instructions. If an interrupt is pending and enabled, the hardware diverts the program to a **handler**. On RISC-V in machine mode, the most privileged level, the hardware

1. saves the address of the instruction that was about to run in the register `mepc`;
2. writes the reason in `mcause`, whose top bit distinguishes interrupts from exceptions caused by an instruction;
3. copies the global enable bit `MIE` to `MPIE` and clears `MIE`, so that a second interrupt does not break in at once;
4. sets the program counter from `mtvec`. In direct mode every trap goes to one address; in vectored mode, interrupt number $k$ goes to the base address plus $4k$, where a jump to its own handler is placed.

Everything else is software. The handler saves the general registers it is going to use, serves the device, makes the device withdraw its request, restores the registers and executes `mret`, which restores the enable bit and jumps to the address in `mepc`.

```text
handler:
    addi sp, sp, -16
    sd   t0, 0(sp)        # save what we are about to change
    sd   t1, 8(sp)
    li   t0, 0x10000004
    lw   t1, 0(t0)        # read DATA: here this also clears the request
    la   t0, last_word
    sw   t1, 0(t0)        # leave the word where the program will find it
    ld   t1, 8(sp)
    ld   t0, 0(sp)
    addi sp, sp, 16
    mret
```

The code assumes that `sp` is a valid stack, that the processor has 64-bit registers and that only this device can interrupt. An operating system would first switch to a stack of its own.

The interrupted program did not ask for a call and has left live values in every register. This is the difference from an ordinary function call, where the caller expects the temporary registers to be lost. A handler that changes `t0` without saving it produces an error that depends on the moment of the interrupt, so it may show up once a week.

## Direct memory access

Interrupts save the waiting but not the copying. If the processor moves each word with a load and a store, a large transfer keeps it busy. A device with **direct memory access** (DMA) reads and writes main memory itself. The processor prepares a description of the job (address, length, direction), writes its location to a control register and goes on with other work. The device transfers the block and raises one interrupt at the end. A network card, for instance, places a whole packet in memory, and the processor reads only the header fields it needs.

Now two parties write to memory, and this has consequences. The processor's caches may hold old copies of the block, so either the hardware keeps them consistent with DMA traffic or the driver has to write back and invalidate the affected lines. And a device that can write to any address can overwrite the operating system, so many systems put a translation unit (an IOMMU) between devices and memory that restricts each device to the pages it was given.

## Worked example: four ways to read a block

Take a device that delivers $40\unit{MB/s}$ and a block of 4,096 bytes, read in words of 8 bytes. The following costs are invented, but of a plausible size: reading a device register and storing the word takes $0.1\unit{\mu s}$, an interrupt with its handler $2\unit{\mu s}$, preparing a DMA transfer $1\unit{\mu s}$.

The block arrives in $4096/(40\times10^6)\unit{s} = 102.4\unit{\mu s}$. It has 512 words, one every $0.2\unit{\mu s}$.

- **Polling** throughout occupies the processor for all $102.4\unit{\mu s}$.
- **One interrupt per word** needs $512 \times 2 = 1024\unit{\mu s}$ of work for $102.4\unit{\mu s}$ of data. It cannot keep up, and is worse than polling.
- **One interrupt per block**, if the device has a buffer that holds the block, followed by a copy, needs $2 + 512 \times 0.1 = 53.2\unit{\mu s}$, or 52% of the time.
- **DMA** needs $1 + 2 = 3\unit{\mu s}$, or 2.9%.

![Processor time spent on one block of 4,096 bytes in the example, against the 102.4 microseconds in which it arrives: polling uses all of it, a copy after one interrupt about half, DMA under 3 per cent, and an interrupt for each word would need ten times the available time.](../../../figures/computer-architecture/processors/io-processor-time.svg)

The first two lines show that interrupts are not better by nature. They pay when the time between events is long compared with the cost of an interrupt. A keyboard with ten events per second costs $10 \times 2 = 20\unit{\mu s}$ per second as interrupts, or $0.002\%$ of the time. A network card with a million packets per second, each with its own interrupt, would need two seconds of work every second. For this reason fast devices join several events in one interrupt, at the price of a delay for the first event, and drivers often switch to polling while the load is high and back to interrupts when it falls.

## Exceptions, system calls and the timer

The same mechanism serves events inside the processor. An **exception** is caused by the instruction being executed: an illegal opcode, or an address whose page is missing. It is *synchronous*, meaning that the same program in the same state produces it at the same instruction, whereas an interrupt is *asynchronous*. For exceptions `mepc` holds the address of the instruction that caused the trap, so that it can be tried again after a repair. A system call is a deliberate exception (`ecall`), and there the handler must advance `mepc` by 4 to avoid repeating the call.

A timer that interrupts at regular intervals is what allows an operating system to take the processor back from a program in an endless loop.

## Common mistakes

**Doing long work in the handler.** While interrupts are disabled, other devices wait, and one with a small buffer may lose data. Handlers usually do the urgent part and leave the rest to a thread.

**Sharing data without protection.** A program that reads, changes and writes a variable can be interrupted in the middle by a handler that changes the same variable, and one update is lost. The program has to disable the interrupt for those few instructions or use an atomic instruction.

**Checking and then sleeping.** If the program finds "no data yet" and the interrupt arrives just before it goes to sleep, it may sleep for ever. The check and the sleep must be made one step, for example by disabling interrupts before the check and using an instruction that waits for an interrupt even while they are disabled.

## Connections

The page extends the [instruction set](instruction-sets-and-assembly-language.md) with events that no instruction requests. The [operating system kernel](../../operating-systems/processes-and-scheduling/operating-system-kernel.md) is entered through these traps, [processor scheduling](../../operating-systems/processes-and-scheduling/cpu-scheduling.md) depends on the timer, and [storage devices](../memory-and-parallelism/storage-devices.md) move their blocks by DMA.
