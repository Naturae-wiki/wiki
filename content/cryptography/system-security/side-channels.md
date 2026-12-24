---
id: cryptography/system-security/side-channels
title: Side channels
summary: Secrets that leak through time, power or shared caches, and code written to avoid it.
prerequisites: [computer-architecture/memory-and-parallelism/cache-memory, cryptography/public-key-cryptography/rsa-cryptosystem]
tags: [security, cryptography, hardware]
aliases: [canali laterali, attacchi a canale laterale]
references:
  - title: "RISC-V Instruction Set Manual, Zkt extension for data-independent execution latency"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/zkt.adoc
    license: CC-BY-4.0
    note: Checked what data-independent latency promises and that loads, stores and branches are excluded.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A cryptographic algorithm is usually analysed as a function: inputs go in, an output comes out, and the opponent sees some of them. A running program does more than compute a function. It takes time, draws power, emits radiation and moves data in and out of caches. If any of these depends on a secret, an observer can learn about the secret without breaking the mathematics. Such an unintended path is a **side channel**.

## What exactly leaks

Let $k$ be a secret, $x$ a public input and $L(k, x)$ what the observer can measure, for example a running time. The implementation leaks through this channel if, for some $x$, the distribution of $L(k, x)$ differs between two possible secrets. In the ideal case the distribution of $L$ depends on $x$ alone, and measuring it, however often, says nothing about $k$ that was not already known.

Noise does not repair a leak; it raises the price of using it. Suppose two secrets give mean times that differ by $\delta$, and independent measurements have standard deviation $\sigma$. The average of $N$ measurements has standard deviation $\sigma/\sqrt N$, which falls to the size of the difference when

$$
N \approx \left(\frac{\sigma}{\delta}\right)^2 .
$$

With a difference of 10 ns buried in noise of 1000 ns, that is about $100^2 = 10\,000$ measurements. A small difference is therefore not automatically a safe one, and adding a random delay whose average is constant mostly increases $\sigma$.

## A comparison that says too much

The simplest case is a comparison of a received value with a secret one. The natural loop stops at the first difference, so its number of steps is one more than the length of the matching prefix, unless everything matches.

![Loop iterations for five guesses against the secret 7302. With an early exit the count grows from 1 to 4 as more leading digits match; with fixed work it is 4 for each guess.](../../../figures/cryptography/system-security/comparison-steps.svg)

The figure shows the counts for a four-digit secret. Without the leak, an opponent who may test guesses has $10^4 = 10\,000$ candidates. If the step count could be read perfectly, each digit could be settled separately, with at most 10 candidates for each of 4 positions, so about 40 in all. The leak has turned a product into a sum. This matters where a server checks a [message authentication code](../symmetric-cryptography/message-authentication-codes.md), since the correct code for a chosen message is a secret of that kind.

The repair is to do the same work for each input of a given length and to combine the differences without branching:

```python
import hmac

def equal_fixed_work(a: bytes, b: bytes) -> bool:
    if len(a) != len(b):          # the length is treated as public
        return False
    difference = 0
    for x, y in zip(a, b):
        difference |= x ^ y       # stays 0 only if all bytes agree
    return difference == 0

print(equal_fixed_work(b"7302", b"7301"), equal_fixed_work(b"7302", b"7302"))
print(hmac.compare_digest(b"7302", b"7301"))
```

```output
False True
False
```

The function illustrates the principle. In practice one calls the library routine, `hmac.compare_digest` in Python, because an interpreter or an optimising compiler may reintroduce differences that the source does not show.

## Exponentiation and RSA

Decryption in [RSA](../public-key-cryptography/rsa-cryptosystem.md) computes $c^d \bmod n$ with a secret exponent $d$. The square-and-multiply method reads the bits of $d$ from the top. It squares for each bit after the first, and multiplies as well when the bit is 1.

Compare two six-bit exponents. For $37 = 100101_2$ there are 5 squarings and 2 multiplications, 7 operations. For $63 = 111111_2$ there are 5 squarings and 5 multiplications, 10 operations. Total time thus reveals roughly how many bits are 1. A finer channel reveals more. If a power trace lets the observer tell a squaring from a multiplication, the sequence of operations spells out the bits themselves.

The **Montgomery ladder** removes this difference. It keeps two values, $a = c^m$ and $b = c^{m+1}$, where $m$ is the part of the exponent read so far. For each bit it performs one multiplication and one squaring:

- bit 0: $(a, b) \leftarrow (a^2,\ ab)$, so the exponents become $2m$ and $2m+1$;
- bit 1: $(a, b) \leftarrow (ab,\ b^2)$, so they become $2m+1$ and $2m+2$.

In both cases the first exponent is now $2m$ plus the new bit and the second is one larger, so the invariant holds and the final $a$ is $c^d$. The operation sequence is the same for each exponent with the same number of bits processed. Two cautions remain: choosing which variable plays which role must not use a secret-dependent branch or address, and the arithmetic itself must take a time independent of its operands.

**Blinding** is a complementary protection for RSA. Before decrypting, pick a random $r$ invertible modulo $n$ and compute $c' = c\,r^e \bmod n$. Then

$$
(c')^d \equiv c^d\, r^{ed} \equiv m\,r \pmod n ,
$$

and multiplying by $r^{-1}$ gives $m$. The device exponentiates a number that the sender of $c$ cannot predict. Try the toy key $n = 55$, $e = 3$, $d = 27$. The message $m = 7$ gives $c = 343 \bmod 55 = 13$. With $r = 2$, $c' = 13 \cdot 8 \bmod 55 = 49$, and decryption yields $14 = 7 \cdot 2$. Since $2 \cdot 28 = 56 \equiv 1$, the inverse of 2 is 28, and $14 \cdot 28 = 392 \equiv 7 \pmod{55}$. The message returns.

## Shared caches

A [cache](../../computer-architecture/memory-and-parallelism/cache-memory.md) makes a recently used block faster to reach. If two programs share one, each can affect how fast the other's accesses are, and so may learn which sets or blocks the other has touched. The contents remain protected; what leaks is the *address*.

That is enough when the address depends on a secret. Consider a table of 256 one-byte entries indexed by a secret byte $s$, aligned to 64-byte blocks. The table spans $256/64 = 4$ blocks. Learning which block was used reveals the top 2 bits of $s$ and leaves $64$ of the 256 candidates. Several software implementations of AES have relied on lookup tables indexed by values derived from the key, which makes this more than a curiosity.

Two repairs are common. One reads the entire table each time and selects the wanted entry by arithmetic, so the sequence of addresses is fixed. The other avoids tables, by computing with logical operations or by using dedicated instructions such as those many processors offer for AES.

Processors also execute instructions *speculatively*, before knowing whether they are needed. Results that turn out unnecessary are discarded, but their traces in the cache may remain. The Spectre family of flaws, published in 2018, showed that code which is correct as written can leak in this way, so protection there needs help from compilers, operating systems and hardware as well.

## Rules for constant-time code

"Constant time" is the customary name, though the time need not be literally constant. The aim is that the time does not depend on *secrets*; it may depend on public quantities such as a message's length. Three rules cover most cases:

1. no branch or loop bound depends on a secret;
2. no memory address depends on a secret;
3. no secret is an operand of an instruction whose duration varies with its operands, which on some processors includes division.

The third rule needs a promise from the hardware. The RISC-V extension Zkt is such a promise: a processor that claims it must execute the instructions on a given list with latency independent of the data. Loads, stores and conditional branches are not on that list, which is why the first two rules remain the programmer's task.

These rules address timing and caches. Power and radiation can still vary with the data being processed when the instruction sequence is fixed. Devices that an opponent may hold, such as smart cards, therefore add **masking**: a secret $s$ is split into $s \oplus r$ and $r$ with a fresh random $r$. Each share alone is uniformly distributed, so a measurement that depends on one of them carries no information about $s$. A measurement that combines both can still leak.

## Common mistakes

Declaring a leak too small to matter without counting measurements ignores the formula above. Testing equal times on one machine is another: a different compiler or processor may behave differently. Finally, a security proof of a cipher concerns a model in which the opponent sees specified inputs and outputs. A side channel does not contradict the proof; it lies outside the model, which is why it belongs in the [threat model](threat-modelling-and-secure-design.md) of the implementation.
