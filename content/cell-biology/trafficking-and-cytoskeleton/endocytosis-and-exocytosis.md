---
id: cell-biology/trafficking-and-cytoskeleton/endocytosis-and-exocytosis
title: "Endocytosis and exocytosis"
summary: "How cells take in and release material in vesicles, from receptor-mediated uptake to regulated secretion, and the balance of membrane area."
prerequisites: [cell-biology/trafficking-and-cytoskeleton/vesicle-transport, physiology/cell-physiology/membrane-transport]
tags: [endocytosis, exocytosis, phagocytosis, clathrin, secretion]
aliases: [endocitosi ed esocitosi, endocitosi, esocitosi]
references:
  - title: "Biology 2e, Bulk Transport"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66376/index.cnxml"
    license: "CC-BY-4.0"
    note: "Phagocytosis, pinocytosis, caveolae and receptor-mediated uptake; LDL receptor and familial hypercholesterolaemia; exocytosis."
  - title: "Kiss-and-Run Is a Significant Contributor to Synaptic Exocytosis and Endocytosis in Photoreceptors"
    author: "Xiangyi Wen, Grant W. Saltzgaber, Wallace B. Thoreson"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC5611439/"
    license: "CC-BY-4.0"
    note: "Full collapse and kiss-and-run; capacitance jumps of 80.1 fF in cones; at least 70% of added membrane rapidly retrieved; effect of a dynamin inhibitor."
  - title: "Munc18-1-regulated stage-wise SNARE assembly underlying synaptic exocytosis"
    author: "Lu Ma, Aleksander A. Rebane, Guangcan Yang, Zhiqun Xi, Yuhao Kang, Ying Gao, Yongli Zhang"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4744192/"
    license: "CC-BY-4.0"
    note: "Partly zipped SNAREs at docked vesicles, calcium trigger, roles of Munc18-1, Munc13, synaptotagmin and complexin, and the alternative model."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Channels, carriers and pumps move ions and small molecules one or a few at a time. A protein, a lipoprotein particle or a bacterium cannot pass that way. Eukaryotic cells handle such cargo by moving pieces of the membrane itself. In **endocytosis** the plasma membrane folds inwards and pinches off a vesicle filled with outside material. In **exocytosis** an internal vesicle fuses with the plasma membrane and opens to the outside. In both cases the cargo stays on the same side of the bilayer: the lumen of a vesicle is equivalent to the exterior of the cell.

One consequence shapes the whole subject. Each event also transfers membrane. A cell that secretes adds to its surface, and one that takes things in removes from it, so the two flows must be matched.

## Ways in

The routes differ in size, machinery and selectivity.

| Route | Typical size | What it takes in |
|---|---|---|
| Phagocytosis | above about 0.5 µm | particles, cells, debris |
| Macropinocytosis | about 0.2 to several µm | gulps of fluid |
| Clathrin-mediated | about 100 nm | receptors with their ligands, and some fluid |
| Caveolae | about 50 to 100 nm | some lipids and proteins |

**Phagocytosis** is triggered by contact. Receptors bind the particle, and actin pushes the membrane around it. Amoebae feed this way; in mammals, macrophages and neutrophils remove microbes and dead cells. The closed phagosome normally fuses with lysosomes, whose enzymes digest the contents. **Pinocytosis** is the general name for uptake of fluid and what is dissolved in it. Further routes without clathrin exist, and their classification is not settled.

## Receptor-mediated uptake, step by step

Follow low-density lipoprotein (LDL), the particle that carries much of the cholesterol in human blood.

1. **Binding.** LDL binds its receptor on the cell surface.
2. **Gathering.** The cytosolic tail of the receptor carries a short signal recognised by the adaptor AP2. AP2 also binds clathrin, so receptors collect in a **coated pit**.
3. **Invagination.** The coat grows and the pit deepens; actin helps where membrane tension is high.
4. **Scission.** The GTPase **dynamin** forms a helix around the neck and, on hydrolysing GTP, constricts and cuts it.
5. **Uncoating.** Clathrin is removed and the vesicle fuses with an **early endosome**.
6. **Sorting.** Proton pumps make the endosome mildly acidic, about pH 6. LDL separates from its receptor. The receptor returns to the surface; LDL goes on to lysosomes, where its cholesterol is released.

Not every receptor is recycled. Many activated growth-factor receptors are sent to lysosomes and degraded, which weakens the signal. In **transcytosis** cargo crosses the cell and leaves on the other side.

In the inherited disease familial hypercholesterolaemia, LDL receptors are missing or defective in many patients. The particles are cleared slowly and LDL cholesterol in the blood rises. Some viruses and toxins exploit the same doors by binding to surface molecules that are taken in.

## Why receptors matter: a calculation

Take a vesicle with an outer diameter of $100\unit{nm}$ and a lumen of $90\unit{nm}$. The lumen volume is

$$
V = \frac{\pi}{6}(90\unit{nm})^3 = 3.8\times10^{-19}\unit{L}.
$$

Suppose a ligand is present outside at $c = 1\unit{nM}$. The mean number swept in with the fluid is

$$
n_{\text{fluid}} = cVN_A = 10^{-9}\times 3.8\times10^{-19}\times 6.02\times10^{23} = 2.3\times10^{-4},
$$

about one molecule in every 4,400 vesicles. Now let the vesicle carry $N = 10$ receptors with dissociation constant $K_D = 1\unit{nM}$. At equilibrium

$$
n_{\text{bound}} = N\,\frac{c}{c+K_D} = 10\times\frac{1}{2} = 5 .
$$

Receptors increase the uptake about $2.2\times10^4$ times.

**Limiting cases.** For $c \ll K_D$ both numbers are proportional to $c$, so the advantage is greatest and constant, $N/(K_DVN_A) \approx 4.4\times10^4$. For $c \gg K_D$ the receptors saturate at 10 while uptake with the fluid keeps growing. The two are equal near $c \approx 43\unit{\mu M}$. Selective uptake is therefore powerful for scarce ligands and nearly irrelevant for abundant solutes.

![Panel a: ligand molecules carried by one 100 nm vesicle against the concentration outside, on logarithmic axes. The solid curve for ten receptors rises and levels off at ten; the dashed line for fluid alone is about 22,000 times lower at 1 nM and catches up only above ten thousand nanomolar. Panel b: plasma membrane area of a cell exchanging 1000 vesicles a minute. It stays at 1257 square micrometres while uptake matches secretion, and climbs along the dashed line when uptake stops at 5 minutes.](../../../figures/cell-biology/trafficking-and-cytoskeleton/receptor-uptake-and-membrane-balance.svg)

## Ways out

**Constitutive exocytosis** runs all the time in most eukaryotic cells. It delivers new lipids and membrane proteins to the surface and releases proteins such as those of the extracellular matrix.

**Regulated exocytosis** stores cargo and waits. Neurons, endocrine cells and digestive gland cells use it. In a nerve terminal:

1. a filled vesicle is tethered and **docked** at the plasma membrane;
2. it is **primed**: in the leading model the SNARE proteins zip part of the way, helped by Munc18 and Munc13, and stop there;
3. an electrical signal opens calcium channels, and the calcium concentration near them rises steeply;
4. calcium binds **synaptotagmin** on the vesicle, which lifts the block that it and another protein, complexin, help to maintain;
5. the SNAREs finish zipping and a fusion pore opens.

Most of the work is done before the signal, which is why release can follow it in less than a millisecond. An alternative model holds that the SNAREs start to assemble only after calcium arrives.

After the pore opens, the vesicle may flatten completely into the surface (**full collapse**), or the pore may close again after a brief release (**kiss-and-run**). In salamander rod photoreceptors, dyes of different sizes suggested that 50 to 70% of release used the second mode, through pores 2.3 to 4.6 nm wide. The share in other cells varies and is debated.

## The balance of membrane area

Let a cell of radius $10\unit{\mu m}$, taken as a smooth sphere, secrete 1,000 vesicles of diameter $0.1\unit{\mu m}$ per minute (an assumed rate). Its area is $4\pi(10)^2 = 1257\unit{\mu m^2}$. The membrane added each minute is

$$
1000 \times \pi (0.1)^2 = 31.4\unit{\mu m^2},
$$

that is $2.5\%$ of the surface. An area equal to the whole surface passes through in $1257/31.4 = 40\unit{min}$. The volume released is only $1000\times\frac{\pi}{6}(0.1)^3 = 0.52\unit{\mu m^3}$ per minute, or $0.0125\%$ of the $4189\unit{\mu m^3}$ of the cell. Small vesicles carry much membrane and little volume, so area is the quantity that goes out of balance first. Without uptake, the surface would grow by $10\%$ in 4 minutes. Cells do not usually let this happen: they retrieve membrane at a comparable rate, except when they grow or spread.

## Check: weighing membrane with electricity

A membrane behaves as a capacitor of about $1\unit{\mu F/cm^2}$, or $10\unit{fF/\mu m^2}$. Fusion of one 100 nm vesicle should add $0.0314\times10 = 0.31\unit{fF}$. Recordings of total capacitance therefore follow the balance of area live. In salamander cones a stimulus raised it by about $80\unit{fF}$, equivalent to $8\unit{\mu m^2}$ of new membrane. In these photoreceptors at least 70% of the increase was removed by rapid endocytosis: the balance is real and fast.

Capacitance shows only the net change. If exocytosis and endocytosis run at equal rates, the trace is flat while traffic is intense.

## Common mistakes and limits

- **"Endocytosed material is in the cytosol."** It is still enclosed by membrane. Nutrients must cross that membrane, usually after digestion.
- **"Phagocytosis is driven by clathrin."** Actin does most of the work for large particles.
- **"Exocytosis is for waste."** Hormones, enzymes, transmitters, matrix and new membrane all leave this way.
- **"The vesicle leaves the cell."** Its contents do. Its membrane joins the surface, at least briefly.
- **Limits of the numbers.** Real cells have folds and microvilli, so their area exceeds that of a sphere. Binding may not reach equilibrium before the pit closes.

## Connections

The coats, Rab proteins and SNAREs come from [vesicle transport](vesicle-transport.md). [Membrane transport](../../physiology/cell-physiology/membrane-transport.md) covers the solutes that cross the bilayer itself, through channels, carriers and pumps like those at work here. *Lysosomes and peroxisomes* follows what happens to swallowed cargo.
