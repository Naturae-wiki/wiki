---
id: programming-languages/compilers/linking-and-loading
title: Linking and loading
summary: Joining separately compiled pieces into one program and placing it in memory.
prerequisites: [programming-languages/compilers/compilers-and-interpreters, operating-systems/memory-and-storage/virtual-memory-and-paging]
tags: [compilers, operating-systems, linking]
aliases: [collegamento e caricamento, linker e loader, collegamento dinamico]
references:
  - title: "Linker (computing)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Linker_(computing)
    license: CC-BY-SA-4.0
    note: Checked defined and undefined symbols, relocation, selection of archive members, and the trade-offs of static and dynamic linking.
  - title: "Operating Systems and Middleware, chapter Virtual Memory"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/vm.tex
    license: CC-BY-SA-3.0
    note: Checked that processes share program text and dynamic-link libraries through read-only mappings.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A large program consists of many source files, and a compiler usually translates them one at a time. That is convenient, since a change in one file requires only that file to be translated again. But it leaves gaps. When the compiler meets a call to a function defined in another file, it does not know at which address the function will be. It writes a call with an empty address and leaves a note: *fill in the address of `add` here*. The **linker** collects the translated files, decides where everything goes, and fills in the gaps. The **loader** then brings the finished program into the memory of a new process. Some gaps may be left open until that moment, or even later, and this is what makes shared libraries possible.

## What an object file contains

The output of the compiler for one source file is an *object file*. Its contents are divided into sections: `.text` holds machine code, `.data` holds variables with initial values, and further sections hold constants and variables that start at zero. Addresses inside each section count from zero, because the final position is unknown.

Two tables accompany the sections. The **symbol table** lists names. A name is *defined* if this file provides it, with its section and offset, and *undefined* if the file uses it and expects another file to provide it. The **relocation table** lists the gaps: the place to be patched, the symbol whose address is needed, and the rule by which the patch is computed.

Take two C files:

```c
/* main.c */
extern int counter;
int add(int amount);
int main(void) { counter = 5; return add(2); }

/* util.c */
int counter = 1;
int add(int amount) { counter += amount; return counter; }
```

The GNU compiler, with light optimisation on a 64-bit x86 processor, turned `main` into 29 bytes and `add` into 15. The symbol table of `main.o` defines `main` and lists `add` and `counter` as undefined. That of `util.o` defines `add` and `counter`. The relocation table of `main.o` has two entries:

| place in `.text` | symbol | addend |
|---|---|---|
| 6 | `counter` | −8 |
| 20 | `add` | −4 |

At both places the object file contains four zero bytes. The table of `util.o` has two more entries, at offsets 4 and 10, both for `counter` with addend −4.

## Step one: resolving symbols

The linker first matches every undefined name with a definition. If no file defines it, linking fails with a message such as *undefined reference to `add`*. If two files both give an ordinary definition of the same global name, linking fails as well. Names marked `static` in C are local to their file and take no part in this.

Libraries need a further rule. A *static library* is an archive of object files, and the linker takes from it only the members that define a name still missing. A chosen member may itself have undefined names, so the search continues. Many traditional Unix linkers go through the files and archives once, from left to right; there an archive named before the file that needs it contributes nothing, and the link fails although the function exists.

## Step two: layout and relocation

Next the linker joins sections of the same kind and gives each an address. Suppose code starts at `0x401000` and data at `0x404000`. Placing the two code sections one after the other gives

$$
\texttt{main} = \mathtt{0x401000},\quad \texttt{add} = \mathtt{0x401000} + 29 = \mathtt{0x40101d},\quad \texttt{counter} = \mathtt{0x404000}.
$$

Now the gaps can be filled. The instructions used here store not an address but a distance, measured from the end of the instruction. With $S$ the address of the symbol, $A$ the addend and $P$ the address of the four bytes being patched, the rule is

$$
\text{value} = S + A - P .
$$

The addend accounts for the bytes between $P$ and the end of the instruction. The gap in the call is the last four bytes of its instruction, so the next instruction starts at $P+4$, and $A=-4$. In `counter = 5` the gap is followed by the constant 5, another four bytes, and so $A=-8$.

For the call, $P = \mathtt{0x401000} + 20 = \mathtt{0x401014}$, and the value is $\mathtt{0x40101d} - 4 - \mathtt{0x401014} = 5$. Check: the next instruction starts at `0x401018`, and five bytes further on is `0x40101d`, the start of `add`.

The program below does the same for all four gaps, using the bytes that the compiler produced.

```python
objects = {
    "main.o": ("4883ec08 c7050000000005000000 bf02000000 e800000000 4883c408 c3",
               {"main": ("text", 0)}, [(6, "counter", -8), (20, "add", -4)]),
    "util.o": ("89f8 030500000000 890500000000 c3",
               {"add": ("text", 0), "counter": ("data", 0)}, [(4, "counter", -4), (10, "counter", -4)]),
}
TEXT, DATA = 0x401000, 0x404000
image, start, symbols = bytearray(), {}, {}
for name, (code, defined, _) in objects.items():          # layout and symbol table
    start[name] = TEXT + len(image)
    for symbol, (section, offset) in defined.items():
        symbols[symbol] = offset + (start[name] if section == "text" else DATA)
    image += bytes.fromhex(code)
for name, (_, _, relocations) in objects.items():         # fill the gaps
    for offset, symbol, addend in relocations:
        P = start[name] + offset
        value = symbols[symbol] + addend - P
        image[P - TEXT:P - TEXT + 4] = value.to_bytes(4, "little", signed=True)
        print(f"{name} {hex(P)} {symbol:8}{hex(value)}")
```

```output
main.o 0x401006 counter 0x2ff2
main.o 0x401014 add     0x5
util.o 0x401021 counter 0x2fdb
util.o 0x401027 counter 0x2fd5
```

A real linker adds start-up code before `main`, so its addresses differ, but the call in our real executable also received the value 5: distances within the joined code did not change.

![The two object files on the left, with their gaps, and the executable on the right after layout and relocation. Each arrow leads from a gap to the symbol whose address it needs; the number written into the gap is the distance from the end of the instruction.](../../../figures/programming-languages/compilers/link-two-objects.svg)

## Loading

An executable file contains, besides code and data, a list of *segments*: which bytes of the file belong at which virtual addresses, and with which permissions. The loader is largely a matter of setting up [virtual memory](../../operating-systems/memory-and-storage/virtual-memory-and-paging.md). It maps the code as readable and executable, constants as read-only, and data as readable and writable but private to the process. It creates a stack, and it passes control to the entry point, whose start-up code eventually calls `main`. Pages are typically read from the file only when they are first touched, so a large program can start before most of it has been read.

Each process has its own address space, so two programs can both be linked for `0x401000` without conflict. Many systems nevertheless choose the base address at random at each start, which makes attacks that rely on known addresses harder. Such a program must be *position-independent*. The distances computed above help here: if code and data move together, $S - P$ does not change and no patch is needed. A pointer stored in the data, on the other hand, holds a full address, and the loader has to correct it.

## Dynamic linking

A static link copies the needed library code into each executable. With *dynamic linking* the executable records only the names it needs and the libraries that should supply them. At start-up a dynamic linker maps those libraries and resolves the names.

One copy of a library's code in physical memory then serves many processes, through read-only mappings. This works only if the code is the same for all of them, so nobody may patch it, although each process may have the library at a different address. The solution is one more level of indirection. Calls go through a table in the private data of the process, and only the table is filled with addresses. The code refers to its table by a fixed distance. Some systems fill an entry when the function is first called, which shortens start-up.

The price of dynamic linking is an indirect call, some work at start-up, and dependence on the environment. A repaired library benefits all programs that use it, once they are restarted, without a new link. An incompatible version can break them all, too. A static executable is larger but carries what it was tested with.

## Common mistakes

**Mixing up declaration and definition.** `int add(int);` tells the compiler the type of the function and satisfies the compiler alone. The missing body is noticed by the linker.

**Expecting the linker to check types.** In C the symbol is only a name. If one file declares `counter` as `int` and another defines it as `double`, a traditional linker joins them without complaint and the program misreads the bytes. Including one shared header in both files lets the compiler notice the conflict.

**Thinking that virtual memory makes relocation unnecessary.** It removes conflicts between processes. Within one process the pieces still have to be placed next to each other, and libraries still cannot know their address in advance.

## Connections

This is the last step of the chain described in [compilers and interpreters](compilers-and-interpreters.md), after [register allocation](register-allocation.md) and the output of machine code. Separate translation also limits [code optimisation](code-optimisation.md): a compiler that sees one file cannot insert the body of `add` into `main`. Link-time optimisation postpones part of the work until all pieces are present. A just-in-time compiler goes further and does both compiling and address filling inside the running process.
