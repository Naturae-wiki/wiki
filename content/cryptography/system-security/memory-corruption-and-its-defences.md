---
id: cryptography/system-security/memory-corruption-and-its-defences
title: Memory corruption and its defences
summary: Why writing past a buffer can take over a program, and the protections that stop it.
prerequisites: [operating-systems/memory-and-storage/virtual-memory-and-paging, computer-architecture/processors/instruction-sets-and-assembly-language, cryptography/system-security/threat-modelling-and-secure-design]
tags: [security, memory-safety, operating-systems]
aliases: [buffer overflow, corruzione della memoria]
references:
  - title: "Operating Systems and Middleware: Supporting Controlled Interaction, security chapter"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/security.tex
    license: CC-BY-SA-3.0
    note: Checked how an overflow on the stack reaches other variables and the return address.
  - title: "C-Based Toolchain Hardening Cheat Sheet"
    author: OWASP Cheat Sheet Series team
    url: https://github.com/owasp/cheatsheetseries/blob/master/cheatsheets/C-Based_Toolchain_Hardening_Cheat_Sheet.md
    license: CC-BY-SA-4.0
    note: Checked what stack canaries, non-executable stacks and address randomisation do and do not stop.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A program's memory holds its data next to the values that steer it: which instruction to return to, which function to call, whether a user has been approved. If the program can be made to write outside the space meant for some input, the input may land on those steering values, and whoever supplied it gains influence over what the program does next. This page explains why that is possible and how each layer of defence breaks one link of the chain.

## Where the danger comes from

In C, an array is passed around as the address of its first element, with no record of its length. The expression `a[i]` means "the element `i` places after that address". For an array of 16 elements, `a[20]` is outside the language's rules: the standard calls it **undefined behaviour**, meaning that it places no requirement on what happens. Compilers normally do not insert a test, so the machine simply computes the address and stores there.

The hardware rarely objects. [Virtual memory](../../operating-systems/memory-and-storage/virtual-memory-and-paging.md) checks permissions page by page, and pages are commonly 4096 bytes. A write 4 bytes past the end of a 16-byte array usually falls on the same page, which is writable, so no fault occurs. The page table protects processes from each other; it knows nothing about the variables inside one process.

This is **memory corruption**. An overflow, writing beyond the end of a buffer, breaks *spatial* safety. Using memory after it has been freed breaks *temporal* safety: the space may by then belong to another object, and both users believe it is theirs.

## Why a return address is within reach

When a function is called, the processor must remember where to continue afterwards. On RISC-V the call instruction puts this return address in the register `ra`, and a function that calls others saves `ra` in its stack frame. Local arrays live in the same frame. The stack grows towards lower addresses, while array indices grow towards higher ones, so running off the end of an array moves towards values saved earlier.

Take a simplified frame, with offsets from the start of a 16-byte buffer (real compilers choose their own layouts):

| Offset | Content |
|---|---|
| 0 to 15 | the buffer |
| 16 to 23 | another local variable |
| 24 to 31 | saved return address |

An input of 16 bytes fits exactly. An input of 20 bytes changes the first $20 - 16 = 4$ bytes of the other variable. An input of 32 bytes replaces the variable and the entire return address. When the function returns, it loads that address and jumps to it, without any way of knowing that the value is not the one it saved. Data supplied from outside has become a control decision.

The return address is one target of several. A function pointer, a length, or a flag that records a successful login can matter just as much, and a protection that watches the return address alone does not notice changes to them.

## The defences, layer by layer

![The simplified stack frame before and after inputs of 16, 20 and 40 bytes, with a canary placed between the variable and the return address. Cells marked x were overwritten by input beyond the buffer; the longest input reaches the return address but must cross the canary first, so the check before returning fails.](../../../figures/cryptography/system-security/stack-canary-frames.svg)

**Stack canaries.** The compiler places an unpredictable value between the local variables and the saved return address, and compares it with a reference copy before returning. In the figure the canary takes bytes 24 to 31 and the return address moves to 32 to 39. A contiguous overflow that reaches the address has crossed the canary, so the comparison fails and the program stops. If the attacker had to guess a canary with 56 random bits in a single attempt, the chance of success would be $2^{-56} \approx 1.4 \times 10^{-17}$. A canary does not detect heap overflows, damage to variables lying before it, or a write that jumps directly to a chosen address. The 20-byte case in the figure passes the check with a corrupted variable.

**Non-executable data.** Page tables carry an execute permission. Marking the stack and heap writable but not executable means that input stored there cannot run as instructions: the fetch faults. The rule that no page should be both writable and executable is often written W^X. It stops injected code, but not **code reuse**, where the altered control flow visits instructions that the program already contains.

**Address space layout randomisation (ASLR).** The system loads the stack, heap, libraries and, if it was built as position independent, the program itself at random places. Redirecting control to existing code needs its address, which now has to be guessed. With $n$ equally likely positions, a single guess succeeds with probability $1/n$. If 28 bits are random, $n = 2^{28} = 268\,435\,456$. If only 8 bits are random, $n = 256$, and a service that restarts after each crash with a fresh layout falls after 256 attempts on average. The protection also rests on secrecy, so a separate flaw that reveals one address can undo it for the whole region that was moved as a unit.

**Control-flow integrity.** The processor or compiler restricts indirect jumps to legitimate destinations. For returns, a **shadow stack** keeps a second copy of each return address in memory that ordinary stores cannot change, and a mismatch raises a fault. For indirect calls, targets must be marked as valid landing places. RISC-V defines optional extensions for both.

These layers fail in different ways, which is what makes them [defence in depth](threat-modelling-and-secure-design.md). They mostly convert a takeover into a crash. That is a real gain, though a crash is still a loss of availability.

## Removing the cause

The layers above act after an invalid write has happened. The root remedy is to make the write impossible. In **memory-safe** languages an array access is checked against the length, and memory is not reused while valid references to it exist, by means of garbage collection or, in Rust, ownership rules checked by the compiler. Python shows the first kind of check:

```python
buffer = bytearray(16)
try:
    buffer[20] = 1
except IndexError as error:
    print("refused:", error)
print(len(buffer), sum(buffer))
```

```output
refused: bytearray index out of range
16 0
```

The faulty line still has a bug, but the bug has a defined outcome and no neighbour was touched. The guarantee covers the safe part of the language: libraries written in C and blocks explicitly marked unsafe remain outside it.

Where C or C++ must stay, the same discipline is applied by hand. Lengths travel with pointers, copies state the size of the destination, and arithmetic on sizes is checked for overflow before use. A copy routine should follow this shape:

```c
#include <stddef.h>
#include <string.h>

/* Returns 0 on success, -1 if the input does not fit. */
int copy_input(char *dst, size_t dst_size, const char *src, size_t n) {
    if (n > dst_size) return -1;
    memcpy(dst, src, n);
    return 0;
}

int main(void) {
    char buffer[16];
    char input[20] = {0};
    return copy_input(buffer, sizeof buffer, input, sizeof input) == -1 ? 0 : 1;
}
```

Here the 20-byte input is refused. Testing with a sanitiser, a compiler mode that adds checks and stops at many invalid accesses, combined with automatically generated inputs, finds mistakes that reading misses. It can only report errors on paths that the tests execute.

## Common mistakes

"The program did not crash, so the write was harmless" is wrong: silent corruption is the usual outcome of a short overflow. "The canary makes the function safe" ignores variables that the canary does not guard. Comparing with `n > dst_size` is correct for raw bytes, but a C string needs one more byte for its terminating zero, so there the length must be strictly smaller than the size. Finally, running a program with few privileges does not prevent corruption; it limits what a corrupted program can reach, which is why it belongs beside these defences and not in their place.

The next page meets the same confusion of data with control in web applications, where the overwritten boundary is one of syntax and not of memory.
