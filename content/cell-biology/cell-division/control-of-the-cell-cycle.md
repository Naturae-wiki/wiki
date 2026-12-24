---
id: cell-biology/cell-division/control-of-the-cell-cycle
title: "Control of the cell cycle"
summary: "Cyclins and cyclin-dependent kinases as the engine of the cycle, and the checkpoints that halt it when something is wrong."
prerequisites: [cell-biology/cell-division/cell-cycle, cell-biology/cells-in-tissues/kinase-cascades]
tags: [cell-biology, cell-cycle, cyclins, cyclin-dependent-kinases, checkpoints, bistability]
aliases: [controllo del ciclo cellulare, regolazione del ciclo cellulare, punti di controllo del ciclo cellulare]
references:
  - title: "Biology 2e, Control of the Cell Cycle"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66479/index.cnxml"
    license: "CC-BY-4.0"
    note: "Three checkpoints and what they monitor, rise and fall of cyclins with stable Cdk levels, activating phosphorylation, Rb and E2F, p53 and p21."
  - title: "Greatwall-Endosulfine: A Molecular Switch that Regulates PP2A/B55 Protein Phosphatase Activity in Dividing and Quiescent Cells"
    author: "N. García-Blanco, A. Vázquez-Bolado, S. Moreno"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6941129/"
    license: "CC-BY-4.0"
    note: "Cdk activity levels in G1, S and M, Wee1 and Cdc25 on tyrosine 15 and their feedback, PP2A/B55 and Greatwall, two interlinked bistable switches, mitotic exit."
  - title: "Cyclin-dependent kinase"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cyclin-dependent_kinase"
    license: "CC-BY-SA-4.0"
    note: "Cyclin partners of Cdk1, Cdk2, Cdk4 and Cdk6, activating threonine, INK4 and CIP/KIP inhibitor families."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A cell that divides must copy its DNA once, then separate the copies, in that order and without leaving either job half done. The order is imposed by a small set of protein kinases whose activity rises and falls once per cycle. Around this engine sit surveillance systems, the **checkpoints**, that can hold it still while a fault is repaired.

The picture to keep in mind is a washing machine whose programme advances by itself, but whose door sensor and water sensor can stop it. Two features make the biological version reliable: its steps are switched, not dialled, and some of them destroy the proteins that came before, so that the cycle runs in one direction.

## The engine: cyclins and their kinases

A **cyclin-dependent kinase** (Cdk) has almost no activity alone. Three conditions make it work.

1. **A cyclin must bind.** Cyclins reshape the catalytic site and help to choose the substrates. Cdk levels stay fairly steady through the cycle; most cyclins are made and destroyed within it.
2. **A threonine on the activation loop must be phosphorylated**, by a Cdk-activating kinase.
3. **Brakes must be off.** The kinase **Wee1** adds an inhibitory phosphate to tyrosine 15 of Cdk1, and the phosphatase **Cdc25** removes it. Inhibitor proteins can also bind: the INK4 family (such as p16) blocks Cdk4 and Cdk6, and the CIP/KIP family (such as p21 and p27) acts mainly on complexes of Cdk2.

In mammalian cells the main partnerships follow one another:

| Complex | When active | Main job |
|---|---|---|
| cyclin D with Cdk4 or Cdk6 | G1 | begins to release the block on S-phase genes |
| cyclin E with Cdk2 | end of G1 | commits the cell to S |
| cyclin A with Cdk2, then Cdk1 | S to early M | drives replication, prepares mitosis |
| cyclin B with Cdk1 | M | condenses chromosomes, builds the spindle |

Yeasts run the whole cycle with one main Cdk and changing cyclins. This suggests that the *amount* of activity matters as well as the partner. Low activity in G1 lets DNA be prepared for replication, an intermediate level starts replication, and a high level starts mitosis. Because activity stays up from S to M, new origins cannot be prepared in that time, and the DNA is normally copied only once.

## Entering S phase: the G1 decision

Growth factors act through the cascade from Ras to ERK, and one result is more **cyclin D**. Then:

1. Cyclin D with Cdk4 or Cdk6 begins to phosphorylate the **retinoblastoma protein**, Rb.
2. Rb with few phosphates holds the transcription factor **E2F** and keeps its genes silent. As phosphates accumulate, Rb lets go.
3. Free E2F switches on genes for replication and for cyclin E.
4. Cyclin E with Cdk2 phosphorylates more Rb. The loop feeds itself.

Past this point, the **restriction point** of mammalian cells, the cycle usually continues even if the growth factors are taken away. The corresponding point in yeast is called *Start*. A cell that does not reach it may leave the cycle for the resting state G0.

## Entering mitosis: a switch with two thresholds

During G2, cyclin B accumulates and binds Cdk1, but Wee1 keeps most complexes inactive. Active Cdk1 phosphorylates both of its regulators: it *activates* Cdc25 and *inhibits* Wee1. So a little active Cdk1 makes more. The page on kinase cascades noted that positive feedback with a steep response can be bistable; here we can compute it.

Let $c$ be the total cyclin B–Cdk1 and $a$ its active part, in units of the activity at which the feedback is half engaged. Let $h = a^4/(1+a^4)$ describe a steep feedback, and let the rate constants of Cdc25 and Wee1 be, in relative units,

$$
D = 0.2 + 0.8h, \qquad W = 1 - 0.8h .
$$

At steady state activation balances inhibition, $D(c-a) = Wa$. Therefore

$$
c = a\,\frac{D+W}{D} = \frac{1.2\,a}{0.2+0.8h} = \frac{6a}{1+4h}.
$$

The numbers are illustrative, not measured. **Try $c = 2.2$.** For $a = 0.405$, $a^4 = 0.027$ and $h = 0.026$, so $c = 2.43/1.105 = 2.20$. But $a = 1.66$ also satisfies the equation, and so does $a = 0.81$. The first two states are stable, the third is a tipping point between them. A cell with the same amount of cyclin can be in interphase or in mitosis, depending on where it came from.

Plotting $c$ against $a$ gives two turning points. Coming from below, activity stays low until $c = 2.47$ and then jumps from $0.57$ to $1.96$. Coming down, it stays high until $c = 1.95$. The entry threshold is higher than the exit threshold, a property called **hysteresis**, which stops the cell from flickering between the two states. Experiments with frog egg extracts have found such a pair of thresholds.

*Check.* Remove the feedback by fixing $h$ at $0$: then $a = c/6$, a straight line with no threshold. The switch comes from the feedback, not from the cyclin.

![Top, a schematic of mammalian phases, not to scale: cyclin D with Cdk4 or Cdk6 is active in G1, cyclin E with Cdk2 around the start of S, cyclin A from S to early M, cyclin B with Cdk1 in M; arrows mark the G1, G2/M and spindle checkpoints. Bottom left, the model run in time: total cyclin B–Cdk1 (dashed) climbs steadily and collapses, while active kinase (solid) stays low and then spikes about every 30 minutes. Bottom right, active against total complex at steady state: solid parts are stable, dotted parts unstable; the jump up occurs at 2.47 and the jump down at 1.95. With Cdc25 halved (grey) the upward threshold moves to 4.39](../../../figures/cell-biology/cell-division/cyclin-cdk-switch.svg)

A second switch works alongside. In animal cells the phosphatase PP2A-B55 removes the phosphates that Cdk1 adds. Active Cdk1 turns on the kinase Greatwall, whose targets block this phosphatase. As the kinase goes up its opponent goes down.

## Leaving mitosis: destruction

High Cdk1 activity prepares its own end. It helps to activate the **anaphase-promoting complex** (APC/C), which tags proteins with ubiquitin for the proteasome. Two targets matter most. The loss of *securin* frees the protease *separase*, which cuts the cohesin that holds sister chromatids together. The loss of cyclin B switches Cdk1 off, and phosphatases reset the cell to interphase.

Adding delayed destruction to the model turns the switch into a clock. If cyclin is made at $0.1$ units per minute from zero, the entry threshold is reached after about $2.47/0.1 = 25$ minutes. In the simulation, which includes a slow background loss, the first spike comes at $30$ minutes, and the cycle then repeats every $30$. This resembles the cycles of early frog embryos, which run with hardly any gap phases. In most other cells growth and checkpoints set the pace.

## Checkpoints: sensors, signals and brakes

A checkpoint has three parts: a sensor of the fault, a kinase cascade that carries the message, and a target in the engine.

- **DNA damage in G1.** Broken DNA activates the kinases ATM and ATR and, through them, Chk2 and Chk1. The protein **p53**, normally destroyed soon after it is made, becomes stable and switches on the gene for **p21**, which inhibits Cdk2 complexes. Replication waits. If damage is severe or lasting, p53 can lead to senescence or to programmed cell death.
- **Damaged or incompletely copied DNA in G2.** The same kinases restrain Cdc25, so Cdk1 stays inhibited. In the model, halving $D$ moves the entry threshold from $2.47$ to $4.39$. At the same rate of synthesis a cell would need $44$ minutes instead of $25$: a modest change in one enzyme becomes a long delay.
- **The spindle checkpoint in M.** Kinetochores not yet attached to microtubules produce an inhibitor of the APC/C. Even one can delay anaphase. When the last is attached the inhibitor fades, and securin and cyclin B are destroyed.

## Common mistakes and limits

- **"Checkpoints are places where every cell stops."** They are signalling systems. In an undisturbed cycle the G1 and G2 damage checkpoints cause little delay, while the spindle checkpoint works in most mammalian mitoses.
- **"Checkpoints repair the damage."** They mainly buy time. Repair is done by other proteins, although p53 also promotes some of them.
- **"Phosphate activates Cdk."** On the activation loop it does; on tyrosine 15 it inhibits.
- **"Each cyclin has one irreplaceable job."** Partners overlap, and many cells can divide without one or another of them.
- **The model is a sketch.** It has one compartment and invented constants. It shows how hysteresis can arise, not the concentrations in a real cell. The scheme in the table is that of mammals; other eukaryotes differ in detail.

## Connections

This page builds on [Cell cycle](cell-cycle.md), which defines the phases and their durations, and on [Kinase cascades](../cells-in-tissues/kinase-cascades.md), which explains steep responses. The jump between two states is an example of the saddle-node bifurcation in [Bifurcations](../../mechanics/nonlinear-dynamics-and-chaos/bifurcations.md). *Mitosis* describes what cyclin B–Cdk1 sets in motion, and *Cellular senescence and telomeres* a lasting arrest that uses p53, p21 and p16. Loss of Rb or p53 is common in cancer: see [Oncogenes and tumour suppressor genes](../../pathology/neoplasia/oncogenes-and-tumour-suppressor-genes.md).
