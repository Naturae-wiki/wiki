---
id: operating-systems/memory-and-storage/virtual-machines-and-containers
title: Virtual machines and containers
summary: Sharing one computer among isolated systems, either by giving each a simulated machine with its own kernel or by isolating groups of processes on one shared kernel.
prerequisites: [operating-systems/memory-and-storage/virtual-memory-and-paging]
tags: [operating-systems, virtualisation, containers, isolation]
aliases: [macchine virtuali e container, virtualizzazione, hypervisor]
references:
  - title: "Operating Systems and Middleware, chapter Processes and Protection"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/processes.tex
    license: CC-BY-SA-3.0
    note: Checked the virtual machine monitor, trapping of privileged instructions, simulated modes and the composition of page mappings.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A company runs three services. One needs an old version of a library, one a new version, and the third is written by a stranger whom nobody quite trusts. Three computers would keep them apart, but each would stand idle most of the time. We would like one computer that behaves like three.

There are two places at which to divide it. The first is below the operating system: a program imitates the hardware several times, and a complete operating system runs on each imitation. These are **virtual machines**. The second is above the kernel: there is one operating system, but it shows each group of processes its own private view of files, network and process numbers. These are **containers**.

![Three applications on one computer. Each virtual machine carries its own kernel above the hypervisor; containers bring their own files but share the kernel; ordinary processes share the kernel and normally the files too.](../../../figures/operating-systems/memory-and-storage/vm-and-container-stacks.svg)

The position of the cut decides nearly everything else: what is duplicated, what can differ between the systems, and what an attacker must break to cross from one to another.

## The virtual machine

The program that divides the hardware is the **hypervisor**, or virtual machine monitor. The operating system inside a virtual machine is the **guest**. A hypervisor may run directly on the hardware or work together with an ordinary operating system, called the **host**.

What it offers to its guests looks like a machine: a processor, a block of memory starting at address 0, a disc, a network card. A guest can be an unmodified operating system that has no idea that it is sharing.

If the guest is built for the same instruction set as the real processor, there is no need to interpret its instructions one by one. Additions, loads and jumps run directly on the processor at full speed. Care is needed only with instructions that touch the shared state of the machine, such as those that command devices, switch interrupts off or change the active page table. (Running a program for a *different* instruction set needs **emulation**, which translates the instructions and is usually much slower.)

## Trap and emulate

A [kernel](../processes-and-scheduling/operating-system-kernel.md) relies on the difference between kernel mode and user mode. Two modes seem too few for three levels: hypervisor, guest kernel and guest application. The classical solution is to run the whole guest, its kernel included, in user mode, and to let the hypervisor remember in a variable which mode the guest *believes* it is in.

When any code in the guest executes a privileged instruction, the hardware traps to the hypervisor, which consults the variable.

- If the guest is in its simulated kernel mode, the instruction came from the guest's kernel and is legitimate there. The hypervisor performs its effect on the virtual machine, for example by recording that *this guest's* interrupts are off, and resumes the guest after it.
- If the guest is in simulated user mode, an application has tried something forbidden. A real machine would trap into its kernel. The hypervisor imitates that: it sets the variable to kernel mode and continues at the guest kernel's trap handler.

The guest's own system calls travel the same way. An application's system call traps to the hypervisor, which passes it on to the guest kernel.

The scheme needs one condition: every instruction whose effect or result depends on the machine's privileged state must trap in user mode. An instruction that instead does something different in silence escapes the hypervisor. The 32-bit x86 processors had some of these. The instruction `POPF`, which loads the flags register, simply ignored the interrupt flag when executed in user mode, so a guest kernel would believe that interrupts were off while nothing had happened. Hypervisors had to translate guest kernel code on the fly to replace such instructions, or the guest had to be modified. Later processors added a separate mode for guests, in which the guest kernel runs with its usual privileges and selected events cause an exit to the hypervisor.

## Two layers of page tables

A guest kernel fills in [page tables](virtual-memory-and-paging.md) that map virtual pages to frames, and it assumes that its frames are numbered from 0. Several guests assume this at once. So the hypervisor adds a second mapping, from the **guest frames** to the **real frames** of the machine.

Suppose that two virtual machines have these tables:

| | Guest's table | Hypervisor's table | Composition |
|---|---|---|---|
| VM 1 | page 5 → 2, page 6 → 7 | 2 → 9, 7 → 4 | page 5 → 9, page 6 → 4 |
| VM 2 | page 5 → 2, page 6 → 3 | 2 → 1, 3 → 6 | page 5 → 1, page 6 → 6 |

Both guests have put page 5 in "their" frame 2, and no conflict arises, because these are the real frames 9 and 1. A guest cannot even name a frame belonging to another, since every number it writes passes through the hypervisor's table.

![The example of the table. Dashed boxes are frame numbers that exist only in the view of a guest; the hypervisor maps them to different real frames.](../../../figures/operating-systems/memory-and-storage/vm-address-translation.svg)

How does the hardware use two tables? One way is for the hypervisor to compute the composition in advance, the last column, and give the processor that **shadow page table**. Each change made by the guest to its own table must then be noticed and copied.

The other way is **nested paging**, where the hardware walks both structures. Let the guest's table have $n$ levels and the hypervisor's $m$. The address of each guest table is itself a guest address, so to read one guest entry the hardware first makes $m$ accesses to translate its address and then one to read it. After $n$ such rounds, the address of the data needs a last translation, with $m$ more accesses. The total is

$$
n(m + 1) + m = (n+1)(m+1) - 1 .
$$

For $m = 0$ this is $n$, the ordinary walk. For $n = m = 4$ it is $24$ accesses instead of 4. The processor's cache of recent translations avoids most of these walks.

## What a trap costs

Ordinary computation runs at almost the speed of the bare machine. The price is paid on entries to the hypervisor. With invented but plausible figures, if a guest causes 20,000 exits per second and each takes $2\unit{\mu s}$ in all, the loss is $40\unit{ms}$ per second, or 4%. A guest that only calculates loses much less, and one that handles very many small network packets can lose much more. Guests therefore often use special drivers that hand over many requests at each exit.

Memory is the other cost. Each guest has its own kernel, caches and background programs. If these occupy $400\unit{MB}$, twenty guests use $8\unit{GB}$ before any service has started.

## Containers

A container is a group of ordinary processes on an ordinary kernel. No processor is imitated and no second kernel is loaded. On Linux it is the result of three separate mechanisms.

- **Namespaces** limit what the processes can *see*. In its own process namespace, the first process of a container is number 1, although the host knows the same process under another number, say 4711. Other namespaces give the container its own file system tree, network interfaces, host name and user numbers.
- **Control groups** limit what they can *use*: processor time, memory, input and output.
- **Images** provide the files. An image is a stack of read-only layers, such as a basic system, then a library, then the application. Containers from the same image share those layers, and each has a thin writable layer on top into which a file is copied when it is first changed (**copy on write**).

A system call made in a container goes straight to the one kernel, as from any process, so there is no hypervisor to pass through. Starting a container means starting a process, not booting a system, and commonly takes well under a second. Twenty containers do not need twenty kernels.

## Choosing between them

The shared kernel is also the limitation. A container cannot bring its own: a Linux program needs a Linux kernel. When Linux containers are used on a Windows or macOS computer, there is usually a Linux virtual machine underneath.

Isolation differs too. A process in a container faces the system call interface of the kernel, with hundreds of calls (a filter may forbid some of them), and an exploitable error behind any one of them may open the whole host. A guest in a virtual machine faces the narrower interface of the hypervisor. An attacker who takes over a guest kernel must still find a fault there. Virtual machines are therefore the usual border between customers who do not trust one another, and containers a convenient way to package and separate the services of one owner. The two are often combined, with containers inside virtual machines.

## Common mistakes

A container is not a light virtual machine. Nothing in it is simulated, and its processes appear in the host's list of processes.

Being the administrator inside a container is not automatically harmless. Unless user numbers are mapped by a namespace, it is the same user number as the host's administrator, restrained only by the restrictions that the kernel applies.

Changes in a container's writable layer vanish when the container is deleted. Data to be kept must be placed in storage outside it.

Virtualisation does not create capacity. If the guests together ask for more processors than the machine has, they take turns, as [processes](../processes-and-scheduling/processes.md) do on any computer.
