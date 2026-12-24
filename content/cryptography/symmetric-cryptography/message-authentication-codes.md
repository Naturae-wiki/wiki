---
id: cryptography/symmetric-cryptography/message-authentication-codes
title: Message authentication codes
summary: Tags computed with a secret key that show a message was not altered.
prerequisites: [cryptography/symmetric-cryptography/cryptographic-hash-functions]
tags: [cryptography, authentication, integrity]
aliases: [codici di autenticazione dei messaggi, MAC, HMAC]
references:
  - title: "Computer Networks: A Systems Approach, Cryptographic Building Blocks"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/security/crypto.rst
    license: CC-BY-4.0
    note: Checked the use of a keyed tag, the HMAC formula with ipad and opad, and why a shared key gives no proof to third parties.
  - title: "Length extension attack"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Length_extension_attack
    license: CC-BY-SA-4.0
    note: Checked how the attack on H(key, message) works, which hash functions allow it and that HMAC avoids it.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A bank receives the message "pay 100 to Bob". Was it really sent by the customer, and did it say 100 when it left? A [hash](cryptographic-hash-functions.md) of the message sent along with it does not help, because whoever changes the message can recompute the hash. A message authentication code (MAC) mixes a secret key into the computation. The sender attaches a short tag, the receiver recomputes the tag with the same key and compares, and someone without the key cannot produce the right tag for a new message.

## Definition and what an attacker may do

A MAC is a function that takes a secret key $K$ and a message $m$ and returns a tag $t = \text{MAC}_K(m)$ of fixed length. Sender and receiver share $K$. The receiver of a pair $(m, t)$ accepts it if $\text{MAC}_K(m) = t$.

The security requirement is stated as a game. The attacker does not know $K$, but may ask for the tags of as many messages as they like, chosen by them. They win if they then present a pair $(m^*, t^*)$ that the receiver accepts, where $m^*$ is a message whose tag they never asked for. The MAC is unforgeable if every attacker with a feasible amount of computation wins only with negligible probability.

The game is deliberately generous. Real attackers often see many tagged messages and can influence their content. And the attacker wins with any new message, even a meaningless one, because the designer of the MAC cannot know which messages will be meaningful to some application.

One attack always exists: guessing. If tags have $\tau$ bits, a random guess is right with probability $2^{-\tau}$, and $q$ attempts on one message with distinct guesses succeed with probability $q/2^\tau$. With $\tau = 32$ and a million attempts this is about $0.00023$; with $\tau = 128$ it is below $10^{-32}$. Guessing the key instead can be done offline, given one or more tagged messages, so keys need to be long too, 128 bits or more.

## Why putting the key first is not enough

The obvious idea is $t = H(K \,\|\, m)$, where $\|$ joins two strings. For hash functions that process blocks one after the other and output their whole final state, such as SHA-256, it fails, and small numbers show how.

Take the toy hash whose state is a number from 0 to 100, starting from 7, and which absorbs a block $b$ by $s \mapsto (s^2 + b) \bmod 101$. It is useless as a real hash, but has the same chain structure. The key is $K = 20$ and the message is the pair of blocks $5, 9$:

$$
\begin{aligned}
7^2 + 20 &= 69, \\
69^2 + 5 &= 4766 \equiv 19, \\
19^2 + 9 &= 370 \equiv 67 \pmod{101}
\end{aligned}
$$

The tag is 67. An attacker who sees the message and the tag wants to append a block 30. They do not know the key, but do not need it: the tag is the state of the hash after the last block, so they continue from there. $67^2 + 30 = 4519 \equiv 75 \pmod{101}$, and 75 is exactly the tag that the owner of the key would compute for the message $5, 9, 30$. This is a valid forgery for a message that was never tagged.

With real SHA-256 the attacker must also account for the padding that the hash adds after the original message. The padding ends up in the middle of the forged message, and to work it out they need the total length of key and message, but not the key. Data formats that ignore odd bytes in the middle have made this a practical attack.

![Top: with the key first, the tag 67 is the state after the last block, so an attacker continues the chain with the block 30 and gets the valid tag 75. Bottom: in the nested form the inner digest 67 is absorbed by a second chain that starts with another key, and only 9 is sent; the values that an observer never sees are drawn in red.](../../../figures/cryptography/symmetric-cryptography/mac-length-extension.svg)

## HMAC

HMAC repairs this by hashing twice:

$$
\text{HMAC}_K(m) = H\big((K_0 \oplus \text{opad}) \,\|\, H((K_0 \oplus \text{ipad}) \,\|\, m)\big)
$$

Here $\oplus$ is the bitwise exclusive or. $K_0$ is the key extended with zero bytes to one block of the hash (64 bytes for SHA-256); a key longer than a block is first hashed. The constants ipad and opad are the bytes `36` and `5c` in hexadecimal, repeated to fill the block. They turn one key into two different ones.

Back in the toy hash, use $K_1 = 20$ inside and $K_2 = 40$ outside. The inner digest is 67 as before, and the outer computation gives $7^2 + 40 = 89$ and $89^2 + 67 = 7988 \equiv 9 \pmod{101}$. The tag is 9. To extend the message the attacker would have to continue from the inner digest, which is never sent. Continuing from 9 only extends the outer input, giving the outer hash of something longer than one digest, which is not how the tag of any message is computed.

The nesting also takes away the attacker's offline search for collisions. With a public hash they can test pairs of messages on their own computer. The inner hash of HMAC starts with a block that depends on the secret key, so they cannot evaluate it, and must ask the owner of the key for every tag. HMAC comes with a security proof that rests on assumptions about the hash function; the proof excludes shortcuts in the construction, not weaknesses of the function itself.

The formula takes a few lines, and agrees with the standard library:

```python
import hashlib, hmac

def my_hmac(key, message):
    if len(key) > 64:
        key = hashlib.sha256(key).digest()
    key = key.ljust(64, b"\0")
    inner = bytes(b ^ 0x36 for b in key)
    outer = bytes(b ^ 0x5c for b in key)
    digest = hashlib.sha256(inner + message).digest()
    return hashlib.sha256(outer + digest).digest()

key = b"a shared secret key"
tag = my_hmac(key, b"pay 100 to Bob")
print(tag.hex()[:16], my_hmac(key, b"pay 900 to Bob").hex()[:16])
print(hmac.compare_digest(tag, hmac.digest(key, b"pay 100 to Bob", "sha256")))
```

```output
2e30a06be3283f6d 8986e6a657ae362a
True
```

Changing one character gives an unrelated tag. In practice, use the library version; the point of writing it out is to see that there is nothing hidden.

## What a tag does not say

**It does not say when.** A recorded message with its tag remains valid, so an attacker can send "pay 100 to Bob" ten times. This is a replay, and the definition does not count it as a forgery because the message was genuinely tagged. The remedy is to include in the tagged message something that must not repeat, such as a counter, and to have the receiver check it.

**It does not convince a third party.** Both parties hold the same key, so the receiver could have produced the tag. A judge cannot tell which of the two did. Digital signatures, where one party alone can sign, are needed for that.

**It does not hide anything.** The message travels in the clear unless it is also encrypted. When both are used, a sound order is to encrypt first and compute the tag over the ciphertext and anything sent along with it, with a separate key, and to check the tag before decrypting anything. Encryption alone is not a substitute, since with many ciphers an attacker can change bits of the plaintext in a predictable way without reading it.

## Common mistakes

**Comparing tags with an ordinary equality test.** A comparison that stops at the first wrong byte takes slightly longer the more leading bytes are right. If an attacker can measure this, they can find a tag byte by byte: at most $256$ trials for each of 16 bytes, or 4096 in total, instead of about $2^{127}$ on average. Hence `compare_digest`, whose running time is designed not to depend on where the inputs differ.

**Joining fields without marking their borders.** The strings "user=1" with "00" and "user=10" with "0" are the same once joined, and so have the same tag. Fields need lengths or separators that cannot occur inside them.

**Leaving something out of the tag.** If the recipient, the version or the message type is not covered by the tag, it can be changed freely.

## Where it leads

Hash functions are not the only starting point. CMAC builds the tag from a block cipher, and other fast MACs evaluate a polynomial whose coefficients come from the message. The authenticated modes of operation of block ciphers combine encryption and a tag in a single primitive, and Transport Layer Security protects its records this way. The same keyed function is useful beyond messages: a server can hand a tagged token to a client and later recognise it as its own.
