---
id: cryptography/symmetric-cryptography/perfect-secrecy-and-the-one-time-pad
title: Perfect secrecy and the one-time pad
summary: The kind of secrecy that holds against unlimited computation, how the one-time pad achieves it, and why its key must be as long as the message.
prerequisites: [cryptography/symmetric-cryptography/security-goals-and-attack-models, probability-and-statistics/probability/probability-axioms, discrete-mathematics/number-theory/modular-arithmetic]
tags: [cryptography, probability, information-theory]
aliases: [segretezza perfetta, cifrario di Vernam, one-time pad]
references:
  - title: "One-time pad"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/One-time_pad
    license: CC-BY-SA-4.0
    note: Checked the conditions for perfect secrecy, Shannon's result, the key length, the history, the effect of key reuse, Venona and pad distribution.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many ciphers can be broken in principle by trying every key; they are safe because nobody has the time. Is there a cipher that would resist even an opponent with unlimited computing power? There is, and the reason is simple. If a ciphertext can be decrypted to *every* message of its length, each by exactly one key, and all keys are equally likely, then trying them all produces a list of all messages and no hint about which is the right one. The attacker has not failed to find the information. It is not there.

The cipher that does this is the **one-time pad**. Its price is a secret key as long as everything that will ever be sent, and we shall prove that no cleverer cipher can avoid the price.

## Definition

An encryption scheme has a set $\mathcal M$ of messages, a set $\mathcal K$ of keys and a set $\mathcal C$ of ciphertexts, all finite. The key $K$ is chosen at random, independently of the message $M$. Encryption produces $C = E_K(M)$, and decryption with the same key always gives $M$ back.

Eve knows the scheme, in line with [Kerckhoffs's principle](security-goals-and-attack-models.md), and may have a good idea of what will be sent. Her knowledge is a probability distribution for $M$. The scheme has **perfect secrecy** if for every distribution of $M$, every message $m$ and every ciphertext $c$ that can occur,

$$
\Pr[M = m \mid C = c] = \Pr[M = m] .
$$

What she believes after seeing the ciphertext is what she believed before. The definition does not say that she knows nothing. If only two messages were plausible, they still are, with the same odds.

**An equivalent form.** Perfect secrecy holds if and only if the distribution of the ciphertext does not depend on the message: for all $m, m'$ and $c$,

$$
\Pr[E_K(m) = c] = \Pr[E_K(m') = c] .
$$

*Proof.* Suppose the second condition holds, and let $p_c$ be the common value. By the law of total probability $\Pr[C = c] = \sum_m \Pr[M = m]\, p_c = p_c$. [Bayes' theorem](../../probability-and-statistics/probability/probability-axioms.md) then gives

$$
\Pr[M = m \mid C = c] = \frac{p_c \Pr[M = m]}{p_c} = \Pr[M = m] .
$$

Conversely, assume perfect secrecy and take a distribution in which every message has positive probability. If $\Pr[C = c] = 0$, then no message ever gives $c$ and both sides are 0. Otherwise Bayes' theorem read the other way gives $\Pr[E_K(m) = c] = \Pr[C = c]$ for each $m$, the same number for all. $\blacksquare$

In the guessing game for attack models, the attacker chooses $m_0$ and $m_1$ and must tell which was encrypted. Under perfect secrecy the two ciphertexts have the same distribution, so every strategy, however long it computes, is right with probability exactly $\tfrac12$.

## The one-time pad

Number the letters from 0 to 25. A message is a sequence $m_1, \dots, m_n$, the key is a sequence $k_1, \dots, k_n$ in which each letter is drawn uniformly and independently, and

$$
c_i = (m_i + k_i) \bmod 26, \qquad m_i = (c_i - k_i) \bmod 26 .
$$

With bits the same recipe is $c_i = (m_i + k_i) \bmod 2$, which is the exclusive or. Any modulus $N$ works.

**Theorem.** For messages of a fixed length $n$ and a uniform key used once, the one-time pad has perfect secrecy.

*Proof.* Fix $m$ and $c$. The equation $c_i \equiv m_i + k_i \pmod N$ has exactly one solution $k_i$ between 0 and $N - 1$, by the rules of [modular arithmetic](../../discrete-mathematics/number-theory/modular-arithmetic.md). So exactly one of the $N^n$ keys turns $m$ into $c$, and $\Pr[E_K(m) = c] = N^{-n}$. This does not depend on $m$. $\blacksquare$

The key may be anything, even $0, 0, \dots, 0$, in which case the message is sent unchanged. That is no flaw. Eve cannot know that it happened, since a readable ciphertext is as likely as any other. Excluding such keys would *destroy* perfect secrecy, because she could then rule out that the message equals the ciphertext.

## Worked example

Take four messages 0, 1, 2, 3, encrypted by $c = (m + k) \bmod 4$. Eve's prior probabilities are $\tfrac12, \tfrac14, \tfrac18, \tfrac18$, and she sees $c = 0$.

![Panel (a): with four equally likely keys each message reaches each ciphertext by exactly one key, and Eve's probabilities after seeing ciphertext 0 equal those before. Panel (b): without key 3, message 1 cannot give ciphertext 0, and the probabilities change.](../../../figures/cryptography/symmetric-cryptography/posterior-after-ciphertext.svg)

With four equally likely keys, each message gives $c = 0$ with probability $\tfrac14$, so nothing changes. Now suppose that only the keys 0, 1, 2 are used, each with probability $\tfrac13$. Message 1 would need key 3 and is excluded. The others keep their relative weights $\tfrac12 : \tfrac18 : \tfrac18$, whose sum is $\tfrac34$. After division Eve has $\tfrac23$, $0$, $\tfrac16$, $\tfrac16$. She has learned something, and three keys for four messages could not have prevented it.

With letters, let the message be `HELLO` and the key `XMCKL`. Then H + X is $7 + 23 = 30 \equiv 4$, which is E, and so on. Decrypting with the wrong key `TQURI` gives another perfectly good word.

```python
ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def shift(text, key, sign):
    return "".join(ABC[(ABC.index(t) + sign * ABC.index(k)) % 26]
                   for t, k in zip(text, key))

c = shift("HELLO", "XMCKL", +1)
print(c, shift(c, "XMCKL", -1), shift(c, "TQURI", -1))
```

```output
EQNVZ HELLO LATER
```

## Why the key must be long

**Theorem (Shannon).** If every message in $\mathcal M$ can be sent, that is, has positive probability, and the scheme has perfect secrecy, then $|\mathcal K| \ge |\mathcal M|$.

*Proof.* Let $c$ be a ciphertext that can occur. Decrypt it with every key. This gives at most $|\mathcal K|$ different messages. If $|\mathcal K| < |\mathcal M|$, some message $m$ is not among them, so $\Pr[M = m \mid C = c] = 0$, although $\Pr[M = m] > 0$. This contradicts perfect secrecy. $\blacksquare$

For all messages of $n$ bits this means at least $2^n$ keys, so keys written in bits need a length of at least $n$. The one-time pad reaches the bound, and in this sense it cannot be improved. A cipher with a 128-bit key cannot have perfect secrecy for messages longer than 128 bits, whatever its design.

When the three sets have the same size and every ciphertext occurs, more can be said: perfect secrecy forces the structure of panel (a). For a given $c$, each message needs a key that leads to $c$, and different messages need different keys, since decryption is unique. So there is exactly one key for each pair $(m, c)$. By the equivalent form these keys all have the same probability, so the key is uniform.

## Why only one time

Use the same key for two messages and subtract the ciphertexts:

$$
c_i - c'_i \equiv (m_i + k_i) - (m'_i + k_i) = m_i - m'_i \pmod N .
$$

The key has vanished. What remains is the difference of two meaningful texts, and that is far from random. Suppose Eve holds two ciphertexts made with one key and guesses that the first message is `ATTACK`.

```python
key = "QKZDWE"
c1, c2 = shift("ATTACK", key, +1), shift("RETIRE", key, +1)
guess = "ATTACK"
found = shift(c1, guess, -1)           # the key, if the guess is right
print(c1, c2, found, shift(c2, found, -1))
```

```output
QDSDYO HOSLNI QKZDWE RETIRE
```

A sensible word in the second message confirms the guess about the first. With one ciphertext alone no confirmation would be possible. This does not contradict the theorem. Two messages of $n$ letters are one message of $2n$ letters, and a key of $n$ letters is too short for it. Reuse has had real consequences: in the project called Venona, American analysts read a part of the Soviet messages for which pad pages had been used twice.

## What the pad does not do

**It does not hide the length.** The theorem concerns messages of one fixed length. If "yes" and "no" are sent as three and two letters, the ciphertext gives the answer away. Messages must be padded to a common length.

**It does not protect against changes.** Adding 1 to a ciphertext letter adds 1 to the decrypted letter, and nobody notices. Authenticity needs [authentication codes](message-authentication-codes.md).

**It does not remove the problem of keys, it moves it.** Someone must carry as much secret key as there will be messages. The gain is in time: the key can be exchanged when a safe meeting is possible, and used later when it is not.

## Common mistakes

**Making the key with a formula.** A key computed from a short seed is not uniform: there are only as many keys as seeds. The result may be a good cipher, but it is not a one-time pad, and the theorem no longer applies.

**Reducing random bytes carelessly.** A random byte has 256 values, and $256 = 9 \cdot 26 + 22$. Taking it modulo 26 gives the letters 0 to 21 with probability $10/256$ and the other four with $9/256$. The remedy is to discard bytes from 234 upwards.

**Calling any strong cipher "perfectly secret".** The term means the equation in the definition, against unlimited computation.

## History and what follows

Frank Miller described the idea in 1882 for telegraphy. Gilbert Vernam built a cipher machine for teleprinters around 1917, and Joseph Mauborgne saw the importance of a random key. Claude Shannon published the proof of its secrecy in 1949.

Practical ciphers accept a weaker promise: Eve may have a tiny advantage, and only a realistic amount of computation. In exchange the key can be short. The most direct way is to keep the one-time pad and replace its key by the output of a [pseudorandom generator](pseudorandom-generators.md).
