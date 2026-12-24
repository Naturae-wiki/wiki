---
id: analytical-chemistry/quantitative-analysis/complexometric-titrations
title: "Complexometric titrations"
summary: "Titration of metal ions with EDTA, conditional stability constants, the role of pH, and the measurement of water hardness."
prerequisites: [inorganic-chemistry/coordination-chemistry/stability-of-complexes, general-chemistry/equilibrium-acids-and-bases/acid-base-titrations]
tags: [analytical-chemistry, complexometric-titration, edta, stability-constant, water-hardness]
aliases: ["Titolazioni complessometriche", "Complessometria", "Durezza dell'acqua"]
references:
  - title: "Ethylenediaminetetraacetic acid"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ethylenediaminetetraacetic_acid"
    license: "CC-BY-SA-4.0"
    note: "Six acid dissociation constants, coordination through two nitrogen and four oxygen atoms, use for water hardness."
  - title: "Eriochrome Black T"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Eriochrome_Black_T"
    license: "CC-BY-SA-4.0"
    note: "Colour change from red (metal complex) to blue (free indicator), pKa values 6.2 and 11.55, use in hardness titrations."
  - title: "Chemistry 2e, Solubility Products"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68868/index.cnxml"
    license: "CC-BY-4.0"
    note: "Solubility products of magnesium and calcium hydroxide."
  - title: "Chemistry 2e, Other Units for Solution Concentrations"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68704/index.cnxml"
    license: "CC-BY-4.0"
    note: "Hardness expressed as milligrams of calcium carbonate per litre."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Many metal ions cannot be titrated with an acid or an oxidant, but almost all of them form complexes. If a ligand binds the metal strongly enough and in a fixed ratio, the metal can be titrated with it: the free ion is used up, and at equivalence its concentration drops by several powers of ten.

A ligand such as ammonia is useless for this. It enters in [several steps](../../inorganic-chemistry/coordination-chemistry/stability-of-complexes.md) of similar strength, so the free metal decreases gradually and no jump appears. The solution is a ligand that grips the ion with all its donor atoms in one step. The standard one is EDTA, ethylenediaminetetraacetic acid. Its anion $\mathrm{edta^{4-}}$, written $\mathrm{Y^{4-}}$ below, offers two nitrogen and four oxygen atoms, enough to wrap a whole ion.

## One metal, one ligand

Whatever the charge of the metal ion, the reaction is normally $1:1$:

$$
\mathrm{M}^{n+} + \mathrm{Y^{4-}} \rightleftharpoons \mathrm{MY}^{(n-4)+}, \qquad K_\mathrm{MY} = \frac{[\mathrm{MY}]}{[\mathrm{M}][\mathrm{Y^{4-}}]}
$$

with concentrations divided by $1\unit{mol/L}$. At equivalence, therefore, $c_\mathrm{M}V_\mathrm{M} = c_\mathrm{Y}V_\text{eq}$ without any coefficients. At $20\unit{^\circ C}$ and an ionic strength of $0.1\unit{mol/L}$, $\log K_\mathrm{MY}$ is

| $\mathrm{Mg^{2+}}$ | $\mathrm{Ca^{2+}}$ | $\mathrm{Zn^{2+}}$ | $\mathrm{Ni^{2+}}$ | $\mathrm{Cu^{2+}}$ | $\mathrm{Fe^{3+}}$ |
|---|---|---|---|---|---|
| 8.79 | 10.69 | 16.50 | 18.62 | 18.80 | 25.1 |

Even magnesium has a constant near $10^9$. The strength comes from the chelate effect and from the negative charge of the ligand.

## The conditional constant

These numbers are misleading by themselves, since they refer to the completely deprotonated ion $\mathrm{Y^{4-}}$. EDTA is a weak acid, and protons compete with the metal for the same donor atoms. With both nitrogen atoms protonated as well, it can release six protons in all. We number the constants $K_{\mathrm{a}1}$ to $K_{\mathrm{a}6}$ in order of release; the values of $\mathrm{p}K_\mathrm{a}$ are approximately $0$, $1.5$, $2.0$, $2.66$, $6.16$ and $10.24$.

Let $c'_\mathrm{Y}$ be the total concentration of EDTA *not bound to the metal*, in all its forms, and $\alpha_\mathrm{Y}$ the fraction present as $\mathrm{Y^{4-}}$. With $h = [\mathrm{H^+}]$, each protonated form follows from the previous one: $[\mathrm{HY}] = [\mathrm{Y}]\,h/K_{\mathrm{a}6}$, $[\mathrm{H_2Y}] = [\mathrm{HY}]\,h/K_{\mathrm{a}5}$, and so on. Adding them up,

$$
\frac{1}{\alpha_\mathrm{Y}} = \frac{c'_\mathrm{Y}}{[\mathrm{Y^{4-}}]} = 1 + \frac{h}{K_{\mathrm{a}6}} + \frac{h^2}{K_{\mathrm{a}6}K_{\mathrm{a}5}} + \dots + \frac{h^6}{K_{\mathrm{a}6}K_{\mathrm{a}5}\cdots K_{\mathrm{a}1}}
$$

At a given temperature and ionic strength this fraction depends only on the pH. Substituting $[\mathrm{Y^{4-}}] = \alpha_\mathrm{Y}c'_\mathrm{Y}$ in $K_\mathrm{MY}$,

$$
K' = \frac{[\mathrm{MY}]}{[\mathrm{M}]\,c'_\mathrm{Y}} = \alpha_\mathrm{Y}K_\mathrm{MY}
$$

This is the **conditional stability constant**. At a fixed pH it is a true constant and describes what the analyst meets: how strongly the metal is held by EDTA *as it is* in that solution.

| pH | $\alpha_\mathrm{Y}$ | $\log K'$, Ca | $\log K'$, Mg |
|---|---|---|---|
| 6 | $2.4\times10^{-5}$ | 6.06 | 4.16 |
| 8 | $5.6\times10^{-3}$ | 8.44 | 6.54 |
| 10 | 0.37 | 10.25 | 8.35 |
| 12 | 0.98 | 10.68 | 8.78 |

Limiting cases: for $h\to0$, $\alpha_\mathrm{Y}\to1$ and $K' = K_\mathrm{MY}$; in acid solution, below about pH 5, the constant falls by two or more powers of ten per unit of pH.

## The titration curve

Take $50.0\unit{mL}$ of $0.0100\unit{mol/L}$ calcium, buffered at pH 10, and EDTA of the same concentration, so $V_\text{eq} = 50.0\unit{mL}$. The quantity to follow is $\mathrm{pCa} = -\log[\mathrm{Ca^{2+}}]$.

- **Start**: $\mathrm{pCa} = 2.00$.
- **Before equivalence**, practically all the EDTA is bound and the free calcium is what remains. After $25.0\unit{mL}$, $0.250\unit{mmol}$ in $75.0\unit{mL}$ is $3.33\times10^{-3}\unit{mol/L}$, $\mathrm{pCa} = 2.48$. The constant plays no part.
- **At equivalence** the solution contains $0.00500\unit{mol/L}$ of complex. The little that dissociates gives equal amounts of calcium and free EDTA, so $[\mathrm{Ca^{2+}}]^2 = 0.00500/K'$. With $K' = 10^{10.25}$ this is $5.3\times10^{-7}\unit{mol/L}$, $\mathrm{pCa} = 6.28$.
- **After equivalence** there is an excess of EDTA. At $60.0\unit{mL}$, $c'_\mathrm{Y}/[\mathrm{CaY}] = 0.100/0.500$, and $[\mathrm{Ca^{2+}}] = [\mathrm{CaY}]/(K'c'_\mathrm{Y})$ gives $\mathrm{pCa} = 10.25 + \log0.200 = 9.55$.

The last branch rises with $K'$ and hence with pH, while the first does not. At pH 10 pCa jumps from $5.00$ to $7.55$ between $49.9$ and $50.1\unit{mL}$. At pH 6 the same interval brings a change of only $0.07$, and there is nothing to see.

![Calculated from the acid constants of EDTA. Left: logarithm of the conditional stability constant against pH for zinc (dotted), calcium (solid) and magnesium (dashed); hydroxide complexes are neglected. The thin line at 8.3 marks the value needed for a sharp end point at 0.01 mol/L; zinc crosses it at pH 4.1, calcium at 7.9, magnesium at 9.9. Right: titration of 50.0 mL of 0.0100 mol/L calcium with EDTA of the same concentration. The jump is large at pH 10, smaller at pH 8 and absent at pH 6.](../../../figures/analytical-chemistry/quantitative-analysis/edta-conditional-constants-and-curves.svg)

**How large must $K'$ be?** Ask that $99.9\%$ of the metal be bound at equivalence, when the complex is $0.0050\unit{mol/L}$. Then $[\mathrm{M}] = c'_\mathrm{Y} = 5\times10^{-6}$, and $K' = 0.0050/(5\times10^{-6})^2 = 2\times10^8$, so $\log K'\geq8.3$. In more dilute solutions the requirement is stricter.

## Choosing the pH

Each metal has a lowest usable pH, the point where its curve on the left crosses the line. This gives a handle for selectivity. At pH 5 zinc can be titrated in the presence of calcium and magnesium, whose conditional constants are far too small.

There is also a ceiling. In basic solution many metal ions form hydroxide complexes or precipitate as hydroxides. A second ligand, such as the ammonia of the buffer, can keep the metal dissolved, but it competes with EDTA. If $\alpha_\mathrm{M}$ is the fraction of the metal not bound to EDTA that is present as the free ion, the constant becomes $\alpha_\mathrm{M}\alpha_\mathrm{Y}K_\mathrm{MY}$. A useful pH is a compromise between the two effects.

A **buffer** is indispensable. The titrant is usually the disodium salt, and its ion $\mathrm{H_2Y^{2-}}$ sets protons free when it reacts:

$$
\mathrm{Ca^{2+} + H_2Y^{2-} \rightarrow CaY^{2-} + 2\,H^+}
$$

Without a buffer the pH would fall during the titration and $K'$ with it.

## Metal indicators

A **metallochromic indicator** is a dye, In, that is itself a ligand and has one colour when free and another when bound to the metal. A trace is added at the start, and binds a small part of the metal. EDTA first takes the free metal, and near equivalence removes it from the dye:

$$
\mathrm{MIn} + \mathrm{Y} \rightarrow \mathrm{MY} + \mathrm{In}
$$

(charges omitted). Eriochrome black T, for example, turns from the red of its magnesium complex to the blue of the free dye. Its acid constants, $\mathrm{p}K_\mathrm{a}$ $6.2$ and $11.55$, show that between these values, and so at pH 10, the free dye is present mainly in one form, the blue one.

Two conditions must hold. The complex of the dye must be *weaker* than that of EDTA, or the colour never changes: the indicator is then said to be **blocked**, as happens to this dye with traces of copper or iron(III). But it must not be too weak, or the colour changes before equivalence.

## Water hardness

The **hardness** of water is the total concentration of calcium and magnesium ions, by custom expressed as the mass of $\mathrm{CaCO_3}$ ($M = 100.09\unit{g/mol}$) that contains the same amount of metal.

**Total hardness (illustrative data).** A sample of $100.0\unit{mL}$, buffered at pH 10 with ammonia, needs $24.60\unit{mL}$ of $0.01000\unit{mol/L}$ EDTA with eriochrome black T. The amount of metal is $0.2460\unit{mmol}$, so

$$
c_\mathrm{Ca}+c_\mathrm{Mg} = 2.460\unit{mmol/L}, \qquad 2.460\times100.09 = 246\unit{mg/L}\ \text{as}\ \mathrm{CaCO_3}
$$

Calcium, with a constant 80 times larger, reacts first, and magnesium after it. The end point is that of magnesium, which binds this dye better than calcium does.

**Calcium alone.** A second sample is brought to about pH 12. Magnesium precipitates as $\mathrm{Mg(OH)_2}$: with $K_{sp} = 8.9\times10^{-12}$ and $[\mathrm{OH^-}] = 0.01$, only about $9\times10^{-8}\unit{mol/L}$ stays in solution. Calcium does not precipitate, because its hydroxide ($K_{sp} = 1.3\times10^{-6}$) would allow $0.013\unit{mol/L}$. With an indicator suited to calcium, $17.90\unit{mL}$ is needed:

$$
c_\mathrm{Ca} = 1.790\unit{mmol/L} = 71.7\unit{mg/L}, \qquad c_\mathrm{Mg} = 2.460-1.790 = 0.670\unit{mmol/L} = 16.3\unit{mg/L}
$$

The pH alone has separated two very similar ions.

## Other ways to titrate

- **Back titration.** If the metal reacts slowly, as aluminium does, or blocks the indicator, an excess of EDTA is added and the rest is titrated with a zinc or magnesium solution.
- **Displacement.** The magnesium complex $\mathrm{MgY^{2-}}$ is added. A metal bound more strongly sets free an equal amount of $\mathrm{Mg^{2+}}$, which is titrated.
- **Masking.** An auxiliary ligand binds an interfering metal so firmly that EDTA does not reach it. Fluoride, for instance, can mask aluminium.

## Common mistakes and limits

- **Using $K_\mathrm{MY}$ instead of $K'$.** At pH 6 this overestimates the binding by a factor of about $40\,000$.
- **Raising the pH without limit.** Hydroxides take the metal away.
- **Adding coefficients for the charge.** One EDTA binds one metal ion, whether it is $\mathrm{Ca^{2+}}$ or $\mathrm{Fe^{3+}}$.
- **Reading the hardness as an amount of calcium carbonate present.** It is a unit of account; the dissolved ions are mostly accompanied by hydrogencarbonate, sulfate or chloride.
- **Forgetting that EDTA is not selective.** Zinc, iron and other traces are counted as hardness unless they are masked.

The constants depend on temperature and ionic strength, so calculated curves are accurate to a few tenths of a unit of pM. The equivalence volume is not affected.

## Connections

The page combines the [stability constants and the chelate effect](../../inorganic-chemistry/coordination-chemistry/stability-of-complexes.md) with the logic of [acid-base titrations](../../general-chemistry/equilibrium-acids-and-bases/acid-base-titrations.md): pM takes the place of pH, and $K'$ that of $1/K_\mathrm{a}$. The separation of magnesium is an application of *solubility equilibria*. *Redox titrations* follow a potential instead, and *Water hardness and treatment* explains where the hardness comes from and how it is removed.
