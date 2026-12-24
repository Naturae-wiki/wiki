---
id: cryptography/public-key-cryptography/certificates-and-transport-layer-security
title: Certificates and Transport Layer Security
summary: How a browser knows whom it talks to and sets up an encrypted connection.
prerequisites: [cryptography/public-key-cryptography/digital-signatures, cryptography/public-key-cryptography/diffie-hellman-key-exchange, cryptography/symmetric-cryptography/message-authentication-codes, computer-networks/internet-protocols/transmission-control-protocol]
tags: [cryptography, network-security, protocols]
aliases: [certificati digitali, TLS, infrastruttura a chiave pubblica]
references:
  - title: "Computer Networks: A Systems Approach, Key Predistribution"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/security/key-distro.rst
    license: CC-BY-4.0
    note: Checked the contents of a certificate, chains of trust, the weakness of a careless authority and revocation lists.
  - title: "Computer Networks: A Systems Approach, Example Systems"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/security/systems.rst
    license: CC-BY-4.0
    note: Checked the place of TLS above TCP, the handshake and record protocols, the implicit sequence number, session tickets and the round trips of older versions.
  - title: "Transport Layer Security"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Transport_Layer_Security
    license: CC-BY-SA-4.0
    note: Checked that TLS 1.3 is current, takes one round trip, encrypts the handshake after ServerHello and drops static RSA key exchange in favour of forward secrecy.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A browser that has never contacted a shop before must send it a card number through a network where anyone on the path can read and change packets. [Diffie-Hellman](diffie-hellman-key-exchange.md) gives two strangers a common secret, but does not tell either of them who the other is: an attacker in the middle can run one exchange with each side and relay the traffic. What is missing is a trustworthy link between a name, such as `shop.example`, and a public key. A certificate supplies that link. Transport Layer Security (TLS) combines it with a key exchange and symmetric encryption into a protected channel that runs over [TCP](../../computer-networks/internet-protocols/transmission-control-protocol.md).

## Certificates and chains

A **certificate** is a signed statement "this public key belongs to this name". It contains the name of the subject, the subject's public key, a period of validity, the name of the issuer, and a [digital signature](digital-signatures.md) by the issuer over all of these. The issuer is called a **certification authority** (CA). Before signing, it checks that the applicant controls the name, typically by asking for a chosen file on the web server or a chosen record in the domain name system.

To check the signature one needs the CA's public key, which may itself come in a certificate from another CA. The chain must end somewhere. Browsers and operating systems carry a list of **root** certificates, whose keys are trusted because they came with the software. A server therefore sends its own certificate and the intermediate ones, and the browser verifies:

1. each certificate is signed with the key contained in the next, and the last is signed by a root on the list;
2. each issuer in the chain is marked as allowed to act as a CA;
3. the present date lies in every period of validity;
4. the name in the first certificate is the name the user asked for.

Leaving out the second check would let the owner of any ordinary certificate issue certificates for other people's names. Leaving out the fourth would accept a perfectly genuine certificate of somebody else.

A certificate is public and can be copied by anyone. It proves nothing about who sent it. The sender must also show possession of the matching private key, which is what the handshake is for.

## The handshake

These are the main messages of a full handshake in TLS 1.3, the current version, when the server alone is authenticated.

**ClientHello.** The browser sends a random number, the algorithms it accepts, the server name it wants, and its Diffie-Hellman value $g^a$.

**ServerHello.** The server answers with its own random number, its choice of algorithms, and $g^b$. Both now compute $g^{ab}$ and derive keys from it, and what the server sends next is already encrypted.

**Certificate.** The server sends its certificate chain.

**CertificateVerify.** The server signs a hash of the transcript, that is of all handshake messages so far, with the private key belonging to the certificate.

**Finished.** The server sends a [message authentication code](../symmetric-cryptography/message-authentication-codes.md) of the transcript, with a key derived from the shared secret. The browser checks everything and replies with its own Finished.

The signature is what defeats the attacker in the middle. It covers both Diffie-Hellman values, so it ties the key of `shop.example` to this particular exchange. An attacker who substitutes a value changes the transcript seen by one side and cannot sign the new one. The random numbers make transcripts differ between connections, so an old signature is of no use. Finished shows that both sides hold the same secret and saw the same messages, and so exposes an attacker who deleted the strong algorithms from the list in transit.

## Worked example with small numbers

All numbers here are toys. Signatures are RSA without padding, and the hash is addition.

*The certificate.* The CA has modulus $33$, public exponent $3$ and private exponent $7$. The shop's name is encoded as $9$ and its public key is the modulus $55$ with exponent $3$; its private exponent is $27$. The hash of the certificate is $9 + 55 = 64 \equiv 31 \pmod{33}$ and the CA's signature is $31^7 \equiv (-2)^7 = -128 \equiv 4 \pmod{33}$. The browser knows $(33, 3)$ in advance and checks $4^3 = 64 \equiv 31$.

*The exchange.* With $p = 23$ and $g = 5$, the browser picks $a = 6$ and sends $5^6 \equiv 8$. The server picks $b = 15$ and sends $5^{15} \equiv 19$. The shared secret is $19^6 \equiv 8^{15} \equiv 2$.

*The proof.* Let the hash of the transcript be the sum of the two values, $8 + 19 = 27$. The server signs it: $27^{27} \equiv 3 \pmod{55}$. The browser checks $3^3 = 27$.

*The attack.* An attacker replaces $19$ by $5^3 \equiv 10$, whose exponent they know. The browser now expects a signature $s$ with $s^3 \equiv 8 + 10 = 18 \pmod{55}$. The server's signature $3$ gives $27$ and is rejected. If the attacker presents a key of their own instead, such as the modulus $85$, the certificate hash becomes $9 + 85 = 94 \equiv 28 \pmod{33}$, and the CA has signed no such statement.

```python
def verify(value, signature, modulus, e=3):
    return pow(signature, e, modulus) == value % modulus

def browser_accepts(name, server_key, cert_signature, a, server_share, proof):
    ca = 33                                          # root key, known in advance
    transcript = pow(5, a, 23) + server_share
    return (verify(name + server_key, cert_signature, ca)
            and verify(transcript, proof, server_key))

share = pow(5, 15, 23)
cert = pow(9 + 55, 7, 33)                            # made by the CA
proof = pow(pow(5, 6, 23) + share, 27, 55)           # made by the shop
print(cert, share, proof, pow(share, 6, 23))
print(browser_accepts(9, 55, cert, 6, share, proof))
print(browser_accepts(9, 55, cert, 6, pow(5, 3, 23), proof))
print(browser_accepts(9, 85, cert, 6, share, proof))
```

```output
4 19 3 2
True
False
False
```

## Forward secrecy

The private key of the certificate signs and does not encrypt. The secrets $a$ and $b$ are chosen afresh for a connection and deleted afterwards. Someone who records the traffic and steals the server's private key a year later can impersonate the server from then on, but cannot decrypt the recording. This property is called **forward secrecy**. Older versions also offered a mode in which the browser encrypted a secret with the server's RSA key; there, one stolen key opened all recorded connections made that way. TLS 1.3 removed that mode.

## The record protocol

After the handshake, data travel in records of at most $2^{14}$ bytes of content. Each is encrypted and authenticated with a symmetric cipher, using different keys in the two directions. A record counter enters the computation without being transmitted. TCP already numbers bytes, but its numbers are not protected against forgery. If an attacker drops, repeats or swaps records, the receiver's counter no longer fits, the check fails and the connection is closed. A closing message marks the regular end, so a cut-off stream can be told from a complete one.

## What it costs in time

Let a round trip take $50\unit{ms}$ and neglect computing time. TCP needs one round trip before the browser can send ClientHello. TLS 1.3 needs one more. The request leaves at $100\unit{ms}$ and the response starts to arrive at $150\unit{ms}$, against $100\unit{ms}$ for plain HTTP. A full handshake in TLS 1.2 takes two round trips, which gives $200\unit{ms}$.

![A TLS 1.3 connection with a one-way delay of 25 ms. The two key shares cross in the clear, and everything after ServerHello is encrypted, including the certificate. The request leaves after two round trips, one for TCP and one for TLS.](../../../figures/cryptography/public-key-cryptography/tls-handshake-timeline.svg)

A browser that returns can use a ticket from the earlier connection and send its request together with ClientHello, saving that round trip. Such early data can be recorded and sent again by an attacker, so it suits requests that do no harm when repeated.

## Limits and common mistakes

- **Reading the padlock as a sign of honesty.** The certificate for `sh0p.example` can be entirely valid. It proves control of that name and says nothing about the owner's intentions.
- **Believing that everything is hidden.** An observer still sees the addresses, the amount and timing of the data and, unless a further extension is used, the server name in ClientHello.
- **Trusting the chain more than its weakest member.** In the basic scheme any trusted CA can issue a certificate for any name, so one careless CA endangers all sites. Public logs of issued certificates help to discover such cases.
- **Forgetting revocation.** If a private key is stolen, the certificate remains formally valid until it expires. CAs publish signed lists of revoked certificates, but clients do not always manage to consult them, which is one reason for short periods of validity.
- **Switching off verification to silence an error.** The connection is then still encrypted, possibly to the attacker.

## Connections

Each earlier tool has one job here: signatures bind names to keys and keys to the exchange, Diffie-Hellman gives the secret, message authentication codes protect the transcript and the records. HTTPS is HTTP over this channel, by default on port 443. Since a quantum computer would undo the key exchange, TLS is also one of the first places where [post-quantum](post-quantum-cryptography.md) methods are being introduced.
