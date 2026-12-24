---
id: cryptography/symmetric-cryptography/block-ciphers-and-aes
title: Block ciphers and AES
summary: Keyed permutations of fixed-size blocks, built from rounds of substitution and mixing as in AES.
prerequisites: [cryptography/symmetric-cryptography/perfect-secrecy-and-the-one-time-pad, discrete-mathematics/number-theory/finite-fields]
tags: [cryptography, block-ciphers, aes]
aliases: [cifrari a blocchi, Advanced Encryption Standard, Rijndael]
references:
  - title: "Advanced Encryption Standard"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Advanced_Encryption_Standard
    license: CC-BY-SA-4.0
    note: Checked the round counts, the order of the steps, the field polynomial, the 2001 date, the best key recovery costs and the cache-timing attacks.
  - title: "Computer Networks: A Systems Approach, Cryptographic Building Blocks"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/security/crypto.rst
    license: CC-BY-4.0
    note: Checked the block and key sizes of DES, Triple DES and AES.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [one-time pad](perfect-secrecy-and-the-one-time-pad.md) needs a fresh key as long as everything it encrypts. A block cipher gives up perfect secrecy in exchange for a short key that can be used many times. Picture an enormous code book that lists, for every possible block of 128 bits, another block to write in its place. The key selects one book out of a huge collection. Nobody could store such a book, so a block cipher is a recipe that computes any entry on demand, arranged so that someone without the key cannot tell the book from one filled in at random.

## Definition and security goal

A **block cipher** with block length $n$ and key length $k$ is a function $E$ that takes a $k$-bit key $K$ and an $n$-bit block $x$ and returns an $n$-bit block $E_K(x)$. For each fixed key, $E_K$ must be a permutation of the $2^n$ blocks: different inputs give different outputs, so an inverse $D_K$ exists with $D_K(E_K(x)) = x$. Both must be fast to compute given $K$. For AES, $n = 128$ and $k$ is 128, 192 or 256.

The key picks out a tiny part of what is possible. There are $(2^{128})!$ permutations of the blocks, and choosing one of them at random would take a key of about $\log_2 (2^{128})! \approx 4.3\times10^{40}$ bits. A 128-bit key reaches at most $2^{128}$ of them.

The usual goal, being a **pseudorandom permutation**, says that this restriction should not be noticeable. An attacker is connected to one of two boxes: one computes $E_K$ for a random secret key, the other a permutation drawn uniformly from all of them. The attacker submits blocks of their choice, sees the results, and guesses which box it is. The cipher is good if no attacker with a realistic amount of computation does noticeably better than a coin toss. This covers the [chosen plaintext model](security-goals-and-attack-models.md); a stronger version allows inverse queries too. Recovering the key would win the game, and so would finding any statistical regularity.

One attack always works in principle: try all keys against a known pair or two. This is why DES, with 56-bit keys, had to be replaced. No proof is known that any practical block cipher meets the goal. Confidence rests on public analysis that has failed to break it.

## Why rounds, and why something non-linear

Two ingredients are needed. **Confusion** makes the relation between key and ciphertext complicated. **Diffusion** makes each input bit influence many output bits. A small lookup table, an S-box, provides confusion for a few bits at a time. A fixed linear map provides diffusion across the block. Neither is enough alone, but alternating them with key material for several rounds is, as far as we know, a sound design. It is called a substitution-permutation network.

The need for the S-box can be proved. Suppose every step were linear over the field with two elements, or the addition of a key. The composition of such steps has the form $E_K(x) = Mx \oplus c_K$, where the matrix $M$ is public and all the key material has collapsed into one constant block $c_K$. A single known pair $(x_0, y_0)$ then gives $c_K = y_0 \oplus Mx_0$, and every other ciphertext can be decrypted by solving $Mx = y \oplus c_K$. A hundred rounds would not help.

The key must also enter in every round. Rounds with no key between them merge into a single public step, and whatever comes before the first key addition or after the last one can be undone by anybody, since the design is known.

## The four steps of AES

AES was standardised in 2001 after a public competition. It arranges the 16 bytes of a block in a $4\times4$ array, the *state*, filled column by column. Each byte is an element of the [finite field](../../discrete-mathematics/number-theory/finite-fields.md) with $2^8$ elements, written as polynomials modulo $x^8+x^4+x^3+x+1$. Bytes are written below as two hexadecimal digits, so $02$ is the polynomial $x$ and $03$ is $x+1$. Addition is the exclusive or.

- **SubBytes** replaces each byte by its image in the S-box: take the inverse in the field (with $00$ sent to itself), then apply a fixed invertible linear map on the 8 bits and add the constant $63$.
- **ShiftRows** rotates row $r$ to the left by $r$ places, for $r = 0, 1, 2, 3$.
- **MixColumns** multiplies each column by a fixed matrix over the field.
- **AddRoundKey** adds the 16 bytes of a round key.

The matrix of MixColumns is

$$
\begin{pmatrix} 02 & 03 & 01 & 01\\ 01 & 02 & 03 & 01\\ 01 & 01 & 02 & 03\\ 03 & 01 & 01 & 02 \end{pmatrix}
$$

Encryption starts with one AddRoundKey. Then come 10 rounds for a 128-bit key, 12 for 192 bits and 14 for 256 bits, each applying the four steps in the order listed, except that the last round leaves out MixColumns. The round keys, 11 of them for a 128-bit key, are derived from the key by a *key schedule* that also uses the S-box. All four steps are invertible, so decryption undoes them in reverse order.

## Working out one column

Apply MixColumns to the column $(db, 13, 53, 45)$. The first output byte is $02\cdot db \oplus 03\cdot 13 \oplus 53 \oplus 45$.

To multiply by $02$, shift the bits left by one; if a ninth bit appears, subtract the field polynomial, which means adding $11b$. In binary $db = 11011011$, and the shift gives $1b6$, so $02\cdot db = 1b6 \oplus 11b = ad$. For the second term, $03\cdot13 = 02\cdot 13\oplus13 = 26\oplus13 = 35$. The sum is

$$
ad \oplus 35 \oplus 53 \oplus 45 = 98 \oplus 53 \oplus 45 = cb\oplus45 = 8e.
$$

The program does the whole column, and computes the S-box from its definition instead of copying a table.

```python
def mul(a, b):                      # product in the field with 256 elements
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = a << 1 ^ (0x11b if a & 0x80 else 0)
        b >>= 1
    return r

def sbox(a):
    x = next((b for b in range(256) if mul(a, b) == 1), 0)
    v = x * 0x101                   # x written twice, so shifts act as rotations
    return (x ^ v >> 4 ^ v >> 5 ^ v >> 6 ^ v >> 7) & 0xff ^ 0x63

def mix(c):
    return [mul(2, c[i]) ^ mul(3, c[(i+1) % 4]) ^ c[(i+2) % 4] ^ c[(i+3) % 4]
            for i in range(4)]

print(bytes(mix([0xdb, 0x13, 0x53, 0x45])).hex(" "))
print(f"{sbox(0x00):02x} {sbox(0x53):02x}", len({sbox(a) for a in range(256)}))
```

```output
8e 4d a1 bc
63 ed 256
```

The S-box takes 256 different values, so it is a permutation of the bytes, as invertibility requires.

## Two rounds reach every byte

Change one byte of the input and follow the difference between the two computations. Adding a round key does not affect a difference, since the key cancels. SubBytes turns a non-zero difference in a byte into another non-zero one, because the S-box is a permutation. ShiftRows only moves it. MixColumns multiplies it by the four entries of one matrix column, none of which is zero, so all four bytes of that column now differ.

In the second round ShiftRows carries these four bytes, which sit in four different rows, to four different columns. Each column then contains exactly one differing byte, and MixColumns spreads it over the whole column. After two rounds all 16 bytes differ, whatever the key and the block. Without ShiftRows the state would split into four independent columns, and AES would be four small ciphers on 32 bits side by side.

![Differences between two AES-128 encryptions whose inputs differ in one bit, shown as the exclusive or of the two states with a dot for equal bytes. One byte becomes four in the first MixColumns, ShiftRows sends the four to different columns, and the second MixColumns makes all sixteen differ.](../../../figures/cryptography/symmetric-cryptography/aes-diffusion.svg)

About half of the 128 bits have changed by then, which is what two unrelated blocks would show. The remaining rounds are still needed: that all bytes differ does not mean that the pattern of differences is unpredictable, and attacks on versions with few rounds exploit such patterns.

## How strong it is

At present the best published key recovery on full AES-128 without side information costs about $2^{126}$ operations, against $2^{128}$ for trying all keys. This is a theoretical gain with no practical meaning. The attacks that have worked in practice target implementations. The S-box is often a table in memory, and which entries are in the processor's cache depends on secret bytes, so timing measurements have revealed keys. Many processors now offer instructions that perform a round without table lookups.

A natural idea for longer keys is to encrypt twice, $y = E_{K_2}(E_{K_1}(x))$, hoping for $2k$ bits of strength. It gains almost nothing. Given a known pair, compute $E_{K_1}(x)$ for every $K_1$ and store the results, then compute $D_{K_2}(y)$ for every $K_2$ and look for a match in the middle. That takes about $2\cdot2^k$ cipher operations instead of $2^{2k}$, at the price of a table of $2^k$ entries. Further pairs weed out accidental matches. This is why Triple DES uses three passes, not two.

## Common mistakes

**Treating the block cipher as an encryption scheme.** $E_K$ handles one block and is deterministic: the same block always gives the same result under the same key. Encrypting messages safely takes a [mode of operation](block-cipher-modes-of-operation.md).

**Expecting integrity.** Every 128-bit string is the encryption of some block. Decrypting an altered block gives a scrambled result, not an error.

**Writing one's own for real use.** The program above follows secret-dependent branches, exactly what timing attacks look for. It is meant for study.

**Judging by key length alone.** The block length matters too. With 64-bit blocks, as in DES and Triple DES, repeated blocks become likely after about $2^{32}$ of them, only 32 GiB of data, and the common modes begin to leak.

## Where it leads

Modes of operation turn the fixed-size permutation into encryption for messages of any length, and some of them add authentication. A block cipher can also serve as the core of a [message authentication code](message-authentication-codes.md) or, run on a counter, as a [pseudorandom generator](pseudorandom-generators.md).
