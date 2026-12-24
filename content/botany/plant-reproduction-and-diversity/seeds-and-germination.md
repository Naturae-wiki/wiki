---
id: botany/plant-reproduction-and-diversity/seeds-and-germination
title: "Seeds and germination"
summary: "The parts of a seed, dormancy and what breaks it, dispersal, and the first steps of the seedling."
prerequisites: [botany/plant-structure/flowers, botany/plant-physiology/plant-hormones]
tags: [seed, germination, dormancy, seed-dispersal, plant-reproduction]
aliases: ["seme", "germinazione", "dormienza"]
references:
  - title: "Biology 2e, Pollination and Fertilization"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66608/index.cnxml
    license: CC-BY-4.0
    note: "Seed parts, storage in monocots and eudicots, scutellum, aleurone, scarification, cold requirement, fruit and seed dispersal."
  - title: "Biology 2e, Plant Sensory Systems and Responses"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66601/index.cnxml
    license: CC-BY-4.0
    note: "Phytochrome Pr and Pfr, light requirement of lettuce seeds, abscisic acid and gibberellins in dormancy."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A seed is a young plant packed for a journey, with food and a protective cover, and with its growth suspended. Two things make it remarkable. It can survive conditions that would kill the seedling, and in many species it does not simply start growing when it gets wet: it responds to signals that a good time or place has been reached. This page describes the package, the brakes on growth and the moment when they are released.

## What a seed contains

A seed develops from a fertilised ovule, a structure introduced in [flowers](../plant-structure/flowers.md). In flowering plants it has three components of different origin:

- The **embryo**, diploid, grown from the zygote. Its axis carries the **radicle** (embryonic root) at one end and the **plumule** (embryonic shoot) at the other. The **hypocotyl** is the stretch between the radicle and the attachment of the **cotyledons**, the seed leaves; the **epicotyl** lies above that attachment.
- The **endosperm**, a food tissue, triploid in most species.
- The **seed coat** (testa), which develops from the ovule's integuments and is therefore tissue of the mother plant.

Food may be stored in different places. In a bean or pea the endosperm is consumed during development and its reserves pass into two thick cotyledons. In tomato, a eudicot too, endosperm remains in the mature seed. In a maize grain most of the food is in the endosperm; the single cotyledon, the **scutellum**, absorbs it and passes it to the rest of the embryo. The grain is strictly a fruit, because the ovary wall is fused to the seed coat.

![Left: schematic bean seed with one cotyledon removed, and maize grain; the bean stores food in its cotyledons, maize mainly in endosperm. Right: growth of an annual population in the model below, with the best result when a little under half of the seeds germinate each year.](../../../figures/botany/plant-reproduction-and-diversity/seed-parts-and-bet-hedging.svg)

## Quiescent or dormant?

A dry pea in a jar does not grow because it lacks water. It is **quiescent**: give it water, oxygen and a suitable temperature and it germinates. A **dormant** seed fails to germinate even when these conditions are met. The test is therefore experimental: sow living seeds in favourable conditions and see whether they start.

Dormancy has two broad causes, which can occur together. In **coat-imposed** dormancy the cover keeps out water or mechanically resists the radicle. In **embryo** or physiological dormancy the block is internal, and the balance of two [plant hormones](../plant-physiology/plant-hormones.md) is central: abscisic acid (ABA) maintains dormancy, gibberellins (GA) promote germination. What matters is the balance and the tissue's sensitivity, not one hormone's concentration alone.

## What breaks dormancy

- **Cold and moist conditions.** Many temperate species need weeks of cold before they respond to warmth. A mild day in autumn then does not trigger growth just before winter.
- **Light.** Small seeds such as those of many lettuce varieties contain little food, and a seedling starting deep in the soil would run out before reaching the surface. Red light converts the pigment phytochrome to its active form, Pfr, which promotes germination; far-red light reverses the effect. Light filtered by leaves is poor in red, so a light-requiring seed can also be held back under a canopy.
- **Damage to the coat**, or scarification: abrasion, microbial action or passage through an animal's gut can let water in.
- **Heat or smoke** from fire, in some plants of fire-prone regions.
- **Time.** Some seeds lose dormancy gradually while dry, a process called after-ripening.

These cues are not interchangeable, and a species may need a sequence of them.

## Why some seeds wait: a small calculation

Consider an annual plant in an unpredictable climate. Each year a fraction $g$ of its seeds germinates. In a good year every germinated seed yields $Y = 10$ new seeds; in a bad year it yields none. An ungerminated seed survives the year with probability $s = 0.9$. Good and bad years are equally likely. Seed numbers are multiplied in the two cases by

$$
\lambda_{\text{good}} = gY + (1-g)s, \qquad \lambda_{\text{bad}} = (1-g)s.
$$

Successive years multiply, so the long-run growth factor is the geometric mean, $\sqrt{\lambda_{\text{good}}\lambda_{\text{bad}}}$. Setting the derivative of its logarithm to zero gives

$$
\frac{Y-s}{gY+(1-g)s} = \frac{1}{1-g}
\quad\Rightarrow\quad
g^{*} = \frac{1}{2} - \frac{s}{2(Y-s)} = 0.45.
$$

At this value $\lambda_{\text{good}} = 5.0$ and $\lambda_{\text{bad}} = 0.49$, with geometric mean $1.57$: the population grows. The limits confirm the reasoning. With $g=0$ nothing reproduces and the factor is $0.9$; with $g=1$ the first bad year destroys everything and the factor is zero, even though the arithmetic mean yield, five seeds per seed, looks excellent. Dormancy that differs among seeds spreads the risk over years. The numbers are invented, and the model ignores crowding and any seasonal cue that predicts a good year.

## Dispersal in space

Dispersal moves offspring away from the parent's shade and from enemies concentrated around it, and lets a species reach new sites. The dispersed unit may be the seed, the whole fruit or a larger part of the plant. Wings and plumes slow the fall, so that wind acts for longer; buoyant fruits such as the coconut float; fleshy fruits are eaten and the seeds dropped elsewhere; hooks cling to fur; some pods split and throw their seeds. Ants, and rodents that bury stores and miss some, also move seeds. As an estimate for wind, a fruit released at $10\ \unit{m}$ that falls at $1\ \unit{m/s}$ in a wind of $4\ \unit{m/s}$ lands about $40\ \unit{m}$ away; without a wing, falling at $5\ \unit{m/s}$, it would land at about $8\ \unit{m}$.

## From water uptake to seedling

Germination begins with **imbibition**, the uptake of water by dry seed material. It is driven by the very low *water potential* of the dry matter and happens in dead seeds too, so swelling is no proof of life. Uptake then slows to a plateau, during which respiration rises, stored messenger RNA and new transcripts are translated, and damage is repaired. Uptake increases again when the radicle elongates and breaks through the covers. By the usual definition, this emergence completes germination; what follows is seedling growth.

Barley shows how food is mobilised. The embryo releases gibberellin, which reaches the **aleurone**, a living layer around the starchy endosperm. The aleurone secretes enzymes, among them amylase, that digest starch to sugars. The scutellum absorbs the products. A grain half without its embryo makes little amylase, but does so when gibberellin is supplied: this observation supports the chain of causes.

The shoot must then cross the soil without damage. In many eudicots a bent **hook** goes first and pulls the tip behind it. In grasses a sheath, the **coleoptile**, covers the young leaves. If the hypocotyl elongates, as in the common bean, the cotyledons are lifted above ground (**epigeal** germination); if the epicotyl does so, as in the pea, they stay below (**hypogeal**). In light, the hook opens and the leaves turn green. The seedling is independent once photosynthesis exceeds its respiration.

## Common mistakes

- **Calling every inactive seed dormant.** A seed without water is quiescent.
- **Assuming that all seeds need light, or darkness.** Requirements differ among species, and many germinate in both.
- **Equating monocots with endosperm and eudicots with its absence.** Tomato is a counterexample.
- **Thinking that a dry seed is lifeless.** Its metabolism is extremely low, and its viability declines with age, faster when warm and moist.

## Connections

The page uses the ovule from [flowers](../plant-structure/flowers.md) and the hormone balance from [plant hormones](../plant-physiology/plant-hormones.md). The delivery that precedes seed formation is treated in *pollination*; the origin of the seed habit and double fertilisation belong to *gymnosperms* and *angiosperms*.
