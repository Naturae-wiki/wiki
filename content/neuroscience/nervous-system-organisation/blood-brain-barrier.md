---
id: neuroscience/nervous-system-organisation/blood-brain-barrier
title: "Blood-brain barrier"
summary: "The tight endothelial barrier, supported by astrocytes, that controls which substances pass from the blood into brain tissue."
prerequisites: [neuroscience/neurons-and-synapses/glial-cells, physiology/cell-physiology/membrane-transport]
tags: [neuroscience, blood-brain-barrier, endothelium, tight-junctions, astrocytes, glut1, p-glycoprotein]
aliases: [barriera ematoencefalica, barriera emato-encefalica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "A blood–brain barrier overview on structure, function, impairment, and biomarkers of integrity"
    author: "H. Kadry, B. Noorani, L. Cucullo"
    url: "https://doi.org/10.1186/s12987-020-00230-3"
    license: "CC-BY-4.0"
    note: "Dye experiments, surface area, cells of the wall, claudins and occludin, routes of transport, size and hydrogen bonds, potassium, disease."
  - title: "Modulation of the Blood–Brain Barrier for Drug Delivery to Brain"
    author: "L. Han"
    url: "https://doi.org/10.3390/pharmaceutics13122024"
    license: "CC-BY-4.0"
    note: "Claudin-5 and small molecules, few vesicles and Mfsd2a, GLUT1, efflux pumps, opening the barrier by osmosis or focused ultrasound."
  - title: "Blood-Brain Barrier Dysfunction in CNS Disorders and Putative Therapeutic Targets: An Overview"
    author: "S. R. Archie, A. Al Shoyaib, L. Cucullo"
    url: "https://doi.org/10.3390/pharmaceutics13111779"
    license: "CC-BY-4.0"
    note: "Number of pericytes, barrier in stroke, multiple sclerosis and epilepsy, GLUT1 deficiency and seizures."
  - title: "New aspects in fenestrated capillary and tissue dynamics in the sensory circumventricular organs of adult brains"
    author: "S. Miyata"
    url: "https://doi.org/10.3389/fnins.2015.00390"
    license: "CC-BY-4.0"
    note: "Circumventricular organs, their fenestrated capillaries and tasks, the area postrema and vomiting, a second barrier around them."
---
The blood changes all the time. After a meal it fills with glucose and amino acids. During exercise its potassium rises. It carries hormones, waste, drugs, and sometimes bacteria. Most organs can live with this. Neurons cannot: they signal with small movements of ions and tiny amounts of transmitter, and a few extra millimoles of potassium, or a dose of glutamate from the last meal, would disturb them.

The **blood–brain barrier** is the property of the brain's small vessels that separates the two worlds. It is not a membrane wrapped around the brain. It is the wall of nearly every capillary inside it. Nor is it simply a wall: it is a border with guarded gates, letting in what the brain needs and sending back much of what it does not.

An early sign of it was a dye. Paul Ehrlich found that certain dyes injected into the blood stained most organs but not the brain. His associate Goldmann put such a dye into the cerebrospinal fluid instead. Now the brain was stained, and the rest of the body was not. So brain tissue *could* take up the dye; something stood between it and the blood.

## What the wall is made of

In most tissues, small dissolved molecules slip out of a capillary through the gaps between its cells. In the brain three things are different.

- **The gaps are closed.** Neighbouring endothelial cells are joined by **tight junctions**, rows of proteins such as *claudin-5* and *occludin* that link one membrane to the next.
- **There are no windows.** The cells lack the pores, or *fenestrations*, found in the capillaries of glands and kidneys.
- **There is little traffic in vesicles.** Few vesicles cross the cell, partly because of the lipid composition of its membrane.

A substance must therefore pass *through* a living cell, across two membranes. That gives the cell the power to choose.

The endothelial cells do not make this barrier alone. **Pericytes** lie against them in a shared basement membrane, and are more numerous here than in the vessels of other tissues. The end-feet of [astrocytes](../neurons-and-synapses/glial-cells.md) cover almost all of the outer surface. Grafts show how much this company matters. When brain tissue from a quail embryo was placed in the body cavity of a chick embryo, the vessels that grew into it formed a barrier. When tissue from the body cavity was placed in the brain, its vessels leaked. The neighbourhood, then, teaches the endothelium to be a barrier.

Together the capillaries of an adult human brain offer a surface estimated at $12$ to $18\unit{m^2}$.

## Five ways to meet the wall

![Left, a capillary wall of two endothelial cells joined by tight junctions, with a pericyte and astrocyte end-feet outside, and five routes: blocked between cells, dissolving through, by carrier, pumped back, and in vesicles. Right, the share taken up in one pass against permeability times surface divided by flow, with points at 95, 26 and 3 per cent](../../../figures/neuroscience/nervous-system-organisation/blood-brain-barrier.svg)

*Left: the routes, not to scale. Right: the curve derived below; A, B and C differ by factors of ten in permeability.*

1. **Between the cells.** This path is almost closed, even to ions.
2. **Through the membranes.** Oxygen and carbon dioxide cross freely, as do many small molecules that dissolve in fat.
3. **By carrier.** Glucose is too polar to dissolve in the membrane. It enters by [facilitated diffusion](../../physiology/cell-physiology/membrane-transport.md) through the carrier **GLUT1**. Other carriers bring amino acids.
4. **Back out.** Pumps driven by ATP, above all **P-glycoprotein**, stand on the blood side. They catch many foreign molecules that have entered the cell and return them to the blood.
5. **In vesicles.** A few large molecules, such as the iron carrier transferrin, bind to a receptor and are carried across in a vesicle.

The barrier also controls the salt solution around the neurons. The potassium of brain fluid is held at about $2.5$ to $2.9\unit{mmol/L}$, while in plasma it is about $4.5\unit{mmol/L}$ and varies.

## Worked example: how much gets in during one pass

Blood spends only a short time in a brain capillary. What fraction $E$ of a substance leaves it on the way?

Let blood flow at rate $F$ through capillaries of total surface $S$ and permeability $P$. Suppose the concentration on the brain side is negligible. Over a small piece of wall $\dd S$, the amount leaving per unit time is $P\,c\,\dd S$, and it must equal the loss from the stream:

$$
F\,\dd c = -P\,c\,\dd S \quad\Longrightarrow\quad c_\text{out} = c_\text{in}\,e^{-PS/F} .
$$

The fraction extracted is therefore

$$
E = 1 - \frac{c_\text{out}}{c_\text{in}} = 1 - e^{-PS/F} .
$$

The number $PS/F$ compares the speed of crossing with the speed of flowing past.

Now take a small fat-soluble molecule A, with an assumed $PS/F = 3$. A rule of thumb from drug research says that each *pair* of extra hydrogen bonds with water lowers the permeability about tenfold. Give A two more, to make B, and two more again, to make C.

| Molecule | $PS/F$ | Extracted in one pass |
|---|---|---|
| A | $3$ | $95\%$ |
| B | $0.3$ | $26\%$ |
| C | $0.03$ | $3\%$ |

Four hydrogen bonds separate a molecule that nearly all leaves the blood from one that nearly all stays.

**Two limits.** When $PS/F$ is small, $E \approx PS/F$, and the uptake per unit time, $FEc_\text{in} = PSc_\text{in}$, does not depend on flow: the *wall* decides. When $PS/F$ is large, $E \to 1$ and the uptake is $Fc_\text{in}$: the *blood flow* decides, and a still greater permeability brings nothing. Tracers of type A can therefore be used to measure blood flow, and tracers of type C to test whether the barrier leaks.

The formula ignores carriers and pumps. A good substrate of P-glycoprotein enters far less than its solubility in fat would suggest.

## Where the barrier is missing, and where it fails

A few small regions near the midline, the **circumventricular organs**, have fenestrated capillaries. Some sample the blood: the *area postrema* in the medulla responds to toxic substances and can trigger vomiting, and others respond to salt and hormones that control thirst. Others release hormones into the blood, as the posterior pituitary does. Cells around these regions form a second barrier that shields the rest of the brain.

In **disease** the barrier can open. In stroke, tight junctions and pericytes are damaged, and fluid and proteins enter the tissue. In *multiple sclerosis*, leakage accompanies the entry of immune cells. Leaked albumin and other plasma proteins act on astrocytes and neurons and may favour seizures. In Alzheimer's disease changes of the barrier are reported, but how far they are cause or consequence is not settled. The carriers matter too: people with an inherited shortage of GLUT1 can have epilepsy although the wall is tight, because the brain receives too little glucose.

For **medicines** the barrier is an obstacle. More than $98\%$ of small molecules are said not to cross it in useful amounts, and most large ones do not either. Methods to open it for a while, with a concentrated solution of mannitol or with focused ultrasound and microbubbles, are used or studied in specialised centres. They carry a price: whatever else is in the blood may enter as well.

## Misconceptions and limits

- **"The astrocytes are the barrier."** In mammals the seal is made by the endothelial cells. Astrocytes and pericytes help to induce and maintain it.
- **"Small molecules pass, large ones do not."** Glucose is small and needs a carrier. Transferrin is large and gets through. Solubility in fat, hydrogen bonds, carriers and pumps matter as well as size.
- **"It is the only barrier."** The *choroid plexus*, which makes most of the cerebrospinal fluid, has leaky capillaries, and there the seal lies in the epithelium above them. The arachnoid forms a third border.
- **"The barrier is fixed."** It changes with inflammation, drugs and disease.
- Many measurements come from rodents or from cells in culture, which are usually leakier than vessels in the living brain.

## Place in the wiki

This page applies [membrane transport](../../physiology/cell-physiology/membrane-transport.md) to a whole organ and continues the story of the end-feet begun in [Glial cells](../neurons-and-synapses/glial-cells.md). *Hypothalamus* describes regions that use the gaps in the barrier, *Stroke and cerebral ischaemia* and *Multiple sclerosis* what follows when it breaks, and *Volume of distribution* the spread of drugs through the body.
