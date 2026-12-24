---
id: general-chemistry/equilibrium-acids-and-bases/polyprotic-acids
title: "Polyprotic acids"
summary: "Acids that lose protons in steps, their successive constants, and how the fraction of each species depends on pH."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/weak-acids-and-bases]
tags: [acids-and-bases, polyprotic-acids, dissociation-constant, species-distribution, ph]
aliases: ["Acidi poliprotici", "Diagramma di distribuzione delle specie"]
references:
  - title: "Chemistry 2e, Polyprotic Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68807/index.cnxml"
    license: "CC-BY-4.0"
    note: "Stepwise dissociation, decreasing constants, separate treatment of the steps, sulfuric acid strong only in the first step."
  - title: "Chemistry 2e, Ionization Constants of Weak Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68866/index.cnxml"
    license: "CC-BY-4.0"
    note: "Successive Ka at 25 °C of oxalic, carbonic and phosphoric acids and Ka of the hydrogensulfate ion."
  - title: "Carbonic acid"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbonic_acid"
    license: "CC-BY-SA-4.0"
    note: "Hydration constant 1.7e-3 at 25 °C; first pKa 6.35 for dissolved carbon dioxide as a whole and 3.75 for the acid molecule itself."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Some acids carry more than one proton that they can give to water. Phosphoric acid, $\mathrm{H_3PO_4}$, has three, carbonic acid has two. They are called **polyprotic** (diprotic with two protons, triprotic with three), and they do not let their protons go all at once. Each departure is a separate equilibrium with its own constant, and each is harder than the one before.

The useful picture is a staircase. At low pH the molecule keeps all its protons. As the pH rises it steps down, one proton at a time, and each step happens around a particular pH, equal to the $\mathrm{p}K_\text{a}$ of that step. If the steps are far apart, at almost any pH only one or two of the species matter. This is why polyprotic acids are easier to handle than their many equations suggest.

Counting hydrogen atoms in the formula is not enough. Ethanoic acid, $\mathrm{CH_3COOH}$, has four, but in water only the one bound to oxygen is given up to a measurable extent: it is monoprotic.

## Successive dissociation constants

For phosphoric acid the three steps are

$$
\begin{aligned}
\mathrm{H_3PO_4 + H_2O} &\rightleftharpoons \mathrm{H_3O^+ + H_2PO_4^-} & K_\text{a1} &= 7.5\times10^{-3}\\
\mathrm{H_2PO_4^- + H_2O} &\rightleftharpoons \mathrm{H_3O^+ + HPO_4^{2-}} & K_\text{a2} &= 6.2\times10^{-8}\\
\mathrm{HPO_4^{2-} + H_2O} &\rightleftharpoons \mathrm{H_3O^+ + PO_4^{3-}} & K_\text{a3} &= 4.2\times10^{-13}
\end{aligned}
$$

at $25\unit{^\circ C}$. Each constant is defined exactly as for a [weak monoprotic acid](weak-acids-and-bases.md); for example

$$
K_\text{a2} = \frac{[\mathrm{H_3O^+}][\mathrm{HPO_4^{2-}}]}{[\mathrm{H_2PO_4^-}]}
$$

where $[\mathrm{X}]$ is the concentration of X divided by $1\unit{mol/L}$, so the constants have no unit. Note that there is a single $[\mathrm{H_3O^+}]$ in the solution. It satisfies all three expressions at the same time; it is not "the protons of step two".

Phosphoric acid beside two diprotic acids at the same temperature:

| Acid | $K_\text{a1}$ | $K_\text{a2}$ | $K_\text{a1}/K_\text{a2}$ |
|---|---|---|---|
| oxalic, $\mathrm{H_2C_2O_4}$ | $6.0\times10^{-2}$ | $6.1\times10^{-5}$ | $9.8\times10^{2}$ |
| carbonic, $\mathrm{H_2CO_3}$ | $4.3\times10^{-7}$ | $4.7\times10^{-11}$ | $9.1\times10^{3}$ |
| phosphoric, $\mathrm{H_3PO_4}$ | $7.5\times10^{-3}$ | $6.2\times10^{-8}$ | $1.2\times10^{5}$ |

The value for carbonic acid needs a comment. Most dissolved carbon dioxide stays as $\mathrm{CO_2}$: at $25\unit{^\circ C}$ the ratio $[\mathrm{H_2CO_3}]/[\mathrm{CO_2}]$ is only about $1.7\times10^{-3}$. The tabulated $K_\text{a1}$ counts both forms together in the denominator. The constant of the $\mathrm{H_2CO_3}$ molecule itself is several hundred times larger ($\mathrm{p}K_\text{a}$ a little below 4), so the molecule is not as weak an acid as the table seems to say.

## Why each proton is harder to remove

Two effects push in the same direction.

**Charge.** The first proton leaves a neutral molecule, the second leaves an ion that is already negative, the third an ion with charge $-2$. Pulling a positive charge away from a more negative one takes more work. The effect is large when the acidic groups are close together, as the $\mathrm{OH}$ groups on one phosphorus atom are, and fades when they are far apart.

**Counting.** Imagine a symmetric diacid whose two groups do not influence each other at all, each with constant $k$. The intact acid can lose a proton from either group, so its first step is twice as favourable: $K_\text{a1} = 2k$. The final dianion can take a proton back at either of two places, so the reverse of the second step is twice as favourable: $K_\text{a2} = k/2$. Hence $K_\text{a1}/K_\text{a2} = 4$ even without any interaction. The ratios in the table are much larger than 4, a sign that the interaction between the groups dominates there.

## Fraction of each species as a function of pH

Let $h = [\mathrm{H_3O^+}]$ and let $c$ be the total concentration of a diprotic acid in all its forms, $c = [\mathrm{H_2A}]+[\mathrm{HA^-}]+[\mathrm{A^{2-}}]$. The two constants give every form in terms of the first:

$$
[\mathrm{HA^-}] = \frac{K_\text{a1}}{h}[\mathrm{H_2A}], \qquad
[\mathrm{A^{2-}}] = \frac{K_\text{a2}}{h}[\mathrm{HA^-}] = \frac{K_\text{a1}K_\text{a2}}{h^2}[\mathrm{H_2A}]
$$

Insert these in the sum, divide each species by $c$, and multiply numerator and denominator by $h^2$. With $D = h^2 + K_\text{a1}h + K_\text{a1}K_\text{a2}$, the fractions are

$$
\alpha_0 = \frac{h^2}{D}, \qquad \alpha_1 = \frac{K_\text{a1}h}{D}, \qquad \alpha_2 = \frac{K_\text{a1}K_\text{a2}}{D}
$$

where the index counts the protons lost. They add up to 1. For a triprotic acid the pattern continues: the four numerators are $h^3$, $K_\text{a1}h^2$, $K_\text{a1}K_\text{a2}h$ and $K_\text{a1}K_\text{a2}K_\text{a3}$, and $D$ is their sum.

The total concentration has dropped out: **the fractions depend on the pH and the constants alone**. Dilution changes them only by changing the pH.

![Fractions of the four species of phosphoric acid against pH at 25 °C. Neighbouring curves cross at one half where the pH equals a pKa: 2.12, 7.21 and 12.38. Between two crossings the intermediate ion accounts for more than 99 per cent at its peak.](../../../figures/general-chemistry/equilibrium-acids-and-bases/phosphoric-acid-species-fractions.svg)

Two features of the graph follow from the formulas.

**Crossings.** $\alpha_0 = \alpha_1$ requires $h = K_\text{a1}$, that is $\mathrm{pH} = \mathrm{p}K_\text{a1}$. In the same way $\alpha_1=\alpha_2$ at $\mathrm{pH}=\mathrm{p}K_\text{a2}$. If the third species is negligible there, both fractions are practically 0.5.

**Peak of an intermediate species.** Write $\alpha_1 = 1/(h/K_\text{a1} + 1 + K_\text{a2}/h)$. It is largest when $h/K_\text{a1}+K_\text{a2}/h$ is smallest. Setting the derivative $1/K_\text{a1} - K_\text{a2}/h^2$ to zero gives $h^2 = K_\text{a1}K_\text{a2}$, so

$$
\mathrm{pH_{peak}} = \tfrac12\left(\mathrm{p}K_\text{a1}+\mathrm{p}K_\text{a2}\right), \qquad
\alpha_{1,\text{max}} = \frac{1}{1+2\sqrt{K_\text{a2}/K_\text{a1}}}
$$

At this pH $\alpha_0=\alpha_2$: molecules with one proton too many and one too few are equally common. For $\mathrm{H_2PO_4^-}$ the peak is at pH 4.67 with a fraction of 0.994. For hydrogenoxalate, whose constants are closer, it reaches only 0.94. For the ideal ratio of 4 it would be 0.50: such an acid never consists mainly of its intermediate form.

## Worked examples

**A solution of phosphoric acid, $c = 0.050\unit{mol/L}$.** Since $K_\text{a2}\ll K_\text{a1}$, first ignore the later steps. The first step alone gives $x^2/(0.050-x) = 7.5\times10^{-3}$, where $x = [\mathrm{H_3O^+}] = [\mathrm{H_2PO_4^-}]$. Here $c/K_\text{a1}$ is less than 7, so the quadratic must be solved: $x = 1.60\times10^{-2}$, and $\mathrm{pH} = 1.80$.

Now the second step. As $[\mathrm{H_3O^+}]$ and $[\mathrm{H_2PO_4^-}]$ are practically equal, they cancel in $K_\text{a2}$:

$$
[\mathrm{HPO_4^{2-}}] \approx K_\text{a2} = 6.2\times10^{-8}
$$

This is tiny compared with $1.6\times10^{-2}$, so ignoring the second step was justified. The third gives

$$
[\mathrm{PO_4^{3-}}] = \frac{K_\text{a3}[\mathrm{HPO_4^{2-}}]}{[\mathrm{H_3O^+}]} = \frac{4.2\times10^{-13}\times6.2\times10^{-8}}{1.60\times10^{-2}} = 1.6\times10^{-18}
$$

Solving the full charge balance numerically, with all steps and water included, gives the same pH to four decimal places. Phosphoric acid on its own behaves like a monoprotic acid.

**Phosphate at pH 7.00.** If other substances fix the pH, use the constants directly:

$$
\frac{[\mathrm{HPO_4^{2-}}]}{[\mathrm{H_2PO_4^-}]} = \frac{K_\text{a2}}{h} = \frac{6.2\times10^{-8}}{1.0\times10^{-7}} = 0.62
$$

so 62% of the phosphate is $\mathrm{H_2PO_4^-}$ and 38% is $\mathrm{HPO_4^{2-}}$. The fractions of $\mathrm{H_3PO_4}$ and $\mathrm{PO_4^{3-}}$ are about $10^{-5}$ and $10^{-6}$. Writing "$\mathrm{PO_4^{3-}}$" for the phosphate in a neutral solution is therefore wrong by six orders of magnitude.

**Sulfuric acid, $c = 0.050\unit{mol/L}$.** The first proton is lost completely, the second has $K_\text{a2} = 1.2\times10^{-2}$. If $y$ is the amount per litre dissociated in the second step,

$$
\frac{(0.050+y)\,y}{0.050-y} = 1.2\times10^{-2} \quad\Rightarrow\quad y = 8.5\times10^{-3}
$$

Then $[\mathrm{H_3O^+}] = 0.0585$ and $\mathrm{pH} = 1.23$. This lies between the values for one proton per molecule (1.30) and for two (1.00). Only 17% of the hydrogensulfate has dissociated, because the $\mathrm{H_3O^+}$ from the first step holds the second one back.

## Common mistakes and limits

- **Assuming sulfuric acid gives two protons per molecule at any concentration.** That is right for the acid consumed by excess base, and approached in very dilute solution, but not for the pH of ordinary solutions.
- **Multiplying the pH calculation by the number of protons.** A $0.050\unit{mol/L}$ solution of phosphoric acid does not contain $0.15\unit{mol/L}$ of $\mathrm{H_3O^+}$.
- **Applying $[\mathrm{A^{2-}}]\approx K_\text{a2}$ everywhere.** It holds for a solution of the pure acid whose steps are well separated. Add a strong acid or a salt and it fails.
- **Separating steps that overlap.** When successive constants differ by less than a factor of roughly 100, three species coexist in appreciable amounts and the full fractions are needed.

The constants are those of dilute solutions. With highly charged ions such as $\mathrm{PO_4^{3-}}$, activities depart from concentrations sooner than with singly charged ones, and constants measured in salty solutions can differ noticeably from those above.

## Connections

This page extends [weak acids and bases](weak-acids-and-bases.md) step by step and uses the same charge balance. The intermediate ions are amphiprotic in the sense of [Brønsted and Lowry](bronsted-lowry-acids-and-bases.md), and solutions of their salts are treated in *acid-base properties of salts*. The peak condition reappears in biochemistry as the isoelectric point of simple *amino acids*, and the fraction diagram of carbonic acid explains the chemistry of rain and of the oceans. Each well-separated step can also serve as a *buffer solution*.
