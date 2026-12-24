---
id: zoology/comparative-physiology/ectothermy-and-endothermy
title: "Ectothermy and endothermy"
summary: "Two strategies for body temperature, what each costs, torpor, and heat exchange between vessels."
prerequisites: [physiology/homeostasis/thermoregulation, zoology/comparative-physiology/allometry-and-metabolic-scaling]
tags: [zoology, comparative-physiology, thermoregulation, endothermy, ectothermy, torpor]
aliases: [ectotermia ed endotermia, animali ectotermi ed endotermi, torpore]
references:
  - title: "Biology 2e, Homeostasis"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66613/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definitions, behavioural regulation, doubling of enzyme activity per 10 degrees, countercurrent exchange in dolphins, sharks, bony fish, bees and hummingbirds."
  - title: "Biology 2e, Animal Form and Function"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66611/index.cnxml"
    license: "CC-BY-4.0"
    note: "Torpor, hibernation and estivation; ground squirrels near 0 degrees Celsius; daily torpor in bats and hummingbirds."
  - title: "Biology 2e, Reptiles"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66591/index.cnxml"
    license: "CC-BY-4.0"
    note: "Reptiles need about 10 per cent of the food energy of an endotherm of similar size; basking and shade."
  - title: "Biology 2e, Energy Flow through Ecosystems"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66702/index.cnxml"
    license: "CC-BY-4.0"
    note: "Net production efficiency: 18 per cent for a caterpillar, 1.6 per cent for a squirrel."
  - title: "Transcriptomic Analysis of Brown Adipose Tissue across the Physiological Extremes of Natural Hibernation"
    author: "M. Hampton, R. G. Melvin, M. T. Andrews"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3875542/"
    license: "CC-BY-4.0"
    note: "Abstract read: thirteen-lined ground squirrels rewarm from 5 to 37 degrees Celsius in 2 to 3 hours during arousals, burning fat in brown adipose tissue."
  - title: "Serum Immune-Related Proteins Are Differentially Expressed during Hibernation in the American Black Bear"
    author: "B. A. Chow, S. W. Donahue, M. R. Vaughan, B. McConkey, M. M. Vijayan"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3692520/"
    license: "CC-BY-4.0"
    note: "Abstract read: metabolic rate of hibernating bears about 25 per cent of the active basal rate."
  - title: "Countercurrent exchange"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Countercurrent_exchange"
    license: "CC-BY-SA-4.0"
    note: "Paired arteries and veins in the limbs of birds and mammals; at most half of the heat passes in parallel flow; near-complete transfer needs balanced flows."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
On a cool morning a lizard and a mouse of the same mass sit a metre apart. The lizard is nearly as cool as the air, moves slowly, and may not need to eat for days. The mouse is at $37\unit{^\circ C}$, quick and alert, and has to feed again soon. They use different sources of body heat. An **ectotherm** gets most of its heat from the surroundings; an **endotherm** makes most of it by its own metabolism. The picture to keep in mind is a house warmed by its windows and a house warmed by a furnace. The first is cheap but depends on the weather. The second is warm at any hour, and the fuel has to be found.

## Two questions, not one

"Cold-blooded" and "warm-blooded" mix up two separate questions.

- **Where does the heat come from?** Mostly outside: *ectothermy*. Mostly metabolism: *endothermy*.
- **How steady is body temperature?** Nearly constant: *homeothermy*. Variable: *poikilothermy*. An animal that switches between the two states is called a **heterotherm**.

The answers combine freely. A fish in the deep sea makes little heat, yet its temperature is steady because the water's is. A hibernating squirrel is an endotherm whose temperature falls close to that of its burrow. A desert lizard in the sun can be warmer than a mammal.

Nor are ectotherms passive. Many regulate by behaviour: they bask, press against warm rock, move into shade or go underground. What they lack is a large internal heat supply.

Birds and mammals are the main groups of endotherms. Others heat part of the body, or do so for part of the time: some sharks and tunas keep their swimming muscles warmer than the water, and honey bees warm their hive in winter.

## What each strategy costs

**The ectotherm.** With little heat of its own, body temperature $T_\text{b}$ follows the place it has chosen. Chemical reactions run faster when warm, so the resting rate rises with $T_\text{b}$, often by a factor of two to three for every $10\unit{K}$. This factor is called $Q_{10}$:

$$
P(T_\text{b}) = P_\text{ref}\; Q_{10}^{\,(T_\text{b} - T_\text{ref})/10\unit{K}} .
$$

The rise stops at high temperatures, where proteins begin to fail.

**The endotherm.** Its resting rate is high even when no extra heat is needed, because its tissues spend more on pumping ions and other basic work. In the cold it must add more. As in the heat balance of [thermoregulation](../../physiology/homeostasis/thermoregulation.md), with $C$ the smallest thermal conductance of the insulated body,

$$
P = \max\!\left[\,B,\; C\,(T_\text{b} - T_\text{a})\,\right] ,
$$

where $B$ is the basal rate and $T_\text{a}$ the air temperature. The extra heat comes from shivering and, in many placental mammals, from brown fat.

**Numbers for $20\unit{g}$.** The line from [allometry and metabolic scaling](allometry-and-metabolic-scaling.md) gives $B = 3.4 \times 0.02^{0.75} = 0.18\unit{W}$. Take $C = 0.026\unit{W/K}$, an illustrative value that puts the lower end of the comfortable range at $37 - 0.18/0.026 \approx 30\unit{^\circ C}$. For the ectotherm assume one tenth of $B$ at the same body temperature, $0.018\unit{W}$ at $37\unit{^\circ C}$, and $Q_{10} = 2$. At $T_\text{a} = 20\unit{^\circ C}$:

- endotherm: $0.026 \times 17 = 0.44\unit{W}$, about $2.5$ times its basal rate;
- ectotherm at air temperature: $0.018 \times 2^{-1.7} = 0.0055\unit{W}$.

The ratio is about $80$. The factor of ten in tissue metabolism is only part of it. The rest arises because cold *raises* the endotherm's spending and *lowers* the ectotherm's.

![Two graphs. Left, logarithmic power axis: resting power of a 20 gram animal against air temperature. The solid endotherm curve falls from about 1 watt at 0 degrees to a level of 0.18 watts above 30 degrees; the dotted ectotherm line rises from about 0.001 to 0.016 watts; the dashed line of the same endotherm in torpor lies between them. Right: blood temperatures along a leg exchanger. Arterial blood cools from 38 to 5.6 degrees on its way to the foot, while venous blood warms from 2 to 34.4 degrees on its way back; the two lines are parallel, 3.6 degrees apart.](../../../figures/zoology/comparative-physiology/ectotherm-endotherm-torpor-exchanger.svg)

## What each strategy buys

An endotherm can be active at night, in winter and at high latitudes, and its muscles and nerves work at a nearly constant temperature. Its aerobic capacity is usually higher, so it can keep up hard work for longer.

An ectotherm needs far less food: for reptiles, roughly $10\,\%$ of the energy used by an endotherm of similar size. It can also turn more of its food into growth and offspring. Net production efficiency was measured at $18\,\%$ in a caterpillar and $1.6\,\%$ in a squirrel. Low demand allows long fasts and very small or slender bodies, which would lose heat too fast for an endotherm. Neither strategy is an improved version of the other. Most animal species are ectotherms.

## Torpor: turning the furnace down

A small endotherm has the highest cost per gram and the smallest reserves. Many survive cold nights or lean seasons by **torpor**: a controlled fall in metabolic rate and usually in body temperature, reversed later with internally produced heat. It is not a failure of regulation, since a torpid animal still controls its entry and its arousal, and many defend a new, lower minimum temperature.

- **Daily torpor** lasts some hours, as in many hummingbirds and bats.
- **Hibernation** is a winter season of long torpor bouts, usually interrupted by short arousals. Ground squirrels can cool to about $0\unit{^\circ C}$.
- **Estivation** is torpor in hot, dry seasons.

**Worked example.** Our $20\unit{g}$ endotherm faces $10$ hours at $15\unit{^\circ C}$. Staying warm takes $0.026 \times 22 = 0.572\unit{W}$, or $20.6\unit{kJ}$, the energy of about $0.52\unit{g}$ of fat. Now let it be torpid at air temperature for $9.5$ hours and then rewarm in half an hour.

1. Torpid rate, with $Q_{10} = 2$: $0.18 \times 2^{-2.2} = 0.039\unit{W}$, giving $1.3\unit{kJ}$.
2. Heat to warm the body, with specific heat $3.5\unit{J/(g\,K)}$: $20 \times 3.5 \times 22 = 1540\unit{J}$.
3. Heat lost while rewarming, at about half the full temperature difference: $0.026 \times 11 \times 1800 \approx 500\unit{J}$.

The total is $3.4\unit{kJ}$, a saving of about $83\,\%$. Rewarming takes more than half of what is spent, so very short bouts save little.

**Check with size.** Rewarming heat grows as $M^{1}$ but basal rate as $M^{0.75}$, so rewarming by $22\unit{K}$ costs the energy of $0.10$ days of basal metabolism at $20\unit{g}$ and $0.83$ days at $100\unit{kg}$. Deep, frequent cooling suits small bodies. Hibernating bears indeed stay much warmer than squirrels, yet their metabolic rate falls to about $25\,\%$ of the basal rate. Measured rewarming in thirteen-lined ground squirrels (*Ictidomys tridecemlineatus*), from $5$ to $37\unit{^\circ C}$, takes $2$ to $3$ hours, much of the heat coming from brown fat.

## Heat exchange between vessels

A warm body must also send blood to cold places: a gull's feet on ice, a dolphin's flippers. In a **countercurrent heat exchanger**, arteries and veins lie side by side with blood flowing in opposite directions, so heat passes from artery to vein and returns to the body.

Let $K$ be the heat capacity carried per second by the blood (flow times specific heat, in $\mathrm{W/K}$), equal in both vessels, and $G$ the total thermal conductance between them. Along a fraction $\dd x$ of the exchanger the heat passed is $G\,(T_\text{A} - T_\text{V})\,\dd x$. With $x$ running from body to foot,

$$
\frac{\dd T_\text{A}}{\dd x} = -\frac{G}{K}(T_\text{A} - T_\text{V}), \qquad
\frac{\dd T_\text{V}}{\dd x} = -\frac{G}{K}(T_\text{A} - T_\text{V}) .
$$

The second sign is negative too, because venous blood flows towards smaller $x$ and warms on the way. Subtracting, $T_\text{A} - T_\text{V}$ is a constant, $D$. With $N = G/K$, arterial blood falls from $T_\text{b}$ to $T_\text{b} - ND$ at the foot, where it is $D$ above the returning blood at $T_\text{f}$. So $T_\text{b} - ND = T_\text{f} + D$, and

$$
D = \frac{T_\text{b} - T_\text{f}}{1 + N}, \qquad
\text{heat lost by the body} = K D = \frac{K\,(T_\text{b} - T_\text{f})}{1 + N} .
$$

**Example.** Let $T_\text{b} = 38\unit{^\circ C}$, $T_\text{f} = 2\unit{^\circ C}$, $N = 9$ and a flow of $2\unit{g/min}$, so $K = 0.127\unit{W/K}$ (assumed values). Without an exchanger the loss is $0.127 \times 36 = 4.6\unit{W}$, more than the $3.4\unit{W}$ that Kleiber's line gives for a $1\unit{kg}$ animal. With it, $D = 3.6\unit{K}$ and the loss is $0.46\unit{W}$.

**Limits.** $N = 0$ returns the full loss; large $N$ makes it vanish. If the blood flowed in the *same* direction in both vessels, they could at best reach a common temperature of $20\unit{^\circ C}$, and half the loss would remain however long the exchanger.

The price is a cold foot, whose tissues must work at that temperature. When heat has to be shed instead, many animals send the blood back through veins near the skin, bypassing the exchanger. In sharks and tunas a similar arrangement keeps muscle heat from being lost at the gills.

## Common mistakes and limits

- **"Cold-blooded animals have cold blood."** A basking lizard may be as warm as a mammal.
- **"Ectotherms cannot regulate their temperature."** Many do, by behaviour.
- **"Torpor is deep sleep."** It is a different state, with a far lower metabolic rate.
- **"The exchanger warms the foot."** It keeps the heat in the body, and the foot stays colder.
- **The model** has one body temperature, one conductance and one $Q_{10}$. Animals change posture, fur and blood flow, and some reduce metabolism in torpor by more than cooling alone explains.

## Connections

The heat balance comes from [thermoregulation](../../physiology/homeostasis/thermoregulation.md), and the dependence on size from [allometry and metabolic scaling](allometry-and-metabolic-scaling.md). *Gas exchange in animals* uses the countercurrent principle again, for oxygen in fish gills.
