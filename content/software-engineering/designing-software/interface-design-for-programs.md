---
id: software-engineering/designing-software/interface-design-for-programs
title: Designing programming interfaces
summary: Making functions and web services easy to use right and hard to use wrong, safe to call again after a failure, and possible to change without breaking their users.
prerequisites: [software-engineering/designing-software/modularity-and-abstraction, computer-networks/internet-protocols/hypertext-transfer-protocol]
tags: [software-design, api, web-services]
aliases: [progettazione di API, interfacce di programmazione, API design]
references:
  - title: "The System Design Primer: Hypertext transfer protocol, Representational state transfer"
    author: Donne Martin
    url: https://github.com/donnemartin/system-design-primer/blob/master/README.md
    license: CC-BY-4.0
    note: Checked which HTTP methods are idempotent and the resource style of naming.
  - title: "Computer Networks: A Systems Approach, section 5.3, Remote Procedure Call"
    author: Larry Peterson, Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/e2e/rpc.rst
    license: CC-BY-4.0
    note: Checked at-most-once semantics and why idempotent procedures tolerate repeated requests.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An interface is written once and read by everyone who calls it. Its author knows the code behind it; its users know the name, perhaps a paragraph of documentation, and whatever the error messages tell them. They will guess, and a good interface is one in which the natural guess is right and a wrong one is caught early. When the users are other programs run by other people, a second demand appears: the interface must be able to change while they go on using it.

## The contract

An application programming interface, or **API**, is a contract. For each operation it states what the caller must supply (the preconditions), what is delivered in return (the postconditions), and what happens when something fails. The same three parts exist for a function in a library and for a web service. In the service, the caller also has to deal with a network that may lose the question or the answer.

Hidden behaviour that callers can observe tends to become part of the contract whether it was promised or not. If a function happens to return its results sorted, some caller will come to rely on it. It is wise to promise explicitly what is meant and to state what is not guaranteed.

## Hard to use wrong

Consider a function that moves money between accounts, called as `transfer(17, 42, 5)`. Nothing in the call shows which account pays, or whether 5 means five euros or five cents. If two numbers are exchanged, the program still runs. The version below removes these errors by its form.

```python
def transfer(*, source, target, amount_cents):
    """Move a positive number of cents from source to target."""
    if type(amount_cents) is not int or amount_cents <= 0:
        raise ValueError(f"amount_cents must be a positive integer, got {amount_cents!r}")
    if source == target:
        raise ValueError(f"source and target are both {source}")
    return {"from": source, "to": target, "cents": amount_cents}

print(transfer(source=17, target=42, amount_cents=500))
try:
    transfer(source=17, target=42, amount_cents=5.0)
except ValueError as e:
    print("ValueError:", e)
try:
    transfer(17, 42, 500)
except TypeError:
    print("TypeError: the arguments must be named")
```
```output
{'from': 17, 'to': 42, 'cents': 500}
ValueError: amount_cents must be a positive integer, got 5.0
TypeError: the arguments must be named
```

Three habits are at work. Names carry the meaning and the unit, and the star makes the caller write them. Errors are reported at the call that caused them, before anything has changed, with a message that contains the offending value. And the function refuses doubtful input instead of repairing it silently. Where the language has static types, giving accounts and amounts distinct types moves some of these checks to compile time.

Consistency does as much as any single choice. If one function takes `(source, target)`, its neighbours should use the same order and the same words.

## Web services as resources

Many web services name things by URLs and act on them with the methods of the [Hypertext Transfer Protocol](../../computer-networks/internet-protocols/hypertext-transfer-protocol.md): `GET /accounts/17` reads an account and `POST /transfers` creates a transfer. The benefit is that part of the contract is already known. A cache or a client library that has never seen this service still knows that `GET` is meant only to read, and that a status code from 400 to 499 reports a fault in the request, while one from 500 to 599 reports a failure of the server. Returning status 200 with an error described in the body throws this away.

The style suits data with clear identities. Actions that do not look like things need some imagination: a transfer is made into a resource of its own, which also gives it an address where its state can be read later.

## Safe to call again

Suppose a client sends `POST /transfers` for 500 cents and no reply arrives. Either the request was lost and nothing happened, or the reply was lost and the money has moved. The client cannot distinguish these cases by waiting. If it gives up, the transfer may be missing; if it repeats the request, the transfer may be made twice.

An operation is **idempotent** if performing it several times has the same effect on the state as performing it once. "Set the address to X" is idempotent, "add 500 cents" is not. The HTTP standard defines `GET`, `PUT` and `DELETE` as idempotent, but not `POST`. A client can repeat an idempotent request without this danger, as long as no other change has come in between.

To make the transfer repeatable, the client chooses a fresh random key for each intended transfer and sends the same key with every attempt. The server stores the key together with the reply.

```python
class Server:
    def __init__(self):
        self.balance = {17: 2000, 42: 0}
        self._replies = {}
    def post_transfer(self, key, source, target, cents):
        if key in self._replies:
            return self._replies[key]
        self.balance[source] -= cents
        self.balance[target] += cents
        reply = {"status": 201, "transfer": len(self._replies) + 1}
        self._replies[key] = reply
        return reply

server = Server()
server.post_transfer("k-81f3", 17, 42, 500)          # suppose this reply is lost
print(server.post_transfer("k-81f3", 17, 42, 500))   # the client tries again
print(server.balance)
```
```output
{'status': 201, 'transfer': 1}
{17: 1500, 42: 500}
```

Account 17 goes from 2000 to 1500, not to 1000. By induction the result holds for any number of attempts: the first to arrive makes the change and stores the key, and each later one finds the key and changes nothing. The argument needs two conditions that this toy meets because it handles one request at a time. The change and the storing of the key must happen together, in one transaction, or a crash between them brings the doubt back. And keys must be kept for longer than clients go on retrying.

![Messages between client and server: the first request moves 500 cents but its reply is lost, the second request carries the same key, and the server returns the stored reply while the balance stays at 1500.](../../../figures/software-engineering/designing-software/interface-retry-with-key.svg)

## Changing without breaking

A change is **backward compatible** if every caller that respected the old contract still works under the new one. This gives a simple rule: the new version must accept at least all that the old one accepted, and must return only what the old one was allowed to return.

| Change | Compatible? | Reason |
|---|---|---|
| New optional input, old behaviour as default | yes | old calls keep their meaning |
| New required input | no | old calls lack it |
| New field in a reply | if clients ignore unknown fields | the contract should say so from the start |
| Field removed or renamed in a reply | no | some client may read it |
| Accepted range widened | yes | old inputs remain valid |
| New status value in a reply | not in general | old clients have no case for it |

When an incompatible change is unavoidable, the usual path is to offer the new version beside the old, for example under `/v2/`, announce an end date, measure who still uses the old one, and remove it when they have moved. Inside one program the author can often change all callers at once, and none of this is needed. The effort is justified by callers one cannot reach.

## Common mistakes

A parameter that is a bare true or false leaves calls such as `export(data, True)` unreadable; a named argument or two functions are clearer. Returning a special value such as $-1$ for "not found" invites arithmetic on it. Returning an unlimited list works until the data grow, and adding pages afterwards breaks clients that expected everything, so lists that can grow should be paged from the first version. Exposing database columns as they are turns every change of storage into a change of interface, which is the leak that [modularity](modularity-and-abstraction.md) warns against.

A practical test costs little: write three programs that use the interface before implementing it. In a larger system these interfaces are the seams between components, whose arrangement is the subject of [software architecture](software-architecture.md).
