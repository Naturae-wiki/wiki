---
id: cell-biology/trafficking-and-cytoskeleton/intermediate-filaments
title: "Intermediate filaments"
summary: "Rope-like filaments of keratins, vimentin and lamins that resist stretching, and how they differ from the other two cytoskeletal polymers."
prerequisites: [cell-biology/trafficking-and-cytoskeleton/actin-filaments, cell-biology/trafficking-and-cytoskeleton/microtubules]
tags: [cell-biology, cytoskeleton, intermediate-filaments, keratin, lamins, mechanics]
aliases: [filamenti intermedi, citocheratine, lamine nucleari]
references:
  - title: "Bend, Push, Stretch: Remarkable Structure and Mechanics of Single Intermediate Filaments and Meshworks"
    author: "K. T. Sapra, O. Medalia"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8394331/"
    license: "CC-BY-4.0"
    note: "Cells 2021. Non-polar, nucleotide-independent; persistence lengths; types; three stretching regimes, 300 and 600 pN, 125% strain; 70-80% dissipation; lamin width."
  - title: "Biology 2e, The Cytoskeleton"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66454/index.cnxml"
    license: "CC-BY-4.0"
    note: "Diameter of 8 to 10 nm, intertwined strands, tension bearing, anchoring of nucleus and organelles, keratin in hair, nails and epidermis."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Pull on a sheet of skin and its cells become long and thin, yet they do not tear. The filaments mainly responsible are neither actin nor microtubules but a third family, the **intermediate filaments**, whose diameter of about 10 nm lies between those of the other two. The picture to keep in mind is a rope: many thin strands lying side by side, easy to bend, hard to break. A rope is a poor strut and has no direction in which a motor could walk, but it holds when it is pulled.

## A family of related proteins

Actin filaments are made of one kind of protein, and microtubules of another. Intermediate filaments are made by a family, encoded in humans by about 70 genes, and different cells use different members.

| Type | Proteins | Typical place |
|---|---|---|
| I and II | keratins, one of each type in every pair | epithelia, hair, nails |
| III | vimentin; desmin | cells of connective tissue; muscle |
| IV | neurofilament proteins | axons of nerve cells |
| V | lamins | inside the nucleus |

A few proteins of the eye lens fall outside these types. All members share one plan: a long central **rod**, almost entirely $\alpha$-helical, between a flexible head and a flexible tail. The rods are alike and build the filament; the heads and tails vary more, and give each type its own partners and regulation.

The **lamins** are the exception in location. They form a meshwork, the nuclear lamina, under the inner nuclear membrane. In mammalian cells their filaments are only about 3.5 nm thick, so not every member of the family has the "intermediate" diameter. Protein complexes that cross the nuclear envelope connect the lamina to the cytoskeleton, and a pull on the cell can therefore reach the nucleus.

## Assembly without a direction

For a cytoplasmic filament such as vimentin, assembly goes through four steps.

1. **Dimer.** Two chains lie parallel and wind around each other as a coiled coil. The dimer has a head end and a tail end: it is polar.
2. **Tetramer.** Two dimers join side by side, shifted, and pointing in **opposite** directions. Turned end for end, the tetramer looks the same: the polarity has cancelled.
3. **Unit-length filament.** About eight tetramers, some 32 chains, associate sideways into a short, thick rod.
4. **Filament.** These units join end to end and then become more compact.

Step 2 explains the main difference from the other two polymers. Actin and microtubules are built from subunits that all point the same way, so their ends differ and motors can tell them apart. An intermediate filament has two equivalent ends. No motor is known to walk along it.

Nor does assembly need ATP or GTP. There is no nucleotide cap, no treadmilling and no dynamic instability. The filaments are not permanent, though: subunits can be exchanged along the length, and cells regulate assembly largely by **phosphorylation**. Added negative charges weaken the contacts between dimers. When the nuclear envelope breaks down in mitosis, phosphorylation of the lamins helps to take the lamina apart.

![Left, assembly in four steps: two wound chains form a dimer with a dot at its head end; two dimers side by side have their dots at opposite ends; eight tetramers stack into a short rod; rods join into a filament whose ends are equivalent. Right, computed force against extension: a steep rise to nearly 10%, a long plateau near 300 pN while the helices open, then a second steep rise above about 120%.](../../../figures/cell-biology/trafficking-and-cytoskeleton/intermediate-filament-assembly-and-stretching.svg)

## Easy to bend

The bending stiffness $\kappa$ of a filament (units $\mathrm{N\,m^2}$) sets its **persistence length**, the distance over which thermal motion lets it keep its direction:

$$
l_p = \frac{\kappa}{k_B T}.
$$

Measured values are about 0.2 to $2\unit{\mu m}$ for intermediate filaments, 10 to $20\unit{\mu m}$ for actin and more than $1\unit{mm}$ for microtubules. Yet an intermediate filament is thicker than actin. Why is it so flexible?

Compare bending with stretching. Take a solid cylinder of diameter $d = 10\unit{nm}$, with area $A = \pi d^2/4 = 78.5\unit{nm^2}$ and second moment of area $I = \pi d^4/64 = 491\unit{nm^4}$. In an optical trap a vimentin filament needs about $300\unit{pN}$ for the first 10% of extension, so Young's modulus is

$$
E = \frac{F}{A\,\varepsilon} = \frac{300\unit{pN}}{78.5\unit{nm^2}\times 0.10} \approx 38\unit{MPa}.
$$

With $l_p = 1\unit{\mu m}$ at $310\unit{K}$, bending gives $\kappa = 4.3\times10^{-27}\unit{N\,m^2}$ and $E = \kappa/I \approx 9\unit{MPa}$, about four times less. A solid rod would give the same answer twice. Now divide the rod into $N$ strands of area $A/N$ that slide freely. For each strand $I$ falls as the square of its area, to $I/N^2$, and the $N$ strands together have $I/N$. For $N = 8$ the apparent bending modulus would be $38/8 \approx 5\unit{MPa}$. The measured value lies between the solid rod and the free strands, which is what a rope with partly sliding strands should show. This is an estimate only: other methods give moduli of several hundred megapascals.

## Hard to break: a two-state model

Pulled slowly, a single vimentin filament passes through three stages. It first stretches like a spring; then it lengthens greatly while the force hardly rises; finally it stiffens. The long middle stage comes from the rods. In an $\alpha$-helix each amino acid takes up about $0.15\unit{nm}$ of length, in an extended chain, as in a $\beta$-sheet, about $0.33\unit{nm}$. If the whole length were converted, the strain would be

$$
s = \frac{0.33 - 0.15}{0.15} = 1.2,
$$

that is, 120%. The figure adds this to the elastic stretch:

$$
\varepsilon(F) = \frac{F}{K} + s\,p(F), \qquad p(F) = \frac{1}{1 + e^{-(F-F_0)/w}},
$$

where $p$ is the converted fraction, $K = 3000\unit{pN}$ the spring constant per unit strain, $F_0 = 300\unit{pN}$ the force at which half the helices are open, and $w = 25\unit{pN}$ the sharpness of the change. At low force $p \to 0$ and only the spring is left; at high force $p \to 1$ and the curve is again a line of slope $K$, shifted by 120%.

**Check.** At $600\unit{pN}$ the model gives a strain of $0.20 + 1.20 = 1.40$. The experiment gave about 1.25 at that force. The agreement is reasonable for so simple a model, although two of its parameters were chosen to fit the start of the curve.

## Worked example: a filament as a shock absorber

Stretch a $10\unit{\mu m}$ filament by half, to $15\unit{\mu m}$. Solving $\varepsilon(F) = 0.50$ numerically gives $F = 283\unit{pN}$, with $p = 0.34$: a third of the rods have opened. The work done, the area under the force curve times the length, is $1.2\times10^{-15}\unit{J}$, or about $2.7\times10^{5}\,k_BT$.

Experiments show that 70 to 80% of such work is not returned on relaxation. Here that is about $0.9\times10^{-15}\unit{J}$ turned into heat or spent on changes of structure. The filament behaves less like a rubber band than like a car's crumple zone: it limits the force by giving way. There is a cost. Vimentin filaments become softer with each cycle, because many helices do not refold, and in a cell such filaments may have to be repaired or replaced.

## What happens when they fail

Desmosomes join the keratin networks of neighbouring cells, so a whole epithelium shares a load. In one inherited skin disorder, **epidermolysis bullosa simplex**, a mutation in keratin 5 or keratin 14 often weakens the network of the basal cells of the epidermis. Ordinary rubbing then breaks these cells, and a blister forms. The cells still have actin and microtubules, which shows that those cannot replace keratin in this role. In muscle, desmin links neighbouring myofibrils, and mutations in it can cause muscle disease. Mutations in the gene of lamins A and C cause a group of disorders that includes muscular dystrophies and a syndrome of premature ageing. Two explanations are discussed, a fragile nucleus and altered control of genes, and both may be at work.

## Common mistakes and limits

- **"Intermediate" does not mean a stage in the assembly of something else.** It refers to diameter.
- **"Only structural."** Resisting tension is the best-known role, but the filaments also take part in signalling, and vimentin affects how cells migrate.
- **"Flexible means weak."** Bending stiffness and breaking force are different properties. The most flexible of the three polymers is also the one that survives nanonewton pulls.
- **"All eukaryotes have them."** Lamins are widespread in animals, but the fruit fly *Drosophila melanogaster* has no typical cytoplasmic intermediate filaments, and plants lack this family.
- The force curves come from single filaments in a test tube. Faster pulling, the salt concentration and cross-links change them, and behaviour inside the network of a living cell is less well known.

## Connections

This page completes the comparison begun with [actin filaments](actin-filaments.md) and [microtubules](microtubules.md): two polar, nucleotide-driven polymers and one non-polar rope. *Cell adhesion and junctions* describes the desmosomes and hemidesmosomes to which keratin is attached. *Nucleus and nuclear pores* places the lamina inside the nuclear envelope. *Mitosis* shows the envelope being taken apart and rebuilt.
