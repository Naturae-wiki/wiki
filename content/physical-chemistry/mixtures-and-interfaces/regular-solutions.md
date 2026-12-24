---
id: physical-chemistry/mixtures-and-interfaces/regular-solutions
title: "Regular solutions"
summary: "A mean-field model of non-ideal mixtures with an enthalpy of mixing, which predicts activity coefficients and separation into two phases."
prerequisites: [thermodynamics/open-and-chemical-systems/solutions, thermodynamics/open-and-chemical-systems/entropy-of-mixing]
tags: [mixtures, activity-coefficients, mean-field, phase-separation, miscibility-gap]
aliases: [soluzioni regolari, modello di soluzione regolare, lacuna di miscibilità]
references:
  - title: "Regular solution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Regular_solution"
    license: "CC-BY-SA-4.0"
    note: "Definition (ideal entropy, non-zero enthalpy of mixing), Hildebrand 1927, pair energies, one-parameter Margules form, two minima and upper critical solution temperature."
  - title: "Azeotrope"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Azeotrope"
    license: "CC-BY-SA-4.0"
    note: "Composition and boiling point of the ethanol-water azeotrope used in the test of the model."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Some pairs of liquids mix in all proportions, some hardly mix, and some mix only when warm. The ideal solution cannot explain this: its entropy always favours mixing and nothing opposes it. A **regular solution** adds the simplest possible opponent, an enthalpy that depends on how much the molecules prefer their own kind. One parameter then accounts for activity coefficients, for the splitting into two layers, and for the temperature at which the layers merge.

The picture is a crowd of two sorts of people who stand at random, without choosing their neighbours, but who feel more or less comfortable according to who stands beside them. Randomness gives the entropy of an ideal mixture, comfort gives the enthalpy. The competition between the two is decided by temperature.

## Definition

A regular solution has the same [entropy of mixing](../../thermodynamics/open-and-chemical-systems/entropy-of-mixing.md) as an ideal solution, but a non-zero enthalpy of mixing. The name was introduced by Joel Hildebrand in the 1920s. In its simplest form, for one mole of mixture of A and B with mole fractions $x_\text{A}$ and $x_\text{B}=1-x_\text{A}$,

$$
\Delta_\text{mix}S=-R\,(x_\text{A}\ln x_\text{A}+x_\text{B}\ln x_\text{B}),\qquad
\Delta_\text{mix}H=\Omega\,x_\text{A}x_\text{B}
$$

The **interaction parameter** $\Omega$ is a molar energy, in $\mathrm{J/mol}$. If $\Omega>0$ mixing absorbs heat and unlike molecules are less well off together than apart; if $\Omega<0$ mixing releases heat. For $\Omega=0$ the solution is ideal. The Gibbs energy of mixing is conveniently written with the pure number $\beta=\Omega/RT$:

$$
\frac{\Delta_\text{mix}G}{RT}=x_\text{A}\ln x_\text{A}+x_\text{B}\ln x_\text{B}+\beta\,x_\text{A}x_\text{B}
$$

## Where the enthalpy comes from

Put $N$ molecules on the sites of a lattice in which each site has $Z$ neighbours, so there are $NZ/2$ pairs. Let $\varepsilon_\text{AA}$, $\varepsilon_\text{BB}$ and $\varepsilon_\text{AB}$ be the energies of a pair of neighbours, negative for attraction. Assume that the molecules are placed **at random**, whatever their energies: this is the mean-field step. Then a given pair is AA with probability $x_\text{A}^2$, BB with $x_\text{B}^2$, and mixed with $2x_\text{A}x_\text{B}$. The energy of the mixture is

$$
U=\frac{NZ}{2}\left(x_\text{A}^2\varepsilon_\text{AA}+x_\text{B}^2\varepsilon_\text{BB}+2x_\text{A}x_\text{B}\varepsilon_\text{AB}\right)
$$

Before mixing it was $U_0=\frac{NZ}{2}(x_\text{A}\varepsilon_\text{AA}+x_\text{B}\varepsilon_\text{BB})$. Since $x_\text{A}-x_\text{A}^2=x_\text{A}x_\text{B}$, and the same for B, the difference is

$$
U-U_0=NZ\,x_\text{A}x_\text{B}\left[\varepsilon_\text{AB}-\tfrac12(\varepsilon_\text{AA}+\varepsilon_\text{BB})\right]
$$

At constant volume of the lattice this is also the enthalpy of mixing. For one mole $N=N_\text{A}$, the Avogadro constant, and comparison gives

$$
\Omega=N_\text{A}Z\left[\varepsilon_\text{AB}-\tfrac12(\varepsilon_\text{AA}+\varepsilon_\text{BB})\right]
$$

What counts is not whether A and B attract each other, since they nearly always do. It is whether the mixed pair is better or worse than the *average* of the two like pairs. For dispersion forces between nonpolar molecules the mixed pair is usually slightly worse, so $\Omega$ is small and positive.

## Activity coefficients

The chemical potential of A is the derivative of the total Gibbs energy with respect to the amount $n_\text{A}$. The ideal part gives $\mu_\text{A}^*+RT\ln x_\text{A}$. The rest is the excess, $G^\text{E}=\Omega\,n_\text{A}n_\text{B}/(n_\text{A}+n_\text{B})$, and

$$
\frac{\partial G^\text{E}}{\partial n_\text{A}}
=\Omega\left[\frac{n_\text{B}}{n_\text{A}+n_\text{B}}-\frac{n_\text{A}n_\text{B}}{(n_\text{A}+n_\text{B})^2}\right]
=\Omega\,x_\text{B}(1-x_\text{A})=\Omega\,x_\text{B}^2
$$

By definition this equals $RT\ln\gamma_\text{A}$, so

$$
\ln\gamma_\text{A}=\beta\,x_\text{B}^2,\qquad \ln\gamma_\text{B}=\beta\,x_\text{A}^2
$$

The limits reproduce the laws of [dilute solutions](../../thermodynamics/open-and-chemical-systems/solutions.md). For nearly pure A, $x_\text{B}\to0$ and $\gamma_\text{A}\to1$: the solvent follows Raoult's law. For very dilute A, $\gamma_\text{A}\to e^{\beta}$, a constant: the solute follows Henry's law with $k_\text{H}=e^{\beta}p_\text{A}^*$. Positive $\Omega$ thus means a vapour pressure above the ideal one, and negative $\Omega$ one below it.

**Example.** Take $\Omega=5.0\unit{kJ/mol}$ at $350\unit{K}$. Then $\beta=5000/(8.314\times350)=1.72$. In an equimolar mixture $\gamma=e^{1.72/4}=1.54$ for both components. A trace of A in B has $\gamma_\text{A}=e^{1.72}=5.6$, so it escapes into the vapour $5.6$ times more readily than Raoult's law says.

## When the mixture splits

![Left: Gibbs energy of mixing over RT for four values of the parameter beta. The curve for 2.5 has two minima, marked and joined by their common tangent. Right: the region of two phases below the critical temperature; the solid line gives the compositions of the coexisting phases, and between it and the dashed line the uniform mixture is metastable.](../../../figures/physical-chemistry/mixtures-and-interfaces/regular-solution-gibbs-energy-and-miscibility-gap.svg)

The left panel shows how the curve changes with $\beta$. For small $\beta$ it is convex, with one minimum. For large $\beta$ the middle bulges upward and two minima appear. A mixture whose composition $x$ (of either component) lies between them can lower its Gibbs energy by dividing into two phases with the compositions of the two minima. The amounts follow from conservation of matter, by the lever rule. Mixing is still spontaneous even for $\beta=2.5$: $\Delta_\text{mix}G$ is negative at all compositions. A negative value is not enough for complete mixing; the curve must also have no bulge.

**The binodal.** In general two phases coexist where one straight line touches the curve at two points. Here the curve is symmetric about $x=\tfrac12$, so the common tangent is horizontal and the points are the minima. Setting the derivative to zero,

$$
\ln\frac{x}{1-x}+\beta\,(1-2x)=0
$$

The solutions, one on each side of $\tfrac12$, form the **binodal**, or coexistence line.

**The spinodal.** The second derivative is $1/x+1/(1-x)-2\beta$. Where it is negative, even the smallest fluctuation of composition lowers the Gibbs energy, and the mixture separates without any barrier. The limit is

$$
x\,(1-x)=\frac{1}{2\beta}
$$

Between binodal and spinodal the uniform mixture is **metastable**: it can last until a large enough droplet of the other phase forms.

**The critical point.** The product $x(1-x)$ is at most $\tfrac14$, so the spinodal exists only for $\beta\ge2$. With $\beta=\Omega/RT$ this defines the **upper critical solution temperature**

$$
T_\text{c}=\frac{\Omega}{2R}
$$

Above it the liquids mix in all proportions. Dimensions: $\mathrm{(J/mol)}/\mathrm{(J\,mol^{-1}\,K^{-1})}=\mathrm{K}$. If $\Omega<0$ the mixture never separates.

**Example.** With $\Omega=5.0\unit{kJ/mol}$ as before, $T_\text{c}=5000/(2\times8.314)=301\unit{K}$. At $270\unit{K}$, $\beta=2.23$, and the binodal equation gives $x=0.235$ and $0.765$. An overall mixture with $x=0.40$ then has a fraction $(0.40-0.235)/(0.765-0.235)=0.31$ in the phase richer in that component. The barrier-free region extends from $0.34$ to $0.66$.

**Poorly soluble substances.** If $\beta$ is large, $x$ is small and the binodal equation becomes $x\approx e^{-\beta}$. For $\beta=7$ this gives $9.1\times10^{-4}$, against $9.2\times10^{-4}$ from the full equation. Mutual solubility is never exactly zero, because the slope of the entropy of mixing is infinite at $x=0$.

## Test on a real mixture

*Azeotropes*, mixtures that boil without changing composition, offer a quick test, because liquid and vapour have equal compositions there and so $\gamma_i=p/p_i^*$. Ethanol and water form one at $78.2\unit{^\circ C}$ and $1\unit{atm}$ with a mole fraction of ethanol of $0.895$. The vapour pressures of the pure liquids at that temperature, calculated from Antoine equations, are about $100.8$ and $43.9\unit{kPa}$, so $\gamma_\text{ethanol}=1.005$ and $\gamma_\text{water}=2.31$. From water, $\beta=\ln2.31/0.895^2=1.04$. The model then predicts $\gamma_\text{ethanol}=e^{1.04\times0.105^2}=1.01$, as good as one can ask. It also gives $\beta<2$: the liquids mix completely, as they do.

The success is partly luck. The model requires the same limiting value $e^\beta$ for a trace of ethanol in water and for a trace of water in ethanol. The curve for this pair on the page *liquid-vapour diagrams and distillation* needed two different constants, $1.68$ and $0.95$, in place of one $\beta$. Small water molecules joined by hydrogen bonds and larger ethanol molecules do not mix at random on equal sites.

## Limits and common mistakes

- **Random mixing is an approximation.** If $\Omega>0$, molecules cluster with their own kind; if $\Omega<0$, unlike neighbours are favoured. The approximation is best when $|\Omega|/Z$ is small compared with $RT$.
- **The critical region is wrong in detail.** Near $T_\text{c}$ the model gives $|x-\tfrac12|\propto(T_\text{c}-T)^{1/2}$. Measured coexistence curves are flatter, with an exponent of about $0.33$, because fluctuations are neglected.
- **Some mixtures separate on heating.** They have a *lower* critical temperature, which a constant positive $\Omega$ cannot give. In practice $\Omega$ often depends on temperature and then contains an entropy as well.
- **"Unlike molecules repel each other."** Oil and water attract one another at contact. In this model liquids separate because the like attractions lost are worth more than the unlike ones gained. For oil in water, which is far from a regular solution, a loss of entropy of the water also counts, and near room temperature it is the main cause.
- **Confusing the minima with the general rule.** Coexisting phases are at the *common tangent*. They coincide with the minima only for a symmetric curve.
- **Different sizes.** For polymers in a solvent the entropy itself must be changed.

## Connections

The page builds on [solutions](../../thermodynamics/open-and-chemical-systems/solutions.md), where activity coefficients are introduced, and on the [entropy of mixing](../../thermodynamics/open-and-chemical-systems/entropy-of-mixing.md). It explains the azeotropes of *liquid-vapour diagrams* and the limited solubility in *solid-liquid phase diagrams*. The same mathematics appears in the *mean-field theory* of magnets, and, with a modified entropy, in the thermodynamics of *polymer solutions*.
