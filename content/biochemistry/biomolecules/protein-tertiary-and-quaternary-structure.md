---
id: biochemistry/biomolecules/protein-tertiary-and-quaternary-structure
title: "Protein tertiary and quaternary structure"
summary: "How side-chain interactions and the hydrophobic effect fix the fold of a protein, domains, and the assembly of subunits."
prerequisites: [biochemistry/biomolecules/protein-secondary-structure, general-chemistry/chemical-bonding/intermolecular-forces]
tags: [protein-structure, protein-folding, hydrophobic-effect, protein-stability, quaternary-structure]
aliases: ["Struttura terziaria e quaternaria delle proteine", "Ripiegamento delle proteine"]
references:
  - title: "Protein Flexibility Facilitates Quaternary Structure Assembly and Evolution"
    author: "Joseph A. Marsh, Sarah A. Teichmann"
    url: "https://doi.org/10.1371/journal.pbio.1001870"
    license: "CC-BY-4.0"
    note: "Folding driven mainly by burial of surface area; subunits; homomers and heteromers; twofold dimers with symmetric interfaces; ordered assembly; role of flexibility in binding."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Helices and sheets are local patterns. A working protein is more: its pieces pack against each other into one compact shape, with a pocket here and a charged patch there, each atom in a definite average position. This complete arrangement of a single chain in space is the **tertiary structure**. When several folded chains join into one particle, their arrangement is the **quaternary structure**.

The picture to keep in mind is a drop of oil with a polar skin. In a protein that lives in water, most of the oily side chains end up inside, away from water, and most of the charged ones outside. Many weak interactions then fix the details. The sum of all of them is a surprisingly small number, and that is why proteins can be unfolded by gentle heating.

## The hydrophobic effect

Water molecules next to a hydrocarbon surface cannot form hydrogen bonds with it. Near room temperature they mostly keep their bonds with each other by arranging themselves around the surface, which restricts their orientations: the entropy of the water falls. When two such surfaces come together, part of this water is released. The tendency of non-polar groups to gather in water, for this reason, is the **hydrophobic effect**.

Two points deserve care. It is not a special attraction between oily groups; they do attract each other by ordinary [dispersion forces](../../general-chemistry/chemical-bonding/intermolecular-forces.md), but the behaviour of water makes the difference. And the balance between entropy and enthalpy changes with temperature: the entropic description holds near $25\unit{^\circ C}$, not at every temperature.

A clear thermodynamic sign of the effect is the heat capacity. Water around exposed non-polar groups has a larger heat capacity than bulk water, so unfolding a protein, which exposes such groups, raises the heat capacity of the solution: $\Delta C_p > 0$.

## Interactions that fix the fold

The burial of non-polar surface gives most of the drive to collapse. The exact shape also depends on other contributions:

- **Close packing.** The interior is packed about as densely as a molecular crystal. Dispersion forces are weak for each pair of atoms, but there are very many pairs, and a side chain of the wrong shape leaves a hole or a collision.
- **Hydrogen bonds.** Buried donors and acceptors must be paired. The backbone does it through [helices and sheets](protein-secondary-structure.md); polar side chains do the rest.
- **Salt bridges.** Oppositely charged groups, such as the side chains of lysine and glutamate, attract each other. On the surface the gain is modest, since water screens the charges and both ions lose part of their hydration.
- **Disulfide bridges.** Two cysteines can be oxidised to form a covalent $\mathrm{S{-}S}$ bond. They are common in secreted proteins and rarer in the reducing interior of cells. Their main effect is to reduce the number of shapes available to the *unfolded* chain, which lowers its entropy and makes unfolding less favourable.
- **Metal ions.** An ion bound by several side chains can hold together a small protein that has little hydrophobic core.

Against all this stands the **conformational entropy** of the chain. The unfolded state is an enormous collection of shapes, the folded one a narrow family. Folding gives up that freedom.

## How stable is a fold?

For many small proteins only two states are populated in appreciable amounts, folded (F) and unfolded (U). For $\mathrm{F} \rightleftharpoons \mathrm{U}$

$$
K = \frac{[\mathrm{U}]}{[\mathrm{F}]}, \qquad \Delta G^\circ = -RT\ln K = \Delta H^\circ - T\,\Delta S^\circ
$$

With this direction, a *positive* $\Delta G^\circ$ means that the folded form is favoured. If $\Delta C_p$ is constant and $T_m$ is the temperature at which $\Delta G^\circ = 0$, integrating $\dd \Delta H^\circ = \Delta C_p\,\dd T$ and $\dd \Delta S^\circ = (\Delta C_p/T)\,\dd T$ from $T_m$ gives

$$
\Delta H^\circ(T) = \Delta H_m + \Delta C_p (T - T_m), \qquad
\Delta S^\circ(T) = \frac{\Delta H_m}{T_m} + \Delta C_p \ln\frac{T}{T_m}
$$

because at $T_m$ the entropy change is $\Delta H_m/T_m$.

**Example.** Take a model protein with values of a realistic size: $\Delta H_m = 300\unit{kJ/mol}$, $T_m = 333.15\unit{K}$ ($60\unit{^\circ C}$), $\Delta C_p = 6.0\unit{kJ/(mol\,K)}$. At $298.15\unit{K}$

$$
\begin{aligned}
\Delta H^\circ &= 300 + 6.0\times(-35.0) = 90.0\unit{kJ/mol}\\
T\,\Delta S^\circ &= 298.15\times\left(\frac{300}{333.15} + 6.0\ln\frac{298.15}{333.15}\right) = 69.9\unit{kJ/mol}\\
\Delta G^\circ &= 90.0 - 69.9 = 20.1\unit{kJ/mol}
\end{aligned}
$$

This corresponds to $K = 3\times10^{-4}$: about one molecule in 3300 is unfolded at any moment. The energy is comparable with that of a single hydrogen bond in water, although the fold contains hundreds of interactions.

![Enthalpy (dashed), temperature times entropy (dotted) and Gibbs energy (solid) of unfolding for the model protein of the example, against temperature. The first two are large and rise steeply together; their difference never exceeds 22 kJ/mol, is largest near 14 °C and vanishes at 60 °C.](../../../figures/biochemistry/biomolecules/protein-stability-against-temperature.svg)

The solid curve has a maximum. Above it stability falls until the protein melts at $T_m$. Below it stability falls too, because the hydrophobic effect weakens in the cold, and some proteins do unfold on cooling. Without the heat capacity term ($\Delta C_p = 0$) the curve would be a straight line and cold unfolding would not exist: a useful limiting case.

Losing the fold without breaking the peptide bonds is called **denaturation**. Heat, extreme pH, or high concentrations of urea can cause it. For many small proteins it is reversible: when the conditions are restored, the chain folds again. This shows that in those cases the sequence is enough to determine the fold.

## Domains

Long chains usually do not form one large globule. They fold into several compact units, the **domains**, often of one to two hundred residues each, joined by short linkers. A domain has its own hydrophobic core and can often fold on its own. Domains are reused in different combinations by different proteins, and a cleft between two domains is a frequent place for an active site, since a hinge movement can open and close it.

## Assembly of subunits

The chains of a protein with quaternary structure are its **subunits**. A complex of equal chains is a **homomer**, one with different chains a **heteromer**. Haemoglobin of adult humans, with two α and two β chains, is a heteromer written $\alpha_2\beta_2$.

Subunits are held by the same interactions that hold a fold: an interface with complementary shape, often with non-polar patches that would otherwise face water. Many homodimers have a twofold axis, so that the same patch on both chains forms the contact. Assembly in many complexes follows a preferred order.

Joining subunits has consequences. A dimer can place an active site at the interface; large structures can be built from small genes; and a change of shape in one subunit can be passed to the others. The effect of concentration is also new. For $\mathrm{D} \rightleftharpoons \mathrm{2M}$ the dissociation constant is $K_\text{d} = [\mathrm{M}]^2/[\mathrm{D}]$, so dilution favours the separate subunits, whereas the folding equilibrium of a single chain does not depend on concentration.

## Common mistakes and limits

- **"All polar groups are outside, all non-polar ones inside."** It is a tendency. Membrane proteins expose oily side chains to the lipids around them.
- **Treating the fold as rigid.** Proteins fluctuate, and flexibility is often needed for binding.
- **Assuming that every protein folds.** Some proteins or segments are disordered in isolation and still functional.
- **Using the two-state model everywhere.** Large proteins with several domains often unfold through intermediates.
- **"Every protein has a quaternary structure."** Many work as single chains.

## Connections

The page adds the side chains to the [secondary structure](protein-secondary-structure.md) and uses the [intermolecular forces](../../general-chemistry/chemical-bonding/intermolecular-forces.md) between them. *Enzyme catalysis* shows what a precisely shaped pocket can do, and *cooperativity and allosteric regulation* how subunits communicate, with haemoglobin as the main case.
