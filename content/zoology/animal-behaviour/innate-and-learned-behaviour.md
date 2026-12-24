---
id: zoology/animal-behaviour/innate-and-learned-behaviour
title: "Innate and learned behaviour"
summary: "Reflexes, fixed action patterns, imprinting, conditioning and social learning, and why the two categories overlap."
prerequisites: [zoology/animal-behaviour/proximate-and-ultimate-causes-of-behaviour]
tags: [zoology, animal-behaviour, ethology, learning, instinct]
aliases: [comportamento innato e appreso, istinto e apprendimento]
references:
  - title: "Biology 2e, Behavioral Biology: Proximate and Ultimate Causes of Behavior"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66699/index.cnxml"
    license: "CC-BY-4.0"
    note: "Reflexes, kinesis and taxis, fixed action patterns, habituation, imprinting, classical and operant conditioning, Blodgett's rats and Tolman's cognitive map."
  - title: "Associative Mechanisms Allow for Social Learning and Cultural Transmission of String Pulling in an Insect"
    author: "S. Alem, C. J. Perry, X. Zhu, O. J. Loukola, T. Ingraham, E. Søvik, L. Chittka"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC5049772/"
    license: "CC-BY-4.0"
    note: "Abstract: few bumblebees innovate, most learn stepwise or by watching a trained bee; the skill spreads through a colony without insight."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A newly hatched duckling can walk, but it must find out whom to follow. A rat needs no lessons to salivate, but it can learn that a sound announces food. Some behaviour appears in working order the first time it is needed; some is built or changed by what happens to the individual. It is tempting to sort all behaviour into these two boxes. Most real behaviour has something of both.

## What the two words mean

**Innate behaviour** develops reliably in normal members of a species (or of one sex or age) without previous experience of the situation in which it is used. **Learned behaviour** has changed as a result of the individual's experience, and the change lasts for some time.

Both belong to the question of *development* among the [four questions about behaviour](proximate-and-ultimate-causes-of-behaviour.md). Two clarifications avoid most confusion:

- *Innate* does not mean "made by genes alone". Every behaviour needs a body and a nervous system that grew in some environment. It means that a particular experience is not needed.
- *Learned* does not mean "free of genes". The ability to learn, and what is learned easily, are inherited and have evolved.

The classic test is the **deprivation experiment**: raise an animal without a specific experience and see whether the behaviour still appears. The result concerns only the experience withheld.

## Behaviour that needs no lesson

**Reflexes** are rapid, involuntary responses to a stimulus through a short nervous pathway, such as pulling a limb away from something hot.

**Kineses and taxes** are simple rules of movement. In a *kinesis* the stimulus changes the speed or the rate of turning, not the direction. Woodlice move faster where conditions are unfavourable, and so spend less time there, without heading anywhere in particular. In a *taxis* the movement is directed, towards the stimulus or away from it.

**Fixed action patterns** are longer sequences that, once released, tend to run to completion even if the stimulus disappears. The feature that releases them is called a **sign stimulus**. For a breeding male three-spined stickleback (*Gasterosteus aculeatus*) it is a red lower half: crude models that do not look like a fish are attacked if they are red below. "Fixed" is too strong if taken literally. The sequences vary between individuals, depend on motivation and can improve with practice, so many authors prefer *modal action pattern*.

## Learning, from simple to social

**Habituation** is a decline in the response to a repeated stimulus that has no consequence. Prairie dogs stop giving alarm calls at human footsteps, but still call at predators. This specificity shows that the change is not mere fatigue or a blunted sense.

**Imprinting** is fast learning limited to a **sensitive period**, often early in life. Ducklings form a bond with the first suitable moving object they meet, normally the mother, but a person can take her place. The tendency to follow and the period in which the bond forms need no teaching; the identity of the object is learned.

**Classical conditioning** links two stimuli. Food makes a dog salivate: it is an *unconditioned* stimulus. A bell at first does not. If the bell regularly comes just before food, it becomes a *conditioned* stimulus and produces salivation by itself.

**Operant conditioning** links an action to its consequence. A rat that presses a lever by chance and receives food presses more often. *Reinforcement* makes an action more frequent and *punishment* makes it less frequent. "Positive" and "negative" say only whether something is added or removed: negative reinforcement is relief from something unpleasant, not punishment.

**Latent learning** goes beyond reward. In a classic study, rats explored a maze for some days without food at the end and seemed to learn little. Once food was provided they quickly caught up with rats that had been fed from the start. They had learned the layout, but had not shown it. *Performance* is not the same as *learning*.

**Social learning** is learning influenced by observing, or interacting with, another animal or its products. In one study a few bumblebees worked out by themselves how to pull a string to reach a reward, while many learned after watching a trained bee. The skill then spread through the colony and could outlast the first bees that knew it. The authors explained this by simple associations plus trial and error. Social transmission, therefore, is not proof of imitation or of insight.

## A quantitative model of conditioning

Conditioning is often described by a rule based on *surprise*. Let $V$ be the strength of the association and $\lambda$ the value that the outcome can support ($1$ with food, $0$ without). After each trial $V$ moves a fraction $\alpha$ of the way towards $\lambda$:

$$
V_{t+1} = V_t + \alpha\,(\lambda - V_t) .
$$

Subtract both sides from $\lambda$: $\lambda - V_{t+1} = (1-\alpha)(\lambda - V_t)$. The gap shrinks by the same factor each time, so starting from $V_0 = 0$,

$$
V_t = \lambda\left[1 - (1-\alpha)^t\right] .
$$

With $\alpha = 0.25$ and $\lambda = 1$ the strength is $0.25$ after one trial, $0.76$ after five and $0.94$ after ten. If the bell then rings without food, $\lambda = 0$ and $V$ is multiplied by $0.75$ per trial: after ten such trials it is $0.94 \times 0.75^{10} = 0.05$. This decline is **extinction**.

**Limiting cases.** With $\alpha = 1$ one trial is enough, and learning in a single pairing does occur. With $\alpha = 0$ nothing is learned. **Where the model fails.** An extinguished response often returns after a pause, although no new pairing has taken place. Extinction must therefore be, at least in part, new learning that masks the old, not erasure as the single number $V$ suggests.

![Left: associative strength over 20 trials. Filled dots: with bell and food it rises quickly at first, then more slowly, and reaches 0.94 at trial 10. Open dots: with the bell alone it falls to 0.05 by trial 20. Right: the curve p equals 1 minus 3 over N separates the conditions in which a fixed response does better, above and to the left, from those in which learning does better, below. Points A (5 occasions) and B (30 occasions) are the two cases of the worked example, both with p equal to 0.7.](../../../figures/zoology/animal-behaviour/conditioning-curve-and-when-learning-pays.svg)

## Worked example: when does learning pay?

Why has selection not made everything innate, or everything learned? Consider a deliberately simple model with invented numbers. An animal meets a situation $N$ times in its life. A fixed response is right with probability $p$, the chance that the present environment matches that of its ancestors. A learner makes $n$ errors and is right afterwards. The expected fractions of correct responses are $p$ for the fixed response and $(N-n)/N$ for the learner, so learning does better if

$$
1 - \frac{n}{N} > p .
$$

Take $p = 0.7$ and $n = 3$.

- **A: $N = 5$.** The learner succeeds in $2/5 = 0.40$ of cases, less than $0.7$. The fixed response wins.
- **B: $N = 30$.** The learner succeeds in $27/30 = 0.90$ of cases. Learning wins.

The boundary is at $N = n/(1-p) = 10$. As $p \to 1$, in a perfectly stable world, it goes to infinity, and learning never repays its errors. If one error is fatal, as when a predator strikes, counting errors equally is wrong, and the advantage of a response that works the first time is greater still. The prediction fits the general pattern: escape responses often work without practice, while the location of food, which changes, is usually learned.

## Why the categories overlap

- **Innate starting points, learned completion.** Many young songbirds must hear an adult to develop normal song, yet a bird reared alone still sings something typical of its species.
- **Prepared learning.** Associations are not all equally easy. Rats readily link a *taste* with later illness, but link a light or a sound with illness much less easily.
- **Learning at a set time.** Imprinting has an inherited timetable and a learned content.

A better question than "innate or learned?" is: *which experiences, at which age, change this behaviour, and by how much?* Differences between individuals can be divided statistically into genetic and environmental parts, but the behaviour of one individual cannot, just as the area of a rectangle cannot be divided into a part due to width and a part due to height.

## Common mistakes and limits

- **"Present at birth" and "innate" are the same.** Flight or courtship may appear late, after maturation, with little learning; and some animals learn before hatching or birth.
- **"Insects are all instinct, mammals all learning."** Bumblebees learn from each other; mammals have reflexes.
- **"Instinct cannot be wrong."** A fixed response fails when conditions change, as when a stickleback attacks a red model.
- **"Clever result, clever mechanism."** Simple explanations should be tested before insight is inferred.

## Connections

This page develops the question of development from [proximate and ultimate causes of behaviour](proximate-and-ultimate-causes-of-behaviour.md). The comparison of costs and benefits returns in *optimal foraging*. *Animal communication* depends on signals that range from innate to learned, and *animal migration* combines inherited directions with experience of the route. *Synaptic plasticity* describes changes between neurons that underlie many forms of learning.
