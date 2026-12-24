---
id: software-engineering/designing-software/software-architecture
title: Software architecture
summary: "The large decisions that are costly to change: layers, services and events, with their effect on change, delay and availability."
prerequisites: [software-engineering/designing-software/modularity-and-abstraction, software-engineering/designing-software/software-requirements]
tags: [software-architecture, software-design, distributed-systems]
aliases: [architettura del software, architettura dei sistemi software]
references:
  - title: "The System Design Primer: availability patterns, application layer, asynchronism"
    author: Donne Martin
    url: https://github.com/donnemartin/system-design-primer/blob/master/README.md
    license: CC-BY-4.0
    note: Checked the product rule for availability in sequence, the description of microservices and their costs, message queues and duplicate delivery.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some design decisions can be reversed in an afternoon, such as the name of a function or the choice of a sorting routine. Others spread through everything built after them: whether the system is one program or twenty, where the data live, whether parts wait for each other. Software architecture is concerned with this second kind. It is the structure of a system in the large, and its purpose is to meet the requirements on quality, such as speed, availability and ease of change, that no single module can provide alone.

## Components, connections and qualities

An **architecture** describes the main components of a system, the responsibility of each, how they communicate, and the rules that new code must follow. The components may be modules of one program or programs on different machines. The principles of [modularity](modularity-and-abstraction.md) still hold: each component should hide its decisions behind an interface.

Functional requirements rarely decide the structure, since almost any structure can compute the right answer. [Quality requirements](software-requirements.md) do. "Take orders while the mail server is down" excludes designs in which an order waits for the mail server. The choice is nearly always a trade-off, because a structure that helps one quality tends to cost another.

## Layers

In a **layered architecture** the components are ordered, and each may use only those below it. A common division of a business application is presentation (screens or web requests), domain logic (the rules of the business) and storage. The strict form allows calls only to the next layer down; the relaxed form allows calls to any lower one.

The rule has a precise effect. Because dependencies run downwards, they contain no cycle, so the lowest layer can be understood and tested without the others, then the next one, and so on upwards. A change that leaves a layer's interface intact stops at that layer. In the strict form, even a change of interface directly concerns the layer above alone.

The cost appears when a feature crosses all layers. Adding a customer's telephone number touches the screen, the rules and the storage. Layers separate technical concerns, so they help when a technology changes, and less when a business feature does.

## One deployment or many services

A **monolith** is a system built and deployed as one unit. It may be well divided into modules inside, and calls between them are ordinary function calls, fast and with no network to fail. A database transaction can cover several modules if they share a database.

A **service-oriented** design divides the system into programs that are deployed separately and communicate over a network. When each is small and serves one business purpose, they are called microservices. Teams can release their services independently, each service can be given as many machines as its own load requires, and a fault may be contained in one process. In exchange, each call can be slow, be lost or succeed without the caller learning of it; a transaction over several services needs special protocols; and there are many programs to deploy and observe instead of one.

If the boundaries are drawn badly, so that each feature requires changes to several services at once, the system has the costs of both designs. Since boundaries are easier to move inside one program, starting with a well-divided monolith is often reasonable for a small team.

## Calls or events

Components can cooperate in two ways. With a **synchronous call**, the caller waits for the answer. With an **event**, a component records that something happened, for example "order 17 placed", in a message queue or log; interested components read it when they can. The producer does not wait for them, nor need it know which they are, as in the observer [design pattern](design-patterns.md).

## A worked example: placing an order

Take an invented shop. Placing an order needs 10 ms of its own work, 80 ms for payment, 30 ms to update the stock and 120 ms to hand a message to the mail server. Suppose each of these four components is available 99.9% of the time, and that failures are independent.

**Design A** calls everything in turn. The customer waits

$$
10 + 80 + 30 + 120 = 240\ \text{ms}.
$$

The order succeeds only if all four components work, so its availability is the product

$$
0.999^4 \approx 0.99601 .
$$

**Design B** calls the payment and then places an event in a queue, which takes 5 ms; stock and mail read the event later. The customer waits $10 + 80 + 5 = 95$ ms. Three components must work: the order program, the payment and the queue. If the queue too is available 99.9% of the time, the result is

$$
0.999^3 \approx 0.99700 .
$$

A month of 30 days has 43,200 minutes, so the expected time during which orders fail is $43{,}200 \times 0.003994 \approx 173$ minutes for A and $43{,}200 \times 0.002997 \approx 129$ minutes for B.

![Timeline of one order in both designs: with calls in turn the customer waits 240 ms for payment, stock and mail, and with a queue the answer comes after 95 ms while stock and mail finish later.](../../../figures/software-engineering/designing-software/architecture-calls-and-events.svg)

The queue has not made the work disappear. In the figure stock and mail still take 30 and 120 ms, only after the answer. That is also where the price is found. If one copy of a book is left and two customers order it before the stock program has read the first event, both orders are accepted. The shop must then apologise and refund one, or reserve the stock synchronously and give up part of the gain: with stock back in the chain the wait is 125 ms and the availability is again $0.999^4$.

Delivery needs care too. Many queues may deliver a message twice, for instance when a reader crashes after acting on it and before confirming it. The stock program should therefore remember which order numbers it has handled, so that a repeated event has no further effect.

**A check on the model.** With $n$ components in the chain, each with availability $a$, the result is $a^n$. For $n = 1$ it is $a$, and as $n$ grows with $a < 1$ it tends to zero: with 100 components at 99.9%, $0.999^{100} \approx 0.905$. The formula assumes independence. If all components run in one machine room and fail together when the power does, the chain is as available as that room, which can be better than the product suggests.

## Recording and testing decisions

Because these decisions last, their reasons should be written down when they are made. A short **decision record** states the situation, the option chosen, the alternatives rejected and the consequences accepted. A later reader can then see whether the reasons still hold, instead of either obeying or overturning a choice blindly.

An architecture can also be examined before it is built. Take a concrete scenario, "the mail server is down for an hour" or "we change payment provider", and follow it through the diagram: which components are touched, and what does the customer see? In design A the first scenario stops all orders. In design B the messages wait in the queue, provided that it has room for an hour of orders.

## Common mistakes

A drawing of boxes is not yet an architecture, since it is the rules about who may call whom, and the reasons, that guide later work. Rules that no tool or review enforces tend to erode, one convenient exception at a time. Copying the structure of a very large company brings its costs without its problems. Events should not be used where the caller needs the answer in order to continue: the order cannot be confirmed before the payment is known. And two services that write to the same database tables are coupled through them, however separate they look.

The connections between components are interfaces that other teams depend on, and [designing programming interfaces](interface-design-for-programs.md) explains how to shape them and change them safely.
