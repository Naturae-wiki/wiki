---
id: cell-biology/trafficking-and-cytoskeleton/protein-sorting
title: "Protein sorting"
summary: "How short signal sequences send each protein to the right compartment, and how it crosses or enters the membrane it meets."
prerequisites: [cell-biology/organelles-and-compartments/endoplasmic-reticulum, cell-biology/organelles-and-compartments/nucleus-and-nuclear-pores]
tags: [cell-biology, protein-sorting, signal-sequence, translocation, membrane-topology]
aliases: [smistamento delle proteine, indirizzamento delle proteine, sequenze segnale]
references:
  - title: "Biology 2e, Ribosomes and Protein Synthesis"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66501/index.cnxml"
    license: "CC-BY-4.0"
    note: "Amino-terminal signal sequences, their usual removal, targeting to mitochondria and chloroplasts, co-translational route into the ER through SRP and the translocation channel."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Nearly all proteins of a eukaryotic cell begin on ribosomes in the cytosol, yet they end up in a dozen different places. The information for the journey is in the protein itself. A short stretch of its amino acids, or a patch on its folded surface, works like a postcode. A receptor reads the code, brings the protein to a membrane, and a channel in that membrane lets it through. A protein with no code stays in the cytosol by default.

## Three parts of every route

Each route can be described by the same three questions.

1. **Which signal?** Signals within a class rarely share one exact sequence. What they share is a property: hydrophobic, positively charged, or able to form a helix with two different faces.
2. **Which receptor and door?** The receptor binds the signal; a protein complex in the membrane, a **translocon** or translocase, forms the passage.
3. **What drives the crossing and sets its direction?** The energy may come from GTP, from ATP, from a voltage, or from the elongation of the chain itself.

| Destination | Typical signal | Door | State of the chain |
|---|---|---|---|
| ER, then secretory route | hydrophobic stretch near the amino end | Sec61 channel | unfolded |
| Mitochondrial matrix | amino-terminal helix, one face positive | TOM, then TIM23 | unfolded |
| Chloroplast stroma | amino-terminal transit peptide | TOC, then TIC | mostly unfolded |
| Peroxisome matrix | often Ser–Lys–Leu at the carboxyl end | peroxins; mechanism still studied | can be folded |
| Nucleus | basic cluster, anywhere on the surface | nuclear pore | usually folded |

The last two rows explain a pattern. Amino-terminal signals for the ER, mitochondria and chloroplasts are usually cut off after arrival, because they are needed once. Nuclear signals are normally kept. In organisms whose nuclear envelope breaks down at mitosis, nuclear proteins must be imported again after each division.

The [nuclear pore](../organelles-and-compartments/nucleus-and-nuclear-pores.md) is a gate through which receptors diffuse with their cargo, with direction set by Ran. The other doors lie in lipid bilayers. Several of these, such as the ER membrane and the inner mitochondrial membrane, must not leak ions while a chain passes, which is a harder problem.

## Into the ER while being made

The [endoplasmic reticulum](../organelles-and-compartments/endoplasmic-reticulum.md) page describes this route for a secreted protein: the signal recognition particle (SRP) binds the signal as it emerges, translation slows, the complex docks on its receptor, both hydrolyse GTP and separate, and the chain is threaded through the channel as it grows.

Why couple crossing to synthesis? A chain that is still being made has not folded, so it fits a narrow channel, and it can move only into the lumen once the ribosome sits on the other side. The cost is timing: the signal must be captured before the chain is finished.

**After translation.** Some proteins, particularly small ones, enter later. Chaperones keep them unfolded in the cytosol. On the lumenal side the chaperone BiP binds the chain as it appears and prevents it from sliding back. Random motion does the moving, and binding makes it one-way. Such a mechanism is a **ratchet**.

## Into the bilayer: reading a topology

A membrane protein also needs an orientation. A hydrophobic segment of about 20 residues in helical form, which rises $0.15\unit{nm}$ per residue, spans $20 \times 0.15 = 3.0\unit{nm}$, about the thickness of the hydrophobic core of a bilayer. Such a segment can have different effects.

- A **cleavable signal** opens the channel and is then removed.
- A **stop-transfer** segment arrives in an open channel, halts the crossing and moves sideways into the lipid.
- A **signal-anchor** is an internal signal that opens the channel, is not cut, and remains as a membrane helix.

Which end of a signal-anchor faces the cytosol depends largely on charge: the flank richer in positive residues tends to stay on the cytosolic side, the **positive-inside rule**.

Now read some chains from the amino end (N) to the carboxyl end (C). A cleaved signal and nothing more gives a soluble lumenal protein. A cleaved signal plus one stop-transfer gives a single helix, with the new N in the lumen and C in the cytosol. One signal-anchor with its N kept in the cytosol gives the opposite orientation. Adding a stop-transfer after that anchor makes a hairpin, with both ends in the cytosol. In general, each helix switches the side of the chain, so an even number leaves both ends on one side and an odd number on opposite sides.

![Panel a: time line of synthesis at 5 residues per second. The signal is exposed at 14 s; a 400-residue chain ends at 80 s, leaving 66 s for SRP, while a 60-residue chain ends at 12 s with its signal still partly inside the ribosome. Panel b: four topologies in the ER membrane, with the lumen below: a soluble protein, two single helices of opposite orientation, and a hairpin.](../../../figures/cell-biology/trafficking-and-cytoskeleton/signal-timing-and-topology.svg)

## Into mitochondria: a voltage and a motor

Most mitochondrial proteins are encoded in the nucleus and made in the cytosol. A matrix protein must cross two membranes, and usually does so after translation, held unfolded by chaperones.

1. Receptors of the **TOM** complex in the outer membrane bind the signal, called a presequence.
2. The chain passes through TOM and reaches **TIM23** in the inner membrane, often at a place where both membranes are close.
3. The matrix is electrically negative relative to the space between the membranes, so the positive presequence is pulled inwards.
4. In the matrix, mitochondrial Hsp70 binds the arriving chain, using ATP, and drives the rest across.
5. A protease removes the presequence and the protein folds.

Other signals and complexes serve the outer membrane, the intermembrane space and many inner membrane proteins. The two envelope membranes of the chloroplast are crossed on similar lines by TOC and TIC, using GTP and ATP but no comparable need for a voltage. Imported proteins of the thylakoid lumen usually carry a second signal, which acts after the first has been removed.

## Worked example: is there time to catch the signal?

Assume a ribosome adds 5 residues per second, a typical order of magnitude for animal cells. Suppose the signal is complete at residue 30, and about 40 residues of the chain are hidden in the ribosome's exit tunnel. The signal is fully outside when the chain has $30 + 40 = 70$ residues, at

$$
t_\text{exposed} = \frac{70}{5} = 14\unit{s}.
$$

A protein of $L$ residues is finished at $t_\text{end} = L/5$ seconds, so the window for SRP is

$$
\Delta t = \frac{L - 70}{5}\unit{s}.
$$

For $L = 400$, $\Delta t = 66\unit{s}$. If SRP slows elongation, the window grows. For $L = 60$ the result is negative, $-2\unit{s}$: the chain is released before its signal is fully exposed. Under these assumptions very short secreted proteins must use another route, as is observed for many of them.

**How strong is the pull of the voltage?** Take a presequence with net charge $+5$ and an inner membrane potential of $150\unit{mV}$. Moving it across fully releases

$$
zF\,\Delta\psi = 5 \times 96485 \times 0.150 = 72\unit{kJ/mol},
$$

about 28 times $RT$ at $310\unit{K}$. That makes the entry of the presequence effectively irreversible, but it says little about the remaining hundreds of residues, whose net charge may be near zero or negative. Hence the need for the motor.

## Check: moving the signal moves the protein

If signals carry the address, transplanting one should redirect a protein, and removing one should strand it. Both are observed. A cytosolic protein joined to a presequence can be imported into mitochondria, and one joined to an ER signal can enter the ER. A secreted protein that loses its signal generally remains in the cytosol. A signal is therefore often *sufficient* as well as *necessary*. There are exceptions: a signal buried by folding is not read, and a protein that folds tightly too early cannot be threaded.

## Common mistakes and limits

- **"The signal is added after translation."** Sequence signals are encoded in the gene. Some later tags, such as mannose 6-phosphate, are indeed added by enzymes.
- **"A signal is always at the amino end and always removed."** Nuclear and many peroxisomal signals are neither.
- **"Secreted proteins need a signal for secretion."** They need one to enter the ER. Many soluble proteins then leave by default, while ER residents carry a retrieval signal, in animals often Lys–Asp–Glu–Leu at the carboxyl end.
- **"One protein, one address."** Some proteins have two signals, or a weak one, and are shared between compartments. Location can also be regulated by hiding a signal.
- **Limits of the topology rules.** They predict simple cases. Large proteins with many helices may insert them in pairs or rearrange them.

## Connections

The page generalises two routes already met, the ER translocon and the nuclear pore. Beyond the ER, proteins no longer cross membranes one chain at a time: they travel inside carriers, the subject of *Vesicle transport*. *Lysosomes and peroxisomes* and *Mitochondria* describe what the delivered proteins do.
