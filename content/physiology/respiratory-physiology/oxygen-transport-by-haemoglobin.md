---
id: physiology/respiratory-physiology/oxygen-transport-by-haemoglobin
title: "Oxygen transport by haemoglobin"
summary: "How haemoglobin binds oxygen cooperatively, giving the sigmoid oxygen dissociation curve and its shifts with pH, carbon dioxide and temperature."
prerequisites: [physiology/respiratory-physiology/alveolar-gas-exchange]
tags: [physiology, haemoglobin, oxygen-dissociation-curve, cooperativity, hill-equation, bohr-effect, oxygen-content]
aliases: [trasporto dell'ossigeno nel sangue, curva di dissociazione dell'emoglobina, effetto Bohr]
references:
  - title: "Hemoglobin Oxygen Affinity in Patients with Cystic Fibrosis"
    author: "D. Böning, A. Littschwager, M. Hütler, R. Beneke, D. Staab"
    url: "https://doi.org/10.1371/journal.pone.0097932"
    license: "CC-BY-4.0"
    note: "P50 near 27 mmHg and Hill coefficient near 2.6 in healthy adults, standard conditions, Bohr coefficient about -0.5, effect of 2,3-bisphosphoglycerate, high affinity of fetal haemoglobin."
  - title: "Gas exchange"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gas_exchange"
    license: "CC-BY-SA-4.0"
    note: "Oxygen content of arterial blood, about 20 mL per 100 mL, oxygen pressure of arterial blood, 100 mmHg, and of blood returning to the lung, 45 mmHg."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Suppose blood were salt water. At the oxygen pressure of the alveoli, a litre would dissolve about $3\unit{mL}$ of oxygen. An adult at rest uses some $250\unit{mL}$ a minute, so the heart would have to pump around 80 litres a minute, even if the tissues stripped the liquid of every trace. It pumps about five. The difference is made by **haemoglobin**, the protein that fills red blood cells and raises the oxygen held by a litre of blood to about $200\unit{mL}$.

Holding a lot of oxygen is only half of the task. A good carrier must grip oxygen in the lung and let go of it in the tissues, although the oxygen pressure differs between them by a modest factor. Haemoglobin manages this because its four binding sites help one another.

## The molecule and its two states

Haemoglobin is made of four protein chains, in adults two of one kind (alpha) and two of another (beta). Each chain cradles a **haem** group with an iron atom at its centre, and each iron can hold one oxygen molecule. The binding is reversible and is not a chemical oxidation: the iron stays in its ferrous form, $\mathrm{Fe^{2+}}$. If it is oxidised to $\mathrm{Fe^{3+}}$ the molecule, now methaemoglobin, no longer carries oxygen at that site.

The four chains can sit together in two arrangements:

- the **T (tense) state**, held by extra bonds between the chains, with a low affinity for oxygen;
- the **R (relaxed) state**, with a high affinity.

Empty haemoglobin prefers T, full haemoglobin prefers R. When oxygen binds to one or two sites of a T molecule, it tips the balance towards R, and the remaining sites then bind more easily. In the other direction, losing one oxygen helps the others to leave. This is **cooperativity**.

## From binding to the curve

The **saturation** $S$ is the fraction of the sites that carry oxygen. To see what cooperativity does, take first a protein with a single site. At balance, binding and release are equally frequent, which gives

$$
S = \frac{P}{P + P_{50}},
$$

where $P$ is the oxygen pressure and $P_{50}$ the pressure at which half of the sites are full. This curve rises steeply at first and then flattens. Against $P$ on an ordinary linear axis it is never S-shaped.

Now imagine the opposite extreme, $n$ sites that fill all together or not at all:

$$
\mathrm{Hb} + n\,\mathrm{O_2} \rightleftharpoons \mathrm{Hb(O_2)}_n, \qquad \frac{[\mathrm{Hb(O_2)}_n]}{[\mathrm{Hb}]} = K P^n .
$$

The full fraction is $S = KP^n/(1+KP^n)$. Setting $S=1/2$ gives $K = 1/P_{50}^n$, and so the **Hill equation**

$$
S = \frac{P^n}{P^n + P_{50}^n}, \qquad \log_{10}\frac{S}{1-S} = n\,(\log_{10}P - \log_{10}P_{50}).
$$

The second form says that a plot of $\log_{10}[S/(1-S)]$ against $\log_{10}P$ is a straight line of slope $n$. Measured blood follows such a line well over the middle of its range, with $P_{50}\approx27\unit{mmHg}$ and $n\approx2.6$ to $2.7$ in healthy adults, at pH $7.4$, $37\unit{°C}$ and a carbon dioxide pressure of $40\unit{mmHg}$.

**Limits.** With $n=1$ the equation returns the single site. With four sites, $n=4$ would mean perfect all-or-none binding. The measured value lies in between, so $n$ is not a number of sites: it is a measure of how strongly they cooperate.

![Two graphs against oxygen pressure from 0 to 120 mmHg. Left, saturation of haemoglobin: the normal S-shaped curve passes through 50 per cent at 27 mmHg, 74 per cent at 40, marked venous blood, and 97 per cent at 100, marked lung; the curve for pH 7.2 lies to its right, that for pH 7.6 to its left, and a curve without cooperation climbs early but reaches only about 80 per cent. Right, oxygen content: with normal haemoglobin it reaches about 206 millilitres per litre, with half the haemoglobin about half of that, while the dissolved part stays close to zero.](../../../figures/physiology/respiratory-physiology/oxygen-dissociation-curve.svg)

*Curves calculated with the equations of this page: Hill coefficient 2.7 for the three S-shaped ones and 1 for the curve without cooperation.*

## Why an S is useful

Evaluate the Hill equation with $n=2.7$ and $P_{50}=27\unit{mmHg}$:

| $P$ / mmHg | 100 | 90 | 60 | 40 | 27 | 20 |
| --- | --- | --- | --- | --- | --- | --- |
| $S$ / % | 97 | 96 | 90 | 74 | 50 | 31 |

- **The flat top protects loading.** If the pressure in the lung falls from $100$ to $60\unit{mmHg}$, saturation drops by only about 8 points. Moderate altitude or mild lung disease therefore takes little oxygen from the blood.
- **The steep part favours unloading.** Between $40$ and $20\unit{mmHg}$ saturation falls by 43 points. A working tissue that lowers its oxygen pressure a little receives a great deal more oxygen, while diffusion into the cells still has some pressure to drive it.

The non-cooperating curve in the figure shows the alternative. With the same $P_{50}$, it would leave the lung only 79% full. If its $P_{50}$ were lowered to $2.9\unit{mmHg}$, it would load to 97% as well, but at $40\unit{mmHg}$ it would still hold 93%, and venous blood would take almost all its oxygen back to the lung.

## Worked example: oxygen content and delivery

One gram of haemoglobin binds about $1.39\unit{mL}$ of oxygen when full (values between $1.34$ and $1.39$ are in use), and each litre of blood dissolves about $0.0314\unit{mL}$ per mmHg. The **oxygen content** is the sum:

$$
C = 1.39\,[\mathrm{Hb}]\,S + 0.0314\,P .
$$

With $150\unit{g/L}$ of haemoglobin, arterial blood at $100\unit{mmHg}$ holds $1.39\times150\times0.972 + 3.1 = 206\unit{mL/L}$. Venous blood at $40\unit{mmHg}$ holds $1.39\times150\times0.743+1.3 = 156\unit{mL/L}$. The tissues have taken $50\unit{mL}$ from each litre. At a blood flow of $5\unit{L/min}$ that is

$$
5\unit{L/min}\times50\unit{mL/L} = 250\unit{mL/min},
$$

the resting consumption we began with. Three quarters of the oxygen comes back unused, a reserve that exercise draws on.

Two variations are instructive. Halve the haemoglobin to $75\unit{g/L}$ and leave the lungs healthy. The arterial pressure and saturation do not change, but the content falls to $104\unit{mL/L}$. To give up the same $50\unit{mL}$, the blood must leave the tissues at about $28\unit{mmHg}$ instead of $40$. Then restore the haemoglobin and give pure oxygen, which raises the alveolar pressure to about $660\unit{mmHg}$. The content rises only from $206$ to $229\unit{mL/L}$, and most of the gain is dissolved gas, because the haemoglobin was already nearly full.

## The curve moves

Several conditions change the affinity. A **shift to the right** means a higher $P_{50}$: at a given pressure haemoglobin holds less oxygen. The following shift it to the right:

- **more acid** (lower pH) and **more carbon dioxide**. Together these are the *Bohr effect*. Hydrogen ions bind to sites that stabilise the T state. Carbon dioxide acts mostly by forming acid, and partly by binding to the protein;
- **higher temperature**, which weakens the binding of oxygen;
- **more 2,3-bisphosphoglycerate** (BPG), a by-product of glucose breakdown in red cells, which binds to haemoglobin without oxygen and stabilises it.

The opposite changes shift it to the left. The Bohr effect has a simple measured form: with carbon dioxide as the acid, $\log_{10}P_{50}$ changes by about $-0.5$ for each unit by which the pH rises (somewhat less when the acid is lactic acid). If carbon dioxide from a hard-working muscle brought the local pH down to $7.2$, then

$$
P_{50} = 27\times10^{-0.5\times(7.2-7.4)} = 27\times10^{0.1} = 34\unit{mmHg}.
$$

At $40\unit{mmHg}$ saturation falls from 74% to 61%, so blood that was loaded normally in the lung gives up $78\unit{mL}$ per litre instead of $50$, with no fall in the oxygen pressure around the cells. In the lung, carbon dioxide leaves, the curve returns to the left and loading is helped. The shift is thus largely local and temporary, and it brings most oxygen to the tissue that is most active.

A left shift is useful when loading is the hard part. Fetal haemoglobin has a higher affinity than the mother's, partly because it binds BPG less, and so it can take up oxygen from maternal blood across the placenta.

## Common misconceptions and pitfalls

- **"A normal saturation means enough oxygen."** Saturation is a fraction. In anaemia it may be 97% of far too little haemoglobin.
- **"Partial pressure measures the oxygen in the blood."** Only dissolved oxygen produces the pressure. The bound oxygen, about 98% of the total, is a store that refills it.
- **"Carbon monoxide just occupies some places."** It does bind to the haem iron, very tightly, but it also favours the R state, so the remaining sites release their oxygen less readily. The harm is greater than that of losing the same share of haemoglobin. Ordinary pulse oximeters, which use two colours of light, may read falsely high because they can take it for oxygen.
- **"A right shift is always good."** When the oxygen pressure in the lung is very low, the shift also costs loading.

## Limits, and where this leads

The Hill equation is a fit to the middle of the curve. At very low and very high saturation the measured slope approaches one, because there the first or the last oxygen binds almost alone. Clinical analysers use longer empirical formulas. The numbers here are typical for healthy adults at rest; $P_{50}$, haemoglobin concentration and blood flow vary between people and with altitude, pregnancy and disease.

The page rests on [Alveolar ventilation and gas exchange](alveolar-gas-exchange.md), which sets the pressure at which blood is loaded. The flat top of the curve returns in *Ventilation–perfusion matching*, where it explains why well-ventilated alveoli cannot make up for poorly ventilated ones. *Carbon dioxide transport in blood* treats the mirror image of the Bohr effect: deoxygenated haemoglobin carries more carbon dioxide.
