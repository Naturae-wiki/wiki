---
id: organic-chemistry/functional-group-chemistry/amines
title: "Amines"
summary: "Structure and inversion of nitrogen, basicity of alkyl and aryl amines, and their behaviour as nucleophiles."
prerequisites: [organic-chemistry/reaction-mechanisms/sn2-reaction, organic-chemistry/structure-of-organic-molecules/acidity-of-organic-compounds]
tags: [organic-chemistry, amines, basicity, nitrogen-inversion, nucleophiles]
aliases: ["Ammine", "Basicità delle ammine", "Inversione dell'azoto"]
references:
  - title: "Amine"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Amine"
    license: "CC-BY-SA-4.0"
    note: "Acid exponents in the table except ammonia, inversion barrier of 7 kcal/mol, geometry of nitrogen, order of basicity in the gas phase, role of solvation, mixtures from alkylation."
  - title: "Chemistry 2e, Ionization Constants of Weak Bases"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68867/index.cnxml"
    license: "CC-BY-4.0"
    note: "Base constant of ammonia at 25 °C; constants of methylamine, trimethylamine and aniline compared with the first source."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Replace one or more hydrogens of ammonia by carbon groups and you have an **amine**. Nitrogen keeps its lone pair, and nearly everything an amine does begins there. The pair can take a proton: amines are the most common organic bases. It can attack carbon: amines are good nucleophiles. How well it does either depends on how free the pair is, and that depends on the groups around nitrogen.

## Classes and structure

An amine is **primary**, $\mathrm{RNH_2}$, **secondary**, $\mathrm{R_2NH}$, or **tertiary**, $\mathrm{R_3N}$, according to the number of carbon groups *on nitrogen*. The rule differs from that for alcohols, where one counts the carbons attached to the carbon that bears OH. So *tert*-butylamine, $\mathrm{(CH_3)_3CNH_2}$, is a primary amine. With four groups the nitrogen has no lone pair and carries a positive charge: a **quaternary ammonium ion**, $\mathrm{R_4N^+}$.

In alkylamines nitrogen has three σ bonds and a lone pair directed roughly to the corners of a tetrahedron. The three bonded atoms and nitrogen form a low **pyramid**, with angles near $109^\circ$. In aniline, $\mathrm{C_6H_5NH_2}$, the pyramid is clearly flatter, though not planar, because a flatter nitrogen lets the pair overlap better with the π system of the ring.

N–H bonds allow primary and secondary amines to form *hydrogen bonds* with one another. These are weaker than those of alcohols, since nitrogen is less electronegative than oxygen. Methylamine and ethylamine are gases under ordinary conditions, while methanol and ethanol are liquids. Tertiary amines have no N–H and can only accept hydrogen bonds, for example from water.

## The inversion of nitrogen

A nitrogen with three different groups and a lone pair looks like a [stereocentre](../structure-of-organic-molecules/chirality-and-enantiomers.md) with four different substituents. One would expect two enantiomers. Yet a simple amine of this kind cannot be separated into them, because it turns continuously from one to the other. Nitrogen passes through the plane of its three substituents and comes out on the other side, like an umbrella in a strong wind.

![Energy against the position of nitrogen relative to the three carbon atoms bound to it. Two equal minima, with nitrogen below and above the plane, correspond to pyramidal molecules that are mirror images. Between them a maximum of about 29 kilojoules per mole corresponds to the planar transition state, in which the lone pair lies half on each side.](../../../figures/organic-chemistry/functional-group-chemistry/inversion-of-nitrogen-in-amines.svg)

At the top of the barrier nitrogen is flat, with its lone pair in a $p$ orbital. For a typical trialkylamine the barrier is about $7\unit{kcal/mol}$, that is $29\unit{kJ/mol}$. How fast is the inversion? Take the barrier as the activation Gibbs energy $\Delta G^\ddagger$ and use the Eyring equation, with $k_\mathrm B$ the Boltzmann constant, $h$ the Planck constant and $R$ the gas constant:

$$
k = \frac{k_\mathrm BT}{h}\,e^{-\Delta G^\ddagger/RT}
= 6.2\times10^{12}\unit{s^{-1}}\times e^{-29300/(8.314\times298)}
\approx 5\times10^{7}\unit{s^{-1}} .
$$

Each molecule inverts tens of millions of times a second at room temperature. For two mirror forms to survive a day, the barrier would have to be above about $100\unit{kJ/mol}$.

Inversion is blocked, or slowed, in two ways. A quaternary ion has no lone pair, so $\mathrm{[NR^1R^2R^3R^4]^+}$ with four different groups can be resolved like a carbon stereocentre. And a small ring, as in aziridines, hinders the flat arrangement, which would need angles near $120^\circ$.

## Basicity

An amine takes a proton from water:

$$
\mathrm{RNH_2 + H_2O \rightleftharpoons RNH_3^+ + OH^-},\qquad
K_\mathrm b = \frac{[\mathrm{RNH_3^+}][\mathrm{OH^-}]}{[\mathrm{RNH_2}]} .
$$

It is convenient to quote the $\mathrm pK_\mathrm a$ of the **conjugate acid** $\mathrm{RNH_3^+}$. In water at $25\unit{^\circ C}$, $\mathrm pK_\mathrm a+\mathrm pK_\mathrm b = 14.00$. The larger the $\mathrm pK_\mathrm a$, the stronger the base.

| Amine | $\mathrm pK_\mathrm a$ of the conjugate acid |
|---|---|
| Ammonia | $9.26$ |
| Methylamine | $10.62$ |
| Dimethylamine | $10.64$ |
| Trimethylamine | $9.76$ |
| 4-Methoxyaniline | $5.36$ |
| Aniline | $4.62$ |
| 4-Nitroaniline | $1.00$ |

**Alkylamines.** Alkyl groups release electron density and stabilise the positive ion, so methylamine is a stronger base than ammonia. One would then expect the order tertiary, secondary, primary, ammonia. This is what is found in the *gas phase*. In water trimethylamine falls behind. The reason is solvation: an ammonium ion is stabilised by hydrogen bonds from its N–H groups to water, and $\mathrm{(CH_3)_3NH^+}$ has only one, against three in $\mathrm{CH_3NH_3^+}$. The two effects work against each other, and the methylamines end up within one unit.

**Arylamines.** Aniline is a million times weaker than methylamine: $10^{10.62-4.62} = 10^{6}$. In aniline the pair is partly shared with the ring, as described on the page on [electronic effects](../structure-of-organic-molecules/electronic-effects-in-organic-molecules.md). In the anilinium ion it is used for the new N–H bond, and that stabilisation is lost. The base is stabilised more than the ion, and the equilibrium shifts toward the base. A nitro group in *para* position extends the delocalisation and costs almost four more units. A methoxy group, a donor, gives back a part.

**Amides.** In an amide, $\mathrm{RCONH_2}$, the pair is conjugated with a carbonyl group and shifted toward its oxygen. The nitrogen of an amide is not basic in water.

## Worked examples

**A solution of methylamine.** For $c=0.100\unit{mol/L}$ at $25\unit{^\circ C}$, $K_\mathrm b = 10^{-(14.00-10.62)} = 4.17\times10^{-4}$. With $x=[\mathrm{OH^-}]=[\mathrm{RNH_3^+}]$, the equation $x^2 = K_\mathrm b(c-x)$ gives $x = 6.25\times10^{-3}\unit{mol/L}$ and $\mathrm{pH} = 11.8$. Six per cent of the amine is protonated. The same concentration of aniline has a pH of only $8.8$.

**Separation by pH.** The fraction protonated is

$$
f = \frac{1}{1+10^{\,\mathrm{pH}-\mathrm pK_\mathrm a}} .
$$

At pH 2 aniline has $f = 0.998$: it is present as a salt, which dissolves in water. At pH 7, $f = 0.004$: it is neutral and prefers an organic solvent. Shaking an organic solution with dilute acid therefore moves the amine into the water and leaves neutral compounds behind. Adding base sets it free again. At pH 7 methylamine is still $99.98\%$ protonated, and the same holds roughly for any amine group on an alkyl chain in a neutral solution.

## Amines as nucleophiles

An amine reacts with a primary alkyl halide by the [SN2 mechanism](../reaction-mechanisms/sn2-reaction.md): the lone pair attacks carbon from behind, and the halide leaves. The first product is a salt, and a base (often a second molecule of amine) removes the proton:

$$
\mathrm{RNH_2 + R'Br \rightarrow RR'NH_2^+ + Br^-},\qquad
\mathrm{RR'NH_2^+ + RNH_2 \rightleftharpoons RR'NH + RNH_3^+} .
$$

The product $\mathrm{RR'NH}$ is again an amine with a free pair, often as nucleophilic as the first one. It attacks the halide too, and then so does the tertiary amine. The result is a **mixture** that extends to the quaternary salt.

**How bad is it?** Suppose that ammonia and each amine react at the same rate, and let $m$ be the average number of alkyl groups that have reached each nitrogen. Groups arriving at random follow a Poisson distribution, and the share of nitrogens with $n$ groups is $P_n = e^{-m}m^n/n!$ (for $n$ up to 3, the rest being quaternary).

- One halide for each ammonia, $m=1$: $37\%$ unreacted, $37\%$ primary, $18\%$ secondary, $6\%$ tertiary, $2\%$ quaternary.
- Ten ammonia molecules for each halide, $m=0.1$: $90.5\%$ unreacted, $9.0\%$ primary, $0.5\%$ secondary. Of the alkylated molecules $95\%$ are primary.

A large excess of ammonia solves the problem in part. The real rates are not equal, but the conclusion is the same. Better methods use a nitrogen that can react only once and is freed afterwards, or form a C=N bond and reduce it.

With carbonyl compounds the same attack leads to imines and amides, which have their own pages.

**Nucleophile or base?** Bulk separates the two roles. A proton is small and exposed, and even a crowded amine reaches it. Carbon is surrounded by other groups. Hindered tertiary amines are therefore used when a base is wanted that does not attack carbon. Electronic effects act on both roles: aniline is a weaker base than an alkylamine and usually a slower nucleophile.

## Checks, common mistakes and limits

- **A check on the numbers.** The base constant of aniline tabulated independently, $4.3\times10^{-10}$, corresponds to a $\mathrm pK_\mathrm a$ of $14.00-9.37 = 4.63$, in agreement with the table. Values from different sources commonly differ by some hundredths, and sometimes more.
- **Two meanings of "the $\mathrm pK_\mathrm a$ of an amine".** The numbers above refer to $\mathrm{RNH_3^+}$. As *acids*, neutral amines are extremely weak, with exponents far above that of water.
- **Drawing the amine and the acid together in water.** At pH 7 an alkylamine is mainly $\mathrm{RNH_3^+}$. The ion has no lone pair and is not a nucleophile.
- **Explaining the order in water by alkyl groups alone.** The order depends on the solvent.
- **Calling nitrogen with three different groups never chiral.** The molecule is chiral at each instant. The two forms interconvert too fast to be separated.
- **Forgetting the limits of the Eyring estimate.** It uses an energy barrier in place of a Gibbs energy, and light atoms can also tunnel through a barrier. The order of magnitude is what counts.

## Connections

The page applies the [SN2 reaction](../reaction-mechanisms/sn2-reaction.md) and the reasoning on [acidity](../structure-of-organic-molecules/acidity-of-organic-compounds.md) to nitrogen. *Heterocyclic compounds* treats nitrogen inside aromatic rings, and *linear free-energy relationships* measures the effect of substituents on aniline. *Acetals and imines* starts from the attack of an amine on a carbonyl group, *nucleophilic acyl substitution* leads to amides, and *amino acids* carry an amino group that is protonated at neutral pH.
