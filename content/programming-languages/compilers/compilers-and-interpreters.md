---
id: programming-languages/compilers/compilers-and-interpreters
title: Compilers and interpreters
summary: Translating a program before running it or executing it directly, the stages of a compiler, and the mixtures used in practice.
prerequisites: [programming-languages/language-concepts/programming-paradigms, computer-architecture/processors/instruction-sets-and-assembly-language]
tags: [compilers, interpreters, programming-languages]
aliases: [compilatori e interpreti, compilatore, interprete]
references:
  - title: "Compiler"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Compiler
    license: CC-BY-SA-4.0
    note: Checked the three stages and their phases, bytecode, just-in-time compilation, cross-compilers and the reuse of front and back ends.
  - title: "Dive into Deep Learning: Compilers and Interpreters"
    author: Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_computational-performance/hybridize.md
    license: CC-BY-SA-4.0
    note: Checked the overhead of interpretation and why seeing the whole code allows a compiler to simplify it.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A processor understands only its own [instruction set](../../computer-architecture/processors/instruction-sets-and-assembly-language.md), yet hardly anyone writes in it. Something has to stand between the text of a program and the machine. There are two basic ways to do it, much like two ways of using a recipe in a foreign language. You can have the whole recipe translated once, then cook from the translation as often as you like. Or an interpreter can stand beside you, reading each line and doing what it says, every time you cook.

A **compiler** is a program that takes a program in a source language and produces an equivalent program in a target language, often machine code. An **interpreter** is a program that takes a source program *and its input* and carries out the computation directly. In symbols, let $P$ be a program and $x$ its input. An interpreter computes $\text{interp}(P, x) = P(x)$. A compiler computes $P' = \text{comp}(P)$, and later $P'(x) = P(x)$ for every $x$, without the compiler being present.

## The stages of a compiler

Translation is divided into stages, each with a simpler job than the whole. Take the assignment `area = w * h + 2 * 3`.

1. **Lexical analysis** cuts the characters into tokens: `area`, `=`, `w`, `*`, `h`, `+`, `2`, `*`, `3`. Comments disappear, and in most languages so do spaces.
2. **Parsing** recovers the structure and records it as a tree, in which `*` binds more tightly than `+`.
3. **Semantic analysis** checks what the grammar cannot express: whether `w` and `h` are declared, and whether their types allow multiplication. A symbol table records what is known about each name.
4. **Intermediate code** is generated from the tree. It is a simple language, independent of the source and largely of the processor.
5. **Optimisation** rewrites the intermediate code into something faster or smaller with the same results. Here `2 * 3` becomes `6`, so that the multiplication is done once by the compiler and never by the program.
6. **Code generation** chooses the processor's instructions, decides which values live in registers, and orders the instructions.

The first three stages, together with the generation of intermediate code, form the **front end**, which depends on the source language. Code generation belongs to the **back end**, which depends on the processor. The optimiser sits between them. A common intermediate language makes the parts interchangeable. With $m$ languages and $n$ processors, separate compilers would number $mn$, while $m$ front ends and $n$ back ends are enough: $4 + 3 = 7$ parts instead of $12$ compilers for four languages and three processors.

![The statement area = w * h + 2 * 3 on its way through a compiler: tokens, the tree of the right-hand side, stack code, stack code after the constant 2 * 3 has been computed, and RISC-V instructions, with w in register a0 and h in a1. An interpreter of trees stops after the second stage and computes the value 26 directly.](../../../figures/programming-languages/compilers/compiler-stages.svg)

## A compiler and an interpreter in thirty lines

Both can be written for the expression on the right of the assignment. The tree is a nested tuple: `(operator, left, right)`, with names and numbers as leaves. The interpreter walks the tree and returns a value.

```python
tree = ("+", ("*", "w", "h"), ("*", 2, 3))
OPS = {"+": lambda a, b: a + b, "*": lambda a, b: a * b}

def interpret(t, env):
    if isinstance(t, tuple):
        op, left, right = t
        return OPS[op](interpret(left, env), interpret(right, env))
    return env[t] if isinstance(t, str) else t

print(interpret(tree, {"w": 4, "h": 5}))
```

```output
26
```

The compiler walks the same tree but returns *code*. The target is a small stack machine: `push` puts a number or the value of a variable on a stack, and an operator replaces the two top values by its result. To keep the program short, `fold` computes constant parts on the tree, before any code exists, instead of on the intermediate code.

```python
def fold(t):
    if not isinstance(t, tuple):
        return t
    op, left, right = t[0], fold(t[1]), fold(t[2])
    if isinstance(left, int) and isinstance(right, int):
        return OPS[op](left, right)
    return (op, left, right)

def compile_expr(t):
    if isinstance(t, tuple):
        return compile_expr(t[1]) + compile_expr(t[2]) + [(t[0],)]
    return [("push", t)]

def run(code, env):
    stack = []
    for instr in code:
        if instr[0] == "push":
            stack.append(env.get(instr[1], instr[1]))
        else:
            b, a = stack.pop(), stack.pop()
            stack.append(OPS[instr[0]](a, b))
    return stack.pop()

code = compile_expr(fold(tree))
print(len(compile_expr(tree)), len(code))
print(" ; ".join(" ".join(map(str, i)) for i in code))
print(run(code, {"w": 4, "h": 5}), run(code, {"w": 10, "h": 2}))
```

```output
7 5
push w ; push h ; * ; push 6 ; +
26 26
```

By hand, with $w = 4$ and $h = 5$, the stack goes through $[4]$, $[4, 5]$, $[20]$, $[20, 6]$ and $[26]$. The second run, with $w = 10$ and $h = 2$, also gives $20 + 6 = 26$, and it needed no new compilation.

A real back end would not use a stack for this. With `w` in register `a0` and `h` in `a1`, two RISC-V instructions are enough (`mul` belongs to the extension for multiplication):

```text
mul  a0, a0, a1
addi a0, a0, 6
```

## Why the translation is right

A compiler must preserve meaning, and for this small language that can be proved. **Claim:** for every tree $t$ whose variables have values in the environment, running `compile_expr(t)` from any stack $S$ ends with the stack $S$ plus one more value on top, `interpret(t)`.

*Proof*, by [structural induction](../../discrete-mathematics/logic-and-proof/mathematical-induction.md) on the tree. For a leaf, the code is a single `push`, which adds the leaf's value. For $t = (\mathit{op}, l, r)$, the code is that of $l$, then that of $r$, then $\mathit{op}$. By the hypothesis for $l$ the stack becomes $S, v_l$. The hypothesis holds from *any* stack, so the code of $r$, starting from $S, v_l$, gives $S, v_l, v_r$. The operator removes these two values and pushes $v_l \mathbin{\mathit{op}} v_r$, which is the value the interpreter returns. $\blacksquare$

The step `fold` is harmless too: it replaces a subtree without variables by the value that `interpret` would give it, so the value of the whole tree is unchanged.

The words "from any stack" carry the proof. With the weaker claim "starting from an empty stack", the step for $r$ would fail, since $v_l$ is already there.

## What each costs

The interpreter does extra work on each visit to a node: it inspects the kind of node, looks up the operator and follows references to the children, all to perform one addition. Inside a loop it repeats this at every round. The compiler makes these decisions once.

Suppose, with invented numbers, that compiling takes $200$ ms, and that one run takes $2$ ms compiled and $52$ ms interpreted. After $n$ runs the totals are $200 + 2n$ and $52n$, equal when $50n = 200$, that is, $n = 4$. For fewer runs interpretation wins, and beyond that the compiler's advantage grows towards the ratio $52/2 = 26$. The limits agree with experience: a command typed once at a prompt suits an interpreter, a video decoder suits a compiler.

Speed is one consideration among several. A compiler examines the whole program before it runs and can report an undeclared variable in a branch that is rarely taken. An interpreter can start at once and makes it easy to inspect a running program. Compiled machine code is tied to one processor family and usually to one operating system, whereas source code runs wherever an interpreter exists.

## Mixtures

Most systems combine the two ideas. The standard implementations of Python and Java first compile the source to **bytecode**, instructions for an imaginary machine like our stack machine, and a program called a virtual machine then executes the bytecode. Java distributes the bytecode, and so gains portability.

A **just-in-time** compiler goes one step further. Typically the program starts in an interpreter, which counts how often each part is executed, and the parts that prove "hot" are translated into machine code while the program runs. Compilation time is thus spent where the break-even point will probably be passed. The running system also knows things that an ahead-of-time compiler can only guess, such as the types that actually occur.

A **cross-compiler** runs on one kind of machine and produces code for another, which is how programs for small embedded devices are built. A compiler may also be written in the language it compiles. An older or simpler compiler, or an interpreter to run it, is then needed the first time; getting it started in this way is called bootstrapping.

## Common mistakes

**Calling a language "compiled" or "interpreted".** These words describe implementations. C has interpreters, and Python has compilers to machine code. A language's design can favour one approach, and that is what the usual phrase means.

**Thinking that a compiler must produce machine code.** The definition asks for an equivalent program in some target language. Compilers that emit bytecode, C or JavaScript are compilers too.

**Expecting the compiler to find all errors.** It finds violations of the language's static rules. Whether `w * h` was the right formula is not among them.

**Assuming that the optimiser may do anything that looks equal.** Replacing $(a + b) + c$ by $a + (b + c)$ is correct for integers of unlimited size, but can change the result in floating point because of [rounding errors](../../numerical-analysis/core-algorithms/rounding-errors.md).

## Where each stage is studied

The later pages on lexical analysis and parsing explain how tokens and trees are obtained, with finite automata and grammars. [Type systems](../language-concepts/type-systems.md) are the heart of semantic analysis. Code optimisation and register allocation, also treated later, cover the second half of the pipeline. The claim that compiled code "means the same" needs an exact definition of meaning, which [operational semantics](operational-semantics-and-program-verification.md) supplies.
