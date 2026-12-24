---
id: organic-chemistry/reaction-mechanisms/electrophilic-aromatic-substitution
title: "Electrophilic aromatic substitution"
summary: "Why benzene substitutes instead of adding, the arenium ion mechanism, and the effect of substituents on rate and position."
prerequisites: [organic-chemistry/structure-of-organic-molecules/aromaticity, organic-chemistry/reaction-mechanisms/carbocations-carbanions-and-radicals]
tags: [organic-chemistry, reaction-mechanisms, aromatic-substitution, arenium-ion, directing-effects]
aliases: ["Sostituzione elettrofila aromatica", "Orientamento nella sostituzione aromatica"]
references:
  - title: "Electrophilic aromatic directing groups"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Electrophilic_aromatic_directing_groups"
    license: "CC-BY-SA-4.0"
    note: "Relative nitration rates of the halobenzenes and isomer distributions for fluorobenzene, iodobenzene, toluene and tert-butylbenzene; halogens deactivate but direct ortho and para."
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Average bond energies of C-H, C-C, C=C, C-Br, H-Br and Br-Br used in the enthalpy estimates."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Benzene has a cloud of π electrons above and below its ring, so one expects it to react with species that lack electrons. It does, but in its own way. An alkene and bromine give an *addition* product, in which the double bond has disappeared. Benzene, helped by a catalyst, gives bromobenzene: one hydrogen has been *replaced*, and the ring is as aromatic as before. Reactions of this type,

$$
\mathrm{Ar{-}H + E^+ \rightarrow Ar{-}E + H^+},
$$

where $\mathrm{Ar}$ is the aromatic group and $\mathrm{E^+}$ an electrophile, are **electrophilic aromatic substitutions**. They are the main way to attach new groups to a benzene ring. Two questions run through the page: why substitution, and, if the ring already carries a group, where does the next one go?

## Why substitution and not addition

Compare the reaction enthalpies in the gas phase, estimated from average bond energies in $\mathrm{kJ/mol}$: $611$ for C=C, $345$ for C–C, $415$ for C–H, $275$ for C–Br, $190$ for Br–Br and $370$ for H–Br.

**Addition to an ordinary alkene.** A C=C bond becomes C–C, Br–Br breaks and two C–Br bonds form:

$$
\Delta H \approx (611 + 190) - (345 + 2\times275) = -94\unit{kJ/mol}.
$$

**Addition to benzene.** The bonds are the same, but the product is a cyclohexadiene, which is no longer aromatic. Most of the stabilisation of benzene, some $150\unit{kJ/mol}$, is lost. The sum is about $-94+150 = +56\unit{kJ/mol}$: unfavourable.

**Substitution.** The aromatic ring is present on both sides:

$$
\Delta H \approx (415 + 190) - (275 + 370) = -40\unit{kJ/mol}.
$$

These are rough estimates, uncertain by some tens of $\mathrm{kJ/mol}$, but the difference between the two paths is larger than that. Substitution wins because it gives the aromaticity back.

## The mechanism: the arenium ion

![Top: a pi pair of benzene attacks the electrophile E in a slow step. The arenium ion has one ring carbon bonded to both H and E and a positive charge drawn in turn on the two carbons next to it and on the one opposite. Loss of a proton in a fast step gives the substituted ring. Bottom: with a group G on the ring, ortho and para attack place one third of the charge on the carbon that carries G; meta attack does not.](../../../figures/organic-chemistry/reaction-mechanisms/arenium-ion-and-positions-of-attack.svg)

**Step 1, attack.** A π pair of the ring forms a bond with $\mathrm{E^+}$. The attacked carbon now has four σ bonds: it is $sp^3$ and has left the π system. Four π electrons remain, spread over five carbons. This cation is the **arenium ion** (also σ complex or Wheland intermediate).

**Step 2, loss of the proton.** A base present in the mixture, written B, takes the proton from the $sp^3$ carbon. The C–H pair returns to the ring, which is again aromatic.

The arenium ion is a true [intermediate](../../physical-chemistry/chemical-kinetics/elementary-reactions-and-mechanisms.md), with an energy minimum of its own. It is a stabilised carbocation, but it is not aromatic, and that makes step 1 difficult. The Hückel model gives an idea of the cost. The six electrons of benzene have the energy $6\alpha+8\beta$; the four of the five-carbon cation have $4\alpha+5.46\beta$. The two electrons that go into the new bond account for $2\alpha$, so the ring gives up $2.54|\beta|$ of π bonding, more than the $2|\beta|$ of an isolated double bond. The same model puts a charge of exactly $+1/3$ on each of the three carbons *ortho* and *para* to the point of attack, as the three resonance forms suggest.

**The rate law.** Let $k_1$ and $k_{-1}$ be the constants of step 1 forward and backward, and $k_2$ that of step 2. In the *steady-state approximation* applied to the arenium ion $\mathrm I$, formation equals consumption, $k_1[\mathrm{ArH}][\mathrm{E^+}] = (k_{-1}+k_2[\mathrm B])[\mathrm I]$, so

$$
v = k_2[\mathrm B][\mathrm I] = \frac{k_1k_2[\mathrm B]}{k_{-1}+k_2[\mathrm B]}\,[\mathrm{ArH}][\mathrm{E^+}] .
$$

When $k_2[\mathrm B]\gg k_{-1}$, this becomes $v = k_1[\mathrm{ArH}][\mathrm{E^+}]$: step 1 alone decides the rate, and breaking the C–H bond does not matter. A test is to replace hydrogen by deuterium, which forms a bond that breaks more slowly. In typical nitrations the rate hardly changes. In the opposite limit the rate depends on $k_2$, and such an isotope effect does appear; sulfonation, which is reversible, is an example.

## The electrophiles

Neutral $\mathrm{Br_2}$ or $\mathrm{HNO_3}$ is usually not reactive enough toward benzene. An acid generates a stronger electrophile.

| Reaction | Electrophile | Formed from | Group introduced |
|---|---|---|---|
| Nitration | $\mathrm{NO_2^+}$ | nitric acid and a stronger acid | $\mathrm{NO_2}$ |
| Halogenation | $\mathrm{Br_2}$ or $\mathrm{Cl_2}$ bound to a Lewis acid | halogen and $\mathrm{FeBr_3}$ or $\mathrm{FeCl_3}$ | $\mathrm{Br}$, $\mathrm{Cl}$ |
| Sulfonation | $\mathrm{SO_3}$, free or protonated | sulfuric acid | $\mathrm{SO_3H}$ |
| Friedel-Crafts alkylation | carbocation $\mathrm{R^+}$ or its complex | $\mathrm{RCl}$ and $\mathrm{AlCl_3}$ | $\mathrm{R}$ |
| Friedel-Crafts acylation | acylium ion $\mathrm{RCO^+}$ | $\mathrm{RCOCl}$ and $\mathrm{AlCl_3}$ | $\mathrm{COR}$ |

The two Friedel-Crafts reactions differ in an instructive way. In the alkylation the cation can rearrange, and the product, richer in electrons than benzene, tends to react again. The acylium ion does not normally rearrange, and the acyl group makes the ring less reactive, so the reaction stops after one substitution.

## How a substituent directs

By the [Hammond postulate](carbocations-carbanions-and-radicals.md) the transition state of the uphill step 1 resembles the arenium ion. What stabilises the ion speeds up the attack. The lower part of the figure then gives the rule. *Ortho* and *para* attack place a third of the charge on the carbon that carries the group G; *meta* attack leaves that carbon neutral. The effect of G, described on the page on [electronic effects](../structure-of-organic-molecules/electronic-effects-in-organic-molecules.md), is felt most strongly in the first two cases.

- **Donors with a lone pair** ($\mathrm{NH_2}$, $\mathrm{OH}$, $\mathrm{OCH_3}$). The pair forms a π bond with the positive carbon, and a fourth resonance form appears in which all heavy atoms have an octet. The ring is strongly **activated**, and substitution goes *ortho* and *para*.
- **Alkyl groups.** They stabilise the neighbouring charge by hyperconjugation: activated, *ortho* and *para*.
- **Acceptors** ($\mathrm{NO_2}$, $\mathrm{CHO}$, $\mathrm{CO_2R}$, $\mathrm{C{\equiv}N}$, $\mathrm{CF_3}$, $\mathrm{NR_3^+}$). They destabilise all three ions, and most of all those with the charge next to them. The ring is **deactivated**, and *meta* is the position that suffers least.
- **Halogens.** They withdraw through the σ bond, which slows every position, but their lone pairs still help the *ortho* and *para* ions. They are **deactivating and** ***ortho, para*** **directing**.

So *meta* direction is not an attraction of the *meta* position. All positions react more slowly than in benzene; *meta* is the least slowed.

## Partial rate factors: a worked example

Counting products mixes two things, the reactivity of a position and the number of such positions. The **partial rate factor** $f$ separates them: it is the rate at *one* position, divided by the rate at *one* position of benzene.

Let $r$ be the total rate of the substituted benzene relative to benzene, and $x_o$, $x_m$, $x_p$ the fractions of the three products. Benzene has six equivalent positions, each with $1/6$ of the rate. The substituted ring has two *ortho*, two *meta* and one *para* position. Hence

$$
f_o = \frac{r\,x_o/2}{1/6} = 3r\,x_o,\qquad f_m = 3r\,x_m,\qquad f_p = \frac{r\,x_p}{1/6} = 6r\,x_p .
$$

**Nitration of fluorobenzene.** Measured values are $r = 0.18$, with $13\%$ *ortho*, $0.6\%$ *meta* and $86\%$ *para* product. Then

$$
f_o = 3(0.18)(0.13) = 0.070,\quad f_m = 3(0.18)(0.006) = 0.0032,\quad f_p = 6(0.18)(0.86) = 0.93 .
$$

Fluorobenzene as a whole is about five times slower than benzene. Its *para* position, however, is almost as reactive as a position of benzene, while its *meta* position is some $300$ times less reactive. At *para*, donation nearly cancels withdrawal. At *meta* only withdrawal is left. At *ortho* the closeness of fluorine strengthens the inductive effect.

**Check.** Adding the positions must return the total: $(2f_o+2f_m+f_p)/6 = (0.140+0.006+0.929)/6 = 0.179$. This is $0.18$, apart from the $0.4\%$ missing from the rounded percentages. For benzene itself all factors are 1 and the formula gives $r=1$.

**Toluene.** Nitration gives $58\%$ *ortho*, $5\%$ *meta* and $37\%$ *para*. Per position these are $29$, $2.5$ and $37$: a *para* carbon is the most reactive, although *ortho* gives more product. The ratio $f_p/f_m = 14.8$ corresponds to a difference in activation Gibbs energy of $RT\ln14.8 = 6.7\unit{kJ/mol}$ if the temperature is taken as $298\unit{K}$. A modest energy decides the orientation almost completely.

**Bulk.** With the large *tert*-butyl group in place of methyl, the distribution is $16$, $11$ and $73\%$. The *ortho* share falls because the group blocks the neighbouring positions.

## Common mistakes and limits

- **Placing the charge on the $sp^3$ carbon.** The attacked carbon has four bonds and no charge. The charge is on the carbons *ortho* and *para* to it.
- **Equating activation with *ortho, para* direction.** Halogens are the counterexample.
- **Forgetting the medium.** Aniline is strongly activated, but in strong acid it is largely present as $\mathrm{C_6H_5NH_3^+}$, an acceptor without a free pair.
- **Friedel-Crafts on poor rings.** Rings with strong acceptors, such as nitrobenzene, normally do not react.
- **Expecting pure products.** The rules give the main positions, not exact percentages, which also depend on the electrophile, solvent and temperature. If the reaction is reversible, the final mixture reflects stability instead of rate.
- **Two groups on the ring.** Their effects combine roughly. In a conflict the stronger donor usually prevails.

## Connections

The page joins the stability of [aromatic rings](../structure-of-organic-molecules/aromaticity.md) with that of [carbocations](carbocations-carbanions-and-radicals.md). *Electrophilic addition to alkenes* begins with the same attack and ends differently. *Nucleophilic aromatic substitution* turns all the electronic rules round, *linear free-energy relationships* express the effect of substituents with numbers, and *heterocyclic compounds* apply the same reasoning to pyrrole and pyridine.
