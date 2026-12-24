---
id: cryptography/system-security/user-authentication
title: User authentication
summary: Proving who you are with what you know, have or are, up to passkeys.
prerequisites: [cryptography/public-key-cryptography/password-storage, cryptography/public-key-cryptography/digital-signatures]
tags: [security, authentication, passwords]
aliases: [autenticazione degli utenti, autenticazione a più fattori]
references:
  - title: "Passkey Security Cheat Sheet"
    author: OWASP Cheat Sheet Series team
    url: https://github.com/owasp/cheatsheetseries/blob/master/cheatsheets/Passkey_Security_Cheat_Sheet.md
    license: CC-BY-SA-4.0
    note: Checked the roles, challenge, site scoping, presence and verification flags, limits and algorithm advice.
  - title: "Multifactor Authentication Cheat Sheet"
    author: OWASP Cheat Sheet Series team
    url: https://github.com/owasp/cheatsheetseries/blob/master/cheatsheets/Multifactor_Authentication_Cheat_Sheet.md
    license: CC-BY-SA-4.0
    note: Checked the storage of one-time code seeds, reuse of codes and which factors can be phished.
  - title: "Post Quantum Cryptography Cheat Sheet"
    author: OWASP Cheat Sheet Series team
    url: https://github.com/owasp/cheatsheetseries/blob/master/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.md
    license: CC-BY-SA-4.0
    note: Checked the December 2026 advice on P-256 and that its practical impact is described as unknown.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A server at the end of a network connection sees bytes, not a person. User authentication is the procedure by which it becomes confident that the bytes come from the holder of a particular account. The user shows something that others should be unable to show, and the quality of the method depends on how hard that thing is to guess, to steal, and to trick out of the user.

## Three kinds of evidence

Evidence is traditionally sorted into three **factors**: something the user *knows*, such as a password or PIN; something the user *has*, such as a phone or a security key; and something the user *is*, such as a fingerprint.

**Multi-factor authentication** requires evidence from at least two different kinds. The point is that the kinds tend to be lost in different ways. A password leaks through a database breach or a deceptive page, a device through theft. Two passwords are two pieces of evidence of one kind, and one deceptive page can collect both.

Authentication should be kept apart from two neighbours. *Identification* is the claim, "I am Ada". *Authorisation* decides what Ada may do once the claim has been accepted.

## What passwords can and cannot do

How a server should keep passwords is the subject of [password storage](../public-key-cryptography/password-storage.md): a salted, deliberately slow hash. That protects against someone who has copied the database. Against someone guessing through the login page, the defence is a limit on attempts.

Take a PIN of 4 digits chosen uniformly at random, and 5 permitted attempts. There are $10^4 = 10\,000$ PINs, so an attacker making 5 different guesses succeeds with probability $5/10\,000 = 0.05\%$. Without a limit, 10 000 attempts are certain to succeed. The short secret is acceptable only because something enforces the limit. People do not choose uniformly, so the real figure for chosen PINs is higher.

Two weaknesses remain whatever the length. If a user repeats a password on two sites, a leak at one opens the other; long unique passwords from a password manager address that. And a user can be led to type the password into a page that imitates the real one. This is **phishing**. The password is a secret that must be handed over to be used, so whoever receives it can use it.

## One-time codes

A one-time code proves possession of a device without sending a reusable secret. In the time-based scheme TOTP, server and device share a random key $K$, installed once. Both compute a counter from the clock,

$$
T = \left\lfloor \frac{t}{30} \right\rfloor ,
$$

where $t$ is the time in seconds since the start of 1970 (UTC) and 30 seconds is the usual step. The code is a [message authentication code](../symmetric-cryptography/message-authentication-codes.md) of $T$ under $K$, shortened to, typically, 6 decimal digits. Someone who sees one code cannot feasibly compute the next without $K$.

For example, $t = 95$ gives $T = 3$ and $t = 119$ also gives $T = 3$, while $t = 120$ gives $T = 4$. Clocks disagree a little, so a server may also accept the steps just before and after. Then 3 codes are valid at a time, and one random guess succeeds with probability of about $3/10^6$. Widening the window helps users with bad clocks and attackers in the same proportion. Attempts must be limited here too, and a code already accepted should be refused if it returns.

Two limits follow from the design. The server has to compute the code, so it needs $K$ itself and cannot store merely a hash; a breach that exposes the keys exposes the factor. And a code can be phished: a deceptive page may pass it on to the real site while it is still valid. The code says that the device took part, but not which site the user was looking at.

## Passkeys

A **passkey** replaces the shared secret with a [digital signature](../public-key-cryptography/digital-signatures.md). At registration the user's *authenticator*, which may be a phone, a computer or a separate key, creates a key pair for this one site. The server stores the public key. The private key stays under the control of the authenticator, or of the service that synchronises it between the user's devices. The rules are set by the WebAuthn standard.

![Message sequence of a passkey login between authenticator, browser and server. The server sends a fresh challenge, the user unlocks the authenticator locally, and a signature comes back that the server checks with the stored public key.](../../../figures/cryptography/system-security/passkey-login.svg)

To log in, the server sends a fresh random **challenge**. The browser builds a record, the client data, containing the challenge and the origin of the page it is really showing. The authenticator signs a hash of that record together with its own data, which includes a hash of the site's identifier and two flags. *User presence* says that someone interacted with the device; *user verification* says that the device checked its user, by PIN or biometric. The server then verifies the signature and each of those fields.

Each ingredient closes one gap:

- **The challenge stops replay.** A recorded signature covers an old challenge. With 128 random bits, the chance that one new challenge equals one particular old one is $2^{-128}$.
- **The origin stops phishing.** The credential is scoped to the site's identifier, so on a page of an unrelated domain the browser does not offer it, however similar the name looks to a human eye. A signature made elsewhere would name the wrong origin, and the server would refuse it.
- **The public key makes a leaked database less useful.** It verifies signatures but does not make them, as long as the signature scheme is sound.

That last condition is a moving target, so sites need the ability to replace an algorithm. The algorithm is fixed when a credential is created; changing it means registering a new passkey. The version of the OWASP guidance consulted for this page (December 2026) advises retiring the P-256 and EdDSA signature algorithms and prefers the post-quantum ML-DSA where devices support it. It says that its series *treats* P-256 as broken. This is the policy of that series, and the sheet names no published attack: it cites a second-hand report that the curve is weaker than expected, and calls the practical impact unknown.

## Where biometrics fit

A fingerprint is never read twice in exactly the same way, so matching is approximate and a threshold must be set. A loose one raises the rate of false acceptances, a strict one the rate of false rejections. A fingerprint is also not secret, since people leave prints on what they touch, and it cannot be replaced after a leak. For these reasons passkeys use biometrics *locally*: the reading unlocks the authenticator, and the site receives only a flag and a signature. A passkey counts as two factors, possession plus a PIN or biometric, only if the server asks for user verification and checks the returned flag.

## What login does not cover

Authentication happens at a moment; the **session** that follows is usually represented by a cookie. Whoever obtains that cookie may act as the user without logging in, whatever method was used. Session identifiers must therefore be long and random, travel over encrypted connections, expire, and be renewed at login.

**Recovery** is the other side door. If a lost passkey can be replaced by answering an email, the account is about as strong as the mailbox. A better plan is to register more than one authenticator in advance.

## Common mistakes

Calling a password plus a security question "two factors" is wrong, as both are knowledge. Saying that a second factor makes phishing impossible is wrong for codes that a user types, and true of passkeys only for the login step itself. Believing that the website receives the user's fingerprint confuses the local unlock with the message sent. Finally, a successful login answers "who?", and the server must still ask "may they?" on each request.
