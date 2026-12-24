---
id: general-chemistry/equilibrium-acids-and-bases/solubility-equilibria
title: "Solubility equilibria"
summary: "The solubility product, the common-ion effect, the influence of pH and complex formation, and selective precipitation."
prerequisites: [general-chemistry/chemical-reactions/precipitation-reactions, general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition]
tags: [general-chemistry, solubility-product, common-ion-effect, chemical-equilibrium, selective-precipitation]
aliases: [equilibri di solubilità, prodotto di solubilità, effetto dello ione comune]
references:
  - title: "Chemistry 2e, Precipitation and Dissolution"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68811/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of the solubility product, criterion for precipitation, common-ion effect and selective precipitation."
  - title: "Chemistry 2e, Solubility Products"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68868/index.cnxml"
    license: "CC-BY-4.0"
    note: "Solubility products at 25 °C of CaF2, AgCl, AgBr, AgI, Ag2CrO4 and CaCO3."
  - title: "Chemistry 2e, Formation Constants for Complex Ions"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68869/index.cnxml"
    license: "CC-BY-4.0"
    note: "Formation constant of the diamminesilver(I) ion, 1.7e7."
  - title: "Chemistry 2e, Ionization Constants of Weak Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68866/index.cnxml"
    license: "CC-BY-4.0"
    note: "Dissociation constant of hydrofluoric acid and second dissociation constant of carbonic acid at 25 °C."
  - title: "Calcium fluoride"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Calcium_fluoride"
    license: "CC-BY-SA-4.0"
    note: "Solubility in water, 0.016 g/L at 20 °C, compared with the value calculated from the solubility product."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Shake a little calcium fluoride with water and wait. Most of the powder stays at the bottom, and the solution above it reaches a fixed, small concentration that adding more powder does not change. At the surface of the crystals ions keep leaving and others keep arriving, at equal rates. The solution is **saturated**: solid and dissolved ions are in equilibrium.

On the page about [precipitation reactions](../chemical-reactions/precipitation-reactions.md) salts were sorted into soluble and insoluble. Here those words become a number, and the number answers sharper questions. How much dissolves? Will a precipitate form on mixing? What happens if one of the ions is already present, or if something else in the solution captures it? The idea throughout is that the solid fixes a *product* of concentrations, not each of them.

## The solubility product

For a salt that dissolves into $p$ cations and $q$ anions,

$$
\mathrm{M}_p\mathrm{X}_q\mathrm{(s)} \rightleftharpoons p\,\mathrm{M}^{m+}\mathrm{(aq)} + q\,\mathrm{X}^{n-}\mathrm{(aq)}
$$

with $pm = qn$ for neutrality, the equilibrium constant is the **solubility product**

$$
K_{sp} = \left(\frac{[\mathrm{M}^{m+}]}{c^\circ}\right)^{p}\left(\frac{[\mathrm{X}^{n-}]}{c^\circ}\right)^{q}, \qquad c^\circ = 1\unit{mol/L}
$$

It is dimensionless and depends on temperature. From here on $c^\circ$ is left out and concentrations stand for their values in $\mathrm{mol/L}$.

The formula is the [equilibrium constant](reaction-quotient-and-equilibrium-composition.md) of the dissolution, with one simplification. The solid is a pure phase, so its activity is $1$ and it does not appear. That is why the *amount* of solid is irrelevant, as long as some is present. The expression is strictly true for activities; replacing them with concentrations is good only in dilute solutions.

## From the product to the solubility

The **molar solubility** $s$ is the amount of salt that dissolves per litre of saturated solution. If the salt only splits into its ions and there is no other source of them, then $[\mathrm{M}^{m+}] = ps$ and $[\mathrm{X}^{n-}] = qs$, so

$$
K_{sp} = (ps)^p (qs)^q = p^p q^q s^{p+q}
\quad\Rightarrow\quad
s = \left(\frac{K_{sp}}{p^p q^q}\right)^{1/(p+q)}
$$

For calcium fluoride, $K_{sp} = 4.0\times10^{-11}$ at $25\unit{°C}$, with $p = 1$ and $q = 2$:

$$
s = \left(\frac{4.0\times10^{-11}}{4}\right)^{1/3} = 2.2\times10^{-4}\unit{mol/L}
$$

With a molar mass of $78.07\unit{g/mol}$ this is $17\unit{mg/L}$, close to the tabulated solubility of $16\unit{mg/L}$ at $20\unit{°C}$.

The exponent $1/(p+q)$ matters. Silver chloride has $K_{sp} = 1.6\times10^{-10}$ and silver chromate, $\mathrm{Ag_2CrO_4}$, has $9.0\times10^{-12}$. The chromate has the smaller product, but the solubilities are $1.3\times10^{-5}$ and $1.3\times10^{-4}\unit{mol/L}$: the chromate is about ten times *more* soluble. Products can be compared directly only between salts with the same $p+q$ and the same split.

## Will a precipitate form?

For ions coming from any source, form the ion product $Q$, the same expression with the actual concentrations.

- $Q < K_{sp}$: the solution is unsaturated, and any solid present tends to dissolve.
- $Q = K_{sp}$: saturated.
- $Q > K_{sp}$: supersaturated; precipitation is favoured and goes on until $Q$ falls to $K_{sp}$.

Always use the concentrations *after* mixing. If equal volumes of $2.0\times10^{-4}\unit{mol/L}$ calcium nitrate and $4.0\times10^{-3}\unit{mol/L}$ sodium fluoride are combined, both are halved, and $Q = (1.0\times10^{-4})(2.0\times10^{-3})^2 = 4\times10^{-10}$. This is ten times $K_{sp}$, so calcium fluoride should precipitate.

## The common-ion effect

Now dissolve calcium fluoride in a solution that already contains fluoride at concentration $c$, for example from sodium fluoride. The condition becomes $s(c+2s)^2 = K_{sp}$. If $c \gg 2s$, then

$$
s \approx \frac{K_{sp}}{c^2}
$$

At $c = 0.010\unit{mol/L}$ this gives $4.0\times10^{-7}\unit{mol/L}$, about 540 times less than in pure water, and $2s$ is indeed negligible beside $c$. Since the product must stay fixed, raising one factor lowers the other. If the added ion is calcium instead, $(c+s)(2s)^2 = K_{sp}$ and $s\approx\tfrac12\sqrt{K_{sp}/c}$, a much weaker dependence, $3.2\times10^{-5}\unit{mol/L}$ at the same $c$. The difference comes from the exponents: fluoride enters squared.

![Calculated molar solubility of calcium fluoride at 25 °C on logarithmic scales. Left: added fluoride (solid line) lowers it with slope −2, added calcium (dashed) with slope −1/2; both start from the value in pure water. Right: below about pH 4 the solubility rises, because hydrogen ions convert fluoride into hydrogen fluoride. Activity corrections are ignored.](../../../figures/general-chemistry/equilibrium-acids-and-bases/calcium-fluoride-solubility.svg)

As a limiting case, when $c \to 0$ both equations return $4s^3 = K_{sp}$, and both curves join the pure-water line.

## The influence of pH

Anything that removes a dissolved ion lets more solid dissolve. Hydrogen ions remove anions that are bases, that is, that bind $\mathrm{H^+}$. Fluoride is one, with

$$
\mathrm{HF \rightleftharpoons H^+ + F^-}, \qquad K_a = \frac{[\mathrm{H^+}][\mathrm{F^-}]}{[\mathrm{HF}]} = 6.4\times10^{-4}
$$

The acidity is expressed by $\mathrm{pH} = -\log_{10}[\mathrm{H^+}]$. The dissolved fluorine is shared between the two forms, $[\mathrm{F^-}]+[\mathrm{HF}] = 2s$. Substituting $[\mathrm{HF}] = [\mathrm{H^+}][\mathrm{F^-}]/K_a$ gives

$$
[\mathrm{F^-}] = 2s\,\alpha, \qquad \alpha = \frac{K_a}{K_a + [\mathrm{H^+}]}
$$

and, with $[\mathrm{Ca^{2+}}] = s$, the solubility product becomes $K_{sp} = 4\alpha^2s^3$. Hence

$$
s = \left(\frac{K_{sp}}{4\alpha^2}\right)^{1/3}
$$

At a pH held at $3.00$, $\alpha = 0.39$ and $s = 4.0\times10^{-4}\unit{mol/L}$, nearly twice the value in pure water. At pH 7, $\alpha\approx1$ and nothing changes. $K_{sp}$ is the same in all cases: the acid acts on the free fluoride, not on the constant.

The effect is much larger for stronger bases. Adding the dissolution of calcium carbonate ($K_{sp} = 8.7\times10^{-9}$) to the protonation of carbonate ($1/K_{a2}$, with $K_{a2} = 4.7\times10^{-11}$) gives

$$
\mathrm{CaCO_3(s) + H^+ \rightleftharpoons Ca^{2+} + HCO_3^-}, \qquad K = \frac{K_{sp}}{K_{a2}} \approx 190
$$

so limestone dissolves in acids. Hydroxides behave in the same way, since $\mathrm{H^+}$ removes $\mathrm{OH^-}$. Silver chloride does not, because chloride has almost no tendency to bind $\mathrm{H^+}$ in water.

## Complex formation

A cation can be captured as well. Ammonia binds silver ions into the complex $\mathrm{[Ag(NH_3)_2]^+}$, with formation constant $K_f = 1.7\times10^{7}$. Adding this to the dissolution of a silver halide $\mathrm{AgX}$,

$$
\mathrm{AgX(s) + 2\,NH_3 \rightleftharpoons [Ag(NH_3)_2]^+ + X^-}, \qquad K = K_{sp}K_f
$$

If the ammonia concentration was $c_0$ at the start and $s$ of the salt dissolves, almost all the silver being in the complex, then $K = s^2/(c_0-2s)^2$. Taking the square root and solving,

$$
s = \frac{c_0\sqrt{K}}{1+2\sqrt{K}}
$$

For $c_0 = 1.0\unit{mol/L}$ the results are:

| Salt | $K_{sp}$ | $s$ in water / (mol/L) | $s$ in ammonia / (mol/L) |
|---|---|---|---|
| $\mathrm{AgCl}$ | $1.6\times10^{-10}$ | $1.3\times10^{-5}$ | $4.7\times10^{-2}$ |
| $\mathrm{AgBr}$ | $5.0\times10^{-13}$ | $7.1\times10^{-7}$ | $2.9\times10^{-3}$ |
| $\mathrm{AgI}$ | $1.5\times10^{-16}$ | $1.2\times10^{-8}$ | $5.0\times10^{-5}$ |

The chloride dissolves appreciably and the iodide hardly at all, which gives a classic way to tell them apart. A large excess of a common ion can also act as a ligand: silver chloride forms $\mathrm{[AgCl_2]^-}$ in concentrated chloride, and its solubility then rises again instead of continuing to fall.

## Selective precipitation

Suppose a solution holds chloride and iodide, each $0.010\unit{mol/L}$, and silver ions are added slowly. A salt begins to precipitate when $[\mathrm{Ag^+}] = K_{sp}/[\mathrm{X^-}]$: at $1.5\times10^{-14}\unit{mol/L}$ for the iodide and at $1.6\times10^{-8}\unit{mol/L}$ for the chloride. Iodide comes out first. When chloride is just about to follow, the iodide left is

$$
[\mathrm{I^-}] = \frac{1.5\times10^{-16}}{1.6\times10^{-8}} = 9.4\times10^{-9}\unit{mol/L}
$$

about one millionth of what was there. On paper the separation is nearly perfect. In practice it is somewhat worse, because the solid can trap other ions as it grows.

## Common mistakes and limits

- **Thinking a common ion changes $K_{sp}$.** It changes the solubility; the constant depends on temperature.
- **Doubling twice, or not at all.** In $K_{sp}=[\mathrm{Ca^{2+}}][\mathrm{F^-}]^2$ the fluoride concentration is $2s$ *and* it is squared.
- **Using $K_{sp}$ for concentrated solutions.** Other dissolved salts lower the activities of the ions and usually raise the solubility somewhat.
- **Forgetting other equilibria.** Ion pairs, protonated anions and complexes all make the true solubility larger than the simple formula suggests. The effect is severe for sulfides.
- **Expecting instant equilibrium.** $Q > K_{sp}$ says that precipitation is favoured, not that it is fast.

Published solubility products for the same salt can differ appreciably, so results are best quoted to two digits at most.

## Connections

This page applies the [reaction quotient](reaction-quotient-and-equilibrium-composition.md) to the ionic equations of [precipitation reactions](../chemical-reactions/precipitation-reactions.md). *Weak acids and bases* and *buffer solutions* treat the control of pH used here, and *activity and ionic strength* corrects the concentrations. The chemistry of limestone and carbon dioxide continues in *the carbonate system and ocean acidification* and in *water hardness*, and *gravimetric analysis* relies on the common-ion effect to make precipitation nearly complete.
