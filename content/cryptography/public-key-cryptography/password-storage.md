---
id: cryptography/public-key-cryptography/password-storage
title: Password storage
summary: Keeping passwords so that a stolen database is of little use, with salts and slow hash functions.
prerequisites: [cryptography/symmetric-cryptography/cryptographic-hash-functions]
tags: [cryptography, passwords, authentication]
aliases: [conservazione delle password, password hashing]
references:
  - title: "Operating Systems and Middleware, chapter Security"
    author: Max Hailperin
    url: https://github.com/Max-Hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/security.tex
    license: CC-BY-SA-3.0
    note: Checked that a system stores a hash of the password, compares hashes at login and cannot remind users of a password.
  - title: "Salt (cryptography)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Salt_(cryptography)
    license: CC-BY-SA-4.0
    note: Checked what a salt protects against, why it must differ between passwords, and the usual length of 16 bytes.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A website must be able to check a password, but it does not need to know it. This matters because databases get stolen, and people reuse passwords, so a leaked list opens accounts on other sites too. The goal of password storage is modest: accept that the attacker may one day hold a copy of everything stored, and make sure that turning it back into passwords costs as much as possible.

## Store a digest, not the password

When the user chooses a password $p$, the system computes a [hash](../symmetric-cryptography/cryptographic-hash-functions.md) $H(p)$ and stores only that. At login it hashes what was typed and compares. Equal digests mean, for all practical purposes, equal passwords, because collisions are infeasible to find. A consequence is that a system built this way cannot remind you of a forgotten password; it can only let you set a new one.

Encrypting the passwords would be weaker. The server would need the decryption key at every login, and whoever steals the database from a compromised server has a good chance of finding the key there as well. A hash has no key that undoes it.

One-wayness alone does not finish the job. It says that recovering a random input from its digest is infeasible, but passwords are not random. The attacker takes a list of likely passwords, hashes each and compares. This is an offline attack: it runs on the attacker's own machines, so the site's limit on failed logins does not apply.

## What the attacker pays

Let the list contain $D$ candidate passwords, the database $M$ accounts, and one hash computation cost $c$. With plain hashes the attacker computes the $D$ digests once and looks each account up in the result. The total is about

$$
C_\text{plain} = D\,c
$$

whatever $M$ is. Worse, the $D$ digests can be computed before the theft, once and for all, and shared. Also, two users with the same password have the same digest, which shows the attacker which passwords are popular.

A salt is a random string $s$, chosen afresh for each password and stored next to the digest $H(s \,\|\, p)$, where $\|$ joins the strings. The salt is not secret. It works because a computed digest now helps with one salt only: a guess must be hashed again for every account with a different salt. Trying the whole list against every account costs

$$
C_\text{salted} = M\,D\,c
$$

and nothing useful can be prepared before the salts are known, provided there are too many possible salts to cover. The salt does not make a single account harder. An attacker interested in one person pays $D\,c$ in both cases.

![The same three accounts stored in two ways, with real digests cut to 32 bits. Without a salt, ada and bob visibly share a password and one pass over the guesses tests every account. With a salt, their digests differ and the attacker needs a separate pass for each account.](../../../figures/cryptography/public-key-cryptography/salted-password-records.svg)

How long must a salt be? Two accounts that share a salt lose the benefit with respect to each other. By the birthday bound, $M$ random salts of $b$ bits contain a repetition with probability at most $M^2/2^{b+1}$. For $b = 32$ and $M = 10^6$ this bound exceeds 1, and repetitions are in fact expected. For the usual $b = 128$, even $M = 10^9$ accounts give at most $1.5\times10^{-21}$.

## Counting an attack

The following program attacks a tiny leaked table with a list of five guesses, first without and then with salts, and counts hash computations.

```python
import hashlib

def h(text):
    return hashlib.sha256(text.encode()).hexdigest()

guesses = ["123456", "password", "sunshine", "dragon", "letmein"]
users = [("ada", "sunshine", "3f9a"), ("bob", "sunshine", "c210"),
         ("cho", "dragon", "51d8"), ("eve", "tr4in-9", "7be4")]

plain = {name: h(p) for name, p, salt in users}
table = {h(g): g for g in guesses}              # 5 hashes serve everyone
print(len(table), {u: table.get(d) for u, d in plain.items()})

salted = {name: (salt, h(salt + p)) for name, p, salt in users}
count, found = 0, {}
for name, (salt, digest) in salted.items():
    for g in guesses:
        count += 1
        if h(salt + g) == digest:
            found[name] = g
            break
print(count, found)
```

```output
5 {'ada': 'sunshine', 'bob': 'sunshine', 'cho': 'dragon', 'eve': None}
15 {'ada': 'sunshine', 'bob': 'sunshine', 'cho': 'dragon'}
```

The salted attack stops early when it succeeds: 3 guesses for ada, 3 for bob, 4 for cho and all 5 for eve make 15, against 5 without salts. The same passwords were found in both cases. The salt multiplied the work, but it did not save a password that is on the list. What remains is to raise $c$.

## Slow on purpose

General hash functions are designed to be fast, which is the wrong quality here. Suppose the attacker's hardware computes $10^{10}$ fast hashes per second, and consider passwords of 8 random lower-case letters. There are $26^8 \approx 2.09\times10^{11}$ of them, so trying all takes 21 seconds, and half that on average. If the function is slowed so that the same hardware manages $10^4$ per second, the full search takes $2.09\times10^7$ seconds, about 242 days, for each account.

The defender pays the same factor, but hashes once per login. A login that takes a tenth of a second is acceptable to a person; a tenth of a second per guess is not acceptable to someone with billions of guesses.

The simplest way to slow a hash is to iterate it, as PBKDF2 does with a chosen number of rounds. Its weakness is that iteration needs hardly any memory, so an attacker can run very many copies in parallel on graphics processors or special chips, and gain far more from their budget than the defender does from an ordinary server. Functions such as scrypt and Argon2 are memory-hard: they fill a large block of memory with pseudorandom data and read it back in an order that is hard to exploit; in scrypt, and in some variants of Argon2, the order depends on the data. An attacker who stores less must recompute the missing parts, and memory costs about as much for the attacker as for the defender. With scrypt parameters $N$ and $r$ the memory is about $128\,N\,r$ bytes, so $N = 2^{14}$ and $r = 8$ take 16 MiB per guess.

A record must contain the parameters as well as the salt, so that they can be raised later without locking out old accounts:

```python
import os, hmac

def new_record(password, n=2**14, r=8, p=1):
    salt = os.urandom(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, n=n, r=r, p=p)
    return n, r, p, salt, digest

def check(password, record):
    n, r, p, salt, digest = record
    attempt = hashlib.scrypt(password.encode(), salt=salt, n=n, r=r, p=p)
    return hmac.compare_digest(attempt, digest)

record = new_record("sunshine")
print(check("sunshine", record), check("Sunshine", record))
print(new_record("sunshine")[4] == record[4])
```

```output
True False
False
```

The last line shows that the same password stored twice gives different digests. Costs are raised when a user logs in: that is the moment when the system briefly has the password and can compute a new record.

## Limits and common mistakes

Slowness multiplies the cost of each guess by a constant, but does not change the order of the guesses. A password among the first thousand on every list falls in less than a second at $10^4$ guesses per second. Conversely, a password picked uniformly from $2^{128}$ possibilities is safe even with a fast hash, which is why random keys and session tokens do not need this treatment. The slow function is for the range in between, where human passwords live.

**Using one salt for the whole site.** It defeats tables computed for other sites, but the attacker computes one table for this salt and is back to $D\,c$. A site-wide secret, called a pepper, is a different thing: it is kept outside the database, helps when only the database leaks, and is used in addition to salts.

**Deriving the salt from the user name.** Common names occur on many sites, so tables for them can be prepared in advance. Salts should come from a cryptographic random generator.

**Inventing a scheme.** Combining several fast hashes in a clever order leaves the function fast. Use an established password hash through a maintained library, with parameters as costly as the server can bear.

**Forgetting the way in.** Storage protects against theft of the database. It does nothing against a fake login page, a password reused from another leak, or unlimited guessing at the real login page. Those need rate limits and a second factor.

## Connections

The page uses hash functions in the setting where one-wayness is not enough, because the inputs can be guessed. A [message authentication code](../symmetric-cryptography/message-authentication-codes.md) avoids this problem with a random key. When a key must be derived from a password, for instance to encrypt a disk, the same slow functions and salts are used, for the same reasons.
