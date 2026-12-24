---
id: general-chemistry/equilibrium-acids-and-bases/weak-acids-and-bases
title: "Weak acids and bases"
summary: "Acid and base dissociation constants, the degree of dissociation, and the pH of solutions of weak acids and bases with the usual approximations."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/ph-and-autoionisation-of-water]
tags: [acids-and-bases, weak-acids, dissociation-constant, ph, chemical-equilibrium]
aliases: ["Acidi e basi deboli", "Costante di dissociazione acida", "Grado di dissociazione"]
references:
  - title: "Chemistry 2e, Relative Strengths of Acids and Bases"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68805/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definitions of Ka and Kb, product Ka Kb = Kw for a conjugate pair, percent ionisation and its fall with concentration, 5% test."
  - title: "Chemistry 2e, Ionization Constants of Weak Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68866/index.cnxml"
    license: "CC-BY-4.0"
    note: "Ka at 25 °C of methanoic (formic), ethanoic (acetic) and hypochlorous acids."
  - title: "Chemistry 2e, Ionization Constants of Weak Bases"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68867/index.cnxml"
    license: "CC-BY-4.0"
    note: "Kb of ammonia at 25 °C."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Dissolve hydrogen chloride in water and practically every molecule hands its proton to a water molecule. Do the same with ethanoic acid (acetic acid), and at a concentration of $0.1\unit{mol/L}$ only about one molecule in a hundred does so; the rest stay intact, side by side with a few ions. Both are acids, but the second is a **weak acid**: its reaction with water stops at an equilibrium in which much of the acid is still undissociated.

The picture to keep in mind is a balance that is never frozen. Protons keep passing from acid molecules to water and back, and an equilibrium constant says where the two rates match. From that one constant and the amount of acid dissolved, the pH follows. Weak bases behave in the mirror-image way, taking protons from water and leaving hydroxide ions.

## The constants that measure strength

For a weak acid $\mathrm{HA}$ in water,

$$
\mathrm{HA(aq) + H_2O(l) \rightleftharpoons H_3O^+(aq) + A^-(aq)}
\qquad
K_\text{a} = \frac{[\mathrm{H_3O^+}][\mathrm{A^-}]}{[\mathrm{HA}]}
$$

and for a weak base $\mathrm{B}$,

$$
\mathrm{B(aq) + H_2O(l) \rightleftharpoons BH^+(aq) + OH^-(aq)}
\qquad
K_\text{b} = \frac{[\mathrm{BH^+}][\mathrm{OH^-}]}{[\mathrm{B}]}
$$

$K_\text{a}$ is the **acid dissociation constant** and $K_\text{b}$ the **base dissociation constant** (also called ionisation constants). On this page $[\mathrm{X}]$ stands for the equilibrium concentration of X divided by $c^\circ = 1\unit{mol/L}$, so both constants are pure numbers, and total concentrations $c$ inside formulas are treated in the same way. Water does not appear, because in a dilute solution its activity is very nearly 1. Replacing activities by concentrations is itself an approximation, good when the solution contains few ions.

The larger the constant, the further the equilibrium lies to the right. Because values span many powers of ten, tables often give $\mathrm{p}K_\text{a} = -\log_{10}K_\text{a}$: a *smaller* $\mathrm{p}K_\text{a}$ means a *stronger* acid. At $25\unit{^\circ C}$:

| Acid | $K_\text{a}$ | $\mathrm{p}K_\text{a}$ |
|---|---|---|
| methanoic (formic), $\mathrm{HCOOH}$ | $1.8\times10^{-4}$ | 3.74 |
| ethanoic (acetic), $\mathrm{CH_3COOH}$ | $1.8\times10^{-5}$ | 4.74 |
| hypochlorous, $\mathrm{HClO}$ | $2.9\times10^{-8}$ | 7.54 |

## An acid and its conjugate base share one constant

The ion $\mathrm{A^-}$ left behind by the acid is itself a base, with its own $K_\text{b}$ for the reaction $\mathrm{A^- + H_2O \rightleftharpoons HA + OH^-}$. Multiply the two expressions:

$$
K_\text{a}K_\text{b} = \frac{[\mathrm{H_3O^+}][\mathrm{A^-}]}{[\mathrm{HA}]}\cdot\frac{[\mathrm{HA}][\mathrm{OH^-}]}{[\mathrm{A^-}]} = [\mathrm{H_3O^+}][\mathrm{OH^-}] = K_\text{w}
$$

The concentrations of $\mathrm{HA}$ and $\mathrm{A^-}$ cancel, and what remains is the [ion product of water](ph-and-autoionisation-of-water.md), $1.0\times10^{-14}$ at $25\unit{^\circ C}$. So $\mathrm{p}K_\text{a} + \mathrm{p}K_\text{b} = 14.00$ at that temperature, and the stronger an acid, the weaker its conjugate base. Take ammonia, with $K_\text{b} = 1.8\times10^{-5}$: its conjugate acid, the ammonium ion, has $K_\text{a} = 1.0\times10^{-14}/1.8\times10^{-5} = 5.6\times10^{-10}$.

"Conjugate of a weak acid" does not mean "strong base". Ethanoate has $K_\text{b} = 5.6\times10^{-10}$, which makes it a very weak base; it is only strong in comparison with an ion such as chloride.

## Degree of dissociation and the pH

Let $c$ be the total concentration of acid put into the solution. The **degree of dissociation** $\alpha$ is the fraction of it found as $\mathrm{A^-}$:

$$
\alpha = \frac{[\mathrm{A^-}]}{c}, \qquad 0<\alpha<1
$$

Suppose the acid supplies practically all the $\mathrm{H_3O^+}$, so that the contribution of water can be ignored. Every proton released leaves one $\mathrm{A^-}$, hence $[\mathrm{H_3O^+}] = [\mathrm{A^-}] = \alpha c$ and $[\mathrm{HA}] = (1-\alpha)c$. Inserting these in $K_\text{a}$ gives **Ostwald's dilution law**:

$$
K_\text{a} = \frac{\alpha^2 c}{1-\alpha}
$$

With $x = [\mathrm{H_3O^+}] = \alpha c$ the same equation reads $x^2 + K_\text{a}x - K_\text{a}c = 0$, whose positive root is

$$
x = \frac{-K_\text{a} + \sqrt{K_\text{a}^2 + 4K_\text{a}c}}{2}
$$

If $\alpha$ is small, $1-\alpha\approx1$, and the result shortens to the formula used most often:

$$
[\mathrm{H_3O^+}] \approx \sqrt{K_\text{a}c}, \qquad \alpha\approx\sqrt{\frac{K_\text{a}}{c}}, \qquad \mathrm{pH}\approx\tfrac12\left(\mathrm{p}K_\text{a} - \log_{10}c\right)
$$

For a weak base the algebra is identical with $K_\text{b}$ in place of $K_\text{a}$ and $[\mathrm{OH^-}]$ in place of $[\mathrm{H_3O^+}]$. The pH then comes from $\mathrm{pH} = 14.00 - \mathrm{pOH}$ at $25\unit{^\circ C}$.

## When the approximations hold

Two separate things were neglected, and each has its own test.

1. **The acid used up.** Replacing $1-\alpha$ by 1 is usually accepted when $\alpha<0.05$. Setting $\alpha = 0.05$ in Ostwald's law gives $c/K_\text{a} = 0.95/0.05^2 = 380$, so the square-root formula is safe for $c/K_\text{a}$ above about 400. At that limit it overestimates $[\mathrm{H_3O^+}]$ by 2.6%, an error of only 0.01 in pH.
2. **The protons from water.** This is fine as long as the calculated $[\mathrm{H_3O^+}]$ is well above $10^{-7}$, say above $10^{-6}$. It fails for very weak or very dilute acids.

When the second test fails, use the full charge balance, $[\mathrm{H_3O^+}] = [\mathrm{A^-}] + [\mathrm{OH^-}]$. Writing $h = [\mathrm{H_3O^+}]$, the constant $K_\text{a}$ together with $[\mathrm{HA}]+[\mathrm{A^-}]=c$ gives $[\mathrm{A^-}] = cK_\text{a}/(K_\text{a}+h)$, so

$$
h = \frac{cK_\text{a}}{K_\text{a}+h} + \frac{K_\text{w}}{h}
$$

This is a cubic equation in $h$, easily solved numerically. It contains both simpler formulas as special cases.

![Degree of dissociation against total concentration at 25 °C for methanoic, ethanoic and hypochlorous acids. Solid lines are the full solution including water, dashed lines the square-root approximation. All three acids dissociate more as they are diluted; the dashed lines leave the solid ones once a few per cent of the acid is dissociated.](../../../figures/general-chemistry/equilibrium-acids-and-bases/degree-of-dissociation-and-dilution.svg)

## Worked examples

**Methanoic acid, $c = 0.020\unit{mol/L}$.** Here $c/K_\text{a} = 0.020/1.8\times10^{-4} = 111$, well below 400, so the quadratic is needed:

$$
x = \frac{-1.8\times10^{-4}+\sqrt{(1.8\times10^{-4})^2+4(1.8\times10^{-4})(0.020)}}{2} = 1.81\times10^{-3}
$$

This gives $\mathrm{pH} = 2.74$ and $\alpha = 1.81\times10^{-3}/0.020 = 0.090$, or 9.0%. Check: $x^2/(c-x) = 3.28\times10^{-6}/0.01819 = 1.8\times10^{-4}$, as it must be. The short formula would have given $1.90\times10^{-3}$ and pH 2.72: a small error in pH, but 5% in the concentration.

**Ammonia, $c = 0.15\unit{mol/L}$.** Now $c/K_\text{b} \approx 8300$ and the square root is enough:

$$
[\mathrm{OH^-}] \approx \sqrt{1.8\times10^{-5}\times0.15} = 1.64\times10^{-3}
$$

so $\mathrm{pOH} = 2.78$ and $\mathrm{pH} = 11.22$. The quadratic gives 11.21. About 1.1% of the ammonia is present as $\mathrm{NH_4^+}$.

**What dilution does.** For ethanoic acid the quadratic gives:

| $c\ /\ (\mathrm{mol/L})$ | $\alpha$ | $[\mathrm{H_3O^+}]$ | pH |
|---|---|---|---|
| 0.10 | 1.3% | $1.33\times10^{-3}$ | 2.88 |
| 0.010 | 4.2% | $4.15\times10^{-4}$ | 3.38 |
| 0.0010 | 12.5% | $1.25\times10^{-4}$ | 3.90 |

Each tenfold dilution raises the *fraction* dissociated by about a factor of three, close to $\sqrt{10}$, while the *concentration* of $\mathrm{H_3O^+}$ still falls by about the same factor. The pH therefore rises by roughly 0.5 per step, not by 1 as it would for a strong acid.

The reason lies in the reaction quotient. Diluting everything tenfold divides the numerator of $K_\text{a}$ by 100 and the denominator by 10, so the quotient drops below $K_\text{a}$ and more acid must dissociate to restore it.

## Limits worth checking

If $K_\text{a}\gg c$, the full equation gives $K_\text{a}/(K_\text{a}+h)\to1$ and $h\to c$ (as long as $c$ is far above $10^{-7}$): the weak-acid formula turns smoothly into that of a strong acid. "Weak" and "strong" are therefore ends of a scale, and a fairly weak acid is almost fully dissociated when dilute enough.

If $c\to0$, on the other hand, $h$ tends to $\sqrt{K_\text{w}} = 10^{-7}$ and not to zero. Then $\alpha\to K_\text{a}/(K_\text{a}+10^{-7})$. For ethanoic acid that is 0.994, but for hypochlorous acid only 0.22: protons from water hold back its dissociation however far it is diluted. Ostwald's law, which predicts $\alpha\to1$ for every acid, has left its range of validity; this is where the lowest solid curve in the figure is heading.

## Common mistakes

- **Confusing weak with dilute.** Strength is set by $K_\text{a}$, concentration by how much was dissolved. A concentrated weak acid can have a lower pH than a dilute strong one: $1.0\unit{mol/L}$ ethanoic acid has pH 2.37, while $0.0010\unit{mol/L}$ hydrochloric acid has pH 3.00.
- **Thinking a weak acid neutralises less base.** One mole of ethanoic acid reacts with one mole of sodium hydroxide, just as one mole of hydrochloric acid does. As $\mathrm{H_3O^+}$ is consumed, more acid dissociates.
- **Treating $\alpha$ as a property of the acid.** It depends on concentration, and also on anything else in solution that supplies $\mathrm{H_3O^+}$ or $\mathrm{A^-}$.
- **Using the square root without testing it.** Its result can even exceed $c$, which would mean more protons than acid molecules.
- **Forgetting the temperature.** $K_\text{a}$, $K_\text{b}$ and $K_\text{w}$ all change with it.

The model also assumes a single dissociating proton and ideal behaviour. In solutions with many ions, attraction between the ions makes activities differ from concentrations, and tabulated constants then give only an estimate.

## Connections

This page applies the [reaction quotient and equilibrium calculations](reaction-quotient-and-equilibrium-composition.md) to the conjugate pairs of [Brønsted-Lowry theory](bronsted-lowry-acids-and-bases.md). The relation $K_\text{a}K_\text{b}=K_\text{w}$ is the key to *acid-base properties of salts*. Acids with several protons need one constant per step (*polyprotic acids*), and mixing an acid with its conjugate base gives *buffer solutions*. Why one acid is stronger than another is the subject of *acid strength and molecular structure*.
