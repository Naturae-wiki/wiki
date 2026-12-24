---
id: physiology/endocrine-physiology/hormone-signalling
title: "Hormone signalling"
summary: "How hormones are made, carried in the blood and recognised by target cells, and how peptide and steroid hormones differ in their action."
prerequisites: [physiology/cell-physiology/receptors-and-second-messengers, anatomy/nervous-and-endocrine-systems/endocrine-gland-anatomy]
tags: [physiology, endocrine-system, hormones, receptors, carrier-proteins, half-life]
aliases: [segnalazione ormonale, meccanismo d'azione degli ormoni, ormoni peptidici e steroidei]
references:
  - title: "Hormone"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hormone"
    license: "CC-BY-SA-4.0"
    note: "Chemical classes, prohormones, carrier proteins as reservoir, surface and intracellular receptors, tropic hormones, origin of the word."
  - title: "Thyroid"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thyroid"
    license: "CC-BY-SA-4.0"
    note: "Proportions of T4 and T3 secreted, carrier proteins in the blood, free fractions of 0.03 % and 0.3 %."
  - title: "A New Perspective on Thyroid Hormones: Crosstalk with Reproductive Hormones in Females"
    author: "B. Ren, Y. Zhu"
    url: "https://doi.org/10.3390/ijms23052708"
    license: "CC-BY-4.0"
    note: "Entry of T3 through membrane transporters, nuclear receptors of thyroid and steroid hormones, non-genomic effects, peptide hormones at surface receptors."
  - title: "The Physiology of Insulin Clearance"
    author: "R. N. Bergman, M. Kabir, M. Ader"
    url: "https://doi.org/10.3390/ijms23031826"
    license: "CC-BY-4.0"
    note: "Removal of insulin on its first passage through the liver, and how widely it varies."
  - title: "Adrenocortical Zonation, Renewal, and Remodeling"
    author: "M. Pihlajoki, J. Dörner, R. S. Cochran, M. Heikinheimo, D. B. Wilson"
    url: "https://doi.org/10.3389/fendo.2015.00027"
    license: "CC-BY-4.0"
    note: "Synthesis of steroid hormones from cholesterol by a chain of enzymes, and its control by corticotropin and angiotensin II."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A nerve sends its message along a private line to a few chosen cells. A gland does the opposite: it broadcasts. It drops a chemical, a **hormone**, into the blood, and within about a minute the circulation has offered it to nearly every cell in the body. Yet only some cells respond. The selection happens at the receiver: a cell answers a hormone only if it carries a **receptor** that fits, and such a cell is called a **target cell**. The word comes from a Greek verb meaning *to set in motion*, and Ernest Starling introduced it in 1905.

So a complete account has four stages: the hormone is made, released, carried and recognised. One property of the molecule, whether it dissolves better in water or in fat, decides most of what happens at each stage.

## Making and releasing a hormone

Hormones fall into a few chemical families.

- **Peptides and proteins**, such as insulin, glucagon and growth hormone, are chains of amino acids. The cell makes them as longer precursors (*prohormones*), cuts them to size and packs them in membrane-bound granules. A signal, usually a rise of calcium in the cell, makes granules release their contents into the blood.
- **Steroids**, such as cortisol, aldosterone, testosterone and oestradiol, are built from cholesterol by a chain of enzymes. They slip through membranes, so they cannot be held in a granule. A gland that needs more steroid must make it then and there; to stimulate the gland is to stimulate the enzymes and their supply of cholesterol.
- **Amines** come from single amino acids and divide into two camps. Adrenaline is water-soluble, is stored in granules and behaves like a peptide. **Thyroid hormones** are poorly soluble in water and behave in most ways like steroids, except that the [thyroid follicles](../../anatomy/nervous-and-endocrine-systems/endocrine-gland-anatomy.md) keep a large store of them, bound to a protein.

## Carrying it: free and bound

Water-soluble hormones mostly travel dissolved in plasma. Fat-soluble ones ride on **carrier proteins** made mainly by the liver, some made for one hormone, such as *thyroxine-binding globulin*, and some general, such as albumin. Binding is reversible, and hormone molecules hop on and off:

$$
\text{hormone} + \text{carrier} \rightleftharpoons \text{hormone–carrier complex} .
$$

Only the **free** molecules can leave the capillary easily, enter cells, meet a receptor or be broken down. The bound ones are a reserve. The free share can be strikingly small. The thyroid releases two hormones, T4 (thyroxine, 80 to $90\,\%$ of the output) and the more active T3; only about $0.03\,\%$ of the T4 in blood and $0.3\,\%$ of the T3 is free.

## Recognising it: outside or inside

![Left: a peptide hormone, glucagon, travels free in blood and binds a surface receptor; a second messenger changes proteins already present, within seconds to minutes. Middle: a steroid, cortisol, travels mostly on carriers; free molecules cross the membrane, bind a receptor inside and change which genes are read, over tens of minutes to hours. Right: computed blood level after secretion stops. With all hormone free the half-life is 3 minutes, with 10 % free 30 minutes, with 1 % free 300 minutes.](../../../figures/physiology/endocrine-physiology/hormone-signalling.svg)

A **peptide** cannot cross the cell membrane, so its receptor stands on the surface. What follows is the subject of [Receptors and second messengers](../cell-physiology/receptors-and-second-messengers.md): a messenger such as cyclic AMP rises, or a chain of phosphorylations starts, and proteins *that are already there* are switched on or off. The effect begins within seconds to minutes and ends soon after the hormone has gone.

A **steroid** passes through the membrane and binds a receptor in the cytoplasm or the nucleus. The pair attaches to DNA and changes which genes are read. The cell must then make new RNA and new protein, so the main effect takes tens of minutes to hours to appear, and it outlasts the hormone, because the new proteins stay until they are broken down. Thyroid hormones also act on receptors in the nucleus, but they enter with the help of transport proteins in the membrane.

| | peptide, adrenaline | steroid, thyroid hormone |
|---|---|---|
| store | granules | none (steroid); follicle (thyroid) |
| transport in blood | mostly free | mostly bound |
| receptor | cell surface | inside the cell |
| first main effect | seconds to minutes | tens of minutes to days |
| stay in blood | usually minutes | usually longer |

## Why binding lengthens the stay: a derivation

Let the amount of a hormone in a volume $V$ of blood give a total concentration $H$, of which a constant fraction $f$ is free. The gland adds hormone at a rate $S$ (amount per minute). Cells and organs remove only the free hormone; the **clearance** $Q$ is the volume of plasma that would have to be emptied of free hormone each minute to account for the loss. Counting what comes in and goes out,

$$
V\frac{\dd H}{\dd t} = S - Q f H .
$$

**Steady state.** With no change, $S = Q f H$. The free concentration is

$$
fH = \frac{S}{Q},
$$

and the fraction $f$ has disappeared from the right-hand side. In the long run the free level is set by secretion and removal, not by the carrier.

**After secretion stops.** With $S = 0$ the equation says that $H$ falls at a rate proportional to itself, $\dd H/\dd t = -(Qf/V)H$, so $H = H_0 e^{-(Qf/V)t}$. Setting $H = H_0/2$ gives the **half-life**

$$
t_{1/2} = \frac{\ln 2\; V}{f\,Q} .
$$

A smaller free fraction means a longer half-life, in exact inverse proportion.

## Worked example

Invent a small hormone that, if entirely free, would have a half-life of $3\unit{min}$. Now give it a carrier that leaves only $f = 0.0003$ free, the figure for T4, and keep $V$ and $Q$ the same:

$$
t_{1/2} = \frac{3\unit{min}}{0.0003} = 10\,000\unit{min} \approx 6.9\unit{days} .
$$

Binding alone has turned a signal of minutes into one of a week. With $f = 0.003$, the figure for T3, the same formula gives $1000\unit{min}$, or $17\unit{hours}$: ten times less. The invented starting value makes these illustrations, not measurements, but the direction is right: T4 is the slow reserve and T3 the faster, more active form.

**Checks.** The unit of $V/Q$ is mL divided by mL per minute, a time. If $f = 1$ the formula returns the half-life of the free hormone. If $f \to 0$ nothing can be removed, and the half-life grows without limit.

**What if the liver makes twice as much carrier?** At first more hormone is caught and the free level dips; the gland is then driven by [negative feedback](../homeostasis/homeostasis-and-feedback.md) to refill the reserve. When steady state returns, total hormone is about twice as high but $fH = S/Q$ is back where it was. A blood test of *total* hormone would look abnormal in a person whose cells receive a normal signal.

## Switching a hormone off

A signal that cannot end is not a signal. Peptides are cut up by enzymes, chiefly in the liver and kidney. Insulin, for example, reaches the liver before the general circulation, and in dogs about half was removed on that first pass; estimates in people varied widely, from about 10 to $80\,\%$ in one group of adults without diabetes. Steroids are made water-soluble by the liver and excreted. The target cell plays its part too, by withdrawing or uncoupling its receptors when stimulation lasts.

## Misconceptions and limits

- **"The hormone decides the effect."** The cell does. The same hormone can have different effects in two tissues with different receptors or different machinery.
- **"Peptides are fast, steroids slow, without exception."** Peptide signals such as insulin also change gene activity, over hours. Steroid and thyroid hormones have some rapid effects that do not pass through genes.
- **"Bound hormone is wasted."** It smooths out the bursts of secretion and spreads a poorly soluble molecule evenly through the tissues.
- The derivation treats blood as one stirred volume and $f$ as constant. Real hormones spread into tissues, are released in pulses, and may fill their carrier when the level is high.

## Place in the wiki

This page joins the receptors of the cell to the glands of the body. *The hypothalamic–pituitary axis* shows hormones that control other glands, *Thyroid hormones*, *Adrenal hormones and the stress response* and *Regulation of blood glucose* apply the scheme, and *Drug–receptor interactions* treats binding to a receptor quantitatively.
