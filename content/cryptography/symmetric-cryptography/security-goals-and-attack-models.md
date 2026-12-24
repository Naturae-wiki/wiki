---
id: cryptography/symmetric-cryptography/security-goals-and-attack-models
title: Security goals and attack models
summary: Confidentiality, integrity and authenticity, what an attacker is assumed to know and do, and why the design of a cipher should be public.
prerequisites: []
tags: [cryptography, security, attack-models]
aliases: [obiettivi di sicurezza e modelli di attacco, principio di Kerckhoffs]
references:
  - title: "Computer Networks: A Systems Approach, Problem: Security Attacks"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/security/problem.rst
    license: CC-BY-4.0
    note: Checked confidentiality, integrity, authentication, access control and availability.
  - title: "Computer Networks: A Systems Approach, Cryptographic Building Blocks"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/security/crypto.rst
    license: CC-BY-4.0
    note: Checked public algorithms with secret keys, the 1883 date, the attacks with known and chosen plaintext and the average cost of exhaustive search.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Saying that a system "is secure" means little until two questions are answered: what must not happen, and against whom. A sealed envelope keeps a letter from a curious neighbour, not from a police laboratory, and it does nothing to prove who wrote the letter. Cryptography turns the two questions into precise parts of a definition. A **security goal** says what the attacker must fail to do. An **attack model** says what the attacker knows, sees and can do while trying.

By tradition Alice and Bob are the honest parties, Eve is an attacker who only listens, and Mallory is one who can also change, delete and insert messages.

## What we may want to protect

**Confidentiality**: only the intended parties can learn the content of a message. This is the task of encryption. The original message, the *plaintext*, is turned into a *ciphertext* with the help of a secret *key*, and the holder of the right key turns it back.

**Integrity**: a change made to the message on the way is detected. Cryptography cannot stop Mallory from altering a signal on a cable, but it can ensure that Bob notices and discards the result.

**Authenticity**: the message really comes from the party it claims to come from. It includes integrity, for a message that was altered no longer comes from Alice in the form in which Bob reads it.

Other goals build on these. *Freshness* means that a message is not an old one sent again: a valid order "pay 100 euros", recorded and replayed ten times, is authentic each time. *Non-repudiation* means that Alice cannot later deny to a third party having sent a message. *Availability*, that the service keeps working, is mostly a matter of engineering rather than of cryptography.

The goals are separate, and a tool that achieves one may do nothing for the others. Published software needs authenticity and no confidentiality. Encryption, as the next section shows, can hide a message perfectly and still let anyone modify it.

## Example: hidden but not protected

Encrypt a text by combining each byte with a secret random key byte, using the exclusive or, written $\oplus$. It acts on bits: $0\oplus0=1\oplus1=0$ and $0\oplus1=1\oplus0=1$. Combining twice with the same value cancels, since $(p\oplus k)\oplus k = p$, so the same operation encrypts and decrypts. If the key is as long as the message, random and used once, the ciphertext tells Eve nothing about the content except its length.

Mallory does not know the key, but knows that the message is a payment order of the form `PAY 0100` and that the first digit is the fifth byte. In the usual ASCII code the character `0` is the byte 30 in hexadecimal and `9` is 39, and $30\oplus39 = 09$. Mallory replaces the fifth ciphertext byte $c$ by $c\oplus 09$. Bob computes

$$
(c \oplus 09) \oplus k = (p \oplus k \oplus 09) \oplus k = p \oplus 09 = 30 \oplus 09 = 39,
$$

and reads `PAY 9100`. Neither the key nor the rest of the message was needed, and nothing in the result looks damaged.

![A payment order encrypted with a random key, changed in transit and decrypted. Rows show bytes in hexadecimal: altering one byte of the ciphertext by 09 turns the amount 0100 into 9100, although the attacker never learns the key.](../../../figures/cryptography/symmetric-cryptography/ciphertext-tampering.svg)

The confidentiality of this scheme is as good as it can be, and its integrity is nil. The remedy is a tag computed from the message and a secret key, the subject of [message authentication codes](message-authentication-codes.md). A plain [hash](cryptographic-hash-functions.md) sent beside the message would not be enough, because Mallory could recompute it for the altered message.

## What the attacker is allowed

For encryption, four standard models are ordered by increasing power. In each, the attacker tries to learn something about a ciphertext of interest, called the challenge.

| Model | The attacker has | A realistic source |
|---|---|---|
| Ciphertext only | ciphertexts | listening on a radio channel |
| Known plaintext | some plaintexts with their ciphertexts | standard headers, messages made public later |
| Chosen plaintext | ciphertexts of texts of their choice | a server that encrypts data supplied by users |
| Chosen ciphertext | also decryptions of ciphertexts of their choice, except the challenge | a server whose replies reveal how decryption went |

A scheme that resists a stronger attacker resists the weaker ones too, because having an ability does not oblige one to use it. The converse fails. Take the scheme above but reuse the same key for a second message. One known pair $(p, c)$ gives the key at once, $k = p\oplus c$, and every other message under it can be read up to that length. Reused keys thus collapse under known plaintext, whatever the difficulty with ciphertexts alone.

It is prudent to design for the strongest model that could plausibly occur, since the designer cannot foresee how the tool will be used. A modern general-purpose encryption scheme is expected to withstand at least chosen plaintexts and, when it faces an active attacker, chosen ciphertexts.

## Making "learns nothing" precise

"Eve cannot find the plaintext" is too weak a goal: Eve might find half of it, or tell a "yes" from a "no". The usual definition is a game. The attacker picks two messages of equal length, $m_0$ and $m_1$. A fair coin $b$ is tossed, and the attacker receives the encryption of $m_b$ and must guess $b$. In the chosen plaintext version the attacker may also ask for encryptions of any texts, before and after. Guessing blindly succeeds with probability $\tfrac12$, so what counts is the **advantage**

$$
\left|\Pr[\text{the guess is right}] - \tfrac12\right|.
$$

A scheme is secure in this model if every attacker with a realistic amount of computation has a negligible advantage. The lengths are equal because encryption in general does not hide length.

The definition has an unexpected consequence. Suppose that encryption is deterministic, so that the same key and text always give the same ciphertext. The attacker asks for the encryption of $m_0$ and compares it with the challenge: equal means $b=0$, different means $b=1$. The guess is always right and the advantage is $\tfrac12$, the maximum. However strong its inner workings, a deterministic scheme loses this game. It is a real leak, since anyone watching would see when an order is repeated. Secure encryption must therefore include something that changes each time, such as a random value.

## Why the design should be public

**Kerckhoffs's principle**, stated in 1883, says that a system should remain secure when everything about it except the key is known. The attack models assume it: the attacker always knows the algorithm.

The reasons are practical. A design is shared by all its users, written in programs and devices that can be taken apart, and known to people who change jobs. If it leaks, everything built on it must be replaced, whereas a leaked key is replaced by drawing another. A public design can also be examined by many experts who gain by finding flaws. That nobody has broken a cipher is evidence only if many have tried.

With the algorithm known, trying all keys is always possible in principle, provided the attacker can recognise the right one. A cipher that shifts each letter by a fixed number of places in a 26-letter alphabet has only 25 useful keys and falls in minutes by hand. A key of 128 bits has $2^{128}$ values, and on average half must be tried. At $10^{12}$ trials per second,

$$
\frac{2^{127}}{10^{12}\ \text{s}^{-1}} \approx 1.7\times10^{26}\ \text{s} \approx 5\times10^{18}\ \text{years}.
$$

A large key space is necessary but not sufficient. A cipher that replaces each letter by another according to a secret table has $26! \approx 4\times10^{26}$ keys, and still falls to a ciphertext of a few hundred letters, because the most frequent letters of the language remain the most frequent symbols.

## Common mistakes

**"It is encrypted, so nobody can touch it."** The payment example shows the contrary. Unless a scheme states that it authenticates, assume that it does not.

**Relying on a secret method.** Keeping a design private does no harm in itself. Depending on it does, and it removes the scrutiny that would reveal errors.

**Reading a proof without its model.** A guarantee against chosen plaintexts says nothing about an attacker who measures the time or power used by a device, reads the key from a stolen laptop, or persuades a user to reveal it. Those attacks lie outside the model, not outside the world.

## Where this leads

Each later page on cryptography fixes a goal and a model. Perfect secrecy drops every limit on Eve's computation; block ciphers and their modes aim at chosen plaintext and chosen ciphertext security; authentication codes and digital signatures address authenticity. [Password storage](../public-key-cryptography/password-storage.md) starts from a different attacker, one who already holds the server's database.
