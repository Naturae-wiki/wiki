---
id: zoology/comparative-physiology/gas-exchange-in-animals
title: "Gas exchange in animals"
summary: "Skin, gills, tracheae and lungs compared, and why countercurrent flow extracts more oxygen from water."
prerequisites: [physiology/respiratory-physiology/mechanics-of-breathing, physiology/respiratory-physiology/alveolar-gas-exchange]
tags: [zoology, gas-exchange, gills, tracheae, lungs, countercurrent-exchange]
aliases: [scambi gassosi negli animali, respirazione negli animali, scambio controcorrente]
references:
  - title: "Gas exchange"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gas_exchange"
    license: "CC-BY-SA-4.0"
    note: "Oxygen content of water and air, density, viscosity and diffusion compared, less than 80% extraction in fish gills, crosscurrent flow and air sacs in birds, amphibian skin."
  - title: "Biology 2e, Systems of Gas Exchange"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66645/index.cnxml"
    license: "CC-BY-4.0"
    note: "Limit of about 1 mm for direct diffusion, skin of earthworms and amphibians, gills, insect tracheae and spiracles, alveolar area of 75 square metres."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An animal that burns food with oxygen has to bring the gas in from outside and let carbon dioxide out. The last step, across the wall of a living cell layer, is diffusion, and diffusion is quick over micrometres and hopelessly slow over centimetres. Skin, gills, tracheae and lungs are different ways of dealing with that one fact: each offers a large, thin, moist surface, and most add some means of renewing the medium on one side and the blood on the other. How well this works depends strongly on whether the medium is water or air, and on the *directions* in which medium and blood flow.

## How far diffusion alone can go

For a gas crossing a sheet of tissue, the rate of transfer is

$$
\dot V = \frac{K A\,\Delta P}{d},
$$

where $A$ is the area, $d$ the thickness, $\Delta P$ the difference in partial pressure between the two sides and $K$ a constant that combines the solubility and the diffusivity of the gas in the tissue. An exchange organ with a high rate therefore has a large $A$, a small $d$, and something that keeps $\Delta P$ from fading.

A small animal can do without any organ. Take a ball of tissue of radius $R$ that uses oxygen at a rate $M$ per unit volume. In the steady state, the oxygen crossing a sphere of radius $r$ is what the tissue inside it consumes:

$$
4\pi r^2 K\frac{\dd P}{\dd r} = \frac{4}{3}\pi r^3 M
\quad\Longrightarrow\quad
\frac{\dd P}{\dd r} = \frac{M r}{3K} .
$$

Integrating from the centre to the surface gives $P(R)-P(0) = M R^2/6K$. The centre just receives oxygen when $P(0)=0$, so the largest radius is

$$
R_\text{max} = \sqrt{\frac{6 K P(R)}{M}} .
$$

Assume round values for a small, sluggish animal: $M = 0.1\unit{mL}$ of oxygen per cubic centimetre per hour, $K = 1.4\times10^{-5}\unit{cm^2/(min\,atm)}$ and air-saturated water at the surface, $P(R) = 0.21\unit{atm}$. Then $R_\text{max} \approx 0.10\unit{cm}$, or one millimetre. This is the same order as the usual rule that direct diffusion serves bodies less than about a millimetre across. The square root matters: a tissue that works a hundred times harder has a limit ten times smaller. A flat body fares better than a round one because only its thickness counts, as flatworms show; jellyfish grow large partly because their bulky jelly uses little oxygen.

## Water and air are very different media

Fresh water in equilibrium with air holds roughly $8$ to $10\unit{mL}$ of oxygen per litre; a litre of air holds $210\unit{mL}$. Water is also about 800 times as dense and 100 times as viscous, and oxygen diffuses about 10,000 times faster in air.

To see what this costs, compare two animals that each need one litre of oxygen. Let the first take $80\%$ of the oxygen from water that holds $8\unit{mL/L}$, a very good performance, and the second only $25\%$ of the oxygen from air:

$$
\frac{1000}{8\times0.80} \approx 156\unit{L\ of\ water},
\qquad
\frac{1000}{210\times0.25} \approx 19\unit{L\ of\ air}.
$$

The water weighs about $156\unit{kg}$ and the air about $23\unit{g}$, nearly seven thousand times less. Two consequences follow. Taking a large share of the oxygen from each litre matters much more in water than in air, and moving water in and out through the same opening, as we do with air, would waste work on stopping and reversing a heavy fluid. Many gilled animals instead drive water *one way* across the gills.

Air has a price of its own. The exchange surface must be moist, so it loses water, and fine structures that float apart in water stick together in air. This is why most fish suffocate in air although it is rich in oxygen: the gill filaments collapse on one another and much of the surface is lost. Surfaces of air breathers are mostly folded *inwards*, which protects them and slows evaporation.

Carbon dioxide behaves differently because it is far more soluble in water than oxygen. The water that brings a fish enough oxygen carries its carbon dioxide away easily, so water breathers generally have a lower carbon dioxide pressure in their blood than air breathers.

## Why countercurrent flow extracts more

In a fish gill, water passes between thin plates, the *lamellae*, while blood flows inside them in the opposite direction. To see the advantage, let water enter at pressure $P_w$ and blood at $P_v$. Suppose for simplicity that both streams have the same *capacity rate* $C$, the amount of oxygen gained per minute for each unit rise in partial pressure. Let $G$ be the total conductance of the wall, $KA/d$, and define the *number of transfer units* $N = G/C$.

**Countercurrent.** Follow the water along a coordinate $x$ from $0$ to $1$. It loses oxygen at the rate $C\,\dd P_\text{water}/\dd x = -G\,D$, where $D$ is the local pressure difference between water and blood. Blood runs towards smaller $x$ and gains what the water loses, so its pressure has the same slope along $x$. The two slopes cancel in the difference, and $D$ is the same everywhere. At $x=1$ the blood is just entering, at $P_v$, and the water has dropped by $ND$:

$$
D = (P_w - N D) - P_v
\quad\Longrightarrow\quad
D = \frac{P_w-P_v}{1+N}.
$$

The amount transferred is $G D$. As a share of the maximum, $C(P_w - P_v)$, it is

$$
E_\text{counter} = \frac{N}{1+N} .
$$

**Cocurrent.** If both flow towards larger $x$, the water falls while the blood rises, and the difference shrinks: $\dd D/\dd x = -2 N D$. It ends as $D(1) = (P_w-P_v)\,e^{-2N}$. By symmetry the two pressures approach their mean, and

$$
E_\text{co} = \tfrac{1}{2}\left(1 - e^{-2N}\right) .
$$

With equal capacity rates this can never pass one half, however large or thin the gill, because the two streams reach equilibrium and exchange stops. The countercurrent share tends to $1$.

![Left and centre: oxygen pressure along an exchanger with four transfer units, water solid, blood dashed. With cocurrent flow the two curves meet at 90 mmHg and exchange stops. With countercurrent flow a constant gap of 24 mmHg remains, blood leaves at 126 and water at 54. Right: share of the maximum transfer against the number of transfer units; countercurrent rises towards 100 per cent, crosscurrent towards 63 and cocurrent towards 50.](../../../figures/zoology/comparative-physiology/countercurrent-gas-exchange.svg)

**Example.** Water enters at $150\unit{mmHg}$, blood at $30$, and $N=4$. With cocurrent flow both leave at $90$, so the water has lost $60/150 = 40\%$ of its oxygen. With countercurrent flow $D = 120/5 = 24\unit{mmHg}$: water leaves at $54$, having lost $64\%$, and blood leaves at $126$. The blood ends well *above* the water that is leaving, which cocurrent flow does not allow. Same surface, same flows, $60\%$ more oxygen.

**Checks.** For small $N$ both shares reduce to $N$: when hardly any gas crosses, the direction of flow is irrelevant. For large $N$ the extraction in this example would approach $80\%$, since the entering blood is not free of oxygen. Values quoted for fish are generally below $80\%$.

## Four kinds of organ compared

**Skin.** Earthworms and many amphibians have a dense net of capillaries just under a moist skin. The area is limited to that of the body and the skin cannot be very thin and strong at once, so skin alone suits animals with low demand. Lungless salamanders manage without lungs or, as adults, usually without gills; frogs commonly use skin and lungs together.

**Gills.** Outgrowths into water with a great area and a thin wall occur in fish, many molluscs, crustaceans, annelids and other groups. They arose more than once.

**Tracheae.** Insects and some other arthropods bring *air* almost to the cells. Openings called *spiracles* lead to branching tubes whose finest ends, the tracheoles, lie against the tissues. The blood carries little of the oxygen in most insects. The arrangement works because diffusion in air is so fast; many larger or active insects also pump the tubes with body movements. Spiracles that close save water.

**Lungs.** Mammals ventilate alveoli in and out, as in [mechanics of breathing](../../physiology/respiratory-physiology/mechanics-of-breathing.md). Blood meets a well-mixed gas, so it leaves at best near the [alveolar pressure](../../physiology/respiratory-physiology/alveolar-gas-exchange.md). The human surface is about $75\unit{m^2}$. In birds, air sacs act as bellows and drive air through fine tubes, the *parabronchi*, in one direction, through most of the lung, during both phases of breathing. Blood crosses the tubes roughly at right angles, a *crosscurrent*. In the equal-capacity model each capillary picks up the share $1-e^{-N}$ of the local difference, which gives

$$
E_\text{cross} = 1 - \exp\!\left[-\left(1-e^{-N}\right)\right],
$$

or $63\%$ for $N=4$: between the other two.

## Common mistakes and limits

- **"Gills extract oxygen from the water molecule."** They take up dissolved $\mathrm{O_2}$; the oxygen atoms of $\mathrm{H_2O}$ are not available for breathing.
- **"Bird lungs are countercurrent."** Some textbooks say so. The accepted description is crosscurrent.
- **"Countercurrent flow pumps oxygen uphill."** At every point oxygen moves from higher to lower partial pressure. The arrangement only preserves the difference.
- **"Lungs are better than gills."** Each suits its medium. A mammalian lung filled with water would fail, and a gill in air usually collapses.
- **Limits of the model.** Real capacity rates are unequal and change with activity. Haemoglobin makes the oxygen content of blood a curved function of pressure, so $C$ for blood is not constant. Part of the water also bypasses the lamellae. The numbers above illustrate the principle and are not data for a species.

## Connections

The page combines the diffusion law and the partial pressures of alveolar exchange with a question about flow. What blood does with the oxygen it has loaded depends on [haemoglobin](../../physiology/respiratory-physiology/oxygen-transport-by-haemoglobin.md), and how it travels to the tissues is the subject of *circulation in animals*. The same countercurrent argument, with temperature in place of oxygen pressure, explains the heat exchangers between vessels in *ectothermy and endothermy*, and the water lost from moist surfaces returns in *osmoregulation in animals*.
