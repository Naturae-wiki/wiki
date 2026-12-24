---
id: inorganic-chemistry/transition-metals-and-organometallics/eighteen-electron-rule
title: "Eighteen-electron rule"
summary: "Counting valence electrons in organometallic compounds by the ionic and covalent methods, why eighteen is favoured and when it fails."
prerequisites: [inorganic-chemistry/coordination-chemistry/ligand-field-theory]
tags: [inorganic-chemistry, organometallic-chemistry, electron-counting, transition-metals]
aliases: ["Regola dei 18 elettroni", "Regola del numero atomico effettivo", "Conteggio elettronico"]
references:
  - title: "The 18-electron rule for main-group alkaline earth octacarbonyl complexes"
    author: "Xueming Yang"
    url: "https://doi.org/10.1093/nsr/nwy129"
    license: "CC-BY-4.0"
    note: "Nine valence orbitals, carbonyls of chromium, iron and nickel as eighteen-electron examples, sigma donation and pi back-donation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Chromium binds six molecules of carbon monoxide, iron five and nickel four. The formulas $\mathrm{[Cr(CO)_6]}$, $\mathrm{[Fe(CO)_5]}$ and $\mathrm{[Ni(CO)_4]}$ look unrelated until the electrons are counted. The three neutral atoms have $6$, $8$ and $10$ valence electrons, each $\mathrm{CO}$ brings two, and the sum is $18$ every time.

The **eighteen-electron rule** says that many complexes of transition metals with ligands such as $\mathrm{CO}$, phosphines, alkenes and hydrocarbon groups have eighteen electrons in the valence shell of the metal. It is a guide with a clear domain, not a law. It works because of an energy gap, and where the gap is absent the rule fails.

## Where eighteen comes from

A transition metal has nine valence orbitals: five $(n-1)\mathrm d$, one $n\mathrm s$ and three $n\mathrm p$. Nine orbitals hold eighteen electrons. This is a useful way to remember the number, but it does not explain why all the places should be filled.

The orbital diagram of [ligand field theory](../coordination-chemistry/ligand-field-theory.md) does. In an octahedral complex the levels, from the bottom, are:

1. six metal-ligand **bonding** orbitals ($a_{1g}$, $t_{1u}$, $e_g$), which hold $12$ electrons;
2. three $t_{2g}$ orbitals, non-bonding with σ donors, which hold $6$;
3. six **antibonding** orbitals, of which the lowest are the two $e_g^*$.

Filling the first two groups takes $12+6=18$ electrons. What this gains depends on the ligands.

- With **π acceptors** such as $\mathrm{CO}$, back-donation makes $t_{2g}$ bonding, so it pays to fill it. The strong σ bond pushes $e_g^*$ high, so it pays to leave it empty. Fewer than $18$ electrons waste bonding places; more than $18$ occupy an antibonding orbital.
- With **weak σ donors** such as water, $t_{2g}$ is roughly non-bonding and $e_g^*$ is only weakly antibonding. Any number of d electrons from $0$ to $10$ can be accommodated, and the total goes from $12$ to $22$.

Eighteen is therefore favoured when the gap above the eighteenth electron is large. The number does not depend on the octahedron: other geometries with $m$ two-electron σ bonds and good acceptors leave $9-m$ orbitals of mostly d character below the gap, and $2m+2(9-m)=18$.

## Two ways of counting

A count adds the valence electrons of the metal to those the ligands supply to the bonds. The complex is imagined taken apart, and there are two conventions for the electrons of a bond. Each is consistent, provided it is never mixed with the other.

**Covalent (neutral-ligand) method.** Every bond is split evenly and every fragment is neutral. A ligand such as $\mathrm{CO}$, $\mathrm{NH_3}$, a phosphine or ethene leaves with its pair and counts $2$; it is called an **L** ligand. A ligand such as $\mathrm H$, $\mathrm{Cl}$ or $\mathrm{CH_3}$ leaves as a radical and counts $1$; it is an **X** ligand. The metal brings all its valence electrons, whose number is its group number $g$.

**Ionic method.** Every bond pair goes to the ligand. $\mathrm{H^-}$, $\mathrm{Cl^-}$ and $\mathrm{CH_3^-}$ count $2$, like $\mathrm{CO}$. The metal is an ion in its oxidation state, with that many electrons fewer.

| Ligand | Type | Covalent | Ionic |
|---|---|---|---|
| $\mathrm{CO}$, $\mathrm{NH_3}$, $\mathrm{PR_3}$, $\mathrm{C_2H_4}$ | L | $2$ | $2$ |
| $\mathrm{H}$, terminal halogen, alkyl | X | $1$ | $2$ as an anion |
| $\mathrm{NO}$, linear | LX | $3$ | $2$ as $\mathrm{NO^+}$ |
| $\eta^3$-allyl, $\mathrm{C_3H_5}$ | LX | $3$ | $4$ as an anion |
| $\eta^5$-cyclopentadienyl, $\mathrm{C_5H_5}$ | L₂X | $5$ | $6$ as an anion |
| $\eta^6$-benzene | L₃ | $6$ | $6$ |

The symbol $\eta^k$ ("hapticity $k$") means that $k$ neighbouring atoms of the ligand are bound to the metal. For linear $\mathrm{NO}$ the ionic convention runs the other way: the ligand leaves as a cation and the metal keeps the electron.

## Why the two methods agree

Take a mononuclear complex of charge $q$, with $x$ functions of type X and $l$ of type L, on a metal of group $g$. In the covalent method

$$
N=(g-q)+x+2l .
$$

The charge is subtracted because a cation has lost electrons. In the ionic method each X ligand takes one electron from the metal, whose oxidation state is $x+q$. The metal keeps $g-x-q$ electrons and the ligands count $2$ each:

$$
N=(g-x-q)+2x+2l=(g-q)+x+2l .
$$

The totals are identical. What the metal loses, the ligand gains. The ionic count also gives the d-electron number $n=g-x-q$, useful for magnetism and spectra.

![Stacked bars for nine complexes, each counted twice. The dark part is the metal contribution and the pale part that of the ligands; the split differs between the covalent and the ionic method but the total does not. The carbonyls of chromium and nickel, the manganese hydride and ferrocene reach the dashed line at 18; the vanadium carbonyl has 17, cobaltocene 19, tetrachloridoplatinate(II) 16, hexamethyltungsten 12 and hexaaquanickel(II) 20.](../../../figures/inorganic-chemistry/transition-metals-and-organometallics/electron-counts-against-eighteen.svg)

## Worked examples

**A hydride, $\mathrm{[Mn(CO)_5H]}$.** Manganese is in group 7. Covalent: $7+1+5\times2=18$. Ionic: $\mathrm{Mn^+}$ has $6$ electrons, $\mathrm{H^-}$ gives $2$ and the five $\mathrm{CO}$ give $10$; again $18$.

**A charged complex.** How many $\mathrm{CO}$ will an anion $\mathrm{[Co(CO)_{\mathit k}]^-}$ hold? The metal and the charge give $9+1=10$, so $10+2k=18$ and $k=4$: the known anion is $\mathrm{[Co(CO)_4]^-}$.

**A metal-metal bond.** The fragment $\mathrm{Mn(CO)_5}$ has $7+10=17$ electrons, one short. Two of them can share a pair, and manganese forms the dimer $\mathrm{[Mn_2(CO)_{10}]}$. A single metal-metal bond adds one electron to the count of *each* metal. For $M$ metal atoms and a total of $N_\text{tot}$ electrons, counted without metal-metal bonds, the rule predicts

$$
b=\frac{18M-N_\text{tot}}2
$$

such bonds, because each bond makes up two missing electrons. For $\mathrm{[Mn_2(CO)_{10}]}$, $N_\text{tot}=14+20=34$ and $b=(36-34)/2=1$. For $\mathrm{[Fe_3(CO)_{12}]}$, $N_\text{tot}=24+24=48$ and $b=(54-48)/2=3$, a triangle of iron atoms, as is found. The two-electron bond is less adequate in larger clusters: $\mathrm{[Rh_6(CO)_{16}]}$ gives $b=(108-86)/2=11$, while its octahedron of rhodium atoms has $12$ edges.

## When the rule fails

- **Square planar $\mathrm d^8$ complexes: 16.** Four ligands in a plane push $d_{x^2-y^2}$ far up, and it stays empty. The p orbital perpendicular to the plane is high in energy and also empty. With $8$ d electrons and $4$ ligand pairs the total is $16$. This is common for rhodium(I), iridium(I), palladium(II) and platinum(II). The vacant position lets such complexes take up another ligand, which is important in catalysis.
- **Metals on the left, with few electrons.** To reach $18$, a $\mathrm d^0$ metal would need nine pairs from its ligands, for which there is seldom room. $\mathrm{[W(CH_3)_6]}$ has $12$.
- **Bulky ligands.** They can stop the count at $16$ or $14$, simply because no more ligands fit.
- **Weak-field complexes.** $\mathrm{[Ni(OH_2)_6]^{2+}}$ has $8+12=20$, two of them in the weakly antibonding $e_g^*$.
- **Radicals.** $\mathrm{[V(CO)_6]}$ has $17$. A dimer would need seven neighbours round each vanadium, and it stays a monomer; it is easily reduced to $\mathrm{[V(CO)_6]^-}$, with $18$. Cobaltocene has $19$ and is easily oxidised.

## Checks and common mistakes

- **Parity.** A mononuclear complex with an odd total must have at least one unpaired electron. $\mathrm{[V(CO)_6]}$ is paramagnetic, as the count says. An even total does not prove the opposite: the $20$ electrons of $\mathrm{[Ni(OH_2)_6]^{2+}}$ include two unpaired ones.
- **Mixing the conventions.** $\mathrm{Fe^{2+}}$ with neutral $\mathrm{C_5H_5}$ gives $6+10=16$ for ferrocene. The correct sums are $8+10$ or $6+12$, both $18$.
- **Taking the count as a charge distribution.** The oxidation state is part of the bookkeeping. $\mathrm{[Mn(CO)_5H]}$ is counted with $\mathrm{H^-}$, yet in water it behaves as a weak acid.
- **Forgetting the s electrons.** Neutral nickel in a complex is counted as $\mathrm d^{10}$, not $\mathrm{d^8s^2}$: the $4\mathrm s$ orbital is used in the bonds, and the electrons left on the metal are in d orbitals.
- **Reading eighteen as "unreactive".** The rule speaks of electronic structure. An eighteen-electron complex may still lose a ligand and react through the sixteen-electron species that remains.

## Connections

The rule condenses the orbital diagram of [ligand field theory](../coordination-chemistry/ligand-field-theory.md), and its exceptions follow the strong-field and weak-field distinction of [crystal field theory](../coordination-chemistry/crystal-field-theory.md). *Metal carbonyls* are its best territory, and *metallocenes* show what happens with $15$ to $20$ electrons on one skeleton. In *reactions of organometallic complexes* the count is followed from step to step, usually between $16$ and $18$.
