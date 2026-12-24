---
id: biochemistry/metabolism/photosynthesis
title: "Photosynthesis"
summary: "The light reactions that split water and make ATP and NADPH, the two photosystems, and the fixation of carbon dioxide in the Calvin cycle."
prerequisites: [biochemistry/metabolism/oxidative-phosphorylation, physical-chemistry/photochemistry/photochemical-laws-and-quantum-yield]
tags: [biochemistry, metabolism, photosynthesis, photosystems, calvin-cycle]
aliases: [fotosintesi, fotosintesi clorofilliana, ciclo di Calvin-Benson]
references:
  - title: "Chemistry 2e, Occurrence, Preparation, and Compounds of Oxygen"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68837/index.cnxml"
    license: "CC-BY-4.0"
    note: "Overall equation of photosynthesis from carbon dioxide and water to glucose and oxygen, driven by light and chlorophyll. The mechanism is not covered by this source."
  - title: "Chemistry 2e, Potential, Free Energy, and Equilibrium"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68824/index.cnxml"
    license: "CC-BY-4.0"
    note: "Only the relation ΔG° = −nFE° used for the energy needed to move electrons from water to NADP."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In [oxidative phosphorylation](oxidative-phosphorylation.md) electrons fall from NADH to oxygen, and the fall pays for ATP. Photosynthesis runs electrons the other way, from water up to a coenzyme like NADH, and light pays for the climb. The energised electrons and the ATP made along the way are then used to turn carbon dioxide into sugar. For glucose as the product the balance is

$$
\mathrm{6\,CO_2 + 6\,H_2O \rightarrow C_6H_{12}O_6 + 6\,O_2}
$$

This equation hides two separate sets of reactions. In plants and algae both take place in the chloroplast, but in different places. The **light reactions** occur in the *thylakoid* membrane, which encloses a space called the *lumen*. They split water and make ATP and NADPH. The **Calvin cycle** occurs in the *stroma*, the solution around the thylakoids. It needs no photon itself, but it consumes the ATP and NADPH.

## How large is the climb?

The final acceptor is $\mathrm{NADP^+}$, which differs from $\mathrm{NAD^+}$ by one phosphate group and has nearly the same potential, $E^{\circ\prime}\approx-0.32\unit{V}$ at pH 7. The electrons come from water, whose couple with oxygen lies at $+0.815\unit{V}$:

$$
\mathrm{2\,H_2O + 2\,NADP^+ \rightarrow O_2 + 2\,NADPH + 2\,H^+}
$$

Four electrons move, so with $\Delta_\mathrm{r}G^{\circ\prime}=-nF\,\Delta E^{\circ\prime}$ and $F=96485\unit{C/mol}$,

$$
\Delta_\mathrm{r}G^{\circ\prime} = -4\times96485\unit{C/mol}\times(-0.32-0.815)\unit{V} = +438\unit{kJ/mol}
$$

per mole of $\mathrm{O_2}$. A mole of photons of wavelength $\lambda$ carries $E=N_\mathrm{A}hc/\lambda$, which at $680\unit{nm}$ is $176\unit{kJ/mol}$, or $1.82\unit{eV}$ per photon. One red photon per electron would supply $704\unit{kJ}$, which looks sufficient. It would leave little margin once losses are included and ATP is to be made too. Oxygen-producing organisms use two photons per electron, absorbed by two photosystems in series.

## From a photon to a separated charge

A **photosystem** is a protein complex with a large *antenna* of chlorophylls and carotenoids and one *reaction centre*. A photon absorbed anywhere in the antenna raises a pigment to an excited state, and the excitation, not an electron, hops from pigment to pigment until it reaches the reaction centre. There a special set of chlorophylls, called P680 in photosystem II and P700 in photosystem I after the wavelength in nanometres where they absorb, does the decisive step. The excited pigment gives an electron to a neighbouring acceptor within picoseconds, faster than it could fluoresce or lose the energy as heat:

$$
\mathrm{P^* + A \rightarrow P^+ + A^-}
$$

An excited molecule is a much better electron donor than the same molecule in its ground state. As an estimate, its potential is lower by the photon energy divided by the elementary charge. With $E(\mathrm{P680^+/P680})\approx+1.2\unit{V}$, the excited form has about $1.2-1.82=-0.62\unit{V}$. The same event leaves $\mathrm{P680^+}$, an oxidant strong enough to take electrons from water.

## The Z-scheme

![Potentials at pH 7 of the electron carriers from water to NADPH, with more positive values further down. Water at +0.815 V gives electrons to P680 at +1.2 V. A 680 nm photon lifts them to about −0.62 V. They fall through plastoquinone (PQ), the cytochrome b6f complex and plastocyanin (PC) to P700 at +0.45 V. A 700 nm photon lifts them to about −1.32 V, and they pass through ferredoxin (Fd) to NADPH at −0.32 V.](../../../figures/biochemistry/metabolism/photosynthesis-z-scheme.svg)

Drawn against potential, the path has the shape of a letter Z on its side.

1. **Photosystem II** passes electrons from P680 to **plastoquinone**, a relative of ubiquinone, which takes up protons from the stroma. $\mathrm{P680^+}$ is refilled from water by a cluster of four manganese ions and one calcium ion. The cluster stores four oxidising equivalents, one per photon, before releasing one $\mathrm{O_2}$ and four protons into the lumen.
2. **The cytochrome $b_6f$ complex**, a relative of complex III, oxidises plastoquinol and releases protons into the lumen by a Q cycle. The electrons go to **plastocyanin**, a small copper protein.
3. **Photosystem I** is excited by a second photon and gives an electron to **ferredoxin**, an iron-sulfur protein; plastocyanin refills P700.
4. **Ferredoxin-NADP reductase** collects two electrons and makes NADPH.

The potentials of the bound carriers are rounded, and those of the excited states are estimates.

## Protons and ATP

For each $\mathrm{O_2}$, water oxidation leaves 4 protons in the lumen and the cytochrome complex adds 8, two for each of four electrons: 12 in all. The lumen becomes acidic, and protons return to the stroma through an ATP synthase like that of mitochondria. In thylakoids other ions move and cancel much of the voltage, so the force is mostly a difference in pH, whereas in mitochondria it is mostly electrical.

The rotary ring of the chloroplast enzyme has 14 subunits, so one turn costs 14 protons and makes 3 ATP, or 4.67 protons per ATP. Hence for each $\mathrm{O_2}$ the linear path yields

$$
\frac{12}{14/3} = 2.57\ \mathrm{ATP} \qquad\text{and}\qquad 2\ \mathrm{NADPH}
$$

Electrons can also return from ferredoxin to plastoquinone. This **cyclic electron flow** around photosystem I pumps protons and makes ATP, without oxygen or NADPH.

## The Calvin cycle

The Calvin cycle has three stages, best counted for three molecules of $\mathrm{CO_2}$.

1. **Fixation.** The enzyme **rubisco** adds $\mathrm{CO_2}$ to ribulose 1,5-bisphosphate, a sugar with five carbons. The six-carbon product is cut by water into two molecules of 3-phosphoglycerate. Three $\mathrm{CO_2}$ give six of them.
2. **Reduction.** Each 3-phosphoglycerate receives a phosphate from ATP and is reduced by NADPH to glyceraldehyde 3-phosphate. This uses 6 ATP and 6 NADPH.
3. **Regeneration.** One of the six three-carbon sugars is the net product. The other five, with 15 carbons, are rearranged into three five-carbon sugars, and 3 ATP convert these to ribulose 1,5-bisphosphate.

The carbon count closes: $3\times5+3\times1=18=6\times3$, then $18=3+15$. The cost is 9 ATP and 6 NADPH per three $\mathrm{CO_2}$, that is **3 ATP and 2 NADPH per $\mathrm{CO_2}$**. The product feeds the synthesis of sucrose, starch and the rest of the plant.

## Worked example: photons per carbon and efficiency

Two NADPH per $\mathrm{CO_2}$ require four electrons, each lifted twice, so at least 8 photons. The quantum yield for $\mathrm{O_2}$ is therefore at most $1/8=0.125$ on this scheme. The same 8 photons give 2.57 ATP, but 3 are needed: the missing 0.43 ATP must come from cyclic flow or other routes, which raises the demand a little.

Eight moles of photons at $680\unit{nm}$ carry $8\times176=1407\unit{kJ}$. Burning glucose releases about $2880\unit{kJ/mol}$ of Gibbs energy, so storing one mole of carbon as glucose needs $2880/6=480\unit{kJ}$. The ratio is $480/1407=0.34$. That is an upper estimate for red light. In sunlight, leaves do far worse: about half of the energy lies outside the usable wavelengths, the excess energy of blue photons becomes heat, and bright light saturates the enzymes.

## Limits and common mistakes

- *The oxygen released comes from water, not from carbon dioxide.* Water loses electrons in photosystem II, while the Calvin cycle never releases $\mathrm{O_2}$.
- *"Dark reactions" do not belong to the night.* The Calvin cycle runs mostly in the light, because it needs fresh ATP and NADPH and several of its enzymes are switched on by light.
- *Photosystem II works before photosystem I.* The numbers follow the order of discovery.
- *Glucose is not the direct product.* The cycle exports a three-carbon sugar phosphate.
- *Rubisco is not perfectly selective.* It also adds $\mathrm{O_2}$ to its substrate, starting a costly salvage route called photorespiration. Plants such as maize concentrate $\mathrm{CO_2}$ around the enzyme, at the price of extra ATP.
- Not every photosynthesis makes oxygen: several groups of bacteria have one photosystem and use donors other than water, such as hydrogen sulfide.

## Connections

The page combines the photon counting of [photochemical laws and quantum yield](../../physical-chemistry/photochemistry/photochemical-laws-and-quantum-yield.md) with the proton-motive force of [oxidative phosphorylation](oxidative-phosphorylation.md). Several steps of the Calvin cycle are those of [glycolysis](glycolysis.md) in reverse, with NADPH in place of NADH. The sugar and oxygen produced are the starting materials of respiration in plants and animals alike.
