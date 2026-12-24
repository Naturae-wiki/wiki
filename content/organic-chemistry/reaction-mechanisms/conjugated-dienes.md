---
id: organic-chemistry/reaction-mechanisms/conjugated-dienes
title: "Conjugated dienes"
summary: "The stability of conjugated double bonds, and 1,2 against 1,4 addition as a case of kinetic and thermodynamic control."
prerequisites: [organic-chemistry/reaction-mechanisms/electrophilic-addition-to-alkenes]
tags: [organic-chemistry, dienes, conjugation, kinetic-control, thermodynamic-control, addition-reactions]
aliases: ["Dieni coniugati", "Addizione 1,2 e 1,4", "Controllo cinetico e termodinamico"]
references:
  - title: "Thermodynamic and kinetic reaction control"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermodynamic_and_kinetic_reaction_control"
    license: "CC-BY-SA-4.0"
    note: "HBr and butadiene: products below and above room temperature and reasons; definitions and conditions of the two kinds of control."
  - title: "Hyperconjugation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hyperconjugation"
    license: "CC-BY-SA-4.0"
    note: "Conjugation in butadiene worth 3.5 kcal/mol from hydrogenation (Kistiakowsky), and 8.5 kcal/mol in a later analysis with another reference."
  - title: "Diels-Alder reaction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Diels%E2%80%93Alder_reaction"
    license: "CC-BY-SA-4.0"
    note: "The s-trans form of dienes is usually more stable than the s-cis form by 2 to 5 kcal/mol."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Two double bonds in the same molecule may ignore each other or work together. If they are separated by exactly one single bond, as in buta-1,3-diene, $\mathrm{CH_2{=}CH{-}CH{=}CH_2}$, the $p$ orbitals of the four carbons form one continuous row, and the π electrons belong to the whole row. The diene is then a little more stable than two separate alkenes, and it reacts as a unit: a reagent that attacks one end can finish its work at the other.

This second property gives two products from one reaction, and the experimenter can choose between them with the thermometer. The case is a classic because it shows, on a small molecule, the difference between the product that forms *fastest* and the one that is *most stable*.

## Three kinds of diene

- **Isolated**: at least one $sp^3$ carbon between the double bonds, as in penta-1,4-diene. Each double bond behaves like that of an ordinary alkene.
- **Conjugated**: one single bond between them, as in buta-1,3-diene.
- **Cumulated**: two double bonds on the same carbon, as in propadiene, $\mathrm{CH_2{=}C{=}CH_2}$. The two π systems are perpendicular and not conjugated with each other, and these compounds are usually less stable than their conjugated isomers.

## How much conjugation is worth

Compare the heat released when hydrogen is added. But-1-ene gives butane with $\Delta H^\circ = -126\unit{kJ/mol}$. Two *independent* double bonds of the same type should release twice as much:

$$
2\times(-126) = -252\unit{kJ/mol}.
$$

Buta-1,3-diene, which gives the same butane, releases less. The difference found by Kistiakowsky in the 1930s is $3.5\unit{kcal/mol}$, that is $3.5\times4.184 = 14.6\unit{kJ/mol}$. The diene therefore releases about $237\unit{kJ/mol}$, and it lies $15\unit{kJ/mol}$ lower than expected. This is the usual measure of its **conjugation energy**.

The number is a small fraction of the energy of a π bond, and it depends on the reference chosen. Another analysis, which first corrects for the stabilisation of but-1-ene by its alkyl group, arrives at $8.5\unit{kcal/mol}$, about $36\unit{kJ/mol}$. Nothing in the diene has changed: the imaginary "diene without conjugation" has.

**Where it comes from.** The $p$ orbitals of C2 and C3 overlap too, and give the central bond a partial double character. The bond is also formed by two $sp^2$ orbitals, which are held closer to the nuclei than $sp^3$ orbitals. For both reasons it is shorter and stronger than the single bond of an alkane.

## Shape and orbitals

The partial double bond prefers a flat molecule. There are two flat arrangements, named after the central *single* bond:

- **s-trans**, with the double bonds on opposite sides, the more stable;
- **s-cis**, on the same side, where the inner hydrogens of C1 and C4 are crowded together. Because of this the s-cis form of many dienes is somewhat twisted.

In open-chain dienes the difference is usually $8$ to $21\unit{kJ/mol}$. At $298\unit{K}$ the factor $e^{-\Delta E/RT}$ is $0.03$ for the smaller value and $2\times10^{-4}$ for the larger: the s-cis form is a small minority, but rotation about the central bond is fast, and it is always being renewed.

Four $p$ orbitals combine into four π molecular orbitals. In the simplest treatment the coefficient of carbon $k$ in the orbital $\psi_j$ is

$$
c_{jk} = \sqrt{\tfrac25}\,\sin\frac{jk\pi}{5},\qquad j,k = 1,2,3,4,
$$

the same shape as the standing waves of a string whose ends are one bond length beyond C1 and C4.

| Orbital | C1 | C2 | C3 | C4 | Nodes between atoms |
|---|---|---|---|---|---|
| $\psi_4$ | $0.37$ | $-0.60$ | $0.60$ | $-0.37$ | 3 |
| $\psi_3$, empty | $0.60$ | $-0.37$ | $-0.37$ | $0.60$ | 2 |
| $\psi_2$, filled | $0.60$ | $0.37$ | $-0.37$ | $-0.60$ | 1 |
| $\psi_1$, filled | $0.37$ | $0.60$ | $0.60$ | $0.37$ | 0 |

The energy rises with the number of nodes. The four π electrons fill $\psi_1$ and $\psi_2$. The highest occupied orbital (**HOMO**) is $\psi_2$ and the lowest unoccupied (**LUMO**) is $\psi_3$. Two facts are important later. In both, the *end* carbons have the largest coefficients. And the gap between the two is smaller than the gap between the π and π* orbitals of ethene, so conjugated dienes absorb light of longer wavelength.

## Addition of hydrogen bromide

Treat buta-1,3-diene with one mole of $\mathrm{HBr}$. Two products appear:

- 3-bromobut-1-ene, $\mathrm{CH_3{-}CHBr{-}CH{=}CH_2}$, where H and Br are on neighbouring carbons: **1,2-addition**;
- 1-bromobut-2-ene, $\mathrm{CH_3{-}CH{=}CH{-}CH_2Br}$, where they are on the two ends and the double bond has moved to the middle: **1,4-addition**.

The mechanism is that of [electrophilic addition](electrophilic-addition-to-alkenes.md).

1. **The proton goes to C1.** The cation has its positive charge on C2, next to the remaining double bond. It is an *allylic* cation: the π pair can move over, and the charge is shared between C2 and C4. If the proton went to C2, the charge would stay on C1, a primary carbon without conjugation. That path is much slower.
2. **Bromide attacks.** It can bind at C2 or at C4, since both carry part of the charge.

![Top: HBr adds a proton to carbon 1 of buta-1,3-diene, giving an allylic cation with the charge on carbons 2 and 4; bromide attacks carbon 2, giving the 1,2 product, or carbon 4, giving the 1,4 product. Bottom left: illustrative Gibbs energies, with the lower barrier toward the 1,2 product and the lower final level for the 1,4 product. Bottom right: computed share of the 1,2 product, constant at 80% at minus 80 degrees Celsius, falling from 70% to 15% within some hours at plus 40 degrees.](../../../figures/organic-chemistry/reaction-mechanisms/kinetic-and-thermodynamic-control-in-dienes.svg)

At low temperature the 1,2 product prevails, above room temperature the 1,4 product. Moreover, if the cold mixture is warmed in the presence of HBr, its composition shifts toward 1,4. The products can therefore turn into each other: the C–Br bond is allylic, breaks with relative ease, and gives back the same cation.

**Why 1,2 is faster.** The two resonance forms of the cation are not equivalent. With the charge on C2 it is a secondary cation, on C4 a primary one, so C2 carries more of the charge. Bromide, released near C1 and C2, is also closer to C2.

**Why 1,4 is more stable.** Its double bond has two alkyl groups instead of one, mostly in the E arrangement, and the large bromine sits on a less crowded carbon.

## Kinetic and thermodynamic control

Let A be the 1,2 product and B the 1,4 product, formed from the cation with rate constants $k_\text{A}$ and $k_\text{B}$.

**Kinetic control.** If the products do not return to the cation, their ratio is the ratio of the rates. Both rates contain the same concentrations, and with the [Eyring equation](../../physical-chemistry/chemical-kinetics/transition-state-theory.md)

$$
\frac{[\mathrm A]}{[\mathrm B]} = \frac{k_\text{A}}{k_\text{B}} = e^{(\Delta^\ddagger G_\text{B}-\Delta^\ddagger G_\text{A})/RT}.
$$

**Thermodynamic control.** If both products return many times, equilibrium is reached and only their own stability counts:

$$
\frac{[\mathrm B]}{[\mathrm A]} = K = e^{(G^\circ_\text{A}-G^\circ_\text{B})/RT}.
$$

Temperature does not change the *rules*. It decides whether there is time for the return, which has a much higher barrier than the forward steps.

**Worked example.** The levels of the figure are chosen for illustration, to imitate the observed behaviour. The barriers from the cation are $15.0\unit{kJ/mol}$ to A and $17.2$ to B. The products lie at $-80.0$ and $-84.5\unit{kJ/mol}$. At $-80\unit{^\circ C}$, $RT = 1.606\unit{kJ/mol}$ and

$$
\frac{[\mathrm A]}{[\mathrm B]} = e^{2.2/1.606} = 3.9,
$$

that is, 80% of A. The return from A needs $15.0+80.0 = 95.0\unit{kJ/mol}$. Its rate constant is $8\times10^{-14}\unit{s^{-1}}$: the half-life is of the order of $10^5$ years.

At $+40\unit{^\circ C}$, $RT = 2.604\unit{kJ/mol}$. The first molecules formed are still mostly A, $e^{2.2/2.604} = 2.3$ or 70%. But now the return has a constant of $9\times10^{-4}\unit{s^{-1}}$, and the mixture relaxes to

$$
\frac{[\mathrm B]}{[\mathrm A]} = e^{4.5/2.604} = 5.6,
$$

or 85% of B. The calculated relaxation time is about $3\times10^3\unit{s}$. If the product is isolated after ten seconds it is the kinetic mixture, *at the same temperature*. Time matters as well as heat.

**Check.** If the return is blocked, the second formula loses its meaning, as it must, and if $\Delta^\ddagger G_\text{A} = \Delta^\ddagger G_\text{B}$ the kinetic ratio is 1. At very high temperature both ratios tend to $1$ in this simplified model with fixed Gibbs energies: differences of energy no longer count.

## Other additions

Bromine also adds in the 1,2 and 1,4 manner, to 3,4-dibromobut-1-ene and 1,4-dibromobut-2-ene. Radicals add to C1 for the same reason as the proton, because the radical formed is allylic. When the addition of one diene to the next repeats many times in the 1,4 manner, the result is a rubber: natural rubber has the structure of a polymer of 2-methylbuta-1,3-diene (isoprene) with Z double bonds.

## Common mistakes and limits

- **Identifying "kinetic" with 1,2.** This holds here. In other dienes the fastest product can also be the most stable. Kinetic and thermodynamic are properties of conditions and energies, not of positions.
- **Reading the numbers as places in the name.** 1,2 and 1,4 count along the *diene unit*, wherever it is in the molecule.
- **Thinking that heating favours the more stable product in general.** Heating permits equilibrium. Once equilibrium is reached, further heating changes $K$ according to the reaction enthalpy.
- **Drawing the allylic cation as two species in equilibrium.** It is one ion with two resonance forms.
- **Forgetting the excess.** With two moles of HBr the remaining double bond reacts too.

## Connections

The page extends [electrophilic addition to alkenes](electrophilic-addition-to-alkenes.md) and uses [allylic cations](carbocations-carbanions-and-radicals.md). *Hydrogenation of alkenes and alkynes* explains the heats used here. The *Diels-Alder reaction* needs the s-cis form and the large end coefficients of the HOMO, *pericyclic reactions* need its signs, and the *Hückel method* derives the coefficients of the table. Kinetic and thermodynamic control return in the formation of *enols and enolates*.
