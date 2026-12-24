---
id: thermodynamics/second-law/clausius-statement
title: "Clausius statement"
summary: "Heat cannot flow spontaneously from a colder to a hotter body."
prerequisites: [thermodynamics/second-law/refrigerators-and-heat-pumps]
tags: [thermodynamics, second-law]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.3 \"Second Law of Thermodynamics: Entropy\": heat flows spontaneously from hot to cold."
  - title: "Second law of thermodynamics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Second_law_of_thermodynamics"
    license: "CC-BY-SA-4.0"
    note: "The Clausius statement, its date and the clause on no other change."
aliases: [enunciato di Clausius, second law of thermodynamics, secondo principio della termodinamica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A cup of tea left on a table cools down, and the room warms very slightly. Nobody has seen the reverse: a cup that heats up by itself while the room cools. The energy accounts would balance in both cases, so the first law cannot tell them apart. The **Clausius statement** of the second law of thermodynamics picks the one that happens: left to itself, heat goes from hot to cold. The picture to keep in mind is water and hills. Water runs downhill unaided; it can be raised, but only by a pump, and the pump has to be paid for. In the same way a refrigerator lifts heat from cold to hot, and pays for it with work.

## The statement

Rudolf Clausius put the law into this form in the 1850s. In modern words:

> It is impossible to construct a device that, operating in a cycle, produces no effect other than the transfer of heat from a colder body to a hotter body.

The key words are **no other effect**. The statement does not say that heat cannot go from cold to hot; [refrigerators and heat pumps](refrigerators-and-heat-pumps.md) make it do so every day. It says that such a transfer cannot be the *only* thing that has changed when the device has finished its cycle.

To put it in symbols, let a cyclic device take heat $Q_c$ from a cold body at absolute temperature $T_c$, receive work $W$, and deliver heat $Q_h$ to a hot body at $T_h > T_c$. Heats and work are positive numbers in joules, temperatures are in kelvins. The device returns to its initial state, so the first law gives

$$
Q_h = Q_c + W .
$$

The forbidden device is the one with $W = 0$ and $Q_h = Q_c > 0$. If only heat and work are exchanged, the statement therefore reads: whenever $Q_c > 0$, then $W > 0$. (A device that even gave out work, $W < 0$, is excluded too: friction could turn that work into heat for the hot body, and the forbidden transfer would be all that is left.) The work does not vanish. It arrives in the hot body as extra heat, which is why the back of a refrigerator warms the kitchen by more than the food was cooled.

## Three ways to move heat

![Three processes between a kitchen at 295 K and a freezer at 255 K. Left: 1000 J flow by themselves from the kitchen to the freezer. Centre: a cyclic device carrying 1000 J the other way with no work, which is impossible. Right: a refrigerator doing the same with 400 J of work, delivering 1400 J to the kitchen. Under each, the change of the total entropy.](../../../figures/thermodynamics/second-law/clausius-statement-cases.svg)

The figure compares the cases for a freezer in a kitchen. Heat leaking in through the walls needs no help. The middle device would run a freezer with no power supply, and it does not exist. The right-hand one is the ordinary freezer: with $W = 400\unit{J}$ it extracts $Q_c = 1000\unit{J}$ and releases $1400\unit{J}$.

The numbers at the bottom of the figure use a quantity defined later, on the page about [entropy](entropy.md): a body at constant temperature $T$ that absorbs heat $Q$ gains entropy $Q/T$, in joules per kelvin, and one that gives up $Q$ loses the same amount. The device itself runs in a cycle and ends unchanged.

## The same law in terms of entropy

Suppose heat $Q$ passes directly from the hot body to the cold one. The hot body loses entropy $Q/T_h$ and the cold body gains $Q/T_c$. The total change is

$$
\Delta S = \frac{Q}{T_c} - \frac{Q}{T_h} = Q\,\frac{T_h - T_c}{T_hT_c} > 0 .
$$

It is positive because the same heat counts for more at the lower temperature. The forbidden device would produce the opposite sign,

$$
\Delta S = \frac{Q}{T_h} - \frac{Q}{T_c} < 0,
$$

which the [principle of increase of entropy](principle-of-increase-of-entropy.md) excludes. With work, the hot body receives $Q_c + W$, and the total change must not be negative:

$$
\frac{Q_c + W}{T_h} - \frac{Q_c}{T_c} \ge 0 .
$$

Multiply by $T_h$ and solve for $W$:

$$
Q_c + W \ge Q_c\,\frac{T_h}{T_c} \quad\Rightarrow\quad W \ge Q_c\,\frac{T_h - T_c}{T_c} .
$$

So the Clausius statement, which only says that some work is needed, becomes a number: the least work that will do.

## Worked example: a freezer

Take $T_h = 295\unit{K}$, $T_c = 255\unit{K}$ and $Q_c = 1000\unit{J}$.

- **Heat leaking in** ($1000\unit{J}$ from kitchen to freezer): $\Delta S = 1000/255 - 1000/295 = 3.92 - 3.39 = +0.53\unit{J/K}$. Allowed.
- **Heat carried out with no work**: $\Delta S = -0.53\unit{J/K}$. Forbidden.
- **Least work**: $W_\text{min} = 1000\times(295 - 255)/255 = 157\unit{J}$. The kitchen then receives $1157\unit{J}$, and $1157/295 = 3.92\unit{J/K}$ exactly balances the loss of the freezer.
- **A real freezer** using $400\unit{J}$: $\Delta S = 1400/295 - 1000/255 = 4.746 - 3.922 = +0.82\unit{J/K}$. Allowed, with some waste.

**Checks.** The expression for $W_\text{min}$ is an energy times a ratio of temperatures, so it is an energy. When $T_c \to T_h$ it goes to zero: moving heat between bodies at equal temperature is free in the ideal limit. When $T_c \to 0$ it grows without bound, a first sign of how hard it is to approach absolute zero.

## Which body is hotter?

The [zeroth law](../temperature-and-heat/zeroth-law.md) says when two bodies have the *same* temperature: when no net heat flows between them in contact. It does not say which of two unequal bodies is the hotter. The Clausius statement supplies the ordering: body $A$ is hotter than body $B$ if heat flows by itself from $A$ to $B$ when they touch. This direction does not depend on the size of the bodies or on how much energy they hold. A red-hot needle dropped into a lake gives heat to the lake, although the lake contains vastly more internal energy.

## Common mistakes

- **"Heat never flows from cold to hot."** It does in every refrigerator. It never does so as the sole effect of a cycle.
- **Leaving the door of a refrigerator open to cool the kitchen.** The device releases $Q_h = Q_c + W$ into the same room, so on balance the room warms by the work supplied.
- **"A lens can beat the law."** Sunlight focused by a lens can heat a target a great deal, but never above the temperature of the Sun's surface: a passive lens that did so would carry net heat from cold to hot with no other effect.
- **Thinking of energy as going only one way.** Two bodies in view of each other both emit [thermal radiation](../temperature-and-heat/thermal-radiation.md). The colder one does send energy to the hotter; the *net* flow, which is the heat, goes from hot to cold.
- **Assuming the compensation must be work.** Another lasting change can do instead, if it raises the entropy enough. An absorption refrigerator is driven by heat from a burner, which falls to room temperature as it operates.

As with every form of the second law, the statement concerns bodies made of very many molecules. In tiny systems, over short times, energy can fluctuate the wrong way.

## Connections

This page builds on [refrigerators and heat pumps](refrigerators-and-heat-pumps.md). Its twin is the [Kelvin–Planck statement](kelvin-planck-statement.md), which is about engines instead of heat flow; violating either would allow violating the other, as shown in the [equivalence of the two statements](equivalence-of-the-statements-of-the-second-law.md). From this common starting point come [Carnot's theorem](carnot-theorem.md) and, in the end, entropy.
