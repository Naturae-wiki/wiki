---
id: cryptography/public-key-cryptography/rsa-cryptosystem
title: RSA cryptosystem
summary: Public-key encryption whose security relies on the difficulty of factoring, and why the textbook version is unsafe.
prerequisites: [discrete-mathematics/number-theory/fermat-and-euler-theorems, discrete-mathematics/number-theory/primality-testing, cryptography/symmetric-cryptography/security-goals-and-attack-models]
tags: [cryptography, public-key, factoring]
aliases: [crittosistema RSA, crittografia a chiave pubblica RSA]
references:
  - title: "RSA cryptosystem"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/RSA_cryptosystem
    license: CC-BY-SA-4.0
    note: Checked key generation, the correctness proof, the attacks on unpadded RSA, factoring from d, close and shared primes, OAEP and Bleichenbacher's attack.
  - title: "Computer Networks: A Systems Approach, Cryptographic Building Blocks"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/security/crypto.rst
    license: CC-BY-4.0
    note: Checked the idea of public and private keys, the inventors and date, the link with factoring, key sizes of at least 1024 bits and the slowness compared with secret-key ciphers.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

With a symmetric cipher, whoever can encrypt can also decrypt. Public-key encryption separates the two abilities. Anyone may use Bob's public key to lock a message, as anyone may drop a letter into a letter box, but only Bob's private key opens it. RSA, published by Rivest, Shamir and Adleman in 1978, builds such a lock from an asymmetry in arithmetic: multiplying two large primes is quick, while recovering them from the product is, as far as anyone has found, not feasible with classical computers when they are large enough.

## Keys and formulas

Bob prepares his keys once:

1. He chooses two different large primes $p$ and $q$ at random, using a [primality test](../../discrete-mathematics/number-theory/primality-testing.md), and computes $n = pq$.
2. He computes $\varphi(n) = (p-1)(q-1)$.
3. He chooses $e$ with $1<e<\varphi(n)$ and $\gcd(e, \varphi(n)) = 1$.
4. He computes the inverse $d$ of $e$ modulo $\varphi(n)$, so that $ed\equiv1\pmod{\varphi(n)}$, with the extended [Euclidean algorithm](../../discrete-mathematics/number-theory/euclidean-algorithm.md).

The public key is $(n, e)$ and the private key is $d$. The primes and $\varphi(n)$ must stay secret too. A message is a number $m$ with $0\le m<n$, and

$$
c = m^e \bmod n, \qquad m = c^d \bmod n
$$

are encryption and decryption. This bare form is called *textbook RSA*. It is the mathematical core of real systems, and it must not be used as it stands, for reasons given below.

## Why decryption works

We must show that $m^{ed}\equiv m\pmod n$ for every $m$. By the choice of $d$, there is an integer $k\ge0$ with $ed = 1+k(p-1)(q-1)$.

Consider first the prime $p$. If $p$ does not divide $m$, [Fermat's little theorem](../../discrete-mathematics/number-theory/fermat-and-euler-theorems.md) gives $m^{p-1}\equiv1\pmod p$, so

$$
m^{ed} = m\cdot\left(m^{p-1}\right)^{k(q-1)} \equiv m \pmod p.
$$

If $p$ divides $m$, both sides are 0 modulo $p$. In either case $p$ divides $m^{ed}-m$. The same argument shows that $q$ divides it. Since $p$ and $q$ are different primes, their product $n$ divides it as well, which is the claim.

Euler's theorem would give the result in one line, but only for $m$ coprime to $n$. The argument above covers all messages. It also shows where different primes are needed: with $p = q$ the last step would fail.

## A worked example

Take $p = 11$ and $q = 23$. Then $n = 253$ and $\varphi(n) = 10\cdot22 = 220$. The exponent $e = 3$ is allowed since 3 does not divide 220. Its inverse is $d = 147$, because $3\cdot147 = 441 = 2\cdot220+1$. (Many implementations work modulo the least common multiple of $p-1$ and $q-1$ instead, here 110. That gives the smaller exponent 37, which decrypts just as well, because the proof only needs $ed-1$ to be a multiple of both $p-1$ and $q-1$.)

To encrypt $m = 9$: $9^3 = 729 = 2\cdot253+223$, so $c = 223$.

To decrypt, Bob needs $223^{147}\bmod253$. Knowing the primes, he can work modulo each of them with smaller numbers. Exponents may be reduced modulo $p-1$ and $q-1$ by Fermat's theorem.

- Modulo 11: $223\equiv3$ and $147\equiv7\pmod{10}$, and $3^7 = 2187\equiv9$.
- Modulo 23: $223\equiv16$ and $147\equiv15\pmod{22}$. Since $16 = 2^4$, the power is $2^{60}$. As $2^{11} = 2048\equiv1$, this equals $2^5 = 32\equiv9$.

The number below 253 that leaves 9 in both cases is 9, the original message. In general the two remainders are joined with the [Chinese remainder theorem](../../discrete-mathematics/number-theory/chinese-remainder-theorem.md). This is how real implementations decrypt: two exponentiations with numbers half as long take about a quarter of the time of one full exponentiation, with ordinary multiplication.

## What the security rests on

An attacker who factors $n$ computes $\varphi(n)$ and $d$ just as Bob did. Knowing $\varphi(n)$ is no weaker than knowing the factors. From $\varphi(n) = n-(p+q)+1$ one gets the sum of the primes, and with their product $n$ they are the roots of a quadratic. In the example $p+q = 253-220+1 = 34$, and $t^2-34t+253 = 0$ gives $t = 17\pm6$, that is 11 and 23. Knowledge of $d$ also leads to the factors, by an efficient randomised algorithm.

Recovering $m$ from $c$ without $d$ is called the *RSA problem*. It is at most as hard as factoring. Whether it is equally hard is an open question, so "breaking RSA means factoring" is a belief, not a theorem. No general method faster than factoring is known.

Factoring is far easier than trying all possibilities. The best known classical algorithms take time that grows more slowly than any fixed positive power of $n$, though much faster than any power of its number of digits. A modulus of 2048 bits is commonly rated at roughly 112 bits of security and one of 3072 bits at roughly 128, so RSA keys are much longer than symmetric ones.

The primes must also be unpredictable and not too close together. If $p$ and $q$ are close, $n = s^2-t^2$ with $s = (p+q)/2$ just above $\sqrt n$. For $n = 2021$ the first attempt, $s = 45$, gives $45^2-2021 = 4 = 2^2$ and hence $n = 43\cdot47$. And if two people's moduli share a prime because of a poor random generator, the greatest common divisor of the moduli reveals it.

## Why the textbook version is unsafe

None of the following attacks factors $n$.

**It is deterministic.** Encrypting the same message twice gives the same ciphertext, and everybody has the public key. An attacker who suspects that the message is "yes" or "no", or a four-digit code, encrypts all candidates and compares. No scheme of this kind can satisfy the [definition of security](../symmetric-cryptography/security-goals-and-attack-models.md) against chosen plaintexts.

**Small messages may escape the modulus.** With $e = 3$ and $m = 5$, the ciphertext is $5^3 = 125 < 253$. No reduction took place, and an ordinary cube root returns 5. In real sizes, a 128-bit key encrypted with $e = 3$ under a 2048-bit modulus has a cube of at most 384 bits and is lost at once.

**It is multiplicative.** Since $(m_1m_2)^e = m_1^em_2^e$, the product of two ciphertexts encrypts the product of the messages modulo $n$. Suppose an attacker who holds $c = 223$ can get other ciphertexts decrypted. They choose $s = 2$ and submit $c' = 223\cdot2^3 = 1784\equiv13$, a number that seems unrelated. The answer is $13^{147}\equiv18$, which is $2m$, and dividing by 2 modulo $n$ gives $m = 9$.

![A chosen ciphertext attack on textbook RSA. The sender encrypts 9 as 223; the attacker multiplies this by the encryption of 2 and has the result, 13, decrypted to 18; dividing by 2 modulo 253 recovers the message 9 without the private exponent.](../../../figures/cryptography/public-key-cryptography/rsa-textbook-attack.svg)

## How RSA is used in practice

The cure for all three is to encode the message before exponentiation, adding randomness and structure. In **OAEP**, optimal asymmetric encryption padding, the message, a fixed pattern and a random string are mixed with the help of [hash functions](../symmetric-cryptography/cryptographic-hash-functions.md) into a number of nearly full length. The randomness makes repeated encryptions differ, the length makes $m^e$ exceed $n$ for all usual exponents, and the pattern lets the receiver reject altered ciphertexts, which would almost never decode correctly. The padding must be designed with care: an older format allowed messages to be recovered from servers that merely reported whether the padding of a submitted ciphertext was correct.

RSA is also orders of magnitude slower than a symmetric cipher, and a message is limited to the size of the modulus. So it is used to transport a short random key, and the data are encrypted with that key by a [symmetric mode](../symmetric-cryptography/block-cipher-modes-of-operation.md). This is *hybrid encryption*.

Small public exponents are not wrong in themselves. The usual choice $e = 65537 = 2^{16}+1$ has just two binary ones, so encryption takes 17 multiplications, and with proper padding it is considered safe.

## Common mistakes

**Computing $d$ modulo $n$.** The inverse is taken modulo $\varphi(n)$, since exponents live there. An inverse modulo $n$ would in general not decrypt.

**Sharing one modulus among several users.** Each user's pair $(e, d)$ lets that user factor $n$ and read everyone's messages.

**Trusting a public key because it is public.** RSA says nothing about whose key it is. An attacker who passes off their own key as Bob's reads what was meant for Bob. [Certificates](certificates-and-transport-layer-security.md) address this.

## Where it leads

Applying the private exponent first and the public one afterwards gives a [digital signature](digital-signatures.md), today an important use of RSA. The [Diffie-Hellman key exchange](diffie-hellman-key-exchange.md) has largely replaced RSA for agreeing on session keys on the web, because fresh keys per session protect past traffic if a long-term key leaks. A large quantum computer would factor efficiently with Shor's algorithm, which motivates [post-quantum cryptography](post-quantum-cryptography.md).
