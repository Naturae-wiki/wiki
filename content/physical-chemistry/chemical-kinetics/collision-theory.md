---
id: physical-chemistry/chemical-kinetics/collision-theory
title: "Collision theory of reaction rates"
summary: "Bimolecular gas reactions as sufficiently energetic collisions with a suitable orientation, and the rate constant that follows from the kinetic theory of gases."
prerequisites: [physical-chemistry/chemical-kinetics/arrhenius-equation, physical-chemistry/chemical-kinetics/elementary-reactions-and-mechanisms, thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds]
tags: [chemical-kinetics, collision-theory, kinetic-theory, activation-energy, steric-factor]
aliases: [teoria delle collisioni, teoria degli urti, fattore sterico]
references:
  - title: "Collision theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Collision_theory"
    license: "CC-BY-SA-4.0"
    note: "Trautz 1916 and Lewis 1918, collision frequency and its symbols, measured A for H2 + C2H4, steric factor above 1 for K + Br2, limits in solution."
  - title: "Chemistry 2e, Collision Theory"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68793/index.cnxml"
    license: "CC-BY-4.0"
    note: "Conditions for a reactive collision; rate constants of 2HI = H2 + I2 at five temperatures (555 to 781 K), fitted here to obtain Ea and A."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Two molecules in a gas can react only if they meet. In a gas at ordinary pressure they meet all the time: each molecule is hit billions of times a second. If every collision led to reaction, gas mixtures would be used up in nanoseconds. Most reactions are far slower, so almost all collisions must be ineffective.

Collision theory, proposed independently by Max Trautz (1916) and William Lewis (1918), explains why with a simple picture. Molecules are hard spheres that react when they collide *hard enough*, and, as a correction, *the right way round*. The rate is then a product of three factors: how often molecules collide, what fraction of collisions has enough energy, and what fraction has a suitable orientation. The first two can be calculated from the kinetic theory of gases, with no kinetic measurement except the energy threshold.

## How often molecules collide

Consider the elementary reaction $\mathrm{A + B \rightarrow products}$ between spheres of radii $r_\mathrm{A}$ and $r_\mathrm{B}$, in metres. Their centres cannot come closer than $d = r_\mathrm{A}+r_\mathrm{B}$. Seen from a molecule of $\mathrm{B}$, a molecule of $\mathrm{A}$ collides if its line of approach passes within $d$ of the centre of $\mathrm{B}$, that is, if it crosses a disc of area

$$
\sigma = \pi d^2
$$

called the **collision cross-section**, in $\mathrm{m^2}$. If the relative speed is $v_\text{rel}$, the disc sweeps a volume $\sigma v_\text{rel}$ per unit time. With $n_\mathrm{A}$ and $n_\mathrm{B}$ molecules per cubic metre, the number of A–B collisions per unit volume and time is

$$
Z_\mathrm{AB} = \sigma\,\bar v_\text{rel}\,n_\mathrm{A}n_\mathrm{B}, \qquad \bar v_\text{rel} = \sqrt{\frac{8k_\text{B}T}{\pi\mu}}, \qquad \mu = \frac{m_\mathrm{A}m_\mathrm{B}}{m_\mathrm{A}+m_\mathrm{B}}
$$

The mean relative speed has the form of the mean speed in the [Maxwell distribution](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md), with the **reduced mass** $\mu$ in place of the molecular mass. The reason is that each component of the relative velocity $\vec v_\mathrm{A}-\vec v_\mathrm{B}$ is a difference of two independent Gaussian variables, so its variance is the sum $k_\text{B}T/m_\mathrm{A}+k_\text{B}T/m_\mathrm{B} = k_\text{B}T/\mu$.

For collisions between molecules of one kind, $n_\mathrm{A}n_\mathrm{B}$ is replaced by $\tfrac12n^2$, because otherwise each pair would be counted twice.

## How much energy counts

Suppose a pair reacts if its energy of collision exceeds a threshold $\varepsilon_0$. Which energy? A grazing collision between fast molecules barely disturbs either. In the usual version of the model only the motion **along the line of centres** at the moment of contact counts.

Let $b$ be the impact parameter, the distance between the line of approach and the centre of $\mathrm{B}$ (left panel of the figure). At contact, the velocity makes with the line of centres an angle whose sine is $b/d$, so the part of the kinetic energy $\varepsilon = \tfrac12\mu v_\text{rel}^2$ along that line is $\varepsilon(1-b^2/d^2)$. Reaction requires

$$
\varepsilon\left(1-\frac{b^2}{d^2}\right) \ge \varepsilon_0 \quad\Rightarrow\quad b^2 \le d^2\left(1-\frac{\varepsilon_0}{\varepsilon}\right)
$$

The target for reaction is a disc of this smaller radius. Its area is the **reactive cross-section**

$$
\sigma_\text{r}(\varepsilon) = \sigma\left(1-\frac{\varepsilon_0}{\varepsilon}\right) \quad (\varepsilon > \varepsilon_0), \qquad \sigma_\text{r} = 0 \quad (\varepsilon \le \varepsilon_0)
$$

Now average over the pairs that collide. The Maxwell distribution gives a factor $v_\text{rel}^2e^{-\varepsilon/k_\text{B}T}\,\dd v_\text{rel}$, and fast pairs collide more often in proportion to $v_\text{rel}$. Since $\dd\varepsilon = \mu v_\text{rel}\,\dd v_\text{rel}$, the product $v_\text{rel}^3\,\dd v_\text{rel}$ is proportional to $\varepsilon\,\dd\varepsilon$. The normalised energy distribution *of colliding pairs* is therefore

$$
P(\varepsilon)\,\dd\varepsilon = \frac{\varepsilon}{(k_\text{B}T)^2}\,e^{-\varepsilon/k_\text{B}T}\,\dd\varepsilon
$$

The fraction of collisions that are energetic enough is

$$
\int_{\varepsilon_0}^\infty\left(1-\frac{\varepsilon_0}{\varepsilon}\right)P(\varepsilon)\,\dd\varepsilon = \int_{\varepsilon_0}^\infty\frac{\varepsilon-\varepsilon_0}{(k_\text{B}T)^2}\,e^{-\varepsilon/k_\text{B}T}\,\dd\varepsilon = e^{-\varepsilon_0/k_\text{B}T}
$$

The last step uses the substitution $x = (\varepsilon-\varepsilon_0)/k_\text{B}T$ and $\int_0^\infty xe^{-x}\,\dd x = 1$. A bare Boltzmann factor comes out, with nothing in front.

![Left: a sphere A meets a sphere B with impact parameter b; the dashed circle of radius d is the collision cross-section, and the line joining the centres is the direction in which A pushes on B. Right: distribution of the relative kinetic energy of colliding pairs; the shaded area is the part with enough energy along the line of centres when the threshold is three times the thermal energy, 5.0 per cent of the total.](../../../figures/physical-chemistry/chemical-kinetics/collision-geometry-and-energy-threshold.svg)

## The rate constant

The number of reactive collisions per unit volume and time is $Z_\mathrm{AB}e^{-\varepsilon_0/k_\text{B}T}$. To obtain a molar rate constant, put $n = N_\text{A}[\,\cdot\,]$, divide by the Avogadro constant $N_\text{A}$, and write $E_0 = N_\text{A}\varepsilon_0$ for the threshold per mole:

$$
k = P\,N_\text{A}\,\sigma\sqrt{\frac{8k_\text{B}T}{\pi\mu}}\;e^{-E_0/RT}
$$

The factor $P$ is the **steric factor**, a dimensionless number inserted by hand to account for orientation. Units: $\mathrm{mol^{-1}\cdot m^2\cdot m/s = m^3\,mol^{-1}\,s^{-1}}$, which is multiplied by $1000$ to give $\mathrm{L\,mol^{-1}\,s^{-1}}$. For identical molecules there is an extra factor $\tfrac12$, if the rate counts reaction events.

**Comparison with Arrhenius.** The *measured* activation energy is defined from the slope of $\ln k$, as $E_a = RT^2\,\dd\ln k/\dd T$ (see the [Arrhenius equation](arrhenius-equation.md)). Here $\ln k = \text{const}+\tfrac12\ln T-E_0/RT$, so

$$
E_a = E_0+\tfrac12RT, \qquad A = P\,N_\text{A}\,\sigma\,\bar v_\text{rel}\,e^{1/2}
$$

The threshold and the activation energy are not quite equal, but the difference is only $2.9\unit{kJ/mol}$ at $700\unit{K}$. The factor $\sqrt T$ is hidden by the exponential: from $700$ to $710\unit{K}$, with $E_0 = 182\unit{kJ/mol}$, the exponential grows by $55\%$ and the square root by $0.7\%$. It is this exponential, not a larger number of collisions, that makes reactions speed up on heating.

## Worked example: hydrogen iodide

Take $\mathrm{2HI \rightarrow H_2 + I_2}$ at $700\unit{K}$, treated as a single bimolecular step. A straight-line fit of $\ln k$ against $1/T$ to five published rate constants between $555$ and $781\unit{K}$ gives $E_a = 185\unit{kJ/mol}$ and $A = 8.8\times10^{10}\unit{L\,mol^{-1}\,s^{-1}}$.

1. **Cross-section.** We assume $d = 0.40\unit{nm}$, twice the van der Waals radius of iodine: $\sigma = \pi d^2 = 5.0\times10^{-19}\unit{m^2}$.
2. **Relative speed.** $\mu = \tfrac12\times127.9 = 64.0\unit{u}$, so $\bar v_\text{rel} = 481\unit{m/s}$.
3. **Collisions.** At $1\unit{bar}$, $n = p/k_\text{B}T = 1.03\times10^{25}\unit{m^{-3}}$, and each molecule has $\sigma\bar v_\text{rel}n = 2.5\times10^9$ collisions per second.
4. **Energy.** $E_0 = 185.3-2.9 = 182.4\unit{kJ/mol}$, and $e^{-E_0/RT} = 2.5\times10^{-14}$.
5. **Rate constant with $P = 1$.** $k = \tfrac12\times1000\times N_\text{A}\sigma\bar v_\text{rel}\,e^{-E_0/RT} = 1.8\times10^{-3}\unit{L\,mol^{-1}\,s^{-1}}$.

The measured value at $700\unit{K}$ is $1.2\times10^{-3}$ in the same units. The calculation is within a factor of two, although the diameter is a guess. Comparing the pre-exponential factors, $8.8\times10^{10}$ measured against $1.2\times10^{11}$ calculated, gives $P\approx0.7$. The agreement says nothing about the threshold, which was taken from the experiment.

Steps 3 and 4 show the scale of things: a molecule makes a few billion collisions a second, but energetic enough ones come only about once in $4.5$ hours.

## When the steric factor is far from one

For $\mathrm{H_2 + C_2H_4 \rightarrow C_2H_6}$ the reported pre-exponential factor is $1.24\times10^6\unit{L\,mol^{-1}\,s^{-1}}$. With $d = 0.35\unit{nm}$, $\mu = 1.88\unit{u}$ and $T = 600\unit{K}$ the formula gives $1.0\times10^{12}$, so $P\approx1\times10^{-6}$. Orientation in the everyday sense hardly explains one in a million. Two molecules must reach a precise common arrangement in which two bonds form while others break, and hard spheres have no structure to describe this.

The factor can also exceed one. Potassium atoms and bromine react faster than hard spheres collide, with $P$ above $4$. An electron jumps from the metal atom to the halogen molecule while they are still well apart, and the attraction between the ions pulls them together. This is called the **harpoon mechanism**: the effective target is larger than the molecules.

So $P$ is not predicted; it is a measure of what the model leaves out.

## Common mistakes

- **Taking "enough energy" to mean the energy of one molecule.** The energy that counts is that of the relative motion of the pair. Two fast molecules moving side by side do not react.
- **Saying that heating works mainly by making collisions more frequent.** See the numbers above.
- **Applying the formula to an overall equation.** It describes an elementary bimolecular step.
- **Using gas collision rates in solution without thought.** There the solvent keeps neighbours together for many collisions, and the fastest reactions are limited by diffusion.

## Connections

The model gives a molecular meaning to the two parameters of the [Arrhenius equation](arrhenius-equation.md) and uses the same cross-section as the [mean free path](../../thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md). Its weak point, the steric factor, is what *transition state theory* replaces with an entropy of activation. Reactions in solution and reactions of single molecules need further ideas, treated in *diffusion-controlled reactions* and *unimolecular reactions*.
