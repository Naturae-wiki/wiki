---
id: general-chemistry/chemical-reactions/redox-reactions
title: "Oxidation-reduction reactions"
summary: "Reactions as transfers of electrons, oxidising and reducing agents, and balancing by half-reactions in acidic and basic solution."
prerequisites: [general-chemistry/chemical-reactions/oxidation-numbers, general-chemistry/chemical-reactions/chemical-equations, general-chemistry/chemical-reactions/electrolytes-in-solution]
tags: [general-chemistry, redox, half-reactions, oxidising-agents, balancing-equations]
aliases: [reazioni di ossidoriduzione, reazioni redox, metodo delle semireazioni]
references:
  - title: "Chemistry 2e, Review of Redox Chemistry"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68821/index.cnxml"
    license: "CC-BY-4.0"
    note: "Steps of the half-reaction method in acidic solution and conversion to basic solution with hydroxide ions."
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "Half-reactions of permanganate in acid and in base, and of dichromate, hydrogen peroxide, iron(III), zinc and copper(II)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Leave a strip of zinc in a blue solution of copper(II) sulfate. The strip becomes coated with reddish copper, the blue fades, and zinc ions appear in the solution. Sulfate does nothing; it is a spectator. What has happened is

$$
\mathrm{Zn(s) + Cu^{2+}(aq) \rightarrow Zn^{2+}(aq) + Cu(s)}
$$

Two electrons have moved from each zinc atom to a copper ion. That is the core of every **oxidation-reduction reaction**, or redox reaction: one partner gives up electrons and another takes them. Rusting, combustion, respiration and batteries all belong here.

The picture to keep in mind is a payment. Somebody must pay and somebody must receive, and the two sums are equal. This equality is what makes complicated redox equations easy to balance.

## Definitions

- **Oxidation** is a loss of electrons, shown by a rise in [oxidation number](oxidation-numbers.md).
- **Reduction** is a gain of electrons, shown by a fall in oxidation number.
- The **reducing agent** (reductant) supplies electrons and is itself oxidised: zinc, above.
- The **oxidising agent** (oxidant) takes electrons and is itself reduced: $\mathrm{Cu^{2+}}$.

The agent is the whole species, although a particular atom in it changes its number. In permanganate, $\mathrm{MnO_4^-}$, the oxidising agent is the ion and the atom reduced is manganese.

Each half of the process can be written on its own, with the electrons shown as $\mathrm{e^-}$:

$$
\mathrm{Zn \rightarrow Zn^{2+} + 2\,e^-} \qquad\qquad \mathrm{Cu^{2+} + 2\,e^- \rightarrow Cu}
$$

These are **half-reactions**. The two forms of an element that a half-reaction connects make a **redox couple**, written oxidised form first: $\mathrm{Zn^{2+}/Zn}$ and $\mathrm{Cu^{2+}/Cu}$. In ordinary aqueous solutions electrons do not accumulate as free particles, so one half-reaction needs another that uses what it releases. A half-reaction is an account of electrons, not a claim about how the electrons travel. In many reactions an atom or a group of atoms is transferred, and the change of oxidation number is only the net result.

## Balancing with half-reactions

For a reaction in water, the solvent and its ions may take part, so $\mathrm{H_2O}$, $\mathrm{H^+}$ (short for hydrated hydrogen ions) and $\mathrm{OH^-}$ may be added where needed. In **acidic solution**:

1. Split the reaction into an oxidation and a reduction, and balance in each every element except O and H.
2. Balance O by adding $\mathrm{H_2O}$.
3. Balance H by adding $\mathrm{H^+}$.
4. Balance charge by adding electrons.
5. Multiply the half-reactions by whole numbers so that both involve the same number of electrons, add them, and cancel what appears on both sides.

In **basic solution**, do the same and then add to both sides as many $\mathrm{OH^-}$ as there are $\mathrm{H^+}$. On one side they combine to $\mathrm{H_2O}$; cancel the excess water. This is legitimate because adding the same species to both sides leaves a balanced equation balanced. The result contains no $\mathrm{H^+}$, as it should, since hydrogen ions are very scarce in a basic solution.

**Why step 4 agrees with the oxidation numbers.** Steps 2 and 3 add only O at $-2$ and H at $+1$. If no other atom changes, the total of the oxidation numbers on each side equals the charge on that side, so the difference in charge that the electrons must repair is the total change in oxidation number of the element being oxidised or reduced. The number of electrons is therefore

$$
n = (\text{number of atoms that change}) \times |\Delta\mathrm{ON}|
$$

and this gives an independent check of every half-reaction.

## Worked example in acid: permanganate and iron(II)

Permanganate oxidises iron(II) to iron(III) and becomes manganese(II). For the reduction, four oxygen atoms call for four $\mathrm{H_2O}$ on the right, and these for eight $\mathrm{H^+}$ on the left. The charge is then $-1+8=+7$ on the left and $+2$ on the right, so five electrons are needed on the left:

$$
\mathrm{MnO_4^- + 8\,H^+ + 5\,e^- \rightarrow Mn^{2+} + 4\,H_2O}
$$

Check: manganese goes from $+7$ to $+2$, a change of five. The oxidation is $\mathrm{Fe^{2+} \rightarrow Fe^{3+} + e^-}$, to be taken five times. The sum is

$$
\mathrm{MnO_4^- + 5\,Fe^{2+} + 8\,H^+ \rightarrow Mn^{2+} + 5\,Fe^{3+} + 4\,H_2O}
$$

with charge $-1+10+8=+17$ on the left and $2+15=+17$ on the right.

![Oxidation numbers in the reaction of permanganate with iron(II). One manganese atom falls from +7 to +2 and gains five electrons; five iron ions rise from +2 to +3 and lose one electron each. The coefficient 5 of iron follows from the equality of electrons lost and gained.](../../../figures/general-chemistry/chemical-reactions/electron-ledger-permanganate-iron.svg)

The equation can be put to work at once. Suppose $25.00\unit{mL}$ of an acidified iron(II) solution reacts completely with $18.40\unit{mL}$ of permanganate, $0.0200\unit{mol/L}$. The permanganate used is $18.40\times0.0200=0.368\unit{mmol}$, which takes $5\times0.368=1.84\unit{mmol}$ of electrons, one from each iron ion. The concentration of iron(II) was

$$
\frac{1.84\unit{mmol}}{25.00\unit{mL}} = 0.0736\unit{mol/L}
$$

Assuming a one-to-one reaction would have given a result five times too small.

## Worked example in base: permanganate and sulfite

In basic solution permanganate typically stops at solid manganese(IV) oxide. With sulfite, which becomes sulfate, the half-reactions written as if in acid are

$$
\mathrm{MnO_4^- + 4\,H^+ + 3\,e^- \rightarrow MnO_2 + 2\,H_2O}
$$

$$
\mathrm{SO_3^{2-} + H_2O \rightarrow SO_4^{2-} + 2\,H^+ + 2\,e^-}
$$

Checks: Mn from $+7$ to $+4$ is three electrons, S from $+4$ to $+6$ is two. The least common multiple is six, so take the first twice and the second three times:

$$
\mathrm{2\,MnO_4^- + 3\,SO_3^{2-} + 2\,H^+ \rightarrow 2\,MnO_2 + 3\,SO_4^{2-} + H_2O}
$$

Now add $2\,\mathrm{OH^-}$ to both sides. On the left $2\,\mathrm{H^+}+2\,\mathrm{OH^-}$ become $2\,\mathrm{H_2O}$, one of which cancels the water on the right:

$$
\mathrm{2\,MnO_4^- + 3\,SO_3^{2-} + H_2O \rightarrow 2\,MnO_2(s) + 3\,SO_4^{2-} + 2\,OH^-}
$$

The charge is $-8$ on both sides. The same oxidant has accepted five electrons in acid and three in base: how much an oxidising agent takes depends on the conditions, and must be known before balancing.

## Why inspection is not enough

One might think that conserving atoms and charge always fixes the coefficients. It does not. Both of these equations are balanced:

$$
\mathrm{2\,MnO_4^- + 5\,H_2O_2 + 6\,H^+ \rightarrow 2\,Mn^{2+} + 5\,O_2 + 8\,H_2O}
$$

$$
\mathrm{2\,MnO_4^- + H_2O_2 + 6\,H^+ \rightarrow 2\,Mn^{2+} + 3\,O_2 + 4\,H_2O}
$$

Subtracting the second from the first leaves $\mathrm{4\,H_2O_2 \rightarrow 2\,O_2 + 4\,H_2O}$, twice the disproportionation of hydrogen peroxide, which is balanced by itself and can be added in any amount. Half-reactions remove the ambiguity by saying what oxidises what. If peroxide is the only reductant, $\mathrm{H_2O_2 \rightarrow O_2 + 2\,H^+ + 2\,e^-}$ supplies two electrons for each molecule, permanganate needs five, and the ratio must be $5:2$, as in the first equation.

The same peroxide acts as an oxidant towards iron(II). "Oxidising agent" is thus a role in a given reaction rather than a fixed label, though some substances, such as fluorine, play one role almost exclusively.

## Common mistakes and limits

- **Reversing the agents.** The oxidising agent is the species that is *reduced*.
- **Leaving electrons in the final equation.** If they do not cancel, the multipliers are wrong.
- **Checking atoms but not charge.** $\mathrm{Zn + Ag^+ \rightarrow Zn^{2+} + Ag}$ has balanced atoms and is wrong; two silver ions are needed.
- **Mixing media.** An equation for a basic solution should not contain $\mathrm{H^+}$, and one for an acidic solution should not contain $\mathrm{OH^-}$.
- **Reading a balanced equation as a prediction.** Balancing $\mathrm{Cu + Zn^{2+} \rightarrow Cu^{2+} + Zn}$ is easy, but copper does not noticeably reduce zinc ions under ordinary conditions. Whether a reaction is favoured is decided by *standard electrode potentials* and by the concentrations, and how fast it goes is a separate question again.

## Connections

This page combines [oxidation numbers](oxidation-numbers.md), which tell who loses electrons and how many, with the conservation of atoms and charge from [chemical equations](chemical-equations.md) and the ionic picture of [electrolytes in solution](electrolytes-in-solution.md). In *galvanic cells* the two half-reactions are carried out in separate places, so that the electrons must pass through a wire. The *transition metals* and the *halogens* offer many examples of oxidising and reducing agents, the electron carriers among *enzyme cofactors* run the redox reactions of the cell, and *Marcus theory* studies the speed of the electron transfer itself.
