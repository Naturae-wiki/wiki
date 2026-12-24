---
id: software-engineering/building-software/continuous-integration-and-delivery
title: Continuous integration and delivery
summary: Merging often, testing every change automatically and releasing in small steps.
prerequisites: [software-engineering/building-software/version-control, software-engineering/building-software/software-testing]
tags: [software-engineering, automation, testing]
aliases: [integrazione continua, distribuzione continua, CI/CD]
references:
  - title: "Continuous integration"
    author: The Turing Way Community
    url: https://github.com/the-turing-way/the-turing-way/blob/main/book/website/reproducible-research/ci.md
    license: CC-BY-4.0
    note: Checked the definition of continuous integration and its aim of finding conflicts and bugs early.
  - title: "Best Practices and Recommendations"
    author: The Turing Way Community
    url: https://github.com/the-turing-way/the-turing-way/blob/main/book/website/reproducible-research/ci/ci-practices.md
    license: CC-BY-4.0
    note: Checked small changes, trunk-based development, fast and parallel test stages, and building the artefact once.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two people who work apart for a month and then join their code discover all their disagreements on the same day. If they had joined it every afternoon, each disagreement would have been small and fresh in mind. **Continuous integration** turns this into a rule: everyone merges into one shared line of development often, typically at least daily, and a machine builds and tests each change. **Continuous delivery** extends the rule to the release: every version that passes is kept ready to be put into use, so that releasing becomes a routine decision and not an event.

## Why a clean merge is not enough

[Version control](version-control.md) reports a conflict when two branches edit the same or neighbouring lines. It compares text and does not know what the program means. Suppose the shared version contains a function that takes a percentage:

```python
def discounted(price, percent):
    return price * (100 - percent) / 100

print(discounted(80, 25))
```

```output
60.0
```

Anna changes the parameter to a fraction and updates every call that exists on her branch. Meanwhile Bruno, on his branch, adds a new call `discounted(80, 25)` in another file. Both branches pass all their tests. The two edits touch different files, so they merge without any conflict, and the merged program is wrong:

```python
def discounted(price, fraction):
    return price * (1 - fraction)

print(discounted(80, 25))
```

```output
-1920
```

This is a **semantic conflict**. Only a check of the merged result can reveal it, here a test of Bruno's new feature run on the combined code. Testing each branch separately is therefore not a substitute for integration. A careful set-up tests the change as it will look after merging, and if several changes are waiting, a **merge queue** tests each one together with those ahead of it.

## Why often

With $n$ branches open at once there are $n(n-1)/2$ pairs that may disagree: 1 for two branches, 10 for five and 45 for ten. Branches that live longer hold larger changes, and so more ways for each pair to clash. Merging early keeps both the number and the size small.

There is a second gain, in finding the cause. Suppose each change breaks something with probability $p$, independently. A batch of $k$ changes is entirely sound with probability $(1-p)^k$. For $p = 0.02$ and $k = 20$ this is $0.98^{20} \approx 0.67$, so about one batch in three is broken, and then there are 20 suspects, to be separated by [bisection](debugging.md). When each change is tested by itself, a failure has one suspect, and its author still remembers it. The number of defects made is the same. What falls is the time between making one and learning of it.

Large features need not wait on a long branch. Unfinished work can be merged behind a **feature flag**, a setting that keeps the new code switched off. The code is integrated and compiled every day while users see nothing. Flags must be removed when they have served, since $m$ independent flags allow $2^m$ configurations and few of these are ever tested.

## The pipeline

The automatic sequence of steps is called a **pipeline**. A change that fails at any required step goes no further. A typical order is: build the program, run style checks and unit tests, run integration tests, install the result in a **staging** environment that resembles the real one, and test it there. Cheap checks that often fail come first, so that most faulty changes are rejected within minutes.

Steps that do not need each other's results can run in parallel. The pipeline is then a graph of dependencies without cycles, and with enough machines its duration is the length of the longest path, not the sum of the steps. Take invented durations in minutes: build 2; style check 1 and unit tests 3, both after the build; integration tests 6, after the unit tests; staging 3, after the integration tests and the style check. The total work is $2 + 1 + 3 + 6 + 3 = 15$ minutes. The longest path is build, unit, integration, staging: $2 + 3 + 6 + 3 = 14$ minutes.

Making the style check faster would gain nothing, since it is not on that path. Splitting the integration tests into three equal groups on three machines turns 6 minutes into 2 and the total into $2 + 3 + 2 + 3 = 10$. The work is still 15 machine-minutes, ignoring the cost of starting the extra machines.

![Timing of the pipeline of the example. Above, with one integration job, the last step ends at 14 minutes; below, with the integration tests split over three machines, it ends at 10. Steps on the longest path have thick borders; the style check finishes early in both cases and does not affect the end.](../../../figures/software-engineering/building-software/pipeline-timing.svg)

Two rules make the result trustworthy. The program is **built once**, and the same artefact moves through all later stages; if production received a fresh build, a different compiler or library version could make it differ from what was tested. And the environment is described in files under version control, so that a pass does not depend on something installed by hand on one machine.

## From integration to release

Delivery and deployment are easily confused, partly because both are abbreviated CD. In continuous **delivery** each passing version could be released, and a person decides when. In continuous **deployment** that decision is automatic too, and each passing version goes to users. The second suits a web service; it is less suitable where a release needs certification or where users must install it themselves.

Since no test suite is complete, a cautious release limits the damage of what was missed. In a **canary release** the new version first serves a small part of the traffic. With 5 per cent of 10,000 users, a fault that affects everyone who gets the new version reaches 500 people and not 10,000. If error rates rise, traffic returns to the old version. A small canary also has a limit: a fault that strikes one user in 10,000 will probably not appear among 500, since the chance of at least one case is about $1 - 0.9999^{500} \approx 0.05$.

Returning to the old program is easy only if the data still suit it. A database column that has been removed does not come back with the old code. Such changes are therefore made in compatible steps: add the new column, write to both, move the readers, and remove the old one in a later release.

## Flaky tests and other mistakes

A **flaky** test sometimes fails although nothing is wrong. Rates that look harmless add up. If 500 tests each fail falsely once in 1,000 runs, independently, all pass with probability $0.999^{500} \approx 0.61$, so about 39 per cent of the runs on correct code are red. People learn to press "run again" and soon do so for real failures. Repairing or removing such tests has priority over adding new ones.

A broken shared version blocks everyone, because new changes cannot be judged against it. The usual remedy is to withdraw the offending change at once and look for the cause afterwards. A slow pipeline is harmful as well: people avoid waiting by merging less often and in larger pieces, which is the habit the practice was meant to end.

Buying a service that runs tests is not yet continuous integration if branches live for weeks. Nor does a green result mean "correct": it means that these [tests](software-testing.md) passed, and it is worth no more than they are. Finally, the pipeline holds the passwords and keys needed to publish software, so it needs the same protection as the production system, with each step given only the rights it uses.
