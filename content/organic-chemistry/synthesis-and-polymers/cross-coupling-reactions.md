---
id: organic-chemistry/synthesis-and-polymers/cross-coupling-reactions
title: "Cross-coupling reactions"
summary: "Palladium-catalysed formation of carbon-carbon bonds between aryl or vinyl halides and organometallic partners, with the common catalytic cycle."
prerequisites: [inorganic-chemistry/transition-metals-and-organometallics/organometallic-reactions, organic-chemistry/functional-group-chemistry/organomagnesium-and-organolithium-compounds]
tags: [organic-synthesis, cross-coupling, palladium-catalysis, transmetalation, suzuki-reaction]
aliases: [reazioni di accoppiamento incrociato, cross-coupling, reazione di Suzuki]
references:
  - title: "ProPhos: A Ligand for Promoting Nickel-Catalyzed Suzuki-Miyaura Coupling Inspired by Mechanistic Insights into Transmetalation"
    author: "Jin Yang, Michelle C. Neary, Tianning Diao"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC10921396/"
    license: "CC-BY-4.0"
    note: "Partners and use of the Suzuki coupling, the two roles proposed for the base in transmetalation, nickel(0)/nickel(II) cycle and its slow step."
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Average bond energies of C-Cl, C-Br and C-I."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Joining two benzene rings by a single bond looks simple, and the methods for saturated carbon fail. An aryl halide does not undergo $\mathrm{S_N2}$ substitution: the ring blocks the side opposite to the halogen. A Grignard reagent, a good carbon nucleophile toward carbonyl groups, usually leaves bromobenzene without coupling to it. Add a small amount of a palladium complex and the two partners can combine smoothly.

A **cross-coupling reaction** joins an organic halide $\mathrm{R-X}$ and an organometallic compound $\mathrm{R'-M}$:

$$
\mathrm{R-X + R'-M \xrightarrow{Pd} R-R' + M-X}
$$

Here $\mathrm{R}$ is most often an aryl or vinyl group, $\mathrm{X}$ is iodine, bromine, chlorine or a leaving group such as triflate ($\mathrm{OSO_2CF_3}$), and $\mathrm{M}$ is boron, zinc, magnesium, tin or another element less electronegative than carbon. "Cross" means that the two groups are different; the unwanted products $\mathrm{R-R}$ and $\mathrm{R'-R'}$ are called homocoupling products.

## The common cycle

The palladium does what neither partner can do alone: it takes one group from each and holds the two side by side. The cycle uses two steps known from the [reactions of organometallic complexes](../../inorganic-chemistry/transition-metals-and-organometallics/organometallic-reactions.md), with a new one between them.

![Common cycle of palladium cross-coupling, read clockwise from the top. L is a phosphine or another two-electron ligand. The group Ar comes from the halide, Ar' from the organometallic partner. The two groups must be neighbours, that is cis, before they can leave together in step 4.](../../../figures/organic-chemistry/synthesis-and-polymers/palladium-cross-coupling-cycle.svg)

1. **Oxidative addition.** The palladium(0) complex $\mathrm{PdL_2}$, $\mathrm{d^{10}}$ with 14 valence electrons, inserts into the $\mathrm{C-X}$ bond. The product $\mathrm{[Pd(Ar)(X)L_2]}$ contains palladium(II), $\mathrm{d^8}$, with four ligands in a square plane and $8+4\times2 = 16$ electrons.
2. **Transmetalation.** The organic group of $\mathrm{Ar'-M}$ passes to palladium, and the halide goes to $\mathrm{M}$. Neither metal changes its oxidation state. The step is favoured because carbon ends up on the more electronegative palladium, and the electropositive $\mathrm{M}$ binds to a halide or to oxygen.
3. **Rearrangement.** If the two organic groups are opposite each other (trans), the complex must first reach the cis arrangement. With a ligand that binds through two atoms, they are cis from the start.
4. **Reductive elimination.** The groups join, $\mathrm{Ar-Ar'}$ leaves, and palladium returns to state $0$, ready for a new turn.

The oxidation state goes $0 \rightarrow +2 \rightarrow +2 \rightarrow 0$, and the electron count $14 \rightarrow 16 \rightarrow 16 \rightarrow 14$: the cycle closes. The scheme is simplified. In many systems the active species has a single bulky ligand, or anions bind to palladium as well, and each step can be a sequence of smaller ones.

## Why the halide matters

When oxidative addition is the slow step, the reactivity follows the ease of breaking the $\mathrm{C-X}$ bond: usually $\mathrm{Ar-I > Ar-Br > Ar-Cl}$. The average bond energies are about $240$, $275$ and $330\unit{kJ/mol}$. Aryl chlorides are often the cheapest and need more electron-rich palladium, which is obtained with bulky, strongly donating phosphines. The bulk helps in a second way: it favours complexes with fewer ligands and pushes the two organic groups together in the last step.

The difference is useful. In a molecule with one iodine and one chlorine, the iodine can often be replaced first and the chlorine later, with another partner.

## The partners and their names

The first and last steps are common to the family. The named reactions differ mainly in $\mathrm{M}$.

| Name | Partner $\mathrm{R'-M}$ | Main feature |
|---|---|---|
| Suzuki | boronic acid, $\mathrm{R'-B(OH)_2}$, or its ester | stable to air and water, tolerant; needs a base |
| Negishi | organozinc, $\mathrm{R'-ZnX}$ | fast transmetalation; sensitive to water |
| Kumada | Grignard reagent, $\mathrm{R'-MgX}$ | direct, but attacks many carbonyl groups |
| Stille | organotin, $\mathrm{R'-SnR_3}$ | tolerant; toxic tin by-products |
| Sonogashira | terminal alkyne, usually with a copper(I) salt and a base | forms $\mathrm{C(sp)-C(sp^2)}$ bonds |

The more polar the $\mathrm{C-M}$ bond, the easier transmetalation tends to be, and the fewer functional groups survive. An [organomagnesium compound](../functional-group-chemistry/organomagnesium-and-organolithium-compounds.md) would react with a ketone elsewhere in the molecule; a boronic acid usually does not.

The *Heck reaction* is a close relative with a different middle part. The partner is an alkene without any metal: it inserts into the $\mathrm{Pd-Ar}$ bond, and beta-hydride elimination then releases the substituted alkene. A base removes $\mathrm{HX}$ from palladium at the end.

## The role of the base in the Suzuki reaction

The bond between carbon and boron has little polarity, and a neutral boronic acid transfers its group slowly. The base opens a faster way, for which two paths have been proposed:

- the hydroxide adds to boron and gives the boronate $\mathrm{[Ar'B(OH)_3]^-}$, which then displaces the halide on palladium;
- the hydroxide first replaces the halide on palladium, and the $\mathrm{Pd-OH}$ group binds a neutral boronic acid.

Both lead to an intermediate with a $\mathrm{Pd-O-B}$ bridge, from which the group $\mathrm{Ar'}$ moves to the metal. Which path dominates depends on the metal, the ligands and the base. In nickel analogues, where transmetalation is often the slowest part of the cycle, replacing the halide with hydroxide was found to limit the rate with one phosphine and not with another.

## A worked example

Take 4-bromotoluene and phenylboronic acid, with sodium hydroxide as the base in the equation:

$$
\mathrm{C_7H_7Br + C_6H_5B(OH)_2 + NaOH \rightarrow C_{13}H_{12} + NaBr + B(OH)_3}
$$

The product is 4-methylbiphenyl. The new bond forms exactly between the carbon that carried bromine and the carbon that carried boron, so no mixture of positional isomers is expected.

**Atom economy.** The molar masses are $171.03$, $121.93$ and $40.00\unit{g/mol}$ for the reactants, in total $332.96\unit{g/mol}$, and $168.23\unit{g/mol}$ for the product. The share of the reactant mass that ends in the product is $168.23/332.96 = 50.5\%$. The rest is salt and boric acid.

**Turnover.** Suppose that $0.10\%$ of palladium, in moles relative to the halide, gives a yield of $92\%$. The turnover number is $0.92/0.0010 = 920$.

**Metal left behind.** For each mole of halide there are $0.0010\times106.42 = 0.106\unit{g}$ of palladium and $0.92\times168.23 = 154.8\unit{g}$ of product. If all the metal stayed in the product, its mass fraction would be $6.9\times10^{-4}$, or $690$ parts per million. This is one reason why low catalyst loadings and careful removal of the metal matter, above all for medicines.

**A comparison.** If the two aryl groups, in equal amounts, were paired at random, as in a mixture of radicals of equal reactivity, half of the pairs would be mixed and a quarter of each kind homocoupled. The yield based on either group could not exceed $50\%$. The catalyst does better because the two groups enter by different steps, one only as a halide and the other only as an organometallic compound.

## What goes wrong

- **Homocoupling.** Oxygen can cause two molecules of boronic acid to join. When the palladium is added as a palladium(II) salt, its reduction to palladium(0) may also consume some of the partner.
- **Beta-hydride elimination.** An alkyl group on palladium with a hydrogen on the $\beta$ carbon can become an alkene before the coupling. This is why alkyl halides are harder substrates than aryl and vinyl halides, which do not have this easy path.
- **Protodeboronation.** The carbon-boron bond is replaced by carbon-hydrogen, and the partner is lost.
- **Death of the catalyst.** Palladium(0) with too few ligands gathers into metal particles, often visible as a black solid.

## Common mistakes

- **Reading the reaction as an $\mathrm{S_N2}$ substitution.** The halide leaves onto palladium, not by attack from the back. Vinyl halides usually keep their geometry: an *E* halide gives the *E* product.
- **Swapping the roles.** The halide enters by oxidative addition, the organometallic partner by transmetalation.
- **Assuming that the slow step is always the same.** It changes with the halide, the partner and the ligand, so a better ligand for one coupling may be a worse one for another.
- **Forgetting the base** in a Suzuki reaction written on paper. Without it the boron by-product and the mechanism make little sense.

## Connections

The elementary steps are those of [organometallic complexes](../../inorganic-chemistry/transition-metals-and-organometallics/organometallic-reactions.md); the reagents with magnesium and lithium, also the starting point for many boron and zinc compounds, are in [organomagnesium and organolithium compounds](../functional-group-chemistry/organomagnesium-and-organolithium-compounds.md). Other cycles of the same kind are in *homogeneous catalysis by metal complexes*. In *retrosynthetic analysis* cross-coupling allows a cut between two unsaturated carbons, a cut that classical reactions rarely permit.
