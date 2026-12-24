---
id: neuroscience/higher-functions/memory-systems
title: "Memory systems"
summary: "Working, declarative and procedural memory, the role of the hippocampus, and the consolidation of memories over time."
prerequisites: [neuroscience/circuits-and-plasticity/synaptic-plasticity, neuroscience/nervous-system-organisation/limbic-system]
tags: [neuroscience, memory, hippocampus, amnesia, consolidation, working-memory, procedural-memory]
aliases: [sistemi di memoria, memoria dichiarativa e procedurale, consolidamento della memoria]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Classic and recent advances in understanding amnesia"
    author: "R. J. Allen"
    url: "https://doi.org/10.12688/f1000research.13737.1"
    license: "CC-BY-4.0"
    note: "What is lost and spared after medial temporal damage, temporally graded retrograde amnesia, causes, open debates on facts, recognition and working memory."
  - title: "Brain neural patterns and the memory function of sleep"
    author: "G. Girardeau, V. Lopes-dos-Santos"
    url: "https://doi.org/10.1126/science.abi8370"
    license: "CC-BY-4.0"
    note: "Hippocampal sharp-wave ripples, replay of waking activity in sleep, effect of disrupting ripples in rodents, coupling with cortical rhythms."
---
You can hold a telephone number in mind just long enough to dial it. You can recall your last birthday. You can ride a bicycle. We call all three *memory*, but they are different abilities. They last for different times, depend on different parts of the brain, and can be lost separately.

The clearest evidence comes from people in whom one kind of memory has failed while the others go on working. This page uses that evidence to sort memory into **systems**, and then asks how a memory changes as it gets older.

## The kinds of memory

**Working memory** holds a little information for seconds, ready for use, as when you carry a digit in mental arithmetic.

**Long-term memory** lasts from minutes to a lifetime. It divides in two.

- **Declarative memory** can be brought to mind and told. It includes **episodic memory**, for events you lived through, with their place and time, and **semantic memory**, for facts such as the capital of France.
- **Non-declarative memory** shows itself in what you do. It includes skills and habits (**procedural memory**), simple conditioning, and *priming*: something met recently is processed more easily, even if you do not remember meeting it.

![Left, a tree of memory: working memory, and long-term memory divided into declarative (episodic, semantic) and non-declarative (skills, conditioning, priming), marked as kept or lost in the patient H. M. Right, a model in which the hippocampal part of a memory falls over ten years while the cortical part rises](../../../figures/neuroscience/higher-functions/memory-systems.svg)

*Left: the main kinds of memory, and what one man could still acquire after the removal of his hippocampal region. Right: the consolidation model worked out below. The rates are invented; the shape is the point.*

## The man who could not add a memory

Henry Molaison, known in the literature as H. M., had severe epilepsy. In 1953, when he was 27, a surgeon removed the inner part of both of his temporal lobes. This included about half of the length of each hippocampus and nearly all of the neighbouring *entorhinal cortex*, the main gateway between the hippocampus and the rest of the cortex.

The operation left his intelligence above average. He could repeat a short list of digits. But once his attention moved on, what had just happened was gone. Two terms describe the loss.

- **Anterograde amnesia** is the inability to form new lasting memories after the damage.
- **Retrograde amnesia** is the loss of memories formed *before* it.

In amnesia of this kind, retrograde loss is often **graded**: recent memories suffer more than remote ones. The hippocampus, then, cannot be the one permanent store. Old memories must be able to live elsewhere.

H. M. also learned new motor skills. His performance improved with practice, though he did not recall having practised. Skill and recollection can come apart.

Similar amnesia can follow lack of oxygen, inflammation of the brain caused by the herpes simplex virus, head injury, and stroke. It can also follow damage to other stations of the [limbic system](../nervous-system-organisation/limbic-system.md) connected with the hippocampus.

## Where each kind depends on the brain

**Working memory** seems to be held largely as *activity*. In monkeys that must remember a cue for a few seconds, some neurons of the prefrontal cortex go on firing through the delay. Neurons that excite one another can keep such firing going. When the activity stops, the content fades unless it has been stored in another way. The amount is small: when rehearsal and grouping are prevented, young adults hold about $3$ to $5$ items. Whether these are fixed "slots" or a shared resource, spread more thinly as items are added, is debated.

**Declarative memory** needs the hippocampus and the cortex around it, at least at first. An event is scattered over the cortex: what was seen in one area, what was heard in another. The usual view is that the hippocampus quickly stores a pattern that *binds* these pieces, so that a part of the event can bring back the whole. Lasting changes at its synapses, described in [Synaptic plasticity](../circuits-and-plasticity/synaptic-plasticity.md), are the leading candidate for the storage step.

**Procedural memory** can be acquired without a working hippocampus. The basal ganglia, the cerebellum and the motor areas of the cortex take a large part in it. It is usually built slowly, through repetition.

## Consolidation: a memory on the move

**Consolidation** is the stabilisation of a memory after learning. At single synapses it takes hours and needs new proteins. **Systems consolidation** is slower. Over weeks to years, recall comes to depend less on the hippocampus and more on connections within the cortex.

Why keep two stores? If the cortex changed quickly with each new event, new learning would overwrite old knowledge. A fast store that records first, and a slow one that is taught gradually, avoid the conflict.

Part of the teaching seems to occur in sleep. In rodents, groups of hippocampal cells that were active together while the animal explored become active again during non-REM sleep, in short bursts called **sharp-wave ripples**. Interrupting the ripples after training weakened later spatial memory. The ripples also tend to coincide with rhythms of the cortex, which would suit a dialogue between the two.

## Worked example: why recent memories are the fragile ones

Let a memory have strength $H$ in the hippocampus and $C$ in the cortex. At the moment of learning, $H = 1$ and $C = 0$. Suppose that the hippocampal trace fades at a rate $a$ and teaches the cortex at a rate $c$, and that the cortical trace fades slowly at a rate $b$:

$$
\frac{\dd H}{\dd t} = -aH, \qquad \frac{\dd C}{\dd t} = cH - bC .
$$

The first equation gives $H = e^{-at}$. Insert this in the second and try $C = A\,(e^{-bt} - e^{-at})$, which starts at zero. The terms in $e^{-bt}$ cancel, and those in $e^{-at}$ require $A(a - b) = c$, so

$$
C = \frac{c}{a-b}\left(e^{-bt} - e^{-at}\right).
$$

Take $a = 0.5$, $c = 0.35$ and $b = 0.01$ per year, values chosen only for illustration. Now remove the hippocampus. A memory of age $t$ keeps the fraction $C/(H+C)$ of its strength.

| Age of the memory | $H$ | $C$ | Fraction kept |
|---|---|---|---|
| half a year | $0.779$ | $0.154$ | $17\%$ |
| $1$ year | $0.607$ | $0.274$ | $31\%$ |
| $2$ years | $0.368$ | $0.437$ | $54\%$ |
| $10$ years | $0.007$ | $0.641$ | $99\%$ |

This is graded retrograde amnesia. The same model gives the anterograde kind: with no $H$ there is nothing to teach the cortex, and $C$ stays at zero.

**A check from experiment.** Rats learned to fear a place where they had received a shock. Damage to the hippocampus one day later abolished the memory. After damage $28$ days later, clear fear of the place remained. The time scale is far shorter than in the table, but the order is the same.

**Limiting case.** If $c = 0$ the cortex never learns, and a hippocampal lesion would erase old and new memories alike. A gradient is therefore evidence for transfer, provided that old and recent memories were equally strong and equally well tested, which is hard to ensure in people.

## Misconceptions and limits

- **"Short-term memory means what happened today."** In this field it means seconds. What you did this morning is already long-term memory. A person with amnesia may hold a conversation well and forget it entirely afterwards.
- **"The hippocampus is where memories are stored."** It is essential for making new declarative memories and for recalling recent ones. The content is thought to be spread over the cortex.
- **"The transfer is a settled fact."** The cortex is involved from the start, not only at the end. Some studies find the hippocampus active or necessary even for old, detailed episodes. One influential view is that it stays necessary for vivid episodes while facts become independent of it.
- **"Amnesia wipes out all declarative learning."** H. M. did pick up a few facts after his operation, and some people whose hippocampus was damaged in childhood acquire a good store of knowledge. How much can be learned this way is debated.
- **"Each task uses one system."** Most real tasks use several. Learning to drive starts with rules you can recite and ends with habits you cannot easily describe.
- H. M. was one person, and his lesion went beyond the hippocampus. Conclusions rest on many patients and on experiments in animals.

## Place in the wiki

This page joins the anatomy of the [limbic system](../nervous-system-organisation/limbic-system.md) to the changes at connections of [Synaptic plasticity](../circuits-and-plasticity/synaptic-plasticity.md). *Associative learning* studies conditioning in detail, *Basal ganglia* the circuits of habit, and *Sleep stages and their regulation* the nights in which replay occurs. In *Alzheimer's disease* the entorhinal cortex and the hippocampus are affected early, which is why recent events are often the first to be lost.
