---
id: biochemistry/biomolecules/lipids
title: "Lipids"
summary: "Fatty acids, triglycerides, phospholipids and sterols, their physical properties, and the self-assembly of bilayers."
prerequisites: [organic-chemistry/functional-group-chemistry/nucleophilic-acyl-substitution, physical-chemistry/mixtures-and-interfaces/surfactants-and-micelles]
tags: [biochemistry, lipids, fatty-acids, phospholipids, membranes, self-assembly]
aliases: ["Lipidi", "Acidi grassi e trigliceridi", "Doppio strato fosfolipidico"]
references:
  - title: "Chemistry 2e, Colloids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68784/index.cnxml"
    license: "CC-BY-4.0"
    note: "Fats as esters of long-chain carboxylic acids, their reaction with base to glycerol and soaps, amphiphilic molecules. Phospholipids and bilayers are not covered."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Sugars, proteins and nucleic acids are defined by their structure. **Lipids** are defined by a behaviour: they are the biological molecules that dissolve poorly in water and well in nonpolar solvents. The name covers quite different structures, united by a large hydrocarbon part.

Two jobs follow from that part. Molecules that are almost entirely hydrocarbon separate from water as an oily phase, a compact store of fuel. Molecules with a hydrocarbon part *and* a polar head arrange themselves into sheets two molecules thick. Such sheets are the basis of the membranes that enclose cells.

## Fatty acids

A **fatty acid** is a carboxylic acid with a long, usually unbranched chain, most often with an even number of carbons between 14 and 22. A shorthand gives the carbons and the C=C bonds: palmitic acid is 16:0, stearic acid 18:0, oleic acid 18:1.

- **Saturated** acids have no C=C bond. The chain can stretch into a regular zigzag.
- **Unsaturated** acids have one or more C=C bonds, in nature mostly *cis*. A *cis* bond puts a permanent bend in the chain.

![Top: skeletal formulas of stearic acid, with a straight chain of eighteen carbons, and of oleic acid, whose cis double bond between carbons 9 and 10 bends the chain. Bottom left: section of a micelle, with polar heads outside and single chains inside; the computed packing parameter is 0.33, just below one third. Bottom right: section of a bilayer of lipids with two chains each, heads toward the water on both sides; the packing parameter is 0.66.](../../../figures/biochemistry/biomolecules/fatty-acids-and-bilayer-packing.svg)

The bend matters for melting. Straight chains lie side by side and touch along their whole length, so the many small dispersion attractions add up. Bent chains pack badly and lose part of them. Stearic acid melts near $69\unit{^\circ C}$, oleic acid, with the same number of carbons, near $13\unit{^\circ C}$. Longer chains raise the melting point; each further *cis* bond usually lowers it.

At the pH of a cell, about 7, a fatty acid free in water would be mostly ionised, since its $\mathrm{p}K_\mathrm{a}$ is near 5. The anion $\mathrm{RCO_2^-}$ is a soap.

## Triglycerides

Three fatty acids form esters with the three OH groups of glycerol, $\mathrm{C_3H_5(OH)_3}$. The product is a **triglyceride** (triacylglycerol). With no charged group and no OH left, it is not amphiphilic enough to form micelles or bilayers, and it collects in droplets. Triglycerides rich in saturated chains tend to be solid at room temperature (fats), those rich in *cis* unsaturated chains liquid (oils).

The ester bonds undergo ordinary [nucleophilic acyl substitution](../../organic-chemistry/functional-group-chemistry/nucleophilic-acyl-substitution.md). In base, each of the three is attacked by $\mathrm{OH^-}$ in turn. For the triester of palmitic acid,

$$\mathrm{C_3H_5(O_2CC_{15}H_{31})_3 + 3\,OH^- \rightarrow C_3H_5(OH)_3 + 3\,C_{15}H_{31}CO_2^-}.$$

This is saponification, the origin of soap. In living things enzymes called lipases catalyse the hydrolysis.

As a fuel, triglycerides have two advantages over carbohydrates. Their carbon is more reduced, so more electrons can pass to oxygen for each gram; and they are stored without water, while glycogen binds a good deal of it.

## Phospholipids and sterols

In a **glycerophospholipid** two OH groups of glycerol carry fatty acids and the third a phosphate, which is usually bonded to a small alcohol such as choline, ethanolamine or serine. The result has two tails and one head. In phosphatidylcholine the head carries a negative phosphate and a positive ammonium group: it is zwitterionic, with total charge zero. Phosphatidylserine has a net negative charge at pH 7. *Sphingolipids* have a different backbone, sphingosine, but the same plan: two chains and a polar head.

**Sterols** look quite different. Cholesterol, $\mathrm{C_{27}H_{46}O}$, has four fused rings, nearly flat and rigid, with a short branched tail at one end and a single OH group at the other. It is amphiphilic, but with so small a head it does not form bilayers by itself; it inserts among the phospholipids of animal membranes.

## Why two tails give a sheet

The [hydrophobic effect](../../physical-chemistry/mixtures-and-interfaces/surfactants-and-micelles.md) explains why tails gather, but not the shape they choose. Geometry adds the missing part. Let each molecule have a tail of volume $v$ (in $\mathrm{nm^3}$), a head that occupies an area $a$ at the surface (in $\mathrm{nm^2}$), and a tail that can stretch at most to a length $l$ (in nm). The **packing parameter** is

$$p = \frac{v}{a\,l},$$

a pure number, since $\mathrm{nm^3/(nm^2\cdot nm)} = 1$.

Suppose $N$ molecules form a sphere of radius $R$ with the tails inside. The volume and the surface are

$$N v = \tfrac{4}{3}\pi R^3, \qquad N a = 4\pi R^2 .$$

Dividing, $v/a = R/3$. No hole can remain in the centre, so the tails must reach it: $R \leq l$. Therefore $p = R/(3l) \leq 1/3$. The same argument for a long cylinder, where the ratio of volume to surface is $R/2$, gives $p \leq 1/2$. For a flat bilayer each layer of thickness $h$ has $v/a = h \leq l$, which gives $p \leq 1$. Large $p$ thus forbids strongly curved shapes. Among the allowed shapes the smaller ones are usually favoured, because the same molecules make more separate particles.

**Example.** For a saturated chain of $n$ carbons, common empirical estimates are $v = 0.0274 + 0.0269\,n$ (in $\mathrm{nm^3}$) and $l = 0.154 + 0.1265\,n$ (in nm). With $n = 16$, $v = 0.458\unit{nm^3}$ and $l = 2.18\unit{nm}$. Take a head area of $0.64\unit{nm^2}$, typical of phosphatidylcholines:

$$p_\text{one chain} = \frac{0.458}{0.64 \times 2.18} = 0.33, \qquad p_\text{two chains} = 2\,p_\text{one chain} = 0.66 .$$

One chain is just within the limit for spheres. Two chains exceed both 1/3 and 1/2, and leave the bilayer. Doubling the tail doubles the volume while the length stays the same: this is the whole reason.

A flat sheet would still expose tails along its edge. It avoids this by closing on itself into a hollow sphere, a **vesicle**, with water inside and outside. A closed compartment thus forms without any instruction.

## A fluid barrier

The molecules of a bilayer are held by no covalent bond, and in the fluid state they change places sideways easily. Flipping a polar head across the oily middle is much slower, so the two faces of a membrane can keep different compositions. On cooling, the chains straighten and lock into an ordered *gel* phase. *Cis* double bonds and short chains lower this transition temperature, for the same reason that they lower melting points. Cholesterol blurs the transition: it hinders the motion of the chains in the fluid state and disturbs their packing in the ordered one.

The interior lets small nonpolar molecules such as $\mathrm{O_2}$ pass and stops ions, which would have to leave their water of hydration.

**Check on the scale.** Take a cell as a sphere of radius $5.0\unit{\mu m}$. Its area is $4\pi r^2 = 314\unit{\mu m^2} = 3.14\times10^{8}\unit{nm^2}$. Two layers at $0.64\unit{nm^2}$ per lipid need $2 \times 3.14\times10^{8}/0.64 \approx 1\times10^{9}$ molecules. The real number differs, because proteins and cholesterol take up area and real cell surfaces are folded.

## Common mistakes and limits

- **"Lipid" and "fat" are not synonyms.** Fats are triglycerides, one class of lipids.
- **Lipids are not polymers.** A bilayer is an assembly of separate molecules.
- **A *cis* bond bends the chain; a *trans* bond hardly does.** *Trans* chains pack almost like saturated ones.
- **The packing parameter is a guide.** The area $a$ depends on salt, pH and temperature, and mixtures behave as averages. A value near a limit, such as 0.33, decides nothing alone.

## Connections

The page applies the hydrophobic effect of [surfactants and micelles](../../physical-chemistry/mixtures-and-interfaces/surfactants-and-micelles.md) to molecules with two tails, and the [chemistry of esters](../../organic-chemistry/functional-group-chemistry/nucleophilic-acyl-substitution.md) to fats. *Fatty acid metabolism* follows the chains as they are cut two carbons at a time and gives the energy yield. The membrane that stops ions is also what lets a cell store energy as a difference of concentration, the basis of *oxidative phosphorylation*.
