---
id: cell-biology/organelles-and-compartments/endoplasmic-reticulum
title: "Endoplasmic reticulum"
summary: "The membrane network where secreted and membrane proteins are made and folded and where most lipids are assembled."
prerequisites: [microbiology/bacteria/prokaryotic-and-eukaryotic-cells, biophysics/biophysics/biological-membranes]
tags: [cell-biology, endoplasmic-reticulum, protein-folding, lipid-synthesis, secretory-pathway, calcium]
aliases: [reticolo endoplasmatico, reticolo endoplasmatico rugoso e liscio, RE]
references:
  - title: "Biology 2e, The Endomembrane System and Proteins"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66452/index.cnxml"
    license: "CC-BY-4.0"
    note: "Continuity with the nuclear envelope, roles of rough and smooth ER, vesicles to the Golgi, lumenal side ending up outside the cell."
  - title: "The endoplasmic reticulum: structure, function and response to cellular signaling"
    author: "D. S. Schwarz, M. D. Blower"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4700099/"
    license: "CC-BY-4.0"
    note: "SRP and translocon route, ERAD, lumen spacing 50 nm (30 nm in yeast), ribosome size, reticulons and atlastins, calcium 100 nM in cytosol and 100-800 uM in lumen, sheets and tubules by cell type."
  - title: "N-linked glycosylation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/N-linked_glycosylation"
    license: "CC-BY-SA-4.0"
    note: "Precursor of 2 GlcNAc, 9 mannose and 3 glucose on dolichol, Asn-X-Ser/Thr site with X not proline, glucose trimming and calnexin."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The endoplasmic reticulum (ER) is a single, folded and branched membrane bag that runs through the cytoplasm of a eukaryotic cell. A protein that is to be secreted, or to sit in the plasma membrane, usually starts its journey by crossing or entering this membrane. Most of the cell's membrane lipids are assembled in it too. The picture to keep in mind is a workshop with one large wall. Ribosomes and lipid-making enzymes work on the wall, and new proteins are folded and inspected in the closed space behind it.

## One membrane, one lumen, two shapes

The ER membrane is a [lipid bilayer](../../biophysics/biophysics/biological-membranes.md) full of proteins. The space it encloses is the **lumen**. Both are continuous throughout the network and with the nuclear envelope, whose outer membrane is an extension of the ER and whose gap between membranes opens into the same lumen.

The network has two basic shapes. **Sheets**, also called cisternae, are flat double walls, often stacked. **Tubules** are narrow pipes that join at three-way junctions into a net. The lumen is about $50\unit{nm}$ across in mammalian cells and nearer $30\unit{nm}$ in yeast, and is similar in sheets and tubules. Proteins hold the shapes. Reticulons and their relatives push hairpin-shaped segments into the outer leaflet, like wedges, and so stabilise the strong curvature of tubules and sheet edges. Atlastins, enzymes that use GTP, fuse tubule to tubule and create junctions.

Under the electron microscope part of the ER is studded with ribosomes. This is the **rough ER**, mostly sheets. The **smooth ER** has few or none, and is mostly tubules. They are regions of one organelle, and their proportions follow the work of the cell. Pancreatic cells that secrete enzymes are packed with rough sheets; cells of the adrenal cortex, which make steroid hormones, are rich in smooth tubules.

![Cross-sections of a rough sheet, left, and a smooth tubule, right, drawn to one scale: both have a lumen 50 nm across. Ribosomes sit on the cytosolic side of the sheet. Follow the numbers: a chain enters the lumen, receives a glycan, folds with the help of a chaperone, and leaves in a vesicle.](../../../figures/cell-biology/organelles-and-compartments/er-sheet-and-tubule-to-scale.svg)

## How a protein enters

Take a protein due for secretion.

1. **Start in the cytosol.** An ordinary cytosolic ribosome begins to translate the messenger RNA. The first part of the chain to emerge includes a **signal sequence**, a short, largely hydrophobic stretch near the amino end.
2. **Capture.** The signal recognition particle (SRP), a complex of RNA and protein, binds the signal and brings the ribosome, messenger and chain to its receptor on the ER membrane.
3. **Threading.** The ribosome docks on the **translocon**, a protein channel through the bilayer. SRP leaves, translation continues, and the growing chain passes through the channel as it is made.
4. **Cutting.** An enzyme on the lumenal side, signal peptidase, usually removes the signal sequence. When translation ends, the chain is free in the lumen.

A membrane protein follows the same route until a hydrophobic segment, long enough to span the bilayer, enters the translocon. The channel opens sideways, and the segment slides into the lipid. The chain then stays anchored, with one part on each side.

So a ribosome is not "rough ER" by nature. The free and bound ribosomes are of one kind, and the message being translated decides where most of them work. Some proteins, especially short ones, enter after translation instead of during it.

## Folding, and the check before exit

The lumen differs chemically from the cytosol. It is more oxidising, so pairs of cysteines can form disulfide bonds, helped by protein disulfide isomerase. Such bonds are common in proteins that work outside the cell and rare in cytosolic ones.

Many chains also receive a ready-made tree of 14 sugars: 2 N-acetylglucosamine, 9 mannose and 3 glucose units. It is built on a lipid carrier, dolichol, and moved as one block to an asparagine in the sequence Asn–X–Ser or Asn–X–Thr, where X is any amino acid except proline. This is **N-linked glycosylation**. The sugars make the chain more soluble, and they serve as a tag. Enzymes trim the glucose units, and a chain that carries one remaining glucose is held by the chaperones calnexin and calreticulin. If the protein is still misfolded when that glucose is removed, an enzyme puts one back, and the protein is held again.

Another chaperone, BiP, binds exposed hydrophobic patches, which a correctly folded soluble protein would have buried. Proteins that keep failing are pulled back into the cytosol, tagged with ubiquitin and destroyed by the proteasome. This is **ER-associated degradation**. When unfolded proteins pile up, sensors in the ER membrane start the **unfolded protein response**: protein synthesis slows, and genes for chaperones, lipid synthesis and degradation are turned up. If the stress lasts, animal cells may die by apoptosis.

Properly folded cargo gathers at ribosome-free exit sites and leaves in vesicles for the *Golgi apparatus*. Resident proteins that escape are recognised by a short retrieval signal and brought back.

## Lipids, calcium and detoxification

Enzymes that finish most phospholipids, and many that make cholesterol, sit in the ER membrane. The active sites for phospholipid synthesis face the cytosol, so new molecules appear in one leaflet. Left alone, that leaflet would outgrow the other, because lipids flip across a bilayer very slowly by themselves. Proteins called **scramblases** let them cross and keep the two leaflets growing together. Finished lipids leave in vesicles, or are carried one at a time by transfer proteins where the ER lies close to another membrane.

The ER is also a calcium store. Pumps named SERCA move $\mathrm{Ca^{2+}}$ into the lumen, and channels opened by signals let it out. The *sarcoplasmic reticulum* of muscle is smooth ER specialised for this. In liver, smooth ER carries enzymes of the cytochrome P450 family, which oxidise many drugs and other foreign molecules.

## Worked example: how much wall does the shape buy?

How does shape set the membrane area $A$ around a lumen of volume $V$? A wide sheet with lumenal thickness $h$ has two faces. Over a patch of area $a$, the membrane is $2a$ and the lumen $ah$, so

$$
\left(\frac{A}{V}\right)_\text{sheet} = \frac{2a}{ah} = \frac{2}{h}.
$$

A long tubule of lumenal radius $r$ and length $L$ has membrane $2\pi r L$ around a lumen $\pi r^2 L$, so

$$
\left(\frac{A}{V}\right)_\text{tubule} = \frac{2\pi r L}{\pi r^2 L} = \frac{2}{r} = \frac{4}{h} \quad \text{for a diameter } h = 2r.
$$

With $h = 50\unit{nm} = 0.050\unit{\mu m}$, the sheet gives $40\unit{\mu m^2}$ of membrane per cubic micrometre of lumen, and the tubule $80\unit{\mu m^2}$. One round bag of the same $1\unit{\mu m^3}$ would have only $(36\pi)^{1/3} = 4.8\unit{\mu m^2}$.

For a given lumen, tubules offer twice the membrane, which suits work done in and on the membrane, such as lipid synthesis. Sheets offer twice the lumen for a given membrane, and a flat surface where the ribosomes of one messenger can sit side by side. A ribosome is 25 to $30\unit{nm}$ wide, about half the width of a tubule. This shows that the shapes suit their tasks, not why they evolved.

## Check: can the pump pay for the calcium store?

Free calcium is about $100\unit{nmol/L}$ in the cytosol and 100 to $800\unit{\mu mol/L}$ in the lumen. Take $500\unit{\mu mol/L}$, a temperature of $310\unit{K}$, and a negligible voltage across the ER membrane, a usual approximation because other ions leak through it. The minimum work per mole of $\mathrm{Ca^{2+}}$ is

$$
\Delta G = RT\ln\frac{c_\text{lumen}}{c_\text{cytosol}} = 8.314 \times 310 \times \ln 5000 = 22.0\unit{kJ/mol}.
$$

SERCA moves two calcium ions for each ATP, hence $43.9\unit{kJ/mol}$ of ATP. Hydrolysis of ATP in a cell releases roughly $50\unit{kJ/mol}$ or a little more. The numbers fit, with only a modest margin.

## Common mistakes and limits

- **"The lumen is part of the cytoplasm's fluid."** It is separated by a membrane, and is topologically equivalent to the outside of the cell. When a vesicle fuses with the plasma membrane, its lumenal face becomes the outer face. That is why the sugars of plasma membrane glycoproteins point outwards.
- **"Rough ER makes proteins, smooth ER makes lipids."** This is a useful first approximation, but rough ER also makes phospholipids, and the ribosomes on it translate some cytosolic proteins.
- **"All proteins pass through the ER."** Most proteins of the cytosol, nucleus, mitochondria and chloroplasts do not.
- **Limits of the geometry.** Real sheets have edges, holes and twisted connections, and the lumen width varies between cells.

## Connections

This page builds on the compartments of [eukaryotic cells](../../microbiology/bacteria/prokaryotic-and-eukaryotic-cells.md) and on the bilayer as a barrier that proteins and ions cannot simply cross. The *Golgi apparatus* receives the ER's output and continues the work on its sugars. *Protein sorting* treats signal sequences and translocation in general, including the routes to the nucleus and mitochondria, and *Vesicle transport* explains the coats that bud vesicles from the exit sites. The calcium store returns wherever a signal releases it.
