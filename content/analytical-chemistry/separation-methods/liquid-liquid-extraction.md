---
id: analytical-chemistry/separation-methods/liquid-liquid-extraction
title: "Liquid-liquid extraction"
summary: "The distribution of a solute between two immiscible liquids, the effect of pH, and why several small extractions beat a large one."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition, general-chemistry/chemical-bonding/intermolecular-forces, general-chemistry/equilibrium-acids-and-bases/weak-acids-and-bases]
tags: [separation-methods, extraction, partition-coefficient, distribution-ratio, ph]
aliases: ["Estrazione liquido-liquido", "Estrazione con solvente", "Coefficiente di ripartizione"]
references:
  - title: "Chemistry 2e, Solubility"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68782/index.cnxml"
    license: "CC-BY-4.0"
    note: "Immiscible liquids form separate layers, the less dense on top; link between solubility and intermolecular attractions."
  - title: "Computational investigations of physicochemical, pharmacokinetic, toxicological properties and molecular docking of betulinic acid"
    author: "Mohammad Firoz Khan, Nusrat Nahar, Ridwan Bin Rashid, Akhtaruzzaman Chowdhury, Mohammad A. Rashid"
    url: "https://doi.org/10.1186/s12906-018-2116-x"
    license: "CC-BY-4.0"
    note: "Checked only: distribution coefficient of a weak acid falls as pH rises and the ionised form takes over (calculated values)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Shake a coloured water solution with a liquid that does not mix with water, let the two layers settle, and the colour may have moved, wholly or in part, into the other layer. Nothing has reacted. The dissolved substance has simply shared itself between two liquids according to how well each one holds it. **Liquid-liquid extraction** uses this sharing to pull a substance out of a mixture, to concentrate it, or to leave interfering substances behind.

The picture to keep in mind is a constant traffic of molecules across the boundary between the layers. At equilibrium as many cross one way as the other, and the *ratio of concentrations* is fixed, not the amounts. All the practical rules on this page follow from that one fact.

## The partition constant

Take a solute S in contact with water (aq) and an organic solvent (org), two liquids that are nearly insoluble in each other:

$$
\mathrm{S(aq) \rightleftharpoons S(org)}
\qquad
K_\text{D} = \frac{[\mathrm{S}]_\text{org}}{[\mathrm{S}]_\text{aq}}
$$

Here $[\mathrm{S}]$ is the equilibrium concentration divided by $c^\circ = 1\unit{mol/L}$, as in any [equilibrium constant](../../general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition.md). $K_\text{D}$, the **partition constant** (or partition coefficient), is a pure number that depends on the solute, the pair of liquids and the temperature. It is constant only when both solutions are dilute, so that concentrations can stand for activities.

Its size reflects [intermolecular forces](../../general-chemistry/chemical-bonding/intermolecular-forces.md). A molecule with a large hydrocarbon part disturbs the hydrogen bonds between water molecules and gains little in return, so it tends to prefer the organic layer: $K_\text{D} > 1$. Molecules with several $\mathrm{OH}$ groups, and most small ions, are held strongly by water: $K_\text{D} \ll 1$ in a weakly polar solvent.

## The distribution ratio

Chemical analysis usually measures the *total* amount of a substance in a layer, whatever form it has taken. The useful quantity is then the **distribution ratio**

$$
D = \frac{c_\text{org}}{c_\text{aq}}
$$

where $c_\text{org}$ and $c_\text{aq}$ are total concentrations, in $\mathrm{mol/L}$, of all forms of the solute in each layer. If the solute exists in one and the same form in both, $D = K_\text{D}$. If it ionises, associates or binds a metal ion, $D$ changes with the conditions while $K_\text{D}$ does not. This is what gives the analyst control.

## How pH controls the extraction of a weak acid

Let $\mathrm{HA}$ be a [weak acid](../../general-chemistry/equilibrium-acids-and-bases/weak-acids-and-bases.md) with constant $K_\text{a} = [\mathrm{H_3O^+}][\mathrm{A^-}]/[\mathrm{HA}]$ in the water. Assume that only neutral $\mathrm{HA}$ enters the organic layer, and that it stays a single molecule there. Then

$$
D = \frac{[\mathrm{HA}]_\text{org}}{[\mathrm{HA}]_\text{aq} + [\mathrm{A^-}]_\text{aq}}
$$

Substitute $[\mathrm{HA}]_\text{org} = K_\text{D}[\mathrm{HA}]_\text{aq}$ and $[\mathrm{A^-}]_\text{aq} = K_\text{a}[\mathrm{HA}]_\text{aq}/[\mathrm{H_3O^+}]$, then cancel $[\mathrm{HA}]_\text{aq}$:

$$
D = \frac{K_\text{D}}{1 + K_\text{a}/[\mathrm{H_3O^+}]} = \frac{K_\text{D}}{1 + 10^{\,\mathrm{pH} - \mathrm{p}K_\text{a}}}
$$

Two limits check the formula. When the pH is far below $\mathrm{p}K_\text{a}$ the acid is almost all neutral and $D \to K_\text{D}$. When it is far above, the ion dominates and $D$ falls by a factor of ten for each pH unit. At $\mathrm{pH} = \mathrm{p}K_\text{a}$ exactly half of the acid in the water is ionised, and $D = K_\text{D}/2$.

A weak base $\mathrm{B}$ does the reverse, because its ion $\mathrm{BH^+}$ forms at *low* pH. With $\mathrm{p}K_\text{a}$ now referring to $\mathrm{BH^+}$, the same steps give $D = K_\text{D}/(1 + 10^{\,\mathrm{p}K_\text{a} - \mathrm{pH}})$.

**Example.** An acid with $\mathrm{p}K_\text{a} = 4.2$ and a base whose ion has $\mathrm{p}K_\text{a} = 9.2$ are dissolved together in water. For simplicity give both $K_\text{D} = 80$. At $\mathrm{pH}\ 2.0$ the acid has $D = 80/(1 + 10^{-2.2}) = 79.5$ and the base has $D = 80/(1 + 10^{7.2}) = 5.0\times10^{-6}$. The solvent takes up the acid and leaves the base in the water, although their neutral molecules like the solvent equally well. At $\mathrm{pH}\ 9.0$ the roles are exchanged: $D = 1.3\times10^{-3}$ for the acid and $31$ for the base. Shaking the organic layer with fresh water at high pH would therefore bring the acid back into water, a step called *back-extraction*.

## Why several small portions beat a large one

Let a volume $V_\text{aq}$ of water contain an amount $n_0$ of solute, and shake it with a volume $V_\text{org}$ of pure solvent. The solute that remains in the water is a fraction $q$ of the total, so $c_\text{aq} = q n_0/V_\text{aq}$ and $c_\text{org} = (1-q) n_0/V_\text{org}$. Then

$$
D = \frac{(1-q)\,V_\text{aq}}{q\,V_\text{org}}
\quad\Rightarrow\quad
q = \frac{V_\text{aq}}{V_\text{aq} + D V_\text{org}} = \frac{1}{1 + D V_\text{org}/V_\text{aq}}
$$

Remove the solvent and repeat with a fresh portion of the same size. If $D$ has not changed, the same fraction $q$ of what was left stays behind, so after $n$ extractions the fraction remaining is $q^n$. Now divide one fixed total volume $V_\text{tot}$ into $n$ equal portions:

$$
q_n = \left(1 + \frac{D V_\text{tot}}{n V_\text{aq}}\right)^{-n}
$$

**Example.** Take $D = 5$, $V_\text{aq} = 100\unit{mL}$ and $V_\text{tot} = 100\unit{mL}$. A single extraction leaves $1/(1+5) = 16.7\,\%$ in the water. Two portions of $50\unit{mL}$ leave $(1/3.5)^2 = 8.2\,\%$. Five portions of $20\unit{mL}$ leave $(1/2)^5 = 3.1\,\%$. The solvent used is the same; the gain comes from giving the solute a clean solvent each time, when the difference from equilibrium is largest.

![Left: percentage of a solute left in water after one fixed volume of solvent, equal to the volume of water, is used in one to five portions, for a distribution ratio of 5. The gain shrinks with each further division and approaches the dashed limit of 0.67 %. Right: logarithm of the distribution ratio against pH for the acid (solid) and the base (dashed) of the example. Each curve is flat where the molecule is neutral and falls by one unit per pH unit where it is ionised.](../../../figures/analytical-chemistry/separation-methods/extraction-stages-and-ph.svg)

There is a limit. As $n \to \infty$ the expression tends to $q_\infty = \mathrm{e}^{-D V_\text{tot}/V_\text{aq}}$, here $\mathrm{e}^{-5} = 0.67\,\%$. Most of the benefit is won in the first few portions, while the work and the losses grow with each one. The formula also explains when an extraction in portions is pointless: with $D V_\text{tot}/V_\text{aq} \ll 1$ both the single and the divided extraction leave nearly everything behind. Changing the pH or the solvent then helps far more than patience.

## Selectivity between two solutes

For solutes 1 and 2 the **separation factor** is $\alpha = D_1/D_2$, usually written with the larger value on top. A large $\alpha$ is necessary for a clean separation in one step, but not sufficient. If $D_1 = 1000$ and $D_2 = 10$, then $\alpha = 100$, yet with equal volumes the solvent takes $99.9\,\%$ of the first and also $90.9\,\%$ of the second. With $D_1 = 10$ and $D_2 = 0.1$ the ratio is again 100, but the solvent takes $90.9\,\%$ and $9.1\,\%$. It is best to have one ratio well above 1 and the other well below.

## Common mistakes and limits

- **Confusing $K_\text{D}$ and $D$.** The first is an equilibrium constant for one species; the second is a ratio of totals and depends on pH.
- **Reading $D$ as a ratio of amounts.** It is a ratio of concentrations. The amounts also depend on the two volumes.
- **Assuming that the organic layer is on top.** The less dense liquid is on top. Many chlorinated solvents are denser than water and lie below it.
- **Forgetting association.** Carboxylic acids can pair up through hydrogen bonds in weakly polar solvents. The pairs count in $c_\text{org}$, so $D$ then rises with concentration and the simple formula fails.
- **Ignoring ion pairs.** The model says that ions do not enter the solvent at all. A large ion with a suitable partner can do so, and then $D$ stops falling at extreme pH.
- **Expecting instant equilibrium.** Shaking creates a large contact area and speeds up the transfer; it does not change $D$. Too vigorous shaking can give an emulsion that separates slowly.

## Connections

This page applies chemical equilibrium to a substance that changes its surroundings instead of its bonds, and uses the ionisation of weak acids and bases as a switch. The idea of repeated contact with fresh solvent leads directly to *chromatography*, where a moving phase passes over a stationary one and the sharing happens a great many times in a single column. Metal ions can be extracted too, once a ligand has turned them into neutral complexes.
