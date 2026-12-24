---
id: general-chemistry/equilibrium-acids-and-bases/acid-base-properties-of-salts
title: "Acid-base properties of salts"
summary: "Why solutions of salts can be acidic, neutral or basic, from the constants of the conjugate acids and bases of their ions."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/weak-acids-and-bases]
tags: [acids-and-bases, salts, hydrolysis, amphiprotic-ions, ph]
aliases: ["Idrolisi salina", "Idrolisi dei sali", "Proprietà acido-base dei sali"]
references:
  - title: "Chemistry 2e, Hydrolysis of Salts"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68806/index.cnxml"
    license: "CC-BY-4.0"
    note: "Classification of ions, comparison of Ka and Kb for mixed and amphiprotic salts, Ka of the hydrated Al(III) ion, pKa of Fe(III), Cu(II), Zn(II) ions."
  - title: "Chemistry 2e, Ionization Constants of Weak Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68866/index.cnxml"
    license: "CC-BY-4.0"
    note: "Ka at 25 °C of hydrofluoric, ethanoic, hypochlorous, carbonic and phosphoric acids and of the hydrogensulfate ion."
  - title: "Chemistry 2e, Ionization Constants of Weak Bases"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68867/index.cnxml"
    license: "CC-BY-4.0"
    note: "Kb of ammonia at 25 °C."
  - title: "Chemistry 2e, pH and pOH"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68804/index.cnxml"
    license: "CC-BY-4.0"
    note: "Water saturated with air is slightly acidic (pH 5.70) because of dissolved carbon dioxide."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Table salt dissolved in water leaves the pH at 7. Washing soda, sodium carbonate, gives a solution basic enough to feel slippery; ammonium chloride gives an acidic one. All three are salts, and none has an $\mathrm{OH^-}$ or an obvious acid in its formula. Where do the extra $\mathrm{OH^-}$ or $\mathrm{H_3O^+}$ ions come from?

They come from water, through the ions of the salt. When a salt dissolves, its cation and its anion separate and each meets the solvent on its own. An ion that is the conjugate partner of a *weak* acid or base has some acid-base strength of its own, and it reacts with water to a small extent. This reaction is traditionally called **hydrolysis** of the salt, but it is nothing new: it is an ordinary weak-acid or weak-base equilibrium in which the acid or base happens to be an ion.

So the method is always the same. Split the salt into ions, ask of each ion whether it is an acid, a base, both or neither, and treat what is left as a [weak acid or weak base](weak-acids-and-bases.md).

## Sorting the ions

For any conjugate pair in water $K_\text{a}K_\text{b} = K_\text{w}$, with $K_\text{w} = 1.0\times10^{-14}$ at $25\unit{^\circ C}$. The constants are dimensionless, with each concentration divided by $c^\circ = 1\unit{mol/L}$. This one relation sorts the ions.

- **Spectator anions.** $\mathrm{Cl^-}$, $\mathrm{Br^-}$, $\mathrm{I^-}$, $\mathrm{NO_3^-}$ and $\mathrm{ClO_4^-}$ are conjugate bases of strong acids. Their $K_\text{b} = K_\text{w}/K_\text{a}$ is so small that they do not change the pH.
- **Spectator cations.** The ions of the alkali metals and of the heavier alkaline-earth metals ($\mathrm{Ca^{2+}}$, $\mathrm{Sr^{2+}}$, $\mathrm{Ba^{2+}}$) have no measurable effect in ordinary solutions.
- **Basic anions** are conjugate bases of weak acids: $\mathrm{F^-}$, $\mathrm{CH_3CO_2^-}$, $\mathrm{ClO^-}$, $\mathrm{CO_3^{2-}}$.
- **Acidic cations** are conjugate acids of weak bases, such as $\mathrm{NH_4^+}$, and small, highly charged metal ions, discussed below.
- **Amphiprotic anions** still carry a proton they can give away, and can also accept one: $\mathrm{HCO_3^-}$, $\mathrm{H_2PO_4^-}$, $\mathrm{HPO_4^{2-}}$.

A salt made of two spectators is neutral. With one active ion, that ion decides. With two, or with an amphiprotic ion, the constants must be compared.

![Calculated pH of ten salt solutions, all 0.10 mol/L at 25 °C, drawn as bars starting from pH 7. Bars to the left mean acidic solutions: an acidic cation, or dihydrogenphosphate, an amphiprotic anion that is more acid than base. Bars to the right mean basic solutions, from basic anions; potassium nitrate, made of two spectator ions, and ammonium ethanoate, whose two ions balance, sit at 7.](../../../figures/general-chemistry/equilibrium-acids-and-bases/ph-of-salt-solutions.svg)

## One active ion: the pH of the solution

**A basic anion.** Take sodium hypochlorite, $c = 0.050\unit{mol/L}$. The sodium ion is a spectator, and the anion reacts:

$$
\mathrm{ClO^-(aq) + H_2O(l) \rightleftharpoons HClO(aq) + OH^-(aq)}
$$

Hypochlorous acid has $K_\text{a} = 2.9\times10^{-8}$, so

$$
K_\text{b} = \frac{K_\text{w}}{K_\text{a}} = \frac{1.0\times10^{-14}}{2.9\times10^{-8}} = 3.4\times10^{-7}
$$

Because $c/K_\text{b}$ is far above 400, the square-root formula holds:

$$
[\mathrm{OH^-}] \approx \sqrt{K_\text{b}c} = \sqrt{3.4\times10^{-7}\times0.050} = 1.3\times10^{-4}
$$

Hence $\mathrm{pOH} = 3.88$ and $\mathrm{pH} = 10.12$. Only 0.26% of the hypochlorite has reacted, yet the solution is clearly basic.

**An acidic cation.** In $0.25\unit{mol/L}$ ammonium chloride the active ion is $\mathrm{NH_4^+}$, with $K_\text{a} = 1.0\times10^{-14}/1.8\times10^{-5} = 5.6\times10^{-10}$:

$$
\mathrm{NH_4^+(aq) + H_2O(l) \rightleftharpoons NH_3(aq) + H_3O^+(aq)}, \qquad
[\mathrm{H_3O^+}]\approx\sqrt{5.6\times10^{-10}\times0.25} = 1.2\times10^{-5}
$$

and $\mathrm{pH} = 4.93$.

The pattern is general: the *weaker* the parent acid, the *more basic* its salt. In the figure, ethanoate ($K_\text{a}$ of the parent acid $1.8\times10^{-5}$) gives pH 8.87, hypochlorite ($2.9\times10^{-8}$) gives 10.27, and carbonate, whose parent acid is $\mathrm{HCO_3^-}$ ($4.7\times10^{-11}$), gives 11.65.

## Two active ions, or one that does both jobs

Consider a salt $\mathrm{(BH)A}$ of total concentration $c$, with an acidic cation of constant $K_\text{a}(\mathrm{BH^+})$ and a basic anion whose parent acid has constant $K_\text{a}(\mathrm{HA})$. Starting from the dissolved salt and water, each $\mathrm{HA}$ or $\mathrm{H_3O^+}$ is a proton gained, and each $\mathrm{B}$ or $\mathrm{OH^-}$ is a proton lost. Gains and losses must match:

$$
[\mathrm{H_3O^+}] + [\mathrm{HA}] = [\mathrm{OH^-}] + [\mathrm{B}]
$$

Let $h=[\mathrm{H_3O^+}]$. If only a small part of each ion reacts, $[\mathrm{A^-}]\approx[\mathrm{BH^+}]\approx c$, and the constants give $[\mathrm{HA}] = hc/K_\text{a}(\mathrm{HA})$ and $[\mathrm{B}] = K_\text{a}(\mathrm{BH^+})\,c/h$. Substituting and multiplying by $h$,

$$
h^2\left(1+\frac{c}{K_\text{a}(\mathrm{HA})}\right) = K_\text{w} + K_\text{a}(\mathrm{BH^+})\,c
$$

When $c\gg K_\text{a}(\mathrm{HA})$ and $K_\text{a}(\mathrm{BH^+})\,c\gg K_\text{w}$, the 1 and the $K_\text{w}$ drop out, and so does $c$:

$$
h\approx\sqrt{K_\text{a}(\mathrm{HA})\,K_\text{a}(\mathrm{BH^+})}, \qquad
\mathrm{pH}\approx\tfrac12\left[\mathrm{p}K_\text{a}(\mathrm{HA})+\mathrm{p}K_\text{a}(\mathrm{BH^+})\right]
$$

For ammonium fluoride, $\mathrm{pH}\approx\tfrac12(3.19+9.26) = 6.22$. The full calculation at $0.10\unit{mol/L}$ gives 6.23. This agrees with the quick test: $K_\text{a}(\mathrm{NH_4^+}) = 5.6\times10^{-10}$ is larger than $K_\text{b}(\mathrm{F^-}) = 1.6\times10^{-11}$, so the acid wins. For ammonium ethanoate the two constants happen to be equal to two significant figures, and the solution is neutral although both ions react.

An amphiprotic ion $\mathrm{HA^-}$ is the same problem with both jobs done by one ion. The derivation carries over word for word, with $K_\text{a1}$ of its parent acid $\mathrm{H_2A}$ in place of $K_\text{a}(\mathrm{HA})$ and its own constant $K_\text{a2}$ in place of $K_\text{a}(\mathrm{BH^+})$:

$$
\mathrm{pH}\approx\tfrac12\left(\mathrm{p}K_\text{a1}+\mathrm{p}K_\text{a2}\right)
$$

For sodium hydrogencarbonate ($K_\text{a1} = 4.3\times10^{-7}$, $K_\text{a2}=4.7\times10^{-11}$) this gives $\tfrac12(6.37+10.33) = 8.35$: weakly basic. For sodium dihydrogenphosphate ($7.5\times10^{-3}$ and $6.2\times10^{-8}$) it gives 4.67: weakly acidic. In the second case $c$ is not very much larger than $K_\text{a1}$, and the full calculation at $0.10\unit{mol/L}$ gives 4.68.

## Metal ions as acids

Aluminium chloride has no proton in its formula, and yet its solution is as acidic as dilute vinegar. In water the ion is really $\mathrm{[Al(H_2O)_6]^{3+}}$, with six water molecules bound through oxygen. The small, triply charged ion draws electron density from the $\mathrm{O{-}H}$ bonds, and the positive charge of the complex favours the loss of a proton:

$$
\mathrm{[Al(H_2O)_6]^{3+} + H_2O \rightleftharpoons [Al(H_2O)_5(OH)]^{2+} + H_3O^+}, \qquad K_\text{a} = 1.4\times10^{-5}
$$

This is close to the constant of ethanoic acid. A $0.020\unit{mol/L}$ solution has $[\mathrm{H_3O^+}]\approx\sqrt{1.4\times10^{-5}\times0.020} = 5.3\times10^{-4}$ and pH 3.28, counting the first step alone.

The effect generally grows with the charge of the ion and falls with its size. The first $\mathrm{p}K_\text{a}$ is 2.74 for hydrated $\mathrm{Fe^{3+}}$, 4.85 for $\mathrm{Al^{3+}}$, about 6.3 for $\mathrm{Cu^{2+}}$ and 9.6 for $\mathrm{Zn^{2+}}$. Charge and size are not the whole story: $\mathrm{Fe^{3+}}$ is larger than $\mathrm{Al^{3+}}$ and yet more acidic. For $\mathrm{Na^+}$, with a single charge, it is too weak to notice.

## Checks and common mistakes

As $c\to0$ every one of these formulas must return to pure water. The mixed-salt equation does: with $c=0$ it reads $h^2=K_\text{w}$, or pH 7. The square-root formulas do not, since they leave out the protons of water. They should be trusted only when the pH found is at least one unit away from 7.

- **"Salts are neutral because acid and base neutralised each other."** Neutralisation means that equivalent amounts have reacted. The product is neutral only if its ions are spectators or balance each other.
- **"Conjugate base of a weak acid means strong base."** Ethanoate is a very weak base, with $K_\text{b} = 5.6\times10^{-10}$. It is merely much stronger than chloride.
- **Calling every anion with a hydrogen acidic.** $\mathrm{HSO_4^-}$ is ($K_\text{a} = 1.2\times10^{-2}$), but $\mathrm{HCO_3^-}$ and $\mathrm{HPO_4^{2-}}$ give basic solutions.
- **Expecting to measure exactly 7 for sodium chloride.** Water in contact with air absorbs carbon dioxide and reaches a pH near 5.7 without any salt.
- **Trusting two decimals.** Salt solutions contain many ions, so activities differ from concentrations; the pH values here are estimates from ideal behaviour at $25\unit{^\circ C}$.

## Connections

The page is an application of [weak acids and bases](weak-acids-and-bases.md) to the conjugate ions defined by the [Brønsted-Lowry theory](bronsted-lowry-acids-and-bases.md). It explains why the equivalence point in *acid-base titrations* need not fall at pH 7, and why the solubility of salts such as carbonates depends on pH (*solubility equilibria*). Successive steps of the same ion are treated in *polyprotic acids*. Mixing a salt with its parent acid gives a *buffer solution*, and the acidity of metal ions belongs to a wider picture, *Lewis acids and bases*.
