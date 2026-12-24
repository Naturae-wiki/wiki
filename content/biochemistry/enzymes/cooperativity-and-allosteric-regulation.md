---
id: biochemistry/enzymes/cooperativity-and-allosteric-regulation
title: "Cooperativity and allosteric regulation"
summary: "Sigmoidal binding curves, the Hill equation, the concerted and sequential models, and haemoglobin as the classic example."
prerequisites: [biochemistry/enzymes/michaelis-menten-kinetics]
tags: [enzymes, cooperativity, allostery, hill-equation, haemoglobin]
aliases: ["cooperatività e regolazione allosterica", "equazione di Hill", "allosteria"]
references:
  - title: "Using the MWC model to describe heterotropic interactions in hemoglobin"
    author: "Olga Rapp, Ofer Yifrach"
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5549968/
    license: CC-BY-4.0
    note: "Hill and MWC equations, history of the models, T and R states, size of L, c and K_R for human haemoglobin, Hill coefficient near 2.8, effect of protons, carbon dioxide and 2,3-BPG on L."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A protein with one binding site responds sluggishly to the concentration of its ligand. To go from 10% to 90% occupied it needs an 81-fold rise in concentration, whatever its affinity. That is a poor switch. Haemoglobin, which must load oxygen in the lungs and release it where the pressure is only a few times lower, does much better, and so do many enzymes that control metabolic pathways.

They do it with several sites that influence one another. **Cooperativity** means that binding at one site changes the affinity of the others. **Allostery** (from Greek words for "other" and "shape") is the wider idea: a molecule bound at one place changes the behaviour of the protein at another, through a change of its conformation.

## The baseline: independent sites

For a ligand X binding to one site, with dissociation constant $K_\text{d}$ in $\mathrm{mol/L}$, the fraction of occupied sites is

$$
Y = \frac{[\mathrm X]}{K_\text{d} + [\mathrm X]}
$$

This hyperbola has the same form as the [Michaelis-Menten equation](michaelis-menten-kinetics.md), with $Y$ in place of $v/v_\text{max}$. A protein with several identical and *independent* sites gives the same curve: more sites alone do not make a sigmoid.

Solving for the concentration gives $[\mathrm X] = K_\text{d}\,Y/(1-Y)$. The ratio $Y/(1-Y)$ is 9 at $Y = 0.9$ and $1/9$ at $Y = 0.1$, hence the factor of 81.

## The Hill equation measures steepness

Imagine the extreme case in which $n$ sites fill all at once, $\mathrm{P} + n\,\mathrm{X} \rightleftharpoons \mathrm{PX}_n$, with no intermediates. Then $[\mathrm{PX}_n]/[\mathrm P]$ is proportional to $[\mathrm X]^n$, and

$$
Y = \frac{[\mathrm X]^{n}}{K_{0.5}^{\,n} + [\mathrm X]^{n}}
$$

where $K_{0.5}$ is the concentration at half-saturation. Taking logarithms,

$$
\ln\frac{Y}{1-Y} = n\ln[\mathrm X] - n\ln K_{0.5}
$$

Real proteins do not fill in one step, but this formula fits their data well around the middle of the curve. The slope measured there is called the **Hill coefficient** $n_\text{H}$. It is dimensionless and generally not an integer. It is a measure of steepness, *not* a number of sites; for binding at equilibrium it cannot exceed the number of interacting sites.

- $n_\text{H} = 1$: no cooperativity is visible.
- $n_\text{H} > 1$: positive cooperativity, a sigmoidal curve.
- $n_\text{H} < 1$: negative cooperativity, or a mixture of sites with different affinities. The binding curve alone cannot tell these two apart.

From the formula, the rise needed to go from 10% to 90% is $81^{1/n_\text{H}}$. For human haemoglobin $n_\text{H} \approx 2.8$, and $81^{1/2.8} = 4.8$. Less than a five-fold change of pressure does the work of 81-fold.

## The concerted model

Haemoglobin is a tetramer, two α and two β chains, with one haem and one oxygen site in each. In the mid-1960s Monod, Wyman and Changeux proposed a simple mechanism for such proteins, called the **concerted** or MWC model. It has three assumptions.

1. The whole protein exists in two conformations: T (tense), with low affinity, and R (relaxed), with high affinity. All subunits change together, so there are no mixed forms.
2. The two forms are in equilibrium even without ligand, with $L = [\mathrm T_0]/[\mathrm R_0]$.
3. Within each form the sites are independent and equal, with dissociation constants $K_\text{R}$ and $K_\text{T}$. Their ratio is $c = K_\text{R}/K_\text{T} < 1$.

### Deriving the binding curve

Set $\alpha = [\mathrm X]/K_\text{R}$. Relative to empty R, a given site of the R form contributes 1 when empty and $\alpha$ when occupied. Four independent sites give $(1+\alpha)^4$ for all R species together. For the T form each occupied site contributes $c\alpha$, and the empty form has weight $L$. The sum over all species is

$$
Z = (1+\alpha)^4 + L(1+c\alpha)^4
$$

A species with $i$ ligands appears in $Z$ with $\alpha^i$, so $\alpha\,\dd Z/\dd\alpha$ multiplies each weight by its number of ligands. The average number per protein, divided by the four sites, is

$$
Y = \frac{1}{4}\,\frac{\alpha}{Z}\frac{\dd Z}{\dd\alpha}
= \frac{\alpha(1+\alpha)^3 + Lc\alpha(1+c\alpha)^3}{(1+\alpha)^4 + L(1+c\alpha)^4}
$$

Two checks: with $L = 0$ the formula reduces to $\alpha/(1+\alpha)$, the hyperbola of pure R. With $c = 1$, when the two forms bind equally well, it gives the same hyperbola for any $L$. Cooperativity needs *both* two forms and a difference in affinity.

### Why binding favours more binding

With $i$ sites occupied, the ratio of T to R is $Lc^i$, because each ligand favours R by the factor $1/c$. Round values that describe human haemoglobin are $L = 2.5\times10^5$ and $c = 0.009$:

| Oxygen molecules bound | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $\mathrm{[T]/[R]}$ | $2.5\times10^5$ | $2.3\times10^3$ | 20 | 0.18 | 0.0016 |

The empty protein is almost all T; the full one almost all R. The first molecules bind with difficulty, but they tip the balance, and the remaining sites are then found mostly in the high-affinity form. No direct contact between the haems is needed.

## Haemoglobin at work

For a gas the ligand concentration is expressed by its partial pressure $p$, and half-saturation by $P_{50}$. With $K_\text{R} = 0.15\unit{kPa}$ (about $1.1\unit{mmHg}$) and the values above, the formula gives $P_{50} = 3.6\unit{kPa}$ and a Hill coefficient of 2.8 at half-saturation, in agreement with the measured steepness.

![Occupied fraction against oxygen pressure. The computed haemoglobin curve (thick) starts near the T-only curve (dotted), then climbs toward the R-only curve (long dashes). Between 13 and 5 kPa it falls more than the curve of a single site with the same half-saturation pressure (short dashes).](../../../figures/biochemistry/enzymes/haemoglobin-saturation-concerted-model.svg)

Take $13\unit{kPa}$ as a round value for the lungs and $5\unit{kPa}$ for a tissue at rest.

- Haemoglobin: $Y = 0.966$ and $0.720$. It delivers a fraction $0.25$ of its capacity.
- R form only: $0.989$ and $0.971$. It loads well but releases only $0.02$.
- T form only, with $K_\text{T} = 16.7\unit{kPa}$: $0.438$ and $0.231$. It releases $0.21$, but fewer than half of the sites are ever filled.

The advantage grows where oxygen is scarcer. At $2.7\unit{kPa}$ haemoglobin is only $0.32$ saturated, so nearly two thirds of the load has been released.

## Effectors: adjusting the curve

The ligand that acts on its own binding is a *homotropic* effector. A different molecule that binds elsewhere is a *heterotropic* effector. In the concerted model it acts by preferring one form: an **activator** binds better to R and lowers the apparent $L$; an **inhibitor** binds better to T and raises it.

Protons, carbon dioxide and 2,3-bisphosphoglycerate (BPG) all favour the T form of haemoglobin. Suppose they raise $L$ four-fold, to $1.0\times10^6$. The model then gives $P_{50} = 5.2\unit{kPa}$, saturations of $0.909$ at $13\unit{kPa}$ and $0.473$ at $5\unit{kPa}$, and a delivered fraction of $0.44$ instead of $0.25$. A small loss in loading buys a large gain in release. Working tissue produces carbon dioxide and acid, so haemoglobin gives up more oxygen where the demand is greater. The effect of pH and carbon dioxide is known as the Bohr effect.

The same logic controls enzymes. In a *K system* the effector shifts the substrate concentration that gives half the maximum rate; in a *V system* it changes the maximum rate. A typical pattern is **feedback inhibition**: the end product of a pathway inhibits an early enzyme by binding at a site of its own. The product need not resemble the substrate, and the inhibition can be adjusted by evolution independently of the active site.

## The sequential model

Koshland, Némethy and Filmer proposed the alternative **sequential** model. There the subunits change one at a time, each when its own ligand binds (induced fit), and the interactions with neighbours make the next change easier or harder. Mixed forms are therefore central to it.

The difference can be tested. In the concerted model a ligand can only shift the balance toward the form that binds it better, so homotropic cooperativity is always positive. The sequential model also allows negative cooperativity. Both are limiting cases of a general scheme in which each subunit may change with or without its ligand. For the equilibrium binding of oxygen to haemoglobin the concerted model works well, but fast kinetic experiments show changes within single subunits that the two-state picture leaves out.

## Common mistakes

- **Reading $n_\text{H} = 2.8$ as "2.8 sites".** Haemoglobin has four.
- **Using $K_\text{M}$ for a sigmoidal enzyme.** Its rate curve does not follow the Michaelis-Menten equation; one quotes $K_{0.5}$ and $n_\text{H}$.
- **Taking every sigmoid as proof of cooperative binding.** Rate curves can be sigmoidal for kinetic reasons, even in enzymes with one site.
- **Using the Hill equation at the ends of the curve.** At very low concentration real binding becomes proportional to $[\mathrm X]$, not to $[\mathrm X]^{n_\text{H}}$.
- **Treating "allosteric" and "cooperative" as synonyms.** An effector can regulate a protein whose substrate binds without cooperativity.

## Connections

This page extends *Michaelis-Menten kinetics* to enzymes with interacting subunits, and complements *Enzyme inhibition*, which treats inhibitors of enzymes that follow the simple hyperbola. *Gluconeogenesis* uses allosteric effectors to keep two opposite pathways from running at full speed together.
