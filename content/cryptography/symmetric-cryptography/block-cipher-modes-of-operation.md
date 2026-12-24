---
id: cryptography/symmetric-cryptography/block-cipher-modes-of-operation
title: Block cipher modes of operation
summary: Encrypting long messages with a block cipher, why ECB leaks patterns, and authenticated modes.
prerequisites: [cryptography/symmetric-cryptography/block-ciphers-and-aes]
tags: [cryptography, block-ciphers, authenticated-encryption]
aliases: [modalità operative dei cifrari a blocchi, modi di funzionamento dei cifrari a blocchi]
references:
  - title: "Block cipher mode of operation"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation
    license: CC-BY-SA-4.0
    note: Checked the ECB, CBC and CTR formulas, the IV requirements, error propagation, padding and the structure of GCM.
  - title: "Computer Networks: A Systems Approach, Cryptographic Building Blocks"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/security/crypto.rst
    license: CC-BY-4.0
    note: Checked the weakness of ECB, cipher block chaining, counter mode and authenticated encryption with associated data.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A [block cipher](block-ciphers-and-aes.md) such as AES transforms exactly 16 bytes. A message is usually longer, seldom a multiple of 16 bytes, and one of many sent under the same key. A mode of operation is the rule for using the block cipher repeatedly to encrypt such messages. The choice matters as much as the cipher: a perfect block cipher in a bad mode gives bad encryption.

Below, $E_K$ and $D_K$ are the cipher and its inverse under the key $K$, blocks have $n$ bits, the message is $P_1, \dots, P_m$, the ciphertext $C_1, \dots, C_m$, and $\oplus$ is the bitwise exclusive or.

## The obvious mode and its leak

Electronic codebook mode (ECB) encrypts each block on its own: $C_i = E_K(P_i)$. Since $E_K$ is a permutation, $C_i = C_j$ exactly when $P_i = P_j$. Whoever sees the ciphertext can therefore see which blocks of the message are equal, without knowing anything about the key.

![A picture cut into 256 blocks of 4 by 4 pixels and encrypted with a toy cipher on 16-bit blocks. In ECB mode the plain areas become repeated tiles and the shape remains recognisable, with as many different blocks as in the original; in counter mode all the blocks differ and no shape is visible.](../../../figures/cryptography/symmetric-cryptography/modes-on-a-picture.svg)

The leak is not limited to pictures. Records with a fixed layout, runs of zeros and repeated headers all show. It also extends across messages: an observer notices when the same order is sent again. In terms of [the usual game](security-goals-and-attack-models.md), where the attacker names two messages and must tell which one was encrypted, ECB fails at once. The attacker names one message with two equal blocks and one with two different blocks.

The cure has two parts. The input of the cipher must vary from block to block, and it must vary from message to message, through a value sent along with the ciphertext. That value is called an **initialisation vector** (IV) or a **nonce**, a number used once.

## Chaining the blocks

Cipher block chaining (CBC) adds the previous ciphertext block before encrypting, starting from $C_0 = \text{IV}$:

$$
C_i = E_K(P_i \oplus C_{i-1}), \qquad P_i = D_K(C_i)\oplus C_{i-1}
$$

The second formula follows by applying $D_K$ to the first and adding $C_{i-1}$ to both sides. Encryption is sequential, because each step needs the previous result. Decryption can run in parallel, since all the ciphertext blocks are already known.

The IV may be public, but it must be unpredictable. Suppose that Mallory knows the next IV, $v$, and wants to test whether an earlier block with predecessor $C_{i-1}$ was the guess $g$. Mallory gets the block $g\oplus C_{i-1}\oplus v$ encrypted. The cipher then receives $g \oplus C_{i-1}$, and the output equals $C_i$ exactly if the guess was right. A counter is thus a bad IV for CBC.

The last block must be filled to full length. A common rule appends $r$ bytes of value $r$, with $1\le r\le 16$ for AES, and a whole block if nothing was missing, so that the receiver can always remove the padding unambiguously.

## Turning the cipher into a keystream

Counter mode (CTR) never puts the message into the cipher. It encrypts the successive values of a counter and uses the results as a keystream:

$$
C_i = P_i \oplus E_K(N + i - 1), \qquad P_i = C_i \oplus E_K(N+i-1)
$$

where $N$ is the starting value. Encryption and decryption are the same operation, $D_K$ is not needed, blocks can be processed in any order, and a last partial block takes only as much keystream as it needs, so there is no padding.

Why is it secure? Replace $E_K$ by a function whose values are random and independent. As long as no input is used twice, the keystream is a random string, and the scheme is a [one-time pad](perfect-secrecy-and-the-one-time-pad.md): it reveals nothing but the length. The real scheme differs in two ways. A secure block cipher cannot be told from a random permutation, by definition. And a random permutation differs from a random function only in never repeating an output, which $q$ blocks reveal with advantage at most $q(q-1)/2^{n+1}$, by the [birthday bound](cryptographic-hash-functions.md). For AES and $q = 2^{32}$ blocks (64 GiB) that is about $2^{-65}$.

The condition that no counter value repeats under one key, within a message or between messages, carries the whole argument. If two messages use the same values, then $C_i\oplus C'_i = P_i\oplus P'_i$: the keystream cancels, as with a pad used twice.

## The three modes by hand

Take a toy cipher on 4-bit blocks, written as hexadecimal digits, whose key has selected this table:

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | a | b | c | d | e | f |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E(x)$ | 9 | 4 | a | b | d | 1 | 8 | 5 | 6 | 2 | 0 | 3 | c | e | f | 7 |

Encrypt the message `7 7 7 2`.

In ECB it becomes `5 5 5 a`, and the three equal blocks show. In CBC with IV 3:

$$
\begin{aligned}
C_1 &= E(7\oplus3) = E(4) = d, & C_2 &= E(7\oplus d) = E(a) = 0,\\
C_3 &= E(7\oplus0) = E(7) = 5, & C_4 &= E(2\oplus5) = E(7) = 5.
\end{aligned}
$$

In CTR with starting value 8 the keystream is $E(8), E(9), E(a), E(b) = 6, 2, 0, 3$, and the ciphertext is `1 5 7 1`.

The CBC result `d 0 5 5` ends with two equal blocks although the message does not. This accident is informative. Equal outputs mean equal inputs of the cipher, so $P_3\oplus C_2 = P_4\oplus C_3$, and an observer learns $P_3\oplus P_4 = C_2\oplus C_3 = 0\oplus5 = 5$, which is indeed $7\oplus2$. With 16 possible blocks such collisions come quickly. With $n$-bit blocks they are expected after about $2^{n/2}$ blocks, which is why a key must be changed well before then, and why 64-bit block ciphers are being abandoned.

Now damage the second CBC ciphertext block, turning 0 into 1. The receiver computes $D(1)\oplus d = 5\oplus d = 8$ instead of 7, then $D(5)\oplus1 = 6$ instead of 7, then $D(5)\oplus5 = 2$, correct. One block is scrambled and the next has exactly the altered bit flipped. In CTR, changing a ciphertext bit flips just the same bit of the message.

## Authenticated modes

ECB, CBC and CTR aim only at confidentiality. The last paragraph shows how an attacker can steer the plaintext, and there is a worse danger. If a server reports whether the padding of a decrypted CBC message was valid, an attacker who submits altered ciphertexts can use the answers to recover the plaintext byte by byte. Confidentiality itself fails against someone who can tamper.

An **authenticated encryption** mode returns a ciphertext and a tag, and decryption returns either the original message or a refusal. Most such modes also accept *associated data*, for example a packet header, which is sent in the clear but covered by the tag.

Galois/counter mode (GCM) encrypts with CTR and computes the tag from a polynomial. Leaving out the associated data, the ciphertext blocks and a block $L$ encoding the length become coefficients in the [field](../../discrete-mathematics/number-theory/finite-fields.md) with $2^{128}$ elements, evaluated at a secret point $H = E_K(0)$ and masked with a cipher output $S$ that depends on the nonce:

$$
T = C_1H^{m+1} + C_2H^{m} + \dots + C_mH^2 + LH + S
$$

To replace the ciphertext by another one, the attacker must also predict the change in $T$. The difference of the two polynomials, minus the predicted change, is a non-zero polynomial of degree at most $m+1$ if both have at most $m$ blocks. It has at most $m+1$ roots, so the prediction holds for at most $m+1$ of the $2^{128}$ possible values of $H$.

A toy version with integers modulo 17 shows the arithmetic. With $C = (5, 11)$, $L = 2$, $H = 4$ and $S = 9$, the polynomial gives $5\cdot64 + 11\cdot16 + 2\cdot4 = 504 \equiv 11$, and $T = 11 + 9 = 20\equiv3$.

If a nonce is reused, $S$ is the same in both tags and cancels in their difference. What remains is a polynomial equation for $H$ with known coefficients and few solutions, and with $H$ the attacker can forge tags. GCM therefore loses authenticity as well as confidentiality when a nonce repeats.

## Common mistakes

**A constant or restarted nonce.** A counter kept in memory returns to zero when a device restarts. Unless the key changes too, the keystream repeats.

**Using the plaintext before checking the tag.** The guarantee covers only messages that pass the check, so nothing decrypted should be released before it.

**Assuming that length is hidden.** All these modes reveal the message length, exactly in CTR and up to padding in CBC.

## Choosing and going further

For new designs an authenticated mode with a nonce that cannot repeat is the standard choice, and Transport Layer Security uses such modes to protect web traffic. Where a tag must be added separately, a [message authentication code](message-authentication-codes.md) computed over the IV and the ciphertext does the job. All of this presumes that both sides already hold $K$. Obtaining it over a public channel is the subject of the [Diffie-Hellman key exchange](../public-key-cryptography/diffie-hellman-key-exchange.md).
