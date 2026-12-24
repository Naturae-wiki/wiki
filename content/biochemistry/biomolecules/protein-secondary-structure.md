---
id: biochemistry/biomolecules/protein-secondary-structure
title: "Protein secondary structure"
summary: "Alpha helices, beta sheets and turns held by backbone hydrogen bonds, and the allowed angles of the Ramachandran plot."
prerequisites: [biochemistry/biomolecules/peptide-bond-and-primary-structure, general-chemistry/chemical-bonding/hydrogen-bonding]
tags: [protein-structure, secondary-structure, alpha-helix, beta-sheet, ramachandran-plot]
aliases: ["Struttura secondaria delle proteine", "Grafico di Ramachandran"]
references:
  - title: "The Ramachandran Number: An Order Parameter for Protein Geometry"
    author: "Ranjan V. Mannige, Joyjit Kundu, Stephen Whitelam"
    url: "https://doi.org/10.1371/journal.pone.0160023"
    license: "CC0-1.0"
    note: "Secondary structures as localised regions of the plot of phi and psi; third angle omega; opposite twist on the two sides of the falling diagonal; helices compact, sheets extended; loops join them."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Take a chain of rigid plates joined at the corners, and ask it to fold. Each plate has a hydrogen-bond donor on one edge, N–H, and an acceptor on the other, C=O. In an open chain in water these groups bond to water molecules. When the chain folds up and pushes water out, they lose those partners, and a donor or acceptor left alone costs energy. The backbone solves the problem by bonding to itself.

There are few regular ways of doing this without collisions between atoms. The two most common are a coil, the **α helix**, and a flat arrangement of stretched strands, the **β sheet**. These local, repeating patterns of the backbone are the **secondary structure** of a protein. They depend on the backbone, which is common to all residues, and therefore turn up in proteins with unrelated sequences.

## Two angles for each residue

The [peptide bond](peptide-bond-and-primary-structure.md) is planar, usually with $\omega \approx 180^\circ$. What is left to rotate are the two single bonds at each $\mathrm{C_\alpha}$:

- $\phi$ (phi), the torsion angle about the N–$\mathrm{C_\alpha}$ bond, defined by the atoms C (previous residue), N, $\mathrm{C_\alpha}$, C;
- $\psi$ (psi), the torsion angle about the $\mathrm{C_\alpha}$–C bond, defined by N, $\mathrm{C_\alpha}$, C, N (next residue).

Both are measured in degrees from $-180^\circ$ to $+180^\circ$, and $180^\circ$ means that the first and last of the four atoms are on opposite sides. If bond lengths and angles are taken as fixed, the list of $(\phi, \psi)$ pairs gives the whole path of the backbone. If every residue has the *same* pair, the path is a helix, in the geometric sense: each residue is carried onto the next by the same rotation about an axis and the same shift along it. A stretched strand is the special case with about two residues per turn.

## The Ramachandran plot

Most pairs of angles are impossible, because atoms that are not bonded would come too close. A plot of $\psi$ against $\phi$ showing the permitted regions is a **Ramachandran plot**. A simple version can be computed with hard spheres: build the atoms around one alanine residue, vary both angles, and reject a pair if any contact is shorter than a limit, for example $320\unit{pm}$ for two carbon atoms or $240\unit{pm}$ for hydrogen and oxygen.

![Ramachandran plot of an alanine residue computed with hard spheres on a 10 degree grid. Dark cells have no short contact, light cells become possible if all limits are reduced by 20 pm, white cells contain a collision. Numbers mark the right-handed helix, the two kinds of sheet and the left-handed helix.](../../../figures/biochemistry/biomolecules/ramachandran-steric-map.svg)

(Atoms only three bonds apart are allowed to come $20\unit{pm}$ closer.) In this calculation only 11 per cent of the plane is free of short contacts, and 39 per cent if every limit is relaxed by a further $20\unit{pm}$. The size of these areas depends strongly on the limits chosen. The main features do not: a large region at the upper left, where the strands of sheets lie, one at the lower left with the right-handed α helix, and at positive $\phi$ only narrow strips that open with the relaxed limits. The ideal α helix itself lies just outside the dark area, a sign that its atoms are packed tightly.

Two residues do not follow the general map. **Glycine** has no $\mathrm{C_\beta}$, the atom responsible for many of the collisions, so it reaches regions closed to the others. **Proline** has $\phi$ held near $-65^\circ$ by its ring.

## The α helix

With $\phi \approx -57^\circ$ and $\psi \approx -47^\circ$ at each residue, the chain winds into a right-handed helix. The C=O of residue $i$ points along the axis towards the N–H of residue $i+4$ and forms a hydrogen bond with it. All the C=O groups point the same way, towards the C-terminus.

The dimensions follow from the angles. Building a chain with standard bond lengths and these two angles, and finding the rotation and the shift that carry one residue onto the next, gives

$$
n = 3.6\unit{residues/turn}, \qquad d = 156\unit{pm}
$$

where $d$ is the rise per residue along the axis. The **pitch**, the advance per turn, is

$$
p = n\,d = 3.62\times156\unit{pm} \approx 565\unit{pm}
$$

The textbook values are $150\unit{pm}$ and $540\unit{pm}$; the small difference comes from the exact angles and bond lengths used. In the same model the distance from O of residue $i$ to N of residue $i+4$ is $311\unit{pm}$, and from O to H $214\unit{pm}$: the range expected for a [hydrogen bond](../../general-chemistry/chemical-bonding/hydrogen-bonding.md). The agreement shows that the model is consistent. It is not an independent proof, because the two angles were taken from helices that already have these bonds.

The side chains point outwards. Because $360^\circ/3.6 = 100^\circ$, residues $i$, $i+3$, $i+4$ and $i+7$ lie on the same side. A helix with non-polar residues at these places has one oily and one polar face.

**Example.** A helix of 18 residues has 5 turns and is about $18\times150\unit{pm} = 2.7\unit{nm}$ long. The hydrogen bonds join residues 1 and 5, 2 and 6, up to 14 and 18: 14 bonds, not 18. The first four N–H groups and the last four C=O groups find no partner within the helix, and must be satisfied by side chains or water.

## The β sheet

Near $\phi \approx -120^\circ$ to $-140^\circ$ and $\psi \approx 115^\circ$ to $135^\circ$ the chain is almost fully extended. The same calculation gives a rise of about 330 to $350\unit{pm}$ per residue, more than twice that of the helix. An extended strand cannot form hydrogen bonds between neighbouring residues; its C=O and N–H groups point sideways and bond to another strand lying beside it. Several strands side by side make a sheet.

- In an **antiparallel** sheet neighbouring strands run in opposite directions, and the N–H···O bonds are nearly perpendicular to the strands.
- In a **parallel** sheet they run in the same direction, and the hydrogen bonds are slanted.

The sheet is pleated, and side chains point alternately above and below it. The strands of one sheet may be far apart along the sequence. This is an important difference from the helix, where the partners are always four residues apart.

An 18-residue strand would be about $18\times340\unit{pm} = 6.1\unit{nm}$ long, against $2.7\unit{nm}$ for the helix with the same residues.

## Turns and loops

A compact protein must reverse the direction of its chain many times. A **β turn** does it with four residues, often with a hydrogen bond between the C=O of the first and the N–H of the fourth. Glycine and proline are frequent there: the first because it accepts unusual angles, the second because its $\phi$ is already bent. Longer connections without a repeating pattern are called **loops**. They are irregular, but in many proteins they have a well-defined shape.

## Common mistakes and limits

- **"The helix is held by side chains."** The regular hydrogen bonds are between backbone groups. Side chains influence how *likely* a stretch is to be helical. Proline is rare inside helices, since its nitrogen has no hydrogen to donate and its ring collides with the preceding turn.
- **"Hydrogen bonds alone make the fold stable."** The unfolded chain has hydrogen bonds with water. The net gain is a small difference between two large quantities.
- **Reading the plot as a yes or no answer.** Real atoms are not hard spheres. A few residues in good structures lie in unfavourable regions, paid for by other interactions. Many of them in a model, however, suggest an error.
- **Reversing the hand.** Residues are L-amino acids. For D-amino acids the plot is reflected through its centre, and the left-handed helix would be favoured.

## Connections

The planar plates come from [peptide bond and primary structure](peptide-bond-and-primary-structure.md), and the distances and directions of the bonds that hold them from [hydrogen bonding](../../general-chemistry/chemical-bonding/hydrogen-bonding.md). How helices and sheets pack against each other, and why their oily faces turn inwards, is the subject of *protein tertiary and quaternary structure*. A double helix of a different kind, held by bonds between bases instead of backbone groups, appears in *nucleotides and nucleic acids*.
