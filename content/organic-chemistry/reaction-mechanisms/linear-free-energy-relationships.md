---
id: organic-chemistry/reaction-mechanisms/linear-free-energy-relationships
title: "Linear free-energy relationships"
summary: "The Hammett equation, substituent and reaction constants, and what the slope of a Hammett plot says about a transition state."
prerequisites: [organic-chemistry/reaction-mechanisms/electrophilic-aromatic-substitution, organic-chemistry/structure-of-organic-molecules/acidity-of-organic-compounds]
tags: [organic-chemistry, reaction-mechanisms, hammett-equation, substituent-effects, transition-state]
aliases: ["Relazioni lineari di energia libera", "Equazione di Hammett", "Costanti dei sostituenti"]
references:
  - title: "Hammett equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hammett_equation"
    license: "CC-BY-SA-4.0"
    note: "Definition and reference reaction, all substituent and reaction constants used in the text and the figure, meaning of the slope, causes of curved plots."
  - title: "Amine"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Amine"
    license: "CC-BY-SA-4.0"
    note: "Acid exponents of the five protonated anilines plotted in the figure."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
"A nitro group withdraws electrons" is a useful sentence, but it does not say how much. Is a nitro group stronger than a chlorine by a little or by a lot? Does the answer change from one reaction to another? In the 1930s Louis Hammett found that a single number for each substituent, and a single number for each reaction, reproduce a large number of rate and equilibrium constants of substituted benzene derivatives. The number that belongs to the reaction has a second use. It tells whether charge builds up or disappears at the reacting site, and so it gives a view of the [transition state](../../physical-chemistry/chemical-kinetics/transition-state-theory.md), which cannot be isolated.

## The Hammett equation

Take a benzene ring with a reacting group and, in *meta* or *para* position to it, a substituent X. Let $K_\mathrm X$ and $K_\mathrm H$ be the equilibrium constants of a reaction with the substituent and with hydrogen in its place, in the same solvent at the same temperature. For rates use the constants $k_\mathrm X$ and $k_\mathrm H$. Then

$$
\log_{10}\frac{K_\mathrm X}{K_\mathrm H} = \rho\,\sigma
\qquad\text{or}\qquad
\log_{10}\frac{k_\mathrm X}{k_\mathrm H} = \rho\,\sigma .
$$

- $\sigma$ (sigma) is the **substituent constant**. It depends on X and on its position, $\sigma_m$ or $\sigma_p$, but not on the reaction.
- $\rho$ (rho) is the **reaction constant**. It depends on the reaction, solvent and temperature, but not on X.

Both are pure numbers. A reference is needed to fix the scale. It is the dissociation of benzoic acids in water at $25\unit{^\circ C}$, for which $\rho = 1$ by definition. Hence

$$
\sigma = \log_{10}\frac{K_\mathrm X}{K_\mathrm H} = \mathrm pK_\mathrm a(\mathrm H) - \mathrm pK_\mathrm a(\mathrm X)
\qquad\text{(benzoic acids)} .
$$

A positive $\sigma$ means that X makes benzoic acid stronger, so it withdraws electrons. A negative $\sigma$ means that X donates. For hydrogen $\sigma=0$.

## Reading the substituent constants

| Substituent | $\sigma_m$ | $\sigma_p$ |
|---|---|---|
| $\mathrm{NH_2}$ | $-0.16$ | $-0.66$ |
| $\mathrm{OCH_3}$ | $+0.12$ | $-0.27$ |
| $\mathrm{CH_3}$ | $-0.07$ | $-0.17$ |
| $\mathrm H$ | $0$ | $0$ |
| $\mathrm{Cl}$ | $+0.37$ | $+0.23$ |
| $\mathrm{CF_3}$ | $+0.43$ | $+0.54$ |
| $\mathrm{NO_2}$ | $+0.71$ | $+0.78$ |

The [inductive and resonance effects](../structure-of-organic-molecules/electronic-effects-in-organic-molecules.md) are visible here as numbers. From the *meta* position resonance does not reach the carbon that bears the reacting group, and mostly induction remains. From *para* both act. Methoxy is the clearest case. In *meta* it withdraws, because oxygen is electronegative. In *para* it donates, because its lone pair is conjugated with the ring. The two values have opposite signs, and the sentence "methoxy is a donor" is incomplete without the position.

*Ortho* substituents are left out. They are so close to the reacting group that their bulk and direct contacts matter, and no single number describes them.

## Why "free energy" and why "linear"

An equilibrium constant is linked to the standard Gibbs energy by $\Delta G^\circ = -RT\ln K$, so

$$
\log_{10}\frac{K_\mathrm X}{K_\mathrm H} = -\frac{\Delta G^\circ_\mathrm X-\Delta G^\circ_\mathrm H}{2.303\,RT} = -\frac{\delta\Delta G^\circ}{2.303\,RT} ,
$$

where $R$ is the gas constant, $T$ the absolute temperature, and $\delta$ marks the change caused by the substituent. By transition state theory a rate constant obeys the same relation with the activation Gibbs energy $\Delta G^\ddagger$, because the factor in front of the exponential cancels in the ratio. The Hammett equation therefore says

$$
\delta\Delta G^\ddagger = -2.303\,RT\,\rho\,\sigma
\qquad\text{and, for the reference,}\qquad
\delta\Delta G^\circ_\text{ref} = -2.303\,RT\,\sigma .
$$

If both reactions are taken at the same temperature, eliminating $\sigma$ gives

$$
\delta\Delta G^\ddagger = \rho\;\delta\Delta G^\circ_\text{ref} .
$$

The effects of substituents on the energy of one reaction are *proportional* to their effects on another. This is the content of a **linear free-energy relationship**, and $\rho$ is the factor of proportionality. It does not follow from the laws of thermodynamics. It is an empirical regularity, which holds when the substituent acts in the same way in both reactions, namely through electric charge, and fails when something else interferes.

At $298\unit{K}$, $2.303\,RT = 5.71\unit{kJ/mol}$. A *para* nitro group lowers the Gibbs energy of dissociation of benzoic acid by $5.71\times0.778 = 4.4\unit{kJ/mol}$. These are small energies, but they appear in an exponent.

## What the reaction constant says

- **$\rho>0$**: acceptors favour the reaction. Negative charge builds up, or positive charge disappears, near the ring on going to the products or to the transition state.
- **$\rho<0$**: donors favour the reaction. Positive charge builds up, or negative charge disappears.
- **$|\rho|$ large**: the change of charge is large, close to the ring, or well conjugated with it.
- **$\rho\approx0$**: little change of charge, or a reacting site far away.

Some measured values:

| Reaction | $\rho$ |
|---|---|
| Dissociation of benzoic acids, water, $25\unit{^\circ C}$ | $1$ (definition) |
| Dissociation of phenols, water | $+2.01$ |
| Alkaline hydrolysis of ethyl benzoates, water-ethanol, $30\unit{^\circ C}$ | $+2.50$ |
| Alkaline hydrolysis of cinnamic esters, water-ethanol | $+1.27$ |
| Hydrolysis of benzyl chlorides, water-acetone, $69.8\unit{^\circ C}$ | $-1.88$ |

Phenols are more sensitive than benzoic acids, because the negative oxygen of a phenoxide is attached directly to the ring. The two ester hydrolyses proceed by the same mechanism, but in cinnamic esters a $\mathrm{CH{=}CH}$ unit separates the reacting carbon from the ring, and the sensitivity falls to about half.

**Worked example.** How does a *para* nitro group affect the alkaline hydrolysis of ethyl benzoate, and how does a *para* methoxy group?

$$
\frac{k_{\mathrm{NO_2}}}{k_\mathrm H} = 10^{\,2.498\times0.778} = 88,
\qquad
\frac{k_{\mathrm{OCH_3}}}{k_\mathrm H} = 10^{\,2.498\times(-0.268)} = 0.21 .
$$

The nitro ester reacts about $410$ times faster than the methoxy ester. The positive $\rho$ fits the mechanism: hydroxide adds to the carbonyl carbon, and the transition state carries negative charge near the ring.

For the hydrolysis of benzyl chlorides the same groups work in reverse. The factor for nitro is $10^{-1.875\times0.778} = 0.035$, and for methoxy $10^{+0.50} = 3.2$. The negative $\rho$ points to positive charge on the carbon next to the ring: the chloride departs ahead of the arrival of water.

## A plot with a message: anilinium ions

To find $\rho$, plot the logarithm against $\sigma$ and read the slope. Take the dissociation

$$
\mathrm{X{-}C_6H_4{-}NH_3^+ \rightleftharpoons X{-}C_6H_4{-}NH_2 + H^+}
$$

in water, with measured $\mathrm pK_\mathrm a$ of $4.62$ (H), $5.36$ (4-methoxy), $2.75$ (4-trifluoromethyl), $2.46$ (3-nitro) and $1.00$ (4-nitro).

![Hammett plot of five anilinium ions. The points for 4-methoxy, hydrogen, 4-trifluoromethyl and 3-nitro lie close to a straight line of slope 3.1, much steeper than the dashed reference line of slope 1 for benzoic acids. The point for 4-nitro lies well above the line; it would fall on it if its substituent constant were about 1.15 instead of 0.78.](../../../figures/organic-chemistry/reaction-mechanisms/hammett-plot-of-anilinium-ions.svg)

A least-squares line through the first four points has the slope $\rho = 3.1$. The sensitivity is three times that of benzoic acid. The charge disappears from a nitrogen attached directly to the ring, and the lone pair it leaves behind is conjugated with the ring.

The 4-nitro compound does not fit. For $\sigma_p = 0.778$ the line predicts a $\mathrm pK_\mathrm a$ of $2.15$, but the measured value is $1.00$: the ion is $14$ times more acidic than expected. The reason is a new interaction. In 4-nitroaniline the lone pair of $\mathrm{NH_2}$ can pass through the ring on to the oxygens of the nitro group. This **through-conjugation** stabilises the neutral base. It does not exist in benzoate, where the charged oxygens are not conjugated with the ring in this way, so $\sigma_p$ does not contain it. The nitro group at position 3 cannot take part, and it behaves normally.

To describe such cases a second set of constants is used, written $\sigma^-$. From the plot, 4-nitro needs $\sigma^-\approx1.15$ here. In the opposite case, *para* donors facing a strong positive charge next to the ring, as in the arenium ions of [electrophilic aromatic substitution](electrophilic-aromatic-substitution.md), one uses a set called $\sigma^+$. The question "which set gives the better line?" is itself a test of the mechanism.

## Curved plots

Some plots bend, and the direction of the bend is informative.

**Two parallel paths.** If a compound can react by two mechanisms, the constants add, $k = k_1+k_2$, and the faster one dominates. If one has $\rho<0$ and the other $\rho>0$, the logarithm first falls and then rises with $\sigma$: the curve opens *upward*. This signals a **change of mechanism**.

**Two steps in sequence.** If two consecutive steps can each limit the rate, then approximately $1/k = 1/k_1+1/k_2$, and the slower one dominates. The plot follows the lower of two lines and opens *downward*. This signals a **change of the rate-determining step**.

## Checks

For $\mathrm X=\mathrm H$ both sides of the equation are zero. Since $\rho$ and $\sigma$ are pure numbers and the left side is a logarithm of a ratio, the dimensions are consistent. The equation also contains a hidden prediction. For any two reactions of the series, plotting the logarithms of one against those of the other must give a line, with slope $\rho_1/\rho_2$.

## Common mistakes and limits

- **Confusing the signs.** The sign of $\sigma$ describes the substituent, that of $\rho$ the reaction. A donor ($\sigma<0$) accelerates a reaction with $\rho<0$.
- **Reading $\rho$ as a charge.** Its size depends also on distance, solvent and temperature. Compare it with known reactions of the same kind.
- **Mixing conditions.** All points of a plot must share solvent and temperature.
- **Trusting two or three points.** A line needs a wide range of $\sigma$, and the exceptions carry the information.
- **Using it for** ***ortho*** **groups or aliphatic chains.** Other relations of the same family separate polar from steric effects, or replace substituents by the strength of a catalyst or the ionising power of a solvent.

## Connections

The page turns the qualitative rules of [inductive and resonance effects](../structure-of-organic-molecules/electronic-effects-in-organic-molecules.md) into numbers and takes as its reference the [acidity](../structure-of-organic-molecules/acidity-of-organic-compounds.md) of benzoic acids. It is a standard test for mechanisms: *nucleophilic aromatic substitution* has positive reaction constants, while electrophilic substitution has negative ones. *Nucleophilic acyl substitution* discusses the ester hydrolysis of the example.
