---
id: zoology/animal-behaviour/animal-communication
title: "Animal communication"
summary: "Signals by sound, light, smell and movement, the honey bee dance, and what keeps signals honest."
prerequisites: [zoology/animal-behaviour/proximate-and-ultimate-causes-of-behaviour]
tags: [zoology, animal-behaviour, communication, signals, honey-bee]
aliases: [comunicazione animale, segnali onesti, danza delle api]
references:
  - title: "Biology 2e, Behavioral Biology: Proximate and Ultimate Causes of Behavior"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66699/index.cnxml"
    license: "CC-BY-4.0"
    note: "Signal types, pheromones and their uses, stickleback red, cricket and whale sounds, courtship, aggressive and distraction displays, bluff. Not the bee dance or the cost model."
  - title: "Waggle dance distances as integrative indicators of seasonal foraging challenges"
    author: "Margaret J. Couvillon, Roger Schürch, Francis L. W. Ratnieks"
    url: "https://doi.org/10.1371/journal.pone.0093495"
    license: "CC-BY-4.0"
    note: "Abstract read: the dance tells nest mates the location of flowers; mean danced distances of about 0.5 km in spring and 2.2 km in summer."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A cricket chirps in the dark, an ant leaves a trace of scent on the ground, a dog bares its teeth. In each case one animal does something that changes what another animal does. The cricket does not push the female towards him: he spends a little energy on a sound, and she supplies the energy to walk. Communication is influence through information instead of force.

This raises two questions. How can a sound, a colour or a movement carry information? And why should the receiver believe it, when the sender might gain by deceiving?

## Signals and cues

A **signal** is an act or structure that alters the behaviour of a receiver, that evolved because of this effect, and that works because the receiver's response has evolved too. A **cue** is any feature that a receiver can use but that did not evolve for that effect. The carbon dioxide in a mammal's breath guides mosquitoes, but breath did not evolve to call them: it is a cue. The chirp of a cricket is a signal.

The definition uses two of the [four questions about behaviour](proximate-and-ultimate-causes-of-behaviour.md): function (what the effect on the receiver brings to each side) and evolution (how the act became a signal). Many signals probably began as cues. If rivals retreat when they see teeth uncovered before a bite, then uncovering the teeth pays even without the bite, and selection can exaggerate and fix the movement. This process is called *ritualisation*.

## Four channels, four sets of limits

Each channel obeys its own physics, so each suits different messages.

| Channel | Works in the dark | Passes obstacles | How long it lasts | Example |
|---|---|---|---|---|
| Sound | yes | partly | stops with the sender | cricket song, whale song |
| Light | only if produced or lit | hardly | fast changes possible | red belly of a stickleback, firefly flashes |
| Smell | yes | yes, carried by the flow | from seconds to days | alarm and trail pheromones |
| Touch and movement | yes, at close range | no | stops with the sender | the dance of bees |

A **pheromone** is a secreted substance that acts on other members of the same species. Its persistence depends largely on how quickly it evaporates. An alarm substance that fades fast does not keep a colony in alarm after the danger has gone; a trail to food is useful only if it lasts at least as long as the walk.

For sound, distance matters. If a caller radiates equally in all directions and nothing is absorbed, the level falls by $20\log_{10}(r/r_0)$ decibels between $r_0$ and $r$. A call of $70\unit{dB}$ at $1\unit{m}$ is down to $70 - 20\log_{10}40 = 38\unit{dB}$ at $40\unit{m}$. If background noise hides everything below $38\unit{dB}$, that is the range of the call. Real vegetation shortens it, and absorbs high frequencies more than low ones.

## The honey bee dance

A forager of the western honey bee (*Apis mellifera*) that has found rich food may dance on the vertical comb inside the dark hive. In the **waggle dance** she runs straight while shaking her body, circles back, and repeats the run. Nest mates follow her closely, and some then fly out to search. The run carries two pieces of information:

1. **Direction.** The angle between the run and the upward vertical equals the angle between the food and the Sun's azimuth, the compass direction of the point on the horizon below the Sun. Straight up means "towards the Sun".
2. **Distance.** The longer the waggle part lasts, the farther the food. Bees gauge distance largely from the flow of images past their eyes in flight, so the relation shifts with the landscape and differs between populations.

Gravity in the hive thus stands for the Sun outside. The scent of the flowers on the dancer's body adds information about what to look for.

![Left: the dance code; a waggle run at 40 degrees to the right of vertical on the comb stands for food 40 degrees clockwise from the Sun, seen from the hive. Right: a model of honest display; the benefit is the same straight line for both males, the cost curve is lower for the male of higher quality q, and the largest gap between benefit and cost, marked by dotted lines, falls at a more intense display for him, s = 2 instead of 1](../../../figures/zoology/animal-behaviour/bee-dance-and-honest-signal.svg)

### Worked example: reading a dance

A dancer waggles $40^\circ$ to the right of vertical for $1.5\unit{s}$. The Sun's azimuth is $150^\circ$ (measured clockwise from north). The food lies at $150^\circ + 40^\circ = 190^\circ$, slightly west of south. Suppose a calibration made at this hive gives $1\unit{s}$ of waggling per kilometre, an illustrative value of the right order. The distance is then $1.5\unit{km}$. This is a normal trip: in one English study the mean danced distance ranged from about $0.5\unit{km}$ in spring to $2.2\unit{km}$ in summer.

How good is this address? If a follower errs by $15^\circ$, she arrives about $1500\unit{m}\times\tan 15^\circ \approx 400\unit{m}$ to one side. The dance therefore leads to a neighbourhood, not to a flower; smell, sight and memory finish the search.

**Check.** The Sun moves. If its azimuth has advanced by $30^\circ$ to $180^\circ$, the same food must be danced at $190^\circ - 180^\circ = 10^\circ$ from vertical. A dance for a fixed place should turn anticlockwise on the comb as the azimuth increases, and this is what a code tied to the Sun predicts and a code tied to north does not.

## What keeps signals honest

The bees of a colony are mostly close relatives and share its success, so a dancer gains little by misleading. A male courting a female, or two rivals over a territory, have conflicting interests. If every male could claim to be the best at no cost, the claim would carry no information, receivers that ignored it would do better, and the signal would fade. Honest signals persist for several reasons.

- **Common interest.** Both sides gain from the truth.
- **Physical constraint.** An *index* cannot easily be faked: in many species a large body makes a deeper sound.
- **Cost that depends on quality.** The display is affordable to all in principle, but dearer for a weak animal.
- **Punishment.** Opponents test a false claim, and the bluffer pays in a fight.

The third idea can be made exact. Let a male of quality $q$ display with intensity $s$. Receivers reward intensity, so the benefit is $bs$; the cost is $cs^2/q$, smaller for higher quality. His net gain is

$$
W(s) = bs - \frac{c\,s^2}{q} .
$$

At the maximum the slope is zero:

$$
\frac{\dd W}{\dd s} = b - \frac{2cs}{q} = 0 \quad\Rightarrow\quad s^* = \frac{bq}{2c} .
$$

The second derivative, $-2c/q$, is negative, so this is a maximum. The best intensity is proportional to quality, and a receiver that reads $s$ learns $q$. With $b=2$ and $c=1$, a male with $q=1$ does best at $s^*=1$ and gains $2-1=1$; one with $q=2$ does best at $s^*=2$ and gains $4-2=2$. If the weaker male imitates $s=2$, he gets $4-4=0$: the bluff leaves him worse off than the truth.

**Limiting case.** If the cost is the same function for all, $cs^2$, the optimum $b/(2c)$ no longer contains $q$: everyone displays equally and the signal says nothing. Honesty in this model comes from the *difference* in marginal cost, not from cost as such.

## Deception and eavesdropping

Honest does not mean always true. Some aggressive displays probably overstate fighting ability, and a bluff can persist while it is rare enough that believing the display still pays on average. The killdeer (*Charadrius vociferus*) feigns a broken wing and draws predators away from its nest; here the deceived receiver belongs to another species.

Signals also reach unintended receivers. A calling cricket attracts females, but parasitic flies can find it by the same song. The form of a signal is thus a compromise between being noticed by some and missed by others.

## Common mistakes and limits

- **"Signals are for the good of the species."** Selection acts on the consequences for sender and receiver, whose interests may differ.
- **"A costly signal is honest."** Only if the cost or the benefit varies suitably with quality.
- **"The dance is a language like ours."** It refers to a distant place, which is remarkable, but it combines a few graded quantities and has no open-ended grammar.
- **"Every follower obeys the dance."** Many followers rely on their own memory of flowers or on scent.
- **"Signals are either innate or learned."** Many are a mixture of the two.
- The cost model is a sketch. It assumes a fixed reward, while in nature the preferences of receivers evolve together with the display. How often real signals are kept honest by cost is still debated.

## Connections

This page builds on [proximate and ultimate causes of behaviour](proximate-and-ultimate-causes-of-behaviour.md): the dance has a mechanism (gravity, Sun, image flow) and a function (more food for the colony). The Sun compass returns in *animal migration*. The value of information about food belongs with *optimal foraging*, and displays between the sexes with *mating systems and parental care*.
