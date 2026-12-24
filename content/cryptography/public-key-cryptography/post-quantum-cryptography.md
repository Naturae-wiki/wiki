---
id: cryptography/public-key-cryptography/post-quantum-cryptography
title: Post-quantum cryptography
summary: Public-key schemes meant to resist quantum computers, built on lattices, codes and hash functions.
prerequisites: [cryptography/public-key-cryptography/rsa-cryptosystem, cryptography/public-key-cryptography/elliptic-curve-cryptography]
tags: [cryptography, public-key, quantum-computing]
aliases: [crittografia post-quantistica, crittografia basata sui reticoli]
references:
  - title: "Post-quantum cryptography"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Post-quantum_cryptography
    license: CC-BY-SA-4.0
    note: Checked the effect of Shor's and Grover's algorithms, the families, the NIST standards and their dates, the break of SIKE, and the sizes of ML-DSA and McEliece keys.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Almost all public-key cryptography deployed before the 2020s rests on two problems, factoring and discrete logarithms. A large quantum computer would solve both efficiently. No such machine exists yet, but it takes many years to replace cryptography, and a message recorded today can be decrypted later. Post-quantum cryptography looks for public-key schemes that run on ordinary computers and rest on other problems, for which no efficient quantum algorithm is known. The main idea of this page is one of those problems: solving linear equations is easy, and solving them when each contains a small unknown error seems to be hard.

## What a quantum computer breaks

Shor's algorithm finds the period of a function defined on integers or on a finite abelian group, using a number of quantum operations polynomial in the length of the input. Factoring reduces to that. Take $N = 15$ and $a = 7$. The powers of $7$ modulo $15$ are $7, 4, 13, 1, 7, \dots$, with period $r = 4$. So $7^4 - 1 = (7^2-1)(7^2+1)$ is divisible by $15$, and since $7^2 \equiv 4$, the numbers $\gcd(4-1, 15) = 3$ and $\gcd(4+1, 15) = 5$ are the factors. An unlucky $a$ gives an odd period or trivial factors, and one tries another. For a 2048-bit $N$ the period is far too long to find by listing powers, and this is the step that the quantum computer shortens. That breaks [RSA](rsa-cryptosystem.md).

For a discrete logarithm $h = g^x$ in a group of order $n$, consider $f(a, b) = g^a h^b = g^{a + xb}$. It does not change when $(a, b)$ is replaced by $(a - x, b + 1)$, so the hidden period reveals $x$. The argument uses only the group law, so it covers the integers modulo a prime and [elliptic curves](elliptic-curve-cryptography.md) alike. The short keys of elliptic curves are no advantage here.

Symmetric cryptography suffers much less. Grover's algorithm finds a key among $2^k$ with about $2^{k/2}$ evaluations of the cipher, which must largely be carried out one after another. Doubling the key length, for instance from 128 to 256 bits, makes up for this fully. No replacement of ciphers and hash functions is needed.

## Learning with errors

Fix a modulus $q$ and a secret vector $\vec s$ of $n$ integers modulo $q$. A *sample* is a random vector $\vec a$ together with

$$
b = \vec a\cdot\vec s + e \pmod q ,
$$

where $e$ is a random error, small compared with $q$. The **learning with errors** problem asks for $\vec s$, given many samples.

Without errors, $n$ independent equations give $\vec s$ by Gaussian elimination. With errors, elimination multiplies equations by large numbers modulo $q$ and adds them, and the small errors grow until they cover the whole range from $0$ to $q-1$. For suitable $n$, $q$ and error sizes, the best algorithms known, classical or quantum, take exponential time in $n$. The name *lattice* cryptography comes from the geometric reading: the vectors $(\vec a_1\cdot\vec s, \dots, \vec a_m\cdot\vec s)$ modulo $q$ form a regular grid of points in $m$ dimensions, and the vector of all $b$'s is a point close to it. Finding the nearest grid point is hard when there are many dimensions.

## Worked example: encrypting one bit

Take $n = 2$ and $q = 97$, far too small for security. The secret is $\vec s = (23, 58)$. The public key consists of four samples; the errors are shown but stay private.

| $\vec a_i$ | $\vec a_i\cdot\vec s$ | mod 97 | error | $b_i$ |
|---|---|---|---|---|
| (14, 71) | 4440 | 75 | 3 | 78 |
| (65, 9) | 2017 | 77 | −4 | 73 |
| (38, 80) | 5514 | 82 | 5 | 87 |
| (52, 47) | 3922 | 42 | −2 | 40 |

*Elimination fails.* The first two equations without errors give $(23, 58)$. With the published $b_1, b_2$ they give $(51, 17)$, unrelated to the secret.

*Encryption.* The sender chooses a random subset of the samples, adds them up, and adds $\lfloor q/2\rfloor = 48$ to the second part if the bit is $1$. Suppose the subset is the first, third and fourth sample:

$$
\vec u = (14+38+52,\ 71+80+47) = (104, 198) \equiv (7, 4), \qquad v = 78+87+40 = 205 \equiv 11 .
$$

The bit $0$ is sent as $(\vec u, 11)$, the bit $1$ as $(\vec u, 59)$.

*Decryption.* The receiver computes $v - \vec u\cdot\vec s$. Here $\vec u\cdot\vec s = 7\cdot23 + 4\cdot58 = 393 \equiv 5$. The results are $6$ and $54$. The first is near $0$, the second near $48$, and so the bits are read.

Why it works: $v$ is the sum of the chosen $b_i$ plus $48$ times the bit, and $\vec u\cdot\vec s$ is the sum of the chosen $\vec a_i\cdot\vec s$. The difference is $48$ times the bit plus the sum of the chosen errors, in our case $3 + 5 - 2 = 6$. Decryption is right as long as this sum stays below about $q/4$ in size. Here it lies between $-6$ and $8$ for every subset.

![What the receiver computes in the toy scheme, for all sixteen subsets and both bits, on the ring of numbers modulo 97. The sums of errors spread the results slightly around 0 and around 48, well inside the dashed borders at a quarter of the ring on either side.](../../../figures/cryptography/public-key-cryptography/lattice-decryption-ring.svg)

The size of the errors is a compromise. Larger errors protect the key better, and too large ones make decryption fail. With sixteen subsets an attacker would simply try them all; real schemes make the number of combinations astronomically large.

This scheme protects only against someone who listens. A person who can submit altered ciphertexts and see whether decryption succeeds may learn the secret bit by bit. Practical versions therefore add a step: the randomness of the encryption is derived by hashing the message, and the receiver encrypts again and rejects any ciphertext that does not match.

## From the toy to the standard

The American institute NIST published its first three finished post-quantum standards in August 2024. ML-KEM (FIPS 203, formerly Kyber) follows the pattern above. It replaces single numbers by polynomials with 256 coefficients modulo $q = 3329$, so one equation does the work of 256, and it is used to transport a random key for a symmetric cipher. Such a tool is called a *key encapsulation mechanism*. In its middle parameter set the public key holds $3$ polynomials of $256$ coefficients with $12$ bits each, which is $1152$ bytes, plus a seed of $32$ bytes from which the vectors $\vec a$ are generated: $1184$ bytes in all, against $32$ for a common elliptic curve key.

ML-DSA (FIPS 204, formerly Dilithium) is a signature on lattices. In its smallest parameter set the public key has $1312$ bytes and the signature $2420$.

## Codes and hash functions

**Codes.** An error-correcting code adds redundancy to a message so that a few wrong bits can be repaired. For a random-looking linear code the repair seems to be hard, while specially designed codes have fast decoders. In McEliece's scheme, proposed in 1978, the public key describes a well-designed code in scrambled form. The sender encodes the message and adds errors on purpose; only the owner knows the hidden structure and can remove them. The scheme has withstood decades of attack, but its public keys take from about a quarter of a megabyte to more than one. In 2025 NIST selected HQC, a different code-based scheme with much smaller keys, for standardisation.

**Hash functions.** Signatures can be built from a hash function $H$ with nothing else. In Lamport's scheme the private key is a table of random strings $x_{i,0}, x_{i,1}$ for $i = 1, \dots, 256$, and the public key is the table of their hashes. To sign a message, hash it to 256 bits and reveal $x_{i,0}$ or $x_{i,1}$ according to bit $i$. The verifier hashes the revealed strings and compares. A forger would have to invert $H$ or find another message with the same digest. With 32-byte strings a signature takes $256\cdot32 = 8192$ bytes, and each key may sign only once: two signatures reveal both strings at every place where the digests differ. A tree of hashes can place many one-time public keys under a single short root. The standard SLH-DSA (FIPS 205, formerly SPHINCS+) refines this idea. Its signatures take many kilobytes, but its security needs hardly more than a good hash function.

## Common mistakes

- **Confusing it with quantum cryptography.** Quantum key distribution sends quantum states over special links. Post-quantum schemes are ordinary software.
- **Calling a scheme proven safe.** Resistance means that no efficient attack is known. SIKE, a candidate based on maps between elliptic curves, was broken in 2022 by a classical attack. Many deployments therefore combine a new scheme with an elliptic curve exchange, so that an attacker must break both.
- **Thinking there is time until the machine exists.** For confidentiality the clock starts when the ciphertext is recorded. A signature that is only checked today, on the other hand, cannot be forged in the past.
- **Treating the error as a nuisance.** An implementation that leaves $e$ at zero still decrypts correctly, so tests pass, but Gaussian elimination then recovers the secret from the public key.

## Connections

The page replaces the hard problems of RSA and elliptic curves while keeping the tasks the same: agreeing on a key and signing. Protocols that let the parties negotiate algorithms, such as Transport Layer Security, can take the new schemes in, at the price of longer messages.
