---
id: inorganic-chemistry/coordination-chemistry/ligand-substitution-reactions
title: "Ligand substitution reactions"
summary: "Associative and dissociative mechanisms, labile and inert complexes, and the trans effect in square planar complexes."
prerequisites: [inorganic-chemistry/coordination-chemistry/crystal-field-theory, physical-chemistry/chemical-kinetics/elementary-reactions-and-mechanisms]
tags: [ligand-substitution, reaction-mechanism, lability, trans-effect, square-planar]
aliases: ["reazioni di sostituzione dei leganti", "effetto trans", "complessi labili e inerti"]
references:
  - title: "Chemistry 2e, Coordination Chemistry of Transition Metals"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68843/index.cnxml"
    license: "CC-BY-4.0"
    note: "Cis and trans isomers of cobalt(III) and platinum(II) complexes as separate substances with different properties; geometries. It does not treat mechanisms."
  - title: "Chemistry 2e, Spectroscopic and Magnetic Properties of Coordination Compounds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68844/index.cnxml"
    license: "CC-BY-4.0"
    note: "Splitting of the d orbitals in octahedral and square planar fields, high and low spin. The activation energies are derived in the page."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Pour ammonia into a pale blue solution of copper(II) and the deep blue of the ammonia complex appears as fast as the liquids mix. The hexaaqua ion of chromium(III) also has places for ammonia, but at room temperature it lets its water go only over hours or days. Both reactions replace one ligand by another. What differs is the path, and the height of the barrier along it.

## Two ways to change a partner

In a substitution an entering ligand Y takes the place of a leaving ligand X, while the other ligands L stay:

$$
\mathrm{ML}_n\mathrm{X}+\mathrm{Y}\rightarrow\mathrm{ML}_n\mathrm{Y}+\mathrm{X}.
$$

The oxidation state of the metal does not change. The order of bond breaking and bond making gives the limiting mechanisms.

- **Dissociative (D).** X leaves first. An intermediate with one ligand *fewer* exists long enough to choose among the ligands around it.
- **Associative (A).** Y arrives first, giving an intermediate with one ligand *more*, which then expels X.
- **Interchange (I).** X leaves while Y enters, in one step and with no intermediate. It is labelled $\mathrm{I_d}$ if breaking the bond to X dominates the barrier, and $\mathrm{I_a}$ if forming the bond to Y does.

A six-coordinate metal is crowded, so octahedral complexes often follow D or $\mathrm{I_d}$ paths, though large or highly charged ions can lean to $\mathrm{I_a}$. A square planar complex is open above and below its plane, and usually reacts by association.

## Rate laws

**Dissociative path.** Let C be the complex $\mathrm{ML_5X}$ and

$$
\mathrm{C}\ \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}}\ \mathrm{ML_5+X},\qquad \mathrm{ML_5+Y}\ \xrightarrow{k_2}\ \mathrm{ML_5Y}.
$$

The five-coordinate species is scarce and short-lived, so its rates of formation and consumption nearly balance: $k_1[\mathrm C]=\left(k_{-1}[\mathrm X]+k_2[\mathrm Y]\right)[\mathrm{ML_5}]$. Solving for $[\mathrm{ML_5}]$ and inserting it in $v=k_2[\mathrm{ML_5}][\mathrm Y]$ gives

$$
v=\frac{k_1k_2[\mathrm Y]}{k_{-1}[\mathrm X]+k_2[\mathrm Y]}\,[\mathrm C].
$$

The rate $v$ is in $\mathrm{mol\,L^{-1}\,s^{-1}}$, $k_1$ in $\mathrm{s^{-1}}$, and $k_{-1}$ and $k_2$ in $\mathrm{L\,mol^{-1}\,s^{-1}}$. With much Y the rate becomes $k_1[\mathrm C]$ and depends neither on the concentration nor on the nature of Y. Added X slows the reaction, since it recaptures the intermediate.

**Interchange after an encounter.** In water Y and the complex first form a loose pair, an outer-sphere complex, in a fast equilibrium $K=[\mathrm{C{\cdot}Y}]/([\mathrm C][\mathrm Y])$ (here in $\mathrm{L/mol}$). The pair then reacts with constant $k_\mathrm{i}$. If $[\mathrm C]_\mathrm{t}=[\mathrm C]+[\mathrm{C{\cdot}Y}]$ is the total amount per volume and Y is in excess,

$$
v=k_\mathrm{i}[\mathrm{C{\cdot}Y}]=\frac{k_\mathrm{i}K[\mathrm Y]}{1+K[\mathrm Y]}\,[\mathrm C]_\mathrm{t}.
$$

At low $[\mathrm Y]$ this is second order, with constant $k_\mathrm{i}K$. A second-order law therefore does *not* prove association. The better test is to change Y: similar values of $k_\mathrm{i}$ for different ligands point to $\mathrm{I_d}$, very different ones to $\mathrm{I_a}$.

**Square planar complexes.** The law commonly found, with excess Y, is

$$
v=\left(k_\mathrm{s}+k_\mathrm{Y}[\mathrm Y]\right)[\mathrm C].
$$

Two parallel paths add up. In the second, Y attacks directly. In the first a solvent molecule attacks, and is later replaced by Y in a fast step. A plot of the observed first-order constant against $[\mathrm Y]$ is a straight line of slope $k_\mathrm{Y}$ and intercept $k_\mathrm{s}$.

## Labile and inert

A complex is called **labile** if it exchanges ligands quickly, and **inert** if slowly; a customary boundary is a half-life of about one minute at 25 °C. These are words about rate. *Stable* and *unstable* are words about equilibrium, and the two pairs are independent: $\mathrm{[Ni(CN)_4]^{2-}}$ has a very large formation constant and yet exchanges its cyanide quickly.

[Crystal field theory](crystal-field-theory.md) explains part of the pattern. Suppose an octahedral complex loses one ligand on the $z$ axis and becomes a square pyramid. In units of $Dq=\Delta_o/10$, the d energies are obtained by adding the effects of one axial ligand and of four ligands in the plane. They change from $-4$ (three orbitals) and $+6$ (two) to

$$
E_{xz}=E_{yz}=-4.57,\quad E_{xy}=-0.86,\quad E_{z^2}=+0.86,\quad E_{x^2-y^2}=+9.14 .
$$

The sum is zero in both geometries. For each number of d electrons, the difference in total energy is the crystal field part of the activation energy.

- $\mathrm{d^3}$: $2(-4.57)-0.86-3(-4)=+2.0$.
- low-spin $\mathrm{d^6}$: $4(-4.57)+2(-0.86)-6(-4)=+4.0$.
- high-spin $\mathrm{d^4}$: $2(-4.57)-0.86+0.86-(-6)=-3.14$.

![Crystal field energy change when an octahedral complex becomes a square pyramid, for 0 to 10 d electrons. Filled circles: high spin or configurations without a choice. Open squares with dashed stems: low spin. The change is most positive for low-spin d6, cobalt(III), then for d3, chromium(III), and d8, nickel(II); it is negative for high-spin d4 and for d9, copper(II).](../../../figures/inorganic-chemistry/coordination-chemistry/crystal-field-activation-energy.svg)

A positive value adds to the barrier. Low-spin cobalt(III) and chromium(III) are indeed the classic inert ions, which is why their isomers can be separated and kept in bottles. The two most negative values belong to ions with elongated octahedra, whose far ligands are already half way out: copper(II) and chromium(II) are among the most labile. Ions with $\mathrm{d^0}$ or $\mathrm{d^{10}}$ feel no such effect, and for them small size and high charge slow the exchange.

## Worked examples

**Same count, different speed.** Chromium(III) and nickel(II) both have a crystal field cost of $2.0\,Dq=0.20\,\Delta_o$. Take round splittings of $200$ and $100\unit{kJ/mol}$, larger for the ion of higher charge. The costs are $40$ and $20\unit{kJ/mol}$. All else equal, at 298 K the rates would differ by

$$
\exp\!\left(-\frac{20\,000}{8.314\times298}\right)=3\times10^{-4}.
$$

Chromium should be about three thousand times slower. The real gap in water exchange is much greater, by several more powers of ten, because the charge $+3$ also holds water more tightly. The model gives the right direction and only part of the size.

**Reading a dissociative law.** Let $k_1=4.0\times10^{-3}\unit{s^{-1}}$, $k_{-1}/k_2=0.50$ and $[\mathrm X]=0.10\unit{mol/L}$ (invented values). The observed constant $k_1[\mathrm Y]/(0.050\unit{mol/L}+[\mathrm Y])$ is $6.7\times10^{-4}$, $2.7\times10^{-3}$ and $3.8\times10^{-3}\unit{s^{-1}}$ for $[\mathrm Y]=0.010$, $0.10$ and $1.0\unit{mol/L}$. A hundredfold increase of Y raises the rate less than six times, and the values approach $k_1$: the signature of saturation.

## The trans effect

In square planar complexes, mostly of platinum(II), the ligand opposite to the leaving group has a strong influence on the rate. The **trans effect** is this ability of a ligand to speed up the replacement of the one trans to it. An approximate order is

$$
\mathrm{H_2O<NH_3<Cl^-<Br^-<I^-<PR_3\approx H^-<CO\approx CN^-\approx C_2H_4}.
$$

Association passes through a trigonal bipyramid in which Y, X and the ligand trans to X share the equatorial plane. A trans ligand can help in two ways. A strong $\sigma$ donor weakens the bond opposite to it in the starting complex. A $\pi$ acceptor, such as CO, draws away electron density from the crowded equatorial plane and lowers the energy of the transition state.

The effect decides which isomer forms. When ammonia replaces chloride in $\mathrm{[PtCl_4]^{2-}}$, the first product is $\mathrm{[PtCl_3(NH_3)]^-}$. Two of its chlorides are trans to each other and one is trans to ammonia. Chloride has the greater trans effect, so one of the mutually trans chlorides leaves next, and the product is *cis*-$\mathrm{[PtCl_2(NH_3)_2]}$. Starting instead from $\mathrm{[Pt(NH_3)_4]^{2+}}$ and chloride, the second ammonia to leave is the one trans to the first chloride, and the product is the *trans* isomer. The same formula is reached from two sides with two geometries.

## Common mistakes and limits

- **Calling an inert complex stable.** $\mathrm{[Co(NH_3)_6]^{3+}}$ survives in acid although its decomposition is favoured by equilibrium; it is only slow.
- **Deducing the mechanism from the overall equation, or from one order.** Several mechanisms share a rate law; the dependence on the nature of X and Y, and activation volumes, are needed too.
- **Trusting the sign of a crystal field value alone.** It is a correction to a barrier made mostly of metal-ligand bond energy, computed for a rigid geometry. A negative value does not mean that no barrier exists.
- **Confusing trans effect and trans influence.** The first concerns rates; the second is the lengthening of the opposite bond in the ground state.

## Connections

The rate laws apply the methods of [elementary reactions and mechanisms](../../physical-chemistry/chemical-kinetics/elementary-reactions-and-mechanisms.md), and the barriers those of [crystal field theory](crystal-field-theory.md). How far a substitution goes is the subject of *stability constants and the chelate effect*. Inert cobalt complexes made possible the study of *isomerism in complexes*, and the opening of a vacant site is the first event in many *organometallic reactions*.
