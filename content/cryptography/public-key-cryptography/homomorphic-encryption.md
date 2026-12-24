---
id: cryptography/public-key-cryptography/homomorphic-encryption
title: Homomorphic encryption
summary: Computing on encrypted data without decrypting them.
prerequisites: [cryptography/public-key-cryptography/rsa-cryptosystem, cryptography/public-key-cryptography/post-quantum-cryptography]
tags: [cryptography, public-key, privacy]
aliases: [crittografia omomorfica, cifratura omomorfa, crittosistema di Paillier]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Does Fully Homomorphic Encryption Need Compute Acceleration?
    author: Leo de Castro, Rashmi Agrawal, Rabia Yazicigil, Anantha Chandrakasan, Vinod Vaikuntanathan, Chiraag Juvekar, Ajay Joshi
    url: https://arxiv.org/abs/2112.06396
    license: CC-BY-4.0
    note: 'Checked in the abstract and introduction: computing on encrypted data, noise that grows until decryption fails, bootstrapping and its cost. Does not cover Paillier.'
---

Encryption protects data in transit and in storage, but usually not in use: a server that is to add up a column of salaries must first decrypt them. With **homomorphic encryption** the server works on the ciphertexts instead. It multiplies or adds them according to a public recipe and obtains a ciphertext of the result, without ever holding the key. The owner of the key decrypts the answer. The server has done the work and has seen nothing but ciphertexts.

One can picture a locked glove box: a worker can handle what is inside through the gloves, but can neither take it out nor read it. The difficulty is to build the gloves, because a cipher normally tries to destroy every visible relation between message and ciphertext.

## What is required

Besides key generation, encryption $E$ and decryption $D$ there is a public operation *Eval*. For every function $f$ in some supported class and all messages,

$$
D\big(\mathrm{Eval}(f, E(m_1), \dots, E(m_k))\big) = f(m_1, \dots, m_k) .
$$

The size of the result must not grow with the effort of computing $f$; otherwise *Eval* could just attach a description of $f$ and leave the work to the receiver. The schemes are classified by the functions they support. A *partially* homomorphic scheme allows one operation, for example any number of additions. A *somewhat* homomorphic scheme allows two operations, but only a limited number of times. A *fully* homomorphic scheme evaluates every circuit.

Two operations suffice for everything. On bits, addition modulo 2 is the exclusive or and multiplication is the logical and. Together with the constant 1 they build every logic circuit.

## One operation: products and sums

Textbook [RSA](rsa-cryptosystem.md) already has the property for products, since $m_1^e\, m_2^e = (m_1m_2)^e$ modulo $n$. But textbook RSA is deterministic, so anybody can test a guess of the message, and the random padding that repairs this destroys the relation.

Paillier's scheme adds, and it is randomised. Let $n = pq$ with primes such that $n$ has no common factor with $\lambda = \mathrm{lcm}(p-1, q-1)$. The public key is $n$, the private key is $\lambda$. For a message $m$ modulo $n$ and a random $r$ coprime to $n$,

$$
E(m) = (1+n)^m\, r^n \bmod n^2 .
$$

*Why products of ciphertexts are sums of messages.* $E(m_1)E(m_2) = (1+n)^{m_1+m_2}(r_1r_2)^n$, which is an encryption of $m_1+m_2$ with randomness $r_1r_2$.

*Why decryption works.* In the binomial expansion of $(1+n)^k$ every term after the second contains $n^2$, so $(1+n)^k \equiv 1 + kn \pmod{n^2}$. And $r^{n\lambda} \equiv 1 \pmod{n^2}$: modulo $p^2$ the group of units has $p(p-1)$ elements, a number that divides $n\lambda$, and the same holds for $q$. Therefore

$$
E(m)^\lambda \equiv 1 + m\lambda n \pmod{n^2} .
$$

Subtract 1, divide by $n$, and multiply by the inverse of $\lambda$ modulo $n$ to get $m$.

Secrecy rests on an assumption: without the factors of $n$, it should be infeasible to tell an $n$-th power modulo $n^2$ from a random unit. Whoever can factor $n$ can decrypt.

*Example.* Let $n = 5\cdot 7 = 35$, so $n^2 = 1225$ and $\lambda = \mathrm{lcm}(4,6) = 12$, whose inverse modulo 35 is $3$. Encrypt $9$ with $r=2$ and $14$ with $r = 3$:

$$
E(9) = 316\cdot 18 \equiv 788, \qquad E(14) = 491\cdot 607 \equiv 362 .
$$

The server multiplies: $788\cdot 362 \equiv 1056$. The owner computes $1056^{12} \equiv 1086$, then $1085/35 = 31$, then $31\cdot 3 = 93 \equiv 23$, which is $9+14$. Sums are taken modulo $n$, so a real $n$ of thousands of bits leaves plenty of room. An encrypted number can also be multiplied by a known factor $c$, by raising its ciphertext to the power $c$. This is enough for totals, averages and weighted sums.

## Two operations: noise

For both operations, known practical schemes hide the message behind small random errors, as in [learning with errors](post-quantum-cryptography.md). A simple model with whole numbers shows what happens. The secret key is a large odd number $p$. A bit $m$ is encrypted as

$$
c = m + 2e + p\,q ,
$$

with a random large $q$ and a random small $e$ of either sign. To decrypt, take the remainder of $c$ modulo $p$ that lies between $-p/2$ and $p/2$, and then its parity. The remainder is $m + 2e$, which we call the *noise*, as long as $|m+2e| < p/2$; its parity is $m$.

Let two ciphertexts have noises $u_1, u_2$. Their sum is $u_1+u_2$ plus a multiple of $p$, and their product is $u_1u_2$ plus a multiple of $p$. The parities behave as they should: that of the sum is $m_1 + m_2$ modulo 2, that of the product is $m_1m_2$. So adding and multiplying ciphertexts adds and multiplies the bits, provided that the new noise is still below $p/2$ in size.

```python
p = 1001                                   # secret, far too small for real use
def encrypt(m, e, q): return m + 2 * e + p * q
def noise(c):
    r = c % p
    return r - p if r > p // 2 else r
def decrypt(c): return noise(c) % 2

a, b, c = encrypt(1, 6, 5231), encrypt(1, -4, 7177), encrypt(0, 5, 6410)
print("ciphertexts", a, b, c)
for name, x in [("a", a), ("b", b), ("c", c), ("a+b", a + b), ("a*b", a * b), ("a*b+c", a * b + c),
                ("a*a", a**2), ("a*a*a*a", a**4)]:
    print(f"{name:8} noise {noise(x):5}  bit {decrypt(x)}")
```

```output
ciphertexts 5236244 7184170 6416420
a        noise    13  bit 1
b        noise    -7  bit 1
c        noise    10  bit 0
a+b      noise     6  bit 0
a*b      noise   -91  bit 1
a*b+c    noise   -81  bit 1
a*a      noise   169  bit 1
a*a*a*a  noise  -468  bit 0
```

The first seven lines are right. The last should give $1$. The true noise is $13^4 = 28561$, far above the limit of $500$. Reduction modulo $1001$ subtracts $29\cdot 1001$, an odd number, and the parity flips.

Addition is cheap: noise sizes add at worst. Multiplication is expensive: sizes multiply, so the number of *bits* of noise roughly doubles with each level of multiplications. What limits a computation is thus mainly its multiplicative depth, the largest number of multiplications on a path from input to output. The product of eight numbers has depth 7 if computed one after the other and depth 3 as a balanced tree. Lattice schemes use additional techniques that make the noise grow more slowly, but the budget remains finite.

The security of this toy rests on hiding $p$. Since a ciphertext is nearly a multiple of $p$, dropping the errors would let anyone compute $p$ as a greatest common divisor.

## Bootstrapping

Decryption removes noise, but it needs the secret key. In 2009 Craig Gentry found a way around this. The owner publishes the secret key *encrypted under its own public key*. The server treats the noisy ciphertext as ordinary known data and evaluates the decryption algorithm homomorphically, with the encrypted key as input. By the defining property of *Eval*, the output is an encryption of what decryption would return, namely $m$.

The new ciphertext has the noise caused by evaluating the decryption circuit, whatever the noise of the old one was, so long as the old one was still decryptable. If this fixed amount leaves room for at least one more multiplication, the server can alternate: compute, refresh, compute. The depth is then unlimited. The scheme must be designed so that its decryption circuit is shallow enough.

![Noise in bits against multiplicative depth, in a model where fresh ciphertexts have 10 bits of noise, a refresh leaves 20, and decryption fails above 99. Without refreshing, the noise doubles at each level and passes the limit at depth 4; with a refresh whenever the next product would be too noisy, it stays below.](../../../figures/cryptography/public-key-cryptography/noise-and-refresh.svg)

Publishing an encryption of the key under itself needs an extra assumption, called *circular security*, which is believed for the schemes in use but does not follow from ordinary security of encryption.

## What it costs and what it leaves open

Ciphertexts are much larger than the data, and computing on them is slower than computing in the clear, typically by orders of magnitude. A program cannot branch on an encrypted condition, because the server does not know the outcome. Both branches are evaluated, and the result is selected by $b\,x + (1-b)\,y$. A loop has to run for a number of rounds fixed in advance.

The property is also a form of **malleability**: anyone can change a ciphertext into one of a related message. Such a scheme cannot protect against an attacker who may ask for decryptions of modified ciphertexts. Whoever holds the key must not reveal decrypted results to untrusted parties without care. Nor does the owner know that the server computed the agreed function; that needs a separate proof.

## Common mistakes

**"The server learns nothing, so the result is harmless."** The receiver of the result learns what it implies. A total over one person is that person's salary.

**"Homomorphic encryption hides the function."** In the basic form the server knows $f$. Hiding it from the receiver is an additional requirement, since the noise may carry traces of the computation.

**"Partially homomorphic schemes are obsolete."** If sums are all that is needed, Paillier is much simpler, and its ciphertexts carry no noise that grows.

**Counting operations instead of depth.** A thousand additions may cost less budget than three nested products.

## Connections

The page uses the algebra of RSA and the errors of lattice cryptography. Its natural partners are [zero-knowledge proofs](zero-knowledge-proofs.md), which can show that a hidden computation was done correctly, and [secret sharing](secret-sharing.md), in which several servers compute on shares. That second route, secure multiparty computation, exchanges heavy arithmetic for communication.
