---
id: programming-languages/language-concepts/ownership-and-memory-safety
title: Ownership and memory safety
summary: The errors that manual memory allows, and how ownership and borrowing exclude them at compile time.
prerequisites: [programming-languages/language-concepts/garbage-collection, programming-languages/language-concepts/type-systems]
tags: [programming-languages, memory, type-systems]
aliases: [sicurezza della memoria, possesso e prestito, borrow checker]
references:
  - title: "Operating Systems and Middleware: Supporting Controlled Interaction, chapter on security"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/security.tex
    license: CC-BY-SA-3.0
    note: Checked how a write past the end of a buffer overwrites neighbouring data, and that languages such as Java detect it.
  - title: "C-Based Toolchain Hardening Cheat Sheet"
    author: OWASP Cheat Sheet Series team
    url: https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/C-Based_Toolchain_Hardening_Cheat_Sheet.md
    license: CC-BY-SA-4.0
    note: Checked that run-time sanitisers find out-of-bounds accesses and uses after free on the paths that the tests exercise.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A program that asks for a block of heap memory must give it back at some point. If the programmer does this by hand, two questions have to be answered correctly at every line: is this block still mine to use, and whose job is it to free it? The language C leaves both to the programmer and does not check the answers. [Garbage collection](garbage-collection.md) removes the questions, at the cost of a collector that runs beside the program. A third way is to make the answers part of the program's types, so that the compiler can check them and no collector is needed. This is the idea of **ownership**: each block has one variable responsible for it, and every other access is a loan with a limited duration. Rust is the best-known language built on it, and the examples below are in Rust.

## What can go wrong by hand

A memory error is an access to memory that the program has no right to at that moment. An *out-of-bounds access* reads or writes past the end of a block, and may silently change whatever lies next to it. A *use after free* goes through a pointer to a block that was already returned; the allocator may have handed the same bytes to another part of the program. A *double free* returns a block twice, which can corrupt the allocator's own lists.

In C such an access is *undefined behaviour*: the language standard says nothing about what follows. The program may crash, or it may continue with wrong data, and an attacker who controls the input can sometimes choose the wrong data. Testing helps only in part. Run-time checking tools report errors on the paths that the tests take and say nothing about the others.

A language is called **memory safe** if no program written in it can perform such an access. A *leak*, memory that is never freed, is wasteful but does not count as a violation, since nothing invalid is read or written.

## One owner

The first rule has three parts. Each value has one owner, a variable. When the owner goes out of scope, the value is freed. Assigning the value to another variable, or passing it to a function, *moves* the ownership, and the old name can no longer be used. Simple values such as integers, which own no heap memory, are an exception: they are copied, and both names stay valid.

```text
let s = String::from("wiki");   // s owns the bytes on the heap
let t = s;                      // ownership moves to t
println!("{} {}", s, t);        // rejected: borrow of moved value: `s`
```

The assignment copies the pointer, the length and the capacity, not the four bytes of text. Without the third part of the rule, `s` and `t` would both point to the block and both free it at the end of the scope: a double free. With it, exactly one variable is responsible at each moment, so the compiler can insert the call that frees the block at the end of that variable's scope, once.

## Loans

If every function call took ownership, a function that prints a list would also consume it. So a program may create a *reference*, which gives access without responsibility. The value is then *borrowed*. The second rule restricts the loans:

- at any moment a value has either any number of shared references, which may only read, or a single mutable reference, which may also write;
- no reference may outlive the value it points to.

While a shared reference is in use the owner may not modify the value either, and may not move it. The phrase "in use" has a precise meaning: a loan lasts from its creation to the last point where the reference may still be used, not to the end of the block of text.

## A worked example: the list that moves

A growable list keeps its elements in one block. When the block is full, adding an element may require a larger block; the elements are copied there and the old block is freed. A pointer into the old block is then invalid.

```text
1  let mut v = vec![10, 20, 30];
2  let first = &v[0];
3  v.push(40);
4  println!("{}", first);
```

The compiler rejects line 3: *cannot borrow `v` as mutable because it is also borrowed as immutable*. Check the rule by hand. The reference `first` is created on line 2 and last used on line 4, so the shared loan covers lines 2 to 4. The call `push` needs a mutable loan of `v` on line 3, which lies inside. Exchange lines 3 and 4 and the loan covers only lines 2 and 3. The `push` on line 4 is outside, and the program compiles.

![The two orders of the same four lines. A bar shows where the shared loan held by first is live, from its creation to its last use, and a diamond marks the line where push needs exclusive access. In the rejected program the diamond falls inside the bar; in the accepted one it comes after the bar has ended.](../../../figures/programming-languages/language-concepts/loan-ranges.svg)

The equivalent C program compiles, and it often appears to work: whether `push` moves the elements depends on the spare capacity and on what lies behind the block.

## The check as an algorithm

For a program without branches the test is short enough to write out. Each instruction names a variable; a loan is live on a line if its reference is used on that line or later. In this small model only owners are borrowed or moved, not references.

```python
def check(program):
    owned, loans = set(), {}                 # loans: reference -> owner
    for i, (op, x, *rest) in enumerate(program):
        later = {name for _, *names in program[i:] for name in names}
        lent = {owner for ref, owner in loans.items() if ref in later}
        if op == "new":
            owned.add(x)
        elif op == "borrow":                 # x = &rest[0]
            if rest[0] not in owned:
                return f"line {i + 1}: {rest[0]} was moved"
            loans[x] = rest[0]
        elif x not in owned and x not in loans:
            return f"line {i + 1}: {x} was moved"
        elif op in ("write", "move") and x in lent:
            return f"line {i + 1}: {x} is borrowed"
        if op == "move":                     # rest[0] = x
            owned.remove(x)
            owned.add(rest[0])
    return "accepted"

print(check([("new", "v"), ("borrow", "first", "v"), ("write", "v"), ("read", "first")]))
print(check([("new", "v"), ("borrow", "first", "v"), ("read", "first"), ("write", "v")]))
print(check([("new", "s"), ("move", "s", "t"), ("read", "s")]))
```

```output
line 3: v is borrowed
accepted
line 3: s was moved
```

The first two answers are the two programs above, the third is the moved string. A real checker works on the control-flow graph, with branches and loops, and finds where a reference is live by the backward data-flow analysis described under [code optimisation](../compilers/code-optimisation.md). It also distinguishes shared from mutable loans.

A function is checked separately from its callers, so its signature must say how a returned reference relates to the arguments. Rust writes this with *lifetime* parameters, which name the loan that the result prolongs.

## Why the rules are enough

The following is a sketch, not a full proof. Consider a use after free in a program that passes the check. It needs a pointer that is used after its block was freed. The pointer is either the owner or a reference. If it is the owner, the block was freed when the owner went out of scope, and its name cannot be used after that; or the value was moved, and the name was rejected from then on. If it is a reference, the block was freed because the owner went out of scope, was overwritten, or was modified by an operation such as `push`. Each of these needs the value to be free of live loans, so the reference had no later use. Both cases contradict the assumption. A double free is excluded because one owner exists at a time and the block is freed only through it.

The same rules help [threads](../../operating-systems/processes-and-scheduling/threads.md). A data race needs two unsynchronised accesses to one location, at least one of them a write. Two threads holding ordinary references to the same value can hold either readers only or one writer alone.

What the rules do not settle is the value of an index. The compiler generally cannot know whether `v[i]` is within bounds, so the check happens at run time, and a failed check stops the thread in a controlled way instead of reading foreign memory. Memory safety in Rust is thus partly static and partly dynamic.

## What does not fit

A tree suits single ownership: each parent owns its children. A doubly linked list or a general graph does not, since a node is reached from several places. The usual ways out are to keep all nodes in one array and use indices as links, or to use a type for shared ownership that counts references at run time. The second brings back the weakness of reference counting: a cycle of counted references is never freed.

Some library types, such as `Cell` and `Mutex`, allow a change through a shared reference, under restrictions of their own that keep it safe. Other code must go beyond the rules, for example a driver that writes to a hardware address or the implementation of the growable list itself. Rust allows this inside blocks marked `unsafe`, where the programmer takes over the proof. The guarantee for the rest of the program then holds on condition that those blocks are correct.

The checker is also conservative, as any sound decidable check of this kind must be: some programs that would never misuse memory are rejected, and have to be rewritten.

## Common mistakes

**"Memory safe means correct."** A safe program can compute the wrong answer, leak memory, deadlock or stop with a failed bounds check. One class of errors is excluded, not all.

**"A move copies the data."** For a list or a string a move copies a pointer and a few numbers of fixed size, whatever the length of the contents.

**"The loan lasts until the closing brace."** It ends with the last use, which is why reordering two lines was enough above.

## Connections

Ownership is a use of a [type system](type-systems.md) to control not only what a value is but how often and when it may be used. It gives the compiler the information that [dynamic memory allocation](../../operating-systems/memory-and-storage/memory-allocation.md) otherwise expects from the programmer. A lock enforces a similar exclusive access while the program runs; see [race conditions and mutual exclusion](../../operating-systems/concurrency/race-conditions-and-mutual-exclusion.md).
