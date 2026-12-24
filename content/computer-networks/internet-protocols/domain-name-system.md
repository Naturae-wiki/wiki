---
id: computer-networks/internet-protocols/domain-name-system
title: Domain Name System
summary: The distributed directory that turns names into addresses, how authority over it is delegated along a tree, how a resolver finds an answer step by step, and how caching keeps the load bearable.
prerequisites: [computer-networks/internet-protocols/ip-addressing, discrete-mathematics/graph-theory/trees]
tags: [networks, internet, naming, caching]
aliases: [DNS, sistema dei nomi di dominio, risoluzione dei nomi]
references:
  - title: "Computer Networks: A Systems Approach, section 9.3, Infrastructure Applications"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/applications/infrastructure.rst
    license: CC-BY-4.0
    note: Checked HOSTS.TXT, zones, record types, TTL, the resolution steps, local name servers, caching and the root's bootstrap.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

People remember names, and routers need [addresses](ip-addressing.md). A name such as `lab.physics.uni.example` says nothing about where the machine is, and that is an advantage: the machine can move to another network and keep its name. Something must then translate names into current addresses, for every name on the Internet, within a fraction of a second.

In the early Internet the translation was a text file, `HOSTS.TXT`, kept by one office and copied regularly to every machine. A few hundred entries could be managed like this. With more, the office became a bottleneck, the copies were always out of date, and two sites could want the same name. The Domain Name System (DNS), introduced in the 1980s, replaces the file with a tree. Each organisation maintains its own branch, no machine holds everything, and what has been looked up once is remembered for a while.

## A tree of names

A domain name is a path in a [rooted tree](../../discrete-mathematics/graph-theory/trees.md). Each node has a label, siblings have different labels, and the name is written from the node up towards the root, with dots between labels. In `lab.physics.uni.example` the top label is `example` and the most specific one is `lab`. The root's label is empty; written out in full, the name ends with a dot. Because only siblings need different labels, uniqueness can be guaranteed locally: thousands of organisations may have a machine called `www`.

A **domain** is a node together with everything below it. The children of the root are the **top-level domains**, such as `org`, `it` or `example` (the last is reserved for documentation, and all names and addresses in this example are invented).

The tree is divided for administration. A **zone** is a connected part managed as a unit, stored on servers that are said to be **authoritative** for it. Usually there are at least two servers, so that one may fail. The holder of a zone can **delegate** a subtree: it then keeps only a note of who is responsible for that subtree, and no longer its contents.

![The example tree. Each dashed frame is a zone with its own servers; an arrow that crosses into another frame is a delegation, stored in the upper zone as an NS record. The university keeps the address of mail itself but has delegated everything below physics.](../../../figures/computer-networks/internet-protocols/dns-zones.svg)

A zone and a domain are therefore different things. The domain `uni.example` includes `lab.physics.uni.example`; the zone `uni.example` does not, because `physics` was delegated.

## Records

A zone is a collection of **resource records**, each with a name, a type, a value and a **time to live** (TTL), the number of seconds for which a copy may be kept. The common types are:

| Type | Value | Example |
|---|---|---|
| A | an IPv4 address | `lab.physics.uni.example` A `192.0.2.80` |
| AAAA | an IPv6 address | `lab.physics.uni.example` AAAA `2001:db8::50` |
| NS | the name of a server for the zone | `physics.uni.example` NS `ns.physics.uni.example` |
| CNAME | the real name behind an alias | `www.physics.uni.example` CNAME `lab.physics.uni.example` |
| MX | the name of a mail server for the domain | `uni.example` MX `mail.uni.example` (with a preference number) |

The NS record in the table hides a trap. To ask the server `ns.physics.uni.example` one needs its address, but that address is in the zone `physics.uni.example`, which only that zone's own servers can answer for. The circle is broken by the parent zone, which also hands out the address of the child's server, a so-called **glue record**.

The same difficulty arises at the top. Nobody can look up the address of the root servers without already knowing one, so these addresses are published outside the system and supplied with the server software.

## Resolution, step by step

An application does not walk through the tree itself. It asks a **resolver**, usually run by the Internet provider, the organisation or a public service, whose address the computer received when it joined the network. The resolver does the walking.

Suppose it has just started and is asked for the address of `lab.physics.uni.example`.

1. It asks a root server. The root knows no such name but has delegated `example`, so it replies with the servers of `example` and their addresses. This is a **referral**.
2. It sends the same question to a server of `example`, which refers it to `uni.example`.
3. A server of `uni.example` refers it to `physics.uni.example`.
4. A server of `physics.uni.example` is authoritative for the name and replies `192.0.2.80`.

The client's question is **recursive**: it wants a final answer. The resolver's questions are **iterative**: each server gives the best answer it has at once and does nothing more. This division keeps the root and the top-level servers simple, since they need not keep track of unfinished questions.

![The messages of a first lookup, in order from top to bottom. The resolver puts the same question to four servers; the first three reply with a referral and the fourth with the address. The client sees a single question and a single answer.](../../../figures/computer-networks/internet-protocols/dns-resolution.svg)

Each step goes at least one level down the tree. If every referral includes the address of the next server, no alias is met and every server replies, the number of servers asked for one name is therefore at most the number of zones on the path from the root to it. Let the round trip to the resolver take $5\unit{ms}$ and those to the four servers $20$, $30$, $25$ and $15\unit{ms}$ (invented values). The first lookup takes $5 + 20 + 30 + 25 + 15 = 95\unit{ms}$.

## Caching

The resolver stores the records it receives, referrals included, at most until their TTL runs out. The following model of a resolver keeps both kinds, leaving out expiry, aliases and errors. For each lookup it reports which zones were asked.

```python
zones = {
    "": {"example": "NS"},
    "example": {"uni.example": "NS"},
    "uni.example": {"physics.uni.example": "NS",
                    "mail.uni.example": "192.0.2.25"},
    "physics.uni.example": {"lab.physics.uni.example": "192.0.2.80"},
}
answers, known = {}, {""}         # at first only the root is known

def suffixes(name):               # longest first: a.b.c, b.c, c, root
    parts = name.split(".")
    return [".".join(parts[i:]) for i in range(len(parts) + 1)]

def resolve(name):
    asked = []
    while name not in answers:
        zone = next(s for s in suffixes(name) if s in known)
        asked.append(zone or "root")
        owner = next(s for s in suffixes(name) if s in zones[zone])
        value = zones[zone][owner]
        if value == "NS":
            known.add(owner)      # referral: go one zone down
        else:
            answers[name] = value
    return answers[name], asked

for name in ["lab.physics.uni.example"] * 2 + ["mail.uni.example"]:
    print(*resolve(name))
```

```output
192.0.2.80 ['root', 'example', 'uni.example', 'physics.uni.example']
192.0.2.80 []
192.0.2.25 ['uni.example']
```

The repeated question costs no messages beyond the $5\unit{ms}$ to the resolver. A new name nearby skips the root and `example`, since the referral to `uni.example` is remembered. This explains how a small number of root server addresses can serve the whole world: most resolvers already know the servers of the common top-level domains and seldom need the root.

How much does caching save for one name? Let its TTL be $T$, and let questions reach the resolver at random at an average rate $\lambda$ (a Poisson process). A miss stores the record for a time $T$, in which $\lambda T$ questions arrive on average and are answered from the cache. The next question after that is a miss and starts a new cycle. So each cycle has one miss and on average $\lambda T$ hits, and the fraction of questions that must leave the resolver is

$$
\frac{1}{1+\lambda T}
$$

With one question every 10 seconds and a TTL of 300 seconds, $\lambda T = 30$ and the fraction is $1/31 \approx 3.2\%$. For $T = 0$ it is 1, as it should be, and for a name that is hardly ever requested ($\lambda T \ll 1$) caching does almost nothing.

## The price: stale answers

A cache does not learn that the original has changed. If the laboratory's machine gets a new address, a resolver that stored the old record a moment before may repeat it for a whole TTL. A long TTL means little traffic and slow changes; a short one means the opposite. Administrators who plan a move first lower the TTL, wait at least as long as the *old* TTL, so that copies with the long lifetime have expired, and then change the address. Afterwards they raise the TTL again.

"The change is propagating" is a misleading expression. Nothing is being sent out; old copies are expiring, each at its own time. The absence of a name is cached as well, for a limited time, so a name requested just before its creation may seem not to exist for some minutes or even hours.

## Common mistakes

Names are resolved from the right. In `uni.example.attacker.test` the owner is `attacker.test`, whatever the beginning suggests, and fraudulent messages exploit readers who look only at the left.

The dots of a name have nothing to do with the dots of an IPv4 address. Addresses put the most general part first, names put it last, and `lab.physics.uni.example` need not be in the same network as `mail.uni.example`.

The relation between names and addresses is not one to one. One name may have several addresses, to share load among machines, and many names may lead to one address.

Traditional DNS replies are neither encrypted nor signed. A forged reply that reaches the resolver first can be cached and mislead all its users. An extension, DNSSEC, adds digital signatures that let a resolver detect this where they are used.

Finally, DNS does not carry the traffic. Once the application has the address, it opens its connection directly, for example with TCP. The next page follows the most common sequel, a browser that resolves a name and then speaks the Hypertext Transfer Protocol.
