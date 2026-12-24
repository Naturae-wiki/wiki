---
id: inorganic-chemistry/coordination-chemistry/stability-of-complexes
title: "Stability constants and the chelate effect"
summary: "Stepwise and overall formation constants, the Irving-Williams series, and the entropy gain that makes chelates more stable."
prerequisites: [inorganic-chemistry/coordination-chemistry/coordination-compounds, general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition, general-chemistry/thermochemistry/gibbs-energy-of-reaction]
tags: [inorganic-chemistry, coordination-compounds, stability-constant, chelate-effect, entropy, irving-williams-series]
aliases: ["Costanti di stabilità dei complessi", "Costanti di formazione", "Effetto chelante"]
references:
  - title: "Stability constants of complexes"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stability_constants_of_complexes"
    license: "CC-BY-SA-4.0"
    note: "Definitions of stepwise and overall constants; constants, enthalpies and entropies of the cadmium complexes with methylamine and ethylenediamine at 25 °C."
  - title: "Irving–Williams series"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Irving%E2%80%93Williams_series"
    license: "CC-BY-SA-4.0"
    note: "Order of stability from manganese(II) to zinc(II), observed in 1953, and its explanations with their limits."
  - title: "Chemistry 2e, Formation Constants for Complex Ions"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68869/index.cnxml"
    license: "CC-BY-4.0"
    note: "Overall formation constant of hexaamminenickel(II), 2.0e8, equal to the product of the six stepwise constants used on the page."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Add ammonia to a green solution of nickel(II) and the colour turns blue, then violet. Six water molecules around each nickel ion are being replaced by ammonia, one at a time. How far does the exchange go for a given amount of ammonia? And would another ligand hold the metal more tightly? Both questions are about equilibrium, and the answers are numbers: the **stability constants**.

One result stands out. Ethane-1,2-diamine (en) binds nickel through the same kind of nitrogen atom as ammonia, but three molecules of en hold the metal more than a billion times better than six of ammonia. The bonds are about as strong. The advantage comes mostly from the count of free particles.

## Stepwise and overall constants

Let M be the metal ion with its water molecules and L a monodentate ligand (charges omitted). The ligands enter in steps:

$$
\mathrm{ML}_{n-1} + \mathrm{L} \rightleftharpoons \mathrm{ML}_n, \qquad K_n = \frac{[\mathrm{ML}_n]}{[\mathrm{ML}_{n-1}]\,[\mathrm L]} .
$$

$K_n$ is the **stepwise** formation constant. Each concentration is divided by $c^\circ = 1\unit{mol/L}$, so that $K_n$ is a pure number. The water released does not appear, because its activity in dilute solution is practically constant.

The **overall** constant $\beta_n$ refers to $n$ ligands bound at once:

$$
\mathrm{M} + n\,\mathrm{L} \rightleftharpoons \mathrm{ML}_n, \qquad \beta_n = \frac{[\mathrm{ML}_n]}{[\mathrm M]\,[\mathrm L]^n} .
$$

This reaction is the sum of the first $n$ steps, and constants of added reactions multiply, so

$$
\beta_n = K_1K_2\cdots K_n, \qquad \log\beta_n = \sum_{i=1}^n\log K_i .
$$

The Gibbs energy is $\Delta_r G^\circ = -RT\ln\beta_n$. At $25\,^\circ\mathrm{C}$ this is $-5.71\unit{kJ/mol}$ for each unit of $\log\beta_n$. (Tables often use $K_\mathrm f$ for the overall constant with all ligands bound.)

## Why the steps get weaker

For nickel(II) and ammonia at $25\,^\circ\mathrm{C}$ the measured values are

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $\log K_n$ | 2.72 | 2.17 | 1.66 | 1.12 | 0.67 | −0.03 |

Part of the decline is pure statistics. Suppose that all six sites are equivalent and that a bound ligand does not influence the others. A complex with $n-1$ ligands offers $6-(n-1) = 7-n$ free sites for the next one to enter, and the complex $\mathrm{ML}_n$ has $n$ ligands that may leave. Hence

$$
K_n = k\,\frac{7-n}{n},
$$

with $k$ the constant of a single site. From the first to the second step $\log K_n$ should fall by $\log\frac{6}{5/2} = 0.38$. The measured fall is $0.55$, and in every later step too it is larger than the statistical one. The rest is a real effect: with each neutral ammonia molecule that donates electrons, the metal ion attracts the next a little less.

An irregular sequence is a signal that something else changes on the way, such as the coordination number, the geometry or the spin state.

## Composition of the solution

Let $c_\mathrm M$ be the total concentration of metal. Since $[\mathrm{ML}_n]=\beta_n[\mathrm M][\mathrm L]^n$, the fraction of metal with $n$ ligands is

$$
\alpha_n = \frac{[\mathrm{ML}_n]}{c_\mathrm M} = \frac{\beta_n[\mathrm L]^n}{\sum_{j=0}^{6}\beta_j[\mathrm L]^j}, \qquad \beta_0 = 1 .
$$

It depends on the *free* ligand only, not on $c_\mathrm M$.

![Left: fractions of nickel(II) carrying 0 to 6 ammonia molecules against the logarithm of the free ammonia concentration. The curves overlap: each intermediate complex reaches at most about half of the nickel, and the hexaammine dominates only near and above one mole per litre. Right: logarithm of the first formation constant for cobalt(II), nickel(II), copper(II) and zinc(II). Copper is highest with ammonia, ethylenediamine and edta, and each curve with more donor atoms lies higher.](../../../figures/inorganic-chemistry/coordination-chemistry/stepwise-complexation-and-chelate-effect.svg)

**Example.** Let the free ammonia be $0.10\unit{mol/L}$. The terms $\beta_n[\mathrm L]^n$ are $10^{\log\beta_n - n}$, that is $1$, $52$, $776$, $3550$, $4680$, $2190$ and $204$ for $n=0$ to $6$, with sum $11\,450$. The complexes with three, four and five ammonia molecules make up $31$, $41$ and $19\%$, and the hexaammine only $1.8\%$. The mean number of ammonia molecules per nickel is $3.8$. So a large $\beta_6 = 2.0\times10^{8}$ does not mean that $\mathrm{[Ni(NH_3)_6]^{2+}}$ is the main species. To say so one must compare it with *all* the other species.

## The Irving-Williams series

Fix the ligand and change the metal. For the $+2$ ions of the second half of the first d series, with most ligands, the stability follows the order

$$
\mathrm{Mn^{2+} < Fe^{2+} < Co^{2+} < Ni^{2+} < Cu^{2+} > Zn^{2+}},
$$

noted by Irving and Williams. The right-hand graph shows it for the first step. With ammonia $\log K_1$ is $1.99$, $2.72$, $4.04$ and $2.21$ from cobalt to zinc; with en it is $7.38$ (Ni), $10.48$ (Cu) and $5.66$ (Zn).

The ions shrink slightly along the series, so the attraction for a donor grows. On top of this comes the stabilisation of the d electrons in the field of the ligands, which is zero for $\mathrm{d^5}$ manganese and $\mathrm{d^{10}}$ zinc and largest for nickel in an octahedron (see *Crystal field theory*). Copper(II) surpasses nickel because its octahedron is distorted: four ligands come close and are bound very strongly, two stay far away. The distortion has a price. With en, copper has $\log K_1=10.48$ and $\log K_2 = 9.07$, but a third en binds only weakly, since the remaining two sites are the distant ones. No single factor explains the order completely.

## The chelate effect

A **chelating** ligand holds the metal through two or more donor atoms. The **chelate effect** is the greater stability of its complexes compared with those of similar monodentate ligands with the same number of donor atoms.

A clean comparison is cadmium(II) with four N donors, from either methylamine or en, at $25\,^\circ\mathrm{C}$:

| Reaction | $\log\beta$ | $\Delta_r G^\circ$ | $\Delta_r H^\circ$ | $-T\Delta_r S^\circ$ |
|---|---|---|---|---|
| $\mathrm{Cd^{2+}+4\,CH_3NH_2}$ | 6.55 | −37.4 | −57.3 | +19.9 |
| $\mathrm{Cd^{2+}+2\,en}$ | 10.62 | −60.7 | −56.5 | −4.2 |

(energies in $\mathrm{kJ/mol}$). Subtract the first row from the second to obtain the exchange

$$
\mathrm{[Cd(CH_3NH_2)_4]^{2+} + 2\,en \rightleftharpoons [Cd(en)_2]^{2+} + 4\,CH_3NH_2} .
$$

Its enthalpy change is $-56.5+57.3 = +0.8\unit{kJ/mol}$, practically nothing: four Cd–N bonds are replaced by four similar ones. Its Gibbs energy change is $-60.7+37.4=-23.3\unit{kJ/mol}$, which gives $K = 1.2\times10^{4}$. The whole advantage is entropy:

$$
\Delta_r S^\circ = \frac{0.8+23.3}{298.15}\times10^{3} \approx +81\unit{J/(mol\,K)} .
$$

**Where the entropy comes from.** Three particles become five. A particle free to move through the solution has many more arrangements than one that is tied to the metal. A rough estimate counts only mixing. In a solution of $1\unit{mol/L}$ there are about $55$ water molecules per solute particle, so each additional free particle brings about

$$
R\ln 55 = 8.314\times4.01 = 33\unit{J/(mol\,K)} .
$$

Two more particles give $67\unit{J/(mol\,K)}$, most of the $81$ observed.

**A picture through probability.** When one end of en is bound, the other is held within a few hundred picometres of the metal. It meets the second site as if it were present at a very high concentration. The second bond is therefore formed almost for free, and if one end lets go, the other keeps it from leaving.

The effect grows with the number of rings. For nickel, $\log\beta_6 = 8.31$ with six ammonia molecules and $\log\beta_3 = 7.38+6.18+4.11 = 17.67$ with three en. The exchange constant is $10^{9.36}=2.3\times10^{9}$. The ion $\mathrm{edta^{4-}}$, with six donor atoms, replaces six water molecules at once and reaches $\log K=18.62$ in a single step, with some help from its negative charge.

## Check: what dilution does

The two cadmium constants have different exponents of concentration, so their ratio alone does not say how much better the chelate is. Take N donors at a free concentration of $0.010\unit{mol/L}$: this means $0.010\unit{mol/L}$ of methylamine or $0.0050$ of en. The ratio of complex to free metal is

$$
\beta_4[\mathrm{CH_3NH_2}]^4 = 10^{6.55}\times10^{-8} = 0.035, \qquad
\beta_2[\mathrm{en}]^2 = 10^{10.62}\times0.0050^2 = 1.0\times10^{6} .
$$

The methylamine complex has almost completely fallen apart, while the chelate is intact. At $1\unit{mol/L}$ both would be formed. The advantage of a chelate is greatest in dilute solutions, which is where analysts and living cells need it.

## Common mistakes and limits

- **Comparing $\beta$ values with different $n$.** They answer different questions; compute the free metal at the actual concentrations.
- **Confusing stable with inert.** A constant says how far, not how fast. $\mathrm{[Ni(CN)_4]^{2-}}$ is very stable, yet exchanges its cyanide quickly.
- **Forgetting the protons.** Amines and $\mathrm{edta^{4-}}$ are bases. In acid $\mathrm{H^+}$ competes with the metal, and the effective constant falls.
- **Attributing the chelate effect to stronger bonds.** In the cadmium example the enthalpies are equal within $1\unit{kJ/mol}$. In other cases enthalpy contributes as well.
- **Expecting any ring to help.** Rings of five and six members are best. Very small ones are strained, and large ones lose the effect because the free end wanders far.
- **Mixing data.** Constants depend on temperature and on the ionic strength of the medium. The edta values quoted here refer to $20\,^\circ\mathrm{C}$ and an ionic strength of $0.1\unit{mol/L}$.

## Connections

This page applies the [reaction quotient and the equilibrium constant](../../general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition.md) to the ligands of [coordination compounds](coordination-compounds.md), and splits the [Gibbs energy of reaction](../../general-chemistry/thermochemistry/gibbs-energy-of-reaction.md) into enthalpy and entropy. The strength and the single step of edta are the basis of *complexometric titrations*. Which metal prefers which donor atom is the subject of *Hard and soft acids and bases*, and *Metals in biology* shows how proteins, which are large chelating ligands, select their metals.
