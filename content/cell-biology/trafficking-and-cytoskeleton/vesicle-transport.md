---
id: cell-biology/trafficking-and-cytoskeleton/vesicle-transport
title: "Vesicle transport"
summary: "Coat proteins that bud vesicles, Rab proteins that address them and SNARE proteins that fuse them with the target membrane."
prerequisites: [cell-biology/organelles-and-compartments/golgi-apparatus]
tags: [vesicles, coat-proteins, rab-proteins, snare-proteins, membrane-fusion]
aliases: [trasporto vescicolare, traffico vescicolare]
references:
  - title: "Structure of the complete, membrane-assembled COPII coat reveals a complex interaction network"
    author: "Joshua Hutchings, Viktoriya G. Stancheva, Nick R. Brown, Alan C. M. Cheung, Elizabeth A. Miller, Giulia Zanetti"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8016994/"
    license: "CC-BY-4.0"
    note: "Five COPII proteins in two layers, helix of Sar1-GTP, Sec23 as GAP, Sec24 as cargo receptor, inner coat able to remodel membranes, large cargo."
  - title: "Common intermediates and kinetics, but different energetics, in the assembly of SNARE proteins"
    author: "Sylvain Zorman, Aleksander A. Rebane, Lu Ma, Guangcan Yang, Matthew A. Molski, Jeff Coleman, Frederic Pincet, James E. Rothman, Yongli Zhang"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4166003/"
    license: "CC-BY-4.0"
    note: "Parallel four-helix bundle, stepwise zippering, 27 and 13 k_BT for the C-terminal part, neuronal SNAREs, fusion in 0.2 ms and in minutes."
  - title: "Biology 2e, The Endomembrane System and Proteins"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66452/index.cnxml"
    license: "CC-BY-4.0"
    note: "Transport vesicles from the ER to the Golgi and on to the plasma membrane; fate of membrane proteins."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The compartments of a eukaryotic cell are closed by membranes, yet proteins and lipids pass between them all the time. Much of this traffic travels in **vesicles**: small membrane spheres that pinch off one compartment, the donor, and merge with another, the target. The cargo never has to cross a lipid bilayer. The scheme raises three problems. A nearly flat membrane must be bent into a sphere with the right cargo inside; the sphere must find the right target among many; and two membranes that do not fuse by themselves must be made to do so. Broadly, coats solve the first problem, Rab proteins and tethers the second, and SNARE proteins the third.

## Budding: a coat that selects and bends

A **coat** is a protein layer that assembles on the cytosolic face of the donor membrane. It does two jobs at once: it gathers cargo and it helps to curve the membrane. Three coats are the best known.

| Coat | Main route | GTPase that starts it |
|---|---|---|
| COPII | ER to Golgi | Sar1 |
| COPI | Golgi back to the ER, and between cisternae | Arf1 |
| Clathrin with adaptors | trans-Golgi network to endosomes; plasma membrane inwards | Arf1 at the Golgi |

At the plasma membrane clathrin is recruited without an Arf playing the same starting role; a lipid of that membrane and its adaptor protein AP2 mark the site instead.

COPII shows the logic step by step.

1. Sar1 is a small **GTPase**, a protein that switches shape according to whether it holds GTP or GDP. When an exchange factor in the ER membrane loads it with GTP, it exposes a helix with one oily side, which sinks into the membrane.
2. Sar1-GTP recruits the pair Sec23/Sec24. Sec24 binds sorting signals on the cytosolic tails of cargo proteins. Soluble cargo in the lumen can be gathered through receptors that span the membrane.
3. Sec13/Sec31 joins as an outer cage and links the inner units together.
4. The bud closes and separates.
5. Sec23 speeds up GTP hydrolysis by Sar1. In the GDP state Sar1 lets go, and the coat is destabilised.

The last step matters as much as the first. A vesicle still wrapped in its coat would hide the proteins needed for fusion. The GTPase acts as a timer: it lets the coat form, then makes it temporary. Clathrin is removed differently, by the ATP-consuming chaperone Hsc70.

It was long assumed that the outer cage alone imposes the curvature. Experiments with mutant COPII proteins show that the inner layer can also remodel membranes, with the outer layer organising it. The division of labour is still being studied.

## What does bending cost?

Treat the membrane as a thin elastic sheet. For a sphere of radius $R$ made from a symmetric flat membrane, the bending energy per unit area is $\frac{1}{2}\kappa(2/R)^2$, where $\kappa$ is the bending stiffness. Multiplying by the area,

$$
E = \frac{1}{2}\,\kappa\left(\frac{2}{R}\right)^2 4\pi R^2 = 8\pi\kappa .
$$

The radius cancels. With an assumed but typical $\kappa = 20\,k_BT$, the cost is $E \approx 500\,k_BT$ for a small vesicle or a large one. Thermal motion will practically never supply that much, so proteins must.

The cost is shared among the coat units. A patch of area $a$ has to provide

$$
\varepsilon = \frac{2\kappa a}{R^2}.
$$

**Example.** Take $R = 40\unit{nm}$ and a patch $a = 100\unit{nm^2}$, the scale of one protein. Then $\varepsilon = 2\times 20\times 100/1600 = 2.5\,k_BT$. The vesicle has an area of $4\pi R^2 \approx 20\,100\unit{nm^2}$, or about 201 patches, and $201 \times 2.5 \approx 500$, as it should. An energy of $2.5\,k_BT$ is that of a weak protein contact, so hundreds of weak contacts can do together what no single one could. At $R = 25\unit{nm}$ the demand rises to $6.4\,k_BT$ per patch.

As $R$ grows, $\varepsilon$ tends to zero: a large carrier is easy to curve but needs more coat. The estimate leaves out membrane tension, the energy term linked to separating one closed membrane into two (it is also independent of $R$ and can be a sizeable fraction of $8\pi\kappa$), the work of cutting the neck, and lipids or proteins that favour curvature by themselves.

![Panel a: a round of transport from a donor to a target membrane in four stages. A vesicle buds with a coat drawn as squares, loses the coat, carries a Rab protein that finds a tether, and docks and fuses as SNARE proteins of the two membranes zip together. Panel b: bending energy required per 100 square nanometres of coat against vesicle radius; it falls from 10 thermal units at 20 nm to 2.5 at 40 nm and 0.6 at 80 nm, while the total stays near 500.](../../../figures/cell-biology/trafficking-and-cytoskeleton/vesicle-budding-and-fusion.svg)

## Addressing: Rab proteins and tethers

An uncoated vesicle is moved by diffusion or by motor proteins. Recognition begins with **Rab proteins**, a large family of small GTPases; humans have more than 60. Different Rabs mark different membranes. Rab5, for example, is typical of early endosomes and Rab7 of late ones.

A Rab cycles between two states. With GDP it can be held in the cytosol by a protein that covers its lipid tail. At the right membrane an exchange factor loads it with GTP; it then stays in the membrane and binds **effectors**. Some effectors are motors. Others are **tethers**, long proteins or protein complexes that catch a vesicle at a distance, before the membranes touch. GTP hydrolysis eventually ends the signal and allows the Rab to be recycled.

The address is therefore not a single label. It is a combination: the Rab, the lipids of the membrane, the tether and the SNAREs all have to agree. Several moderately selective steps in series give a more reliable choice than one.

## Fusion: SNARE proteins zip up

**SNAREs** are mostly membrane-anchored proteins with a characteristic stretch of about 60 to 70 amino acids. Those on the vesicle are called v-SNAREs and those on the target t-SNAREs. When they meet, four such stretches wind into a parallel **four-helix bundle**. At the synapse of a neuron, synaptobrevin on the vesicle gives one helix, syntaxin on the plasma membrane another, and SNAP-25 the other two.

The bundle forms from the end far from the membranes towards the anchors, like a zip. As it closes, it drags the membranes together, squeezing out the water between them. Lipids of the facing layers mix, a **fusion pore** opens, and the two interiors become continuous.

Afterwards all SNAREs of the complex sit in the same membrane, tightly bound and useless. The ATPase **NSF**, with its partner α-SNAP, pulls them apart so that they can be used again. The energy that drives fusion is thus stored beforehand, and ATP pays for it when the SNAREs are recharged.

## Check: measured zipping energies

Optical tweezers can unzip a single complex. Closing the membrane-near half releases about $27\,k_BT$ in neuronal SNAREs and about $13\,k_BT$ in a yeast set that acts at the plasma membrane. If the whole difference lowered the barrier to fusion, the rate would change by up to $e^{14} \approx 10^6$. Synaptic vesicles can fuse within about $0.2\unit{ms}$ of a signal, whereas yeast vacuoles take minutes; one minute is $3\times10^5$ times longer. The comparison only shows that the size of the effect is plausible. The vacuole uses other SNAREs, and the number of complexes, their regulators and the lipids also matter.

## Common mistakes and limits

- **"The coat guides the vesicle to its target."** Most of the coat is usually shed before fusion, although parts of it may help in tethering.
- **"Rab proteins fuse membranes."** They recruit the factors that bring membranes together. The SNAREs do the mechanical work.
- **"SNAREs alone fix the address."** Some pair with several partners, at least in the test tube.
- **"ATP is burnt at the moment of fusion."** NSF uses it mainly to separate spent complexes.
- **"Every carrier is a small sphere."** Procollagen needs larger carriers, and tubules are common. Mitochondria import most of their proteins through translocators, not in vesicles.

## Connections

The [Golgi apparatus](../organelles-and-compartments/golgi-apparatus.md) is both a target of COPII carriers and a source of COPI and clathrin vesicles; the machinery here is what its transport models rely on. *Endocytosis and exocytosis* applies the same steps at the plasma membrane, where fusion can wait for a calcium signal and the area of the cell surface must be kept in balance.
