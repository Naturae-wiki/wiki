---
id: inorganic-chemistry/coordination-chemistry/hard-and-soft-acids-and-bases
title: "Hard and soft acids and bases"
summary: "Small, weakly polarisable ions prefer partners like themselves, a rule that explains the stability of complexes and the forms of ores."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases, inorganic-chemistry/coordination-chemistry/coordination-compounds]
tags: [hsab, lewis-acid, lewis-base, polarisability, complex-stability, ores]
aliases: ["acidi e basi duri e molli", "teoria HSAB", "durezza chimica"]
references:
  - title: "Chemistry 2e, Solubility Products"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68868/index.cnxml"
    license: "CC-BY-4.0"
    note: "Solubility products of silver chloride, bromide and iodide used in the worked example and the figure."
  - title: "Chemistry 2e, Formation Constants for Complex Ions"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68869/index.cnxml"
    license: "CC-BY-4.0"
    note: "Formation constants of the silver complexes with chloride, ammonia and cyanide."
  - title: "Chemistry 2e, Occurrence, Preparation, and Properties of Transition Metals and Their Compounds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68842/index.cnxml"
    license: "CC-BY-4.0"
    note: "Copper ores are mainly sulfides, with some oxides and hydroxycarbonates; silver sulfide dissolves in cyanide solutions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Add iodide to a suspension of white silver chloride and the solid turns into yellow silver iodide. Silver gives up chloride for iodide, although iodide is the larger ion and attracts a positive charge less strongly. Sodium shows no such taste: its chloride and its iodide both dissolve freely in water. A scale of acid strength alone cannot describe this, because the order of the bases depends on the acid. The idea of hard and soft partners adds the missing property.

## The idea in words

In a [Lewis acid-base](../../general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases.md) bond the base offers an electron pair and the acid accepts it. Two things can hold the pair of partners together: the attraction between opposite charges, and the sharing of electrons.

- A **hard** species is small and holds its electrons tightly. Its electron cloud is hard to deform: it has a low polarisability. Hard acids usually carry a high charge as well.
- A **soft** species is large, or has loosely held outer electrons, and its cloud is easy to deform.

The rule, due to Ralph Pearson, is short: **hard acids prefer hard bases, and soft acids prefer soft bases**. "Prefer" is meant comparatively. It ranks partners in a competition. It does not say that a hard acid and a soft base cannot combine.

## Which species are hard, which soft

| | Acids | Bases (donor atom) |
|---|---|---|
| Hard | $\mathrm{H^+}$, $\mathrm{Li^+}$, $\mathrm{Na^+}$, $\mathrm{Mg^{2+}}$, $\mathrm{Ca^{2+}}$, $\mathrm{Al^{3+}}$, $\mathrm{Fe^{3+}}$, $\mathrm{Ti^{4+}}$ | $\mathrm{F^-}$, $\mathrm{OH^-}$, $\mathrm{H_2O}$, $\mathrm{CO_3^{2-}}$, $\mathrm{PO_4^{3-}}$ (O), $\mathrm{NH_3}$ (N) |
| Borderline | $\mathrm{Fe^{2+}}$, $\mathrm{Co^{2+}}$, $\mathrm{Ni^{2+}}$, $\mathrm{Cu^{2+}}$, $\mathrm{Zn^{2+}}$, $\mathrm{Pb^{2+}}$ | $\mathrm{Br^-}$, pyridine (N) |
| Soft | $\mathrm{Cu^+}$, $\mathrm{Ag^+}$, $\mathrm{Au^+}$, $\mathrm{Hg^{2+}}$, $\mathrm{Pd^{2+}}$, $\mathrm{Pt^{2+}}$ | $\mathrm{I^-}$, $\mathrm{S^{2-}}$, thiolates (S), phosphines (P), $\mathrm{CN^-}$ and CO (C) |

Three regularities make the table easy to rebuild. Going down a group of donor atoms, softness grows: $\mathrm{F<Cl<Br<I}$ and $\mathrm{O<S}$. For one element, a higher charge makes the ion harder: $\mathrm{Fe^{3+}}$ is harder than $\mathrm{Fe^{2+}}$, and $\mathrm{Cu^{2+}}$ than $\mathrm{Cu^+}$. Finally, soft metal ions have many d electrons, in full or nearly full shells far from the nucleus, while hard ones mostly have a noble-gas configuration.

Chloride sits between hard and borderline, and textbooks differ on such cases. The classes are cuts across a continuous scale.

## A number for hardness

Take a species with ionisation energy $I$ and electron affinity $A$ (positive when energy is released), both in electronvolts. The **absolute hardness** is

$$
\eta = \frac{I-A}{2}.
$$

To see why, let $E(N)$ be the energy with $N$ electrons and compare the two neighbours: $E(N-1)-E(N)=I$ and $E(N+1)-E(N)=-A$. The finite-difference second derivative is

$$
\frac{\dd^2E}{\dd N^2}\approx E(N+1)-2E(N)+E(N-1)=I-A=2\eta .
$$

So $\eta$ measures how sharply the energy curves when charge flows in or out. It is large when removing an electron is costly and adding one brings little: the cloud resists change. For a cation $\mathrm{M}^{z+}$, $I$ is the $(z+1)$-th ionisation energy of the metal and $A$ is the $z$-th one, since adding an electron to $\mathrm{M}^{z+}$ simply reverses that ionisation.

**Aluminium against silver.** For $\mathrm{Al^{3+}}$ the fourth ionisation energy is $119.99\unit{eV}$ and the third $28.45\unit{eV}$, so $\eta=(119.99-28.45)/2=45.8\unit{eV}$. For $\mathrm{Ag^+}$ the values are $21.48$ and $7.58\unit{eV}$, and $\eta=6.95\unit{eV}$. A free halide ion does not hold a further electron at all, so $A$ cannot be measured for it; the halogen atoms are used in their place, and give $7.0$, $4.7$, $4.2$ and $3.7\unit{eV}$ from fluorine to iodine.

![Left: absolute hardness of ten metal ions, calculated from ionisation energies; aluminium, magnesium, sodium and calcium ions have long bars, while cadmium, mercury, silver and copper(I) ions have short ones. Right: the Gibbs energy released when solid silver halides form from their ions in water at 25 °C, which grows from chloride to bromide to iodide as the halogen atom gets softer.](../../../figures/inorganic-chemistry/coordination-chemistry/hardness-of-ions-and-silver-halides.svg)

## Where the preference comes from

**Hard with hard.** Consider four ions of single charge, with radii $a<b$ for the cations and $c<d$ for the anions, and treat each pair as two touching charged spheres of energy $-k/(r_++r_-)$. Here $k=N_\mathrm{A}e^2/(4\pi\varepsilon_0)=1.389\times10^{5}\unit{kJ\,pm/mol}$. Compare the matched pairs (small with small, large with large) with the crossed ones:

$$
\Delta E=-k\left[\frac1{a+c}+\frac1{b+d}-\frac1{a+d}-\frac1{b+c}\right].
$$

The bracket is the double integral of $\partial^2(x+y)^{-1}/\partial x\,\partial y = 2/(x+y)^3$ over $x$ from $a$ to $b$ and $y$ from $c$ to $d$. The integrand is positive, so the bracket is positive and $\Delta E<0$. Matching always wins in this model, because the one very short contact gains more than the other pairs lose. With six-coordinate radii of $76$ and $167\unit{pm}$ for lithium and caesium, $133$ and $220\unit{pm}$ for fluoride and iodide,

$$
\mathrm{LiI+CsF\rightarrow LiF+CsI},\qquad \Delta E=-664.8-359.0+469.4+463.1=-91\unit{kJ/mol}.
$$

**Soft with soft.** Charges alone cannot explain silver. The radius of $\mathrm{Ag^+}$ ($115\unit{pm}$) lies between those of sodium ($102\unit{pm}$) and potassium ($138\unit{pm}$), whose halides are all quite soluble. The extra stability of silver iodide comes from covalent sharing. The empty 5s orbital of silver and the filled 5p orbitals of iodide are closer in energy, and overlap better, than the corresponding orbitals of a hard pair; mutual polarisation and dispersion forces add to the effect.

**The solvent takes part.** Water is a hard base. In solution a ligand must displace it, and a small anion such as fluoride must also leave its own strong hydration shell. Soft ligands lose little hydration and so compete well for soft metals.

## Worked examples

**Exchange of halides on silver.** At 25 °C the solubility products of AgCl, AgBr and AgI are $1.6\times10^{-10}$, $5.0\times10^{-13}$ and $1.5\times10^{-16}$. For

$$
\mathrm{AgCl(s)+I^-(aq)\rightleftharpoons AgI(s)+Cl^-(aq)}
$$

the silver ion cancels, and

$$
K=\frac{1.6\times10^{-10}}{1.5\times10^{-16}}=1.1\times10^{6},\qquad \Delta G^\circ=-RT\ln K=-34\unit{kJ/mol}.
$$

The change goes almost to completion, as observed. For bromide in place of iodide, $K=320$ and $\Delta G^\circ=-14\unit{kJ/mol}$: the same direction, less strongly. The order follows the softness of the halide, as the right side of the figure shows.

**Ligands on silver.** The overall constants for $\mathrm{[AgL_2]}$ are $1.8\times10^{5}$ with chloride, $1.7\times10^{7}$ with ammonia and $1\times10^{21}$ with cyanide. The carbon donor wins by many powers of ten. Ammonia, though classed as hard, beats chloride here: hardness does not replace the ordinary strength of the base, which also counts.

## Ores and other uses

When rocks formed, metals competed for oxide, silicate, carbonate and sulfide. Hard ions such as $\mathrm{Al^{3+}}$, $\mathrm{Mg^{2+}}$ and $\mathrm{Ca^{2+}}$ are found with oxygen donors: bauxite, magnesite, limestone, silicates. Soft or borderline ions such as $\mathrm{Hg^{2+}}$, $\mathrm{Ag^+}$, $\mathrm{Cu^+}$, $\mathrm{Pb^{2+}}$ and $\mathrm{Zn^{2+}}$ are found largely as sulfides. Copper shows that this is a tendency: its main ores are sulfides, but oxides and hydroxycarbonates occur too, especially where air and water have altered the deposit.

The rule also predicts how a ligand with two donor atoms binds. Thiocyanate, $\mathrm{SCN^-}$, tends to bind through nitrogen to the hard $\mathrm{Fe^{3+}}$ and through sulfur to the soft $\mathrm{Hg^{2+}}$. The sulfur atoms of proteins are likewise typical sites for soft metal ions.

## Common mistakes and limits

- **Reading "hard" as "strong".** Hydroxide and fluoride are both hard, but hydroxide is a far stronger base towards protons. Strength and hardness are separate properties; compare hardness only when strengths are similar, or when the acid changes and the bases stay fixed.
- **Predicting a single constant.** The rule concerns exchanges, with two acids and two bases. It does not give the size of a formation constant.
- **Trusting $\eta$ for every order.** The computed value for $\mathrm{Cs^+}$, $9.6\unit{eV}$, is below that of zinc, yet caesium behaves as a hard ion in its chemistry. A gas-phase number ignores solvent, geometry and coordination number.
- **Forgetting the chelate effect.** A chelating ligand with donors of the "wrong" type may still bind very firmly.

## Connections

The rule refines the picture of [Lewis acids and bases](../../general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases.md) and helps to choose ligands for the [coordination compounds](coordination-compounds.md) of a given metal. Numerical stabilities, and the entropy that favours chelates, are the subject of *stability constants and the chelate effect*. The form of an ore decides the first steps in the *extraction of metals*, and the choice between sulfur, nitrogen and oxygen donors returns in *metals in biology*.
