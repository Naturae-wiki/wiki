---
id: software-engineering/designing-software/software-requirements
title: Software requirements
summary: Finding out and writing down what a system must do, and how well, before and while building it, in statements that can be checked.
prerequisites: []
tags: [requirements, software-design, specification]
aliases: [requisiti software, ingegneria dei requisiti, requirements engineering]
references:
  - title: "Computer Networks: A Systems Approach, section 1.2, Requirements"
    author: Larry Peterson, Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/foundation/requirements.rst
    license: CC-BY-4.0
    note: Checked that different stakeholders of one system (programmer, operator, designer) list different requirements.
  - title: "The System Design Primer, Availability in numbers"
    author: Donne Martin
    url: https://github.com/donnemartin/system-design-primer/blob/master/README.md
    license: CC-BY-4.0
    note: Checked the meaning of 99.9% availability as permitted downtime.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A program can be free of crashes, fast and well tested, and still be the wrong program. Before asking whether software works, someone has to say what working means. Requirements are that statement: what the people affected by a system need it to do, how well, and within which limits. The difficulty is seldom the writing. People leave out what seems obvious to them, different people want incompatible things, and some needs become visible only when a first version is in use.

## What a requirement states

A **requirement** is a condition that the system must meet to satisfy a need or an obligation. A **stakeholder** is a person or body with an interest in the outcome: users, but also those who pay, operate, maintain or regulate the system. They see different sides of it. For a computer network, the programmer of an application asks for messages delivered correctly and in time, the operator asks for faults that are easy to isolate, and the designer asks for efficient and fair use of resources. A list drawn up with one group will miss the needs of the others.

Requirements are commonly sorted into three kinds. A **functional requirement** describes behaviour: given this input or event, the system does that. A **quality requirement**, also called non-functional, says how well: speed, availability, security, ease of use. A **constraint** limits the solution itself, for example a law on personal data or a machine that must be used. The border is not sharp. "Only staff can see a member's address" is a security quality, but it is met through functions such as signing in.

A requirement should say what is needed and leave open how it is met. "Store members in a table indexed by surname" is a design decision; the need behind it may be "staff can find a member by surname within two seconds".

## From wish to checkable statement

A requirement is useful when two people who read it would agree on whether a given system meets it. "Search must be fast" fails that test. A checkable version names the situation, the quantity and the limit: "With 50 people searching at the same time, at least 95% of searches show results within 2 seconds."

Suppose a trial of 20 searches gives, in seconds, eighteen times below 1.6, one of 1.9 and one of 4.0. Then 19 of 20 are within the limit, which is exactly 95%, and the trial meets the requirement. The average alone would not have told us, and a requirement on the maximum would have failed. With only 20 searches the result is also weak evidence about future ones, so a serious statement fixes the size of the trial as well.

Availability shows how much a figure can hide. "Available 99.9% of the time" over a month of 30 days permits

$$
0.001 \times 30 \times 24 \times 60 = 43.2
$$

minutes of interruption. Whether those may be one block on a Monday morning, and whether planned maintenance counts, must be written down too.

## A worked example: finding gaps and conflicts

A library wants members to renew loans online. Three members of staff are interviewed, and each states a rule:

1. A reserved book cannot be renewed.
2. A loan that is not overdue and has been renewed fewer than twice can be renewed.
3. An overdue loan cannot be renewed.

Each rule is reasonable, and a reader may find nothing wrong with the list. To test it, note that three yes-or-no conditions matter: reserved, overdue, and limit reached (already renewed twice). They give $2^3 = 8$ cases, few enough to examine all of them. For each case, collect the verdicts of the rules that apply.

```python
from itertools import product

def verdicts(reserved, overdue, limit):
    found = set()
    if reserved:
        found.add("refuse")
    if not overdue and not limit:
        found.add("allow")
    if overdue:
        found.add("refuse")
    return found

for case in product([False, True], repeat=3):
    v = verdicts(*case)
    if len(v) != 1:
        names = [n for n, on in zip(["reserved", "overdue", "limit"], case) if on]
        print(names, "conflict" if v else "gap")
```
```output
['limit'] gap
['reserved'] conflict
```

The figure shows the full table. When the limit is reached on a book that is neither reserved nor overdue, no rule applies: probably everyone assumed refusal, but nobody said it. When a book is reserved, not overdue and below the limit, rule 1 refuses and rule 2 allows. Programmers who met these cases in the code would have had to guess, and two of them might have guessed differently.

![The eight combinations of the three conditions with the rules that apply to each: six cases receive one verdict, one case has no rule, marked as a gap, and one case has two opposite verdicts, marked as a conflict.](../../../figures/software-engineering/designing-software/requirements-decision-table.svg)

The table finds the problems but does not solve them; the library must decide. If it answers that reservations take priority and that the limit is firm, rule 2 becomes "a loan that is not reserved, not overdue and below the limit can be renewed", and a fourth rule refuses renewal when the limit is reached. Now the one case with no condition true is allowed by rule 2, and each of the other seven is covered by at least one refusing rule and by no allowing one. Every case has exactly one verdict.

This method, a **decision table**, checks completeness and consistency relative to the conditions listed. It cannot reveal a condition nobody thought of, such as a member whose card has expired.

## The activities, and why they repeat

Work on requirements is usually described as four activities. **Elicitation** finds needs, through interviews, observation of the present work, study of documents and prototypes. **Analysis** looks for gaps, conflicts and priorities, as above. **Specification** writes the result down, as numbered statements, short stories told from a user's side, or step-by-step scenarios. **Validation** returns to the stakeholders and asks whether this is what they need.

They seldom run once in that order. A prototype provokes new wishes, and a cost estimate changes priorities. How much to settle in advance depends on the price of being wrong: a web page for a small group can start from a page of notes and be corrected weekly, while the control software of a medical device needs a detailed and reviewed specification before use.

Because statements change, it helps to give each one an identifier and to record where it came from and which tests check it. This **traceability** answers two questions quickly: what is affected if this requirement changes, and why does this piece of code exist?

## Assumptions about the world

Software acts on the world only through its inputs and outputs, so many needs are met by the program together with facts about its surroundings. "The member is told when a reserved book arrives" is met by sending a message only if the recorded address is right and the member reads messages. Writing such assumptions beside the requirement shows what must be checked by other means. If the assumption is false, a program that does exactly what was specified still fails the member.

## Common mistakes

Vague words such as "user-friendly", "secure" or "as soon as possible" put off a disagreement instead of settling it. Combining several demands in one sentence makes it unclear whether a system that meets half of them passes. Recording solutions as needs closes off better designs. Treating all requirements as equally important leaves no guide when time runs out. Finally, agreement on a document is not proof that the document is right: validation asks whether the need was understood, while [software testing](../building-software/software-testing.md) can show violations of what was written.

Quality requirements in particular shape the large structure of a system, which is the subject of [software architecture](software-architecture.md).
