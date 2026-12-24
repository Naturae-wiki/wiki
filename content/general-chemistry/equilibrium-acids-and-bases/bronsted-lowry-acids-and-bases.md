---
id: general-chemistry/equilibrium-acids-and-bases/bronsted-lowry-acids-and-bases
title: "Brønsted-Lowry acids and bases"
summary: "Acids as proton donors and bases as proton acceptors, conjugate pairs, amphiprotic species and the levelling effect of the solvent."
prerequisites: [general-chemistry/chemical-reactions/electrolytes-in-solution, general-chemistry/chemical-reactions/chemical-equations]
tags: [acids-and-bases, proton-transfer, conjugate-pairs, levelling-effect]
aliases: ["acidi e basi di Brønsted-Lowry", "teoria di Brønsted e Lowry", "coppie coniugate acido-base"]
references:
  - title: "Chemistry 2e, Brønsted-Lowry Acids and Bases"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68803/index.cnxml
    license: CC-BY-4.0
    note: "Definitions, conjugate pairs, amphiprotic species, dates of the Arrhenius and Brønsted-Lowry definitions, extent of water autoionisation."
  - title: "Chemistry 2e, Relative Strengths of Acids and Bases"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68805/index.cnxml
    license: CC-BY-4.0
    note: "Levelling effect in water, hydrogen halides weak in ethanol, inverse relation of strength within a conjugate pair."
  - title: "Chemistry 2e, Ionization Constants of Weak Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68866/index.cnxml
    license: CC-BY-4.0
    note: "Constant of ethanoic acid at 25 °C, 1.8e-5, from which the degree of proton transfer in the example is calculated."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Vinegar and hydrochloric acid taste sour, ammonia and soda do not, and the two groups neutralise each other. What do the members of each group have in common? An early answer, given by Svante Arrhenius in 1884, was that acids release hydrogen ions in water and bases release hydroxide ions. It works for $\mathrm{HCl}$ and $\mathrm{NaOH}$, but it leaves ammonia unexplained, since $\mathrm{NH_3}$ contains no hydroxide, and it ties the idea to one solvent.

In 1923 Johannes Brønsted and Thomas Lowry proposed a wider view: an acid-base reaction is the **transfer of a proton**, a hydrogen nucleus $\mathrm{H^+}$, from one particle to another. The picture to keep in mind is a ball passed between two players. Nobody can throw it unless somebody catches it, and the player who has just thrown it is ready to catch it again.

## Definitions

- A **Brønsted-Lowry acid** is a species that donates a proton.
- A **Brønsted-Lowry base** is a species that accepts a proton. To hold it, the base needs a pair of electrons to share with it, very often a lone pair.

Both are roles in a reaction, played by molecules or by ions. The acid must contain a hydrogen atom that can leave as $\mathrm{H^+}$; the base needs no hydroxide. The general reaction is

$$
\mathrm{HA + B \rightleftharpoons A^- + HB^+}
$$

written here for a neutral acid $\mathrm{HA}$ and a neutral base $\mathrm{B}$. For other charges the rule is the same: the acid loses one unit of positive charge and the base gains it, so the total charge is conserved.

A bare proton does not wander about in a solution. It has no electrons and a radius tens of thousands of times smaller than that of an atom, so it binds at once to any electron pair nearby. In water it is carried by water molecules and written as the **hydronium ion** $\mathrm{H_3O^+}$, itself bound to further molecules by hydrogen bonds. The symbol $\mathrm{H^+(aq)}$ is shorthand for the same thing.

## Conjugate pairs

After giving up its proton, $\mathrm{HA}$ has become $\mathrm{A^-}$, which can take a proton back: it is a base. Likewise $\mathrm{HB^+}$ is an acid. Two species that differ by exactly one proton form a **conjugate pair**, and every proton transfer involves two of them.

![Curved-arrow picture of proton transfer from water to ammonia. The lone pair of nitrogen takes a hydrogen nucleus of water, and the electrons of the O–H bond stay on oxygen. Ammonia, the base, becomes the ammonium ion, its conjugate acid; water, the acid, becomes the hydroxide ion, its conjugate base.](../../../figures/general-chemistry/equilibrium-acids-and-bases/proton-transfer-ammonia-water.svg)

The figure shows how it happens for ammonia in water. The first arrow starts at the lone pair of nitrogen and ends at a hydrogen atom of water: a new N–H bond forms. The second starts at the O–H bond and ends at oxygen, which keeps both electrons of the broken bond. The nitrogen ends with four bonds and a charge of $+1$, the oxygen with one bond, three lone pairs and a charge of $-1$:

$$
\mathrm{NH_3(aq) + H_2O(l) \rightleftharpoons NH_4^+(aq) + OH^-(aq)}
$$

This is the missing explanation: ammonia makes a solution basic without containing hydroxide, because it takes a proton from water.

Some conjugate pairs, always one proton and one unit of charge apart:

| Acid | Conjugate base |
|---|---|
| $\mathrm{H_3O^+}$ | $\mathrm{H_2O}$ |
| $\mathrm{CH_3COOH}$ | $\mathrm{CH_3COO^-}$ |
| $\mathrm{H_2CO_3}$ | $\mathrm{HCO_3^-}$ |
| $\mathrm{NH_4^+}$ | $\mathrm{NH_3}$ |
| $\mathrm{HCO_3^-}$ | $\mathrm{CO_3^{2-}}$ |
| $\mathrm{H_2O}$ | $\mathrm{OH^-}$ |

## Which way the proton goes

An acid is **strong** in a given solvent if it gives its proton to the solvent practically completely, and **weak** if a sizeable part stays undissociated at equilibrium. In $0.10\unit{mol/L}$ hydrochloric acid nearly every $\mathrm{HCl}$ has reacted with water. In $0.10\unit{mol/L}$ ethanoic (acetic) acid, the tabulated constant $1.8\times10^{-5}$ gives a hydronium concentration of $1.3\times10^{-3}\unit{mol/L}$ at $25\,^\circ\mathrm{C}$: only $1.3\%$ of the molecules have lost a proton.

Within a pair the strengths are opposed. An acid that readily gives its proton leaves a base with little hold on it, so *the stronger the acid, the weaker its conjugate base*. Chloride, the conjugate base of $\mathrm{HCl}$, has no noticeable basic character in water, while ethanoate is a weak but real base.

A proton transfer is therefore a competition between two bases for one proton. Equilibrium favours the side with the weaker acid and the weaker base.

**Example.** Mix $0.030\unit{mol}$ of ethanoic acid and $0.020\unit{mol}$ of ammonia in a litre of water. The possible transfer is

$$
\mathrm{CH_3COOH(aq) + NH_3(aq) \rightleftharpoons CH_3COO^-(aq) + NH_4^+(aq)}
$$

Ethanoic acid is a stronger acid than $\mathrm{NH_4^+}$, and $\mathrm{NH_3}$ a stronger base than ethanoate, so the reaction lies far to the right (its equilibrium constant is about $3\times10^4$ at $25\,^\circ\mathrm{C}$). Ammonia is the limiting reactant. The final solution contains very nearly $0.020\unit{mol}$ of $\mathrm{NH_4^+}$, $0.020\unit{mol}$ of $\mathrm{CH_3COO^-}$ and $0.010\unit{mol}$ of unreacted acid. Check: the charges $+0.020$ and $-0.020$ cancel, and the $0.030\unit{mol}$ of acidic protons are all accounted for.

## Amphiprotic species

A species that can either give or accept a proton is **amphiprotic**. Hydrogencarbonate is an example:

$$
\mathrm{HCO_3^- + OH^- \rightarrow CO_3^{2-} + H_2O} \qquad \text{(as an acid)}
$$

$$
\mathrm{HCO_3^- + H_3O^+ \rightarrow H_2CO_3 + H_2O} \qquad \text{(as a base)}
$$

Water is the most important case: it is a base toward $\mathrm{HCl}$ and an acid toward $\mathrm{NH_3}$. It can even react with itself,

$$
\mathrm{H_2O(l) + H_2O(l) \rightleftharpoons H_3O^+(aq) + OH^-(aq)}
$$

a reaction called **autoionisation**. Its extent is tiny. At $25\,^\circ\mathrm{C}$ the hydronium concentration in pure water is $1.0\times10^{-7}\unit{mol/L}$, against about $55.3\unit{mol/L}$ of water, or roughly two hydronium ions per billion molecules.

*Amphoteric* is a wider word: it covers any substance that reacts with both acids and bases. Aluminium oxide is amphoteric, but not amphiprotic, since it has no proton to give.

## The levelling effect

In water, $\mathrm{HCl}$, $\mathrm{HBr}$ and $\mathrm{HI}$ appear equally strong. Yet their molecules do not hold the proton equally tightly. What happens is that all three are much stronger acids than $\mathrm{H_3O^+}$, so each hands its proton to water almost completely, and dilute solutions of equal concentration contain the same acid, $\mathrm{H_3O^+}$, in the same amount. Water has *levelled* them.

The same holds for bases. The oxide ion is a stronger base than hydroxide, so it cannot survive in water:

$$
\mathrm{O^{2-} + H_2O \rightarrow 2OH^-}
$$

In general, the strongest acid that can persist in a solvent in quantity is the protonated solvent, and the strongest base is the deprotonated solvent. In water these are $\mathrm{H_3O^+}$ and $\mathrm{OH^-}$. To tell strong acids apart one needs a solvent that is a poorer proton acceptor. In ethanol the three hydrogen halides are only partly ionised, and their strengths, which increase from $\mathrm{HCl}$ to $\mathrm{HI}$, become visible. A solvent that accepts protons more readily, such as liquid ammonia, levels even some acids that are weak in water, ethanoic acid among them.

## Common mistakes and limits

- **Calling a substance "an acid" without naming the partner.** Water shows that the role depends on the other reactant.
- **Pairing species that differ by more than one proton.** $\mathrm{H_2CO_3}$ and $\mathrm{CO_3^{2-}}$ are not conjugate; $\mathrm{HCO_3^-}$ lies between them. Neither are $\mathrm{H_3O^+}$ and $\mathrm{OH^-}$.
- **Expecting every hydrogen to be acidic.** In ethanoic acid the hydrogen bound to oxygen is given to water; those of the $\mathrm{CH_3}$ group are not.
- **Confusing strong with concentrated.** Strength is the tendency to transfer the proton; concentration is the amount per litre.
- **Thinking that the conjugate base of a weak acid is strong.** It is usually weak as well, only less weak than the conjugate base of a strong acid.

The definition needs no water: gaseous $\mathrm{HCl}$ and $\mathrm{NH_3}$ form solid $\mathrm{NH_4Cl}$ by proton transfer. It does need a proton. Reactions such as $\mathrm{BF_3 + NH_3 \rightarrow F_3B{-}NH_3}$ look like acid-base reactions with none moving, and call for a still wider definition.

## Connections

The page builds on [electrolytes in solution](../chemical-reactions/electrolytes-in-solution.md), where ions are formed and hydrated, and on the conservation of atoms and charge in [chemical equations](../chemical-reactions/chemical-equations.md). *pH and the autoionisation of water* puts numbers on the proton balance in water, *weak acids and bases* measures strength with equilibrium constants, and *Lewis acids and bases* extends the idea to electron pairs.
