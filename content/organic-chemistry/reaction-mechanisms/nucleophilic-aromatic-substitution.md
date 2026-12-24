---
id: organic-chemistry/reaction-mechanisms/nucleophilic-aromatic-substitution
title: "Nucleophilic aromatic substitution"
summary: "Displacement of a leaving group from electron-poor rings by addition and elimination, and the benzyne route."
prerequisites: [organic-chemistry/reaction-mechanisms/electrophilic-aromatic-substitution, organic-chemistry/reaction-mechanisms/sn2-reaction]
tags: [organic-chemistry, reaction-mechanisms, aromatic-substitution, meisenheimer-complex, benzyne]
aliases: ["Sostituzione nucleofila aromatica", "Meccanismo di addizione-eliminazione aromatico", "Meccanismo del benzino"]
references:
  - title: "Nucleophilic aromatic substitution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nucleophilic_aromatic_substitution"
    license: "CC-BY-SA-4.0"
    note: "Addition-elimination, Meisenheimer complex, blocked backside attack, role of ortho and para nitro groups, leaving-group order F > Cl, Br > I, pyridines, concerted cases. Benzyne only named."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The carbon that holds chlorine in chlorobenzene is a poor target for a nucleophile. Hydroxide or an alkoxide, which displace chloride from many alkyl chlorides under mild conditions, leave chlorobenzene untouched under the same conditions. Put nitro groups in the right places, or use a very strong base, and the leaving group can be replaced after all. The overall change is the same as in an ordinary nucleophilic substitution,

$$
\mathrm{Ar{-}X + Nu^- \rightarrow Ar{-}Nu + X^-},
$$

with $\mathrm X$ the leaving group and $\mathrm{Nu^-}$ the nucleophile, but the mechanisms are different. This is **nucleophilic aromatic substitution**. Its two main routes differ in the order of events: *addition, then elimination* on electron-poor rings, and *elimination, then addition* through benzyne.

## Why the usual mechanisms fail

**SN2** requires the nucleophile to approach carbon from the side opposite to the leaving group, as explained on the page on the [SN2 reaction](sn2-reaction.md). For a ring carbon that side is the inside of the ring. The approach is blocked, and the inversion that should follow is impossible for a carbon held flat by its two ring neighbours.

**SN1** would need the leaving group to depart alone and leave an **aryl cation**. Its empty orbital is an $sp^2$ hybrid in the plane of the ring, perpendicular to the π system, so the π electrons cannot stabilise it. Such cations are very unfavourable. They play a role only with an exceptional leaving group, such as $\mathrm{N_2}$ in arenediazonium ions.

Moreover, the ring is covered by a cloud of negative charge, which repels a nucleophile. The reaction needs a way to receive an electron pair.

## Addition and elimination

![Top: a nucleophile adds to the fluorine-bearing carbon of 1-fluoro-4-nitrobenzene in a slow step. The Meisenheimer complex has fluorine and the nucleophile on the same carbon, with the negative charge drawn on the ring carbon that bears the nitro group or on the oxygens of that group. Fluoride leaves in a fast step. Bottom: chlorobenzene marked at the chlorine-bearing carbon loses hydrogen chloride to give benzyne, whose triple bond is attacked with equal probability at either end.](../../../figures/organic-chemistry/reaction-mechanisms/addition-elimination-and-benzyne-routes.svg)

**Step 1, addition.** The nucleophile attacks the carbon that carries X from above or below the ring, not from behind. The carbon becomes $sp^3$, with X and Nu both attached, and a π pair is pushed into the rest of the ring. The result is an anion, the **Meisenheimer complex**: six π electrons spread over five carbons, no longer aromatic.

**Step 2, elimination.** X leaves with its bonding pair, the ring recovers its six electrons over six carbons, and it is aromatic again.

This is the mirror image of [electrophilic aromatic substitution](electrophilic-aromatic-substitution.md). There the intermediate was a cation that welcomed donors. Here it is an anion that welcomes acceptors. In the simple Hückel model the five-carbon system has a non-bonding orbital with weight $1/3$ on each of three carbons, those *ortho* and *para* to the attacked one. It is empty in the arenium ion and holds two electrons here. The charges are therefore $-1/3$ in place of $+1/3$, at the same positions.

**Where must the acceptor be?** At one of these three carbons, *ortho* or *para* to the leaving group. A nitro group there takes the charge on to its two oxygens, as in the second form of the figure. A *meta* nitro group never has the charge next to it. It helps through its inductive effect alone, much less. So the group that directs electrophiles to *meta* activates *ortho* and *para* positions toward nucleophiles. There is no contradiction: a charge of opposite sign makes opposite demands. Two or three nitro groups act together, and other −M groups ($\mathrm{C{\equiv}N}$, $\mathrm{COR}$) work in the same way, less strongly.

The nitrogen of pyridine plays the same part from inside the ring. 2- and 4-chloropyridine are attacked much more easily than 3-chloropyridine, because only from C2 and C4 does the charge reach nitrogen.

## The rate law and the leaving group

Let $k_1$ and $k_{-1}$ be the rate constants of the addition and its reverse, $k_2$ that of the loss of $\mathrm{X^-}$. In the steady state the complex $\mathrm M$ is formed as fast as it is consumed:

$$
k_1[\mathrm{ArX}][\mathrm{Nu^-}] = (k_{-1}+k_2)[\mathrm M]
\quad\Rightarrow\quad
v = k_2[\mathrm M] = \frac{k_1k_2}{k_{-1}+k_2}\,[\mathrm{ArX}][\mathrm{Nu^-}] .
$$

The reaction is second order overall, as an SN2 reaction would be, so kinetics of this form does not distinguish the two. The fraction $k_2/(k_{-1}+k_2)$ is the probability that a complex goes forward instead of back.

- If $k_2\gg k_{-1}$, then $v\approx k_1[\mathrm{ArX}][\mathrm{Nu^-}]$: every addition leads to product, and the bond to X breaks *after* the slow step.
- If $k_2\ll k_{-1}$, then $v\approx (k_1/k_{-1})\,k_2[\mathrm{ArX}][\mathrm{Nu^-}]$: the departure of X matters.

**The evidence of fluorine.** In SN2 reactions fluoride is the worst leaving group of the halogens and iodide the best. In activated aromatic rings the usual order is

$$
\mathrm F > \mathrm{Cl} \approx \mathrm{Br} > \mathrm I .
$$

The bond to carbon that is hardest to break belongs to the fastest compound. The bond to X therefore does not break in the slow step. The slow step is the addition, and fluorine, very electronegative, speeds it up by making the carbon more positive and by stabilising the anion.

**With numbers.** Suppose that $k_2/k_{-1} = 9$ for one leaving group (a value chosen for illustration). A fraction $9/10$ of the additions succeeds, and the rate is $0.90\,k_1[\mathrm{ArX}][\mathrm{Nu^-}]$. If the bond to X broke ten times faster, the fraction would become $90/91 = 0.989$, and the rate would rise by only $10\%$. If the addition were ten times faster, the rate would be ten times larger. Improving the leaving ability hardly helps when that step is already fast.

## The benzyne route

Without an acceptor group the Meisenheimer complex is too high in energy. A very strong base, such as the amide ion $\mathrm{NH_2^-}$, opens another path. It removes a proton *ortho* to the halogen, the halide leaves, and a neutral molecule with formula $\mathrm{C_6H_4}$ remains: **benzyne**.

Benzyne is drawn with a triple bond, but this is no ordinary alkyne. The additional bond is formed by the side-on overlap of two $sp^2$ orbitals in the plane of the ring. They point away from each other and overlap badly. The six π electrons above and below the ring are not involved, and the ring remains aromatic. The weak in-plane bond is broken easily: the nucleophile adds to one of its ends, and the carbanion at the other end takes a proton. Benzyne lives only as a short-lived intermediate.

**The proof is in the positions.** In the addition-elimination route the nucleophile takes exactly the place of X. From benzyne it can enter at either end of the triple bond.

*Labelling.* Mark the carbon that bears chlorine with $\mathrm{^{14}C}$. The two ends of benzyne are equivalent, apart from a tiny isotope effect, so half of the product should have the nucleophile on the marked carbon and half on its neighbour. If only a fraction $b$ of the molecules reacted through benzyne and the rest by direct replacement, the share found on the marked carbon would be

$$
y = (1-b)+\tfrac12 b = 1-\tfrac12 b \quad\Rightarrow\quad b = 2(1-y) .
$$

The limits are right: $y=1$ gives $b=0$, and $y=0.50$ gives $b=1$. An observed share of $0.60$ would mean $b=0.80$. Labelling experiments of this kind on halobenzenes with amide ion gave a share close to one half, and established the mechanism.

*Substituents as labels.* A methyl group does the same without radioactivity. Number the ring from the methyl carbon.

- **4-Chlorotoluene**: the hydrogens next to chlorine are on C3 and C5, equivalent by symmetry. The triple bond is C3–C4, and the products are 3- and 4-methylaniline.
- **2-Chlorotoluene**: only C3 has a hydrogen, since C1 carries the methyl group. The triple bond is C2–C3, and the products are 2- and 3-methylaniline.
- **3-Chlorotoluene**: hydrogens on C2 and C4. Two different arynes form, C2–C3 and C3–C4, and three products are possible: 2-, 3- and 4-methylaniline.
- **2-Chloro-1,3-dimethylbenzene**: both neighbours of the C–Cl carbon carry methyl groups. No benzyne can form, and this route is closed.

The last case is a strong check of the mechanism.

## Telling the routes apart

| | Addition-elimination | Benzyne |
|---|---|---|
| Ring | acceptors *ortho* or *para* to X | no acceptor needed |
| Reagent | many nucleophiles: alkoxides, amines, thiolates | very strong base |
| Needs H next to X | no | yes |
| Position of Nu | that of X | that of X or the next one |
| Intermediate | anion, sometimes stable enough to isolate | neutral, very reactive |

## Common mistakes and limits

- **Drawing an SN2 attack on a ring carbon.** The nucleophile adds to the π system, perpendicular to the ring.
- **Transferring the leaving-group order of SN2.** Fluoride is good here because the departure is not the slow step. With some nucleophiles, notably amines, or in some solvents, the second step can become slow, and the order changes.
- **Putting the acceptor in *meta* position.** The charge does not reach it.
- **Counting the "triple bond" of benzyne among the aromatic electrons.** Its extra pair lies in the plane.
- **Assuming that a complex must exist.** The two-step scheme is the standard model. For weakly activated rings, recent studies find cases in which addition and departure happen in one concerted step, and the Meisenheimer structure is a transition state and not an intermediate.
- **Including every replacement on a ring.** Metal-catalysed substitutions of aryl halides and several reactions of diazonium ions follow other mechanisms.

## Connections

The page reverses the logic of [electrophilic aromatic substitution](electrophilic-aromatic-substitution.md) and shows why the [SN2 mechanism](sn2-reaction.md) does not extend to rings. The role of acceptors comes from [inductive and resonance effects](../structure-of-organic-molecules/electronic-effects-in-organic-molecules.md). *Heterocyclic compounds* describes the electron-poor ring of pyridine, *linear free-energy relationships* shows how to detect the negative charge of a transition state from rates, *nucleophilic acyl substitution* is another case of addition followed by elimination, and *cross-coupling reactions* offer a way to replace halides on rings that are not activated.
