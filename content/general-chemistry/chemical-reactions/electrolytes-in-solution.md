---
id: general-chemistry/chemical-reactions/electrolytes-in-solution
title: "Electrolytes in solution"
summary: "Why some solutes give ions in water, the difference between strong and weak electrolytes, ion hydration and electrical conduction by solutions."
prerequisites: [general-chemistry/chemical-reactions/concentration-and-dilution]
tags: [chemistry, solutions, electrolytes, ions, hydration, conductivity]
aliases: [elettroliti, elettroliti forti e deboli, dissociazione elettrolitica]
references:
  - title: "Chemistry 2e, Electrolytes"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68781/index.cnxml"
    license: "CC-BY-4.0"
    note: "Strong, weak and nonelectrolytes; dissociation of salts and ionisation of molecular acids; ion-dipole attraction; conduction by mobile ions."
  - title: "Chemistry 2e, Colligative Properties"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68783/index.cnxml"
    license: "CC-BY-4.0"
    note: "Measured van 't Hoff factors at 0.050 mol/kg and their explanation by interactions between ions and ion pairs."
  - title: "Chemistry 2e, Ionization Constants of Weak Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68866/index.cnxml"
    license: "CC-BY-4.0"
    note: "Constants of ethanoic and methanoic acid at 25 °C, used for the figure and the example."
  - title: "Conductivity (electrolytic)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Conductivity_(electrolytic)"
    license: "CC-BY-SA-4.0"
    note: "Limiting molar conductivities of H+, Na+ and Cl- at 25 °C; conductivity of drinking water and sea water; rise with temperature."
  - title: "Relative permittivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Relative_permittivity"
    license: "CC-BY-SA-4.0"
    note: "Relative permittivity of water, 78.4 at 25 °C, and of hexane, 1.89 at 20 °C."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Pure water conducts electricity very poorly. Dissolve sugar in it and almost nothing changes; dissolve a pinch of table salt and the conductivity rises a great deal. The difference lies in the particles the solute releases. Sugar goes into solution as whole neutral molecules, while salt goes in as separate ions, charged particles that can move and so carry a current.

A substance that gives ions when it dissolves is an **electrolyte**; one that dissolves without giving ions, such as sucrose or ethanol, is a **nonelectrolyte**. This page explains where the ions come from, why water keeps them apart, and what it means to call an electrolyte strong or weak.

## Two ways to obtain ions

**Dissociation of an ionic solid.** In sodium chloride the ions already exist in the crystal. Dissolving separates them:

$$
\mathrm{NaCl(s)} \rightarrow \mathrm{Na^+(aq)} + \mathrm{Cl^-(aq)}, \qquad \mathrm{CaCl_2(s)} \rightarrow \mathrm{Ca^{2+}(aq)} + 2\,\mathrm{Cl^-(aq)}
$$

**Ionisation of a molecule.** Hydrogen chloride is a gas of covalent molecules and contains no ions. They are created by a reaction with water, in which a proton passes to a water molecule:

$$
\mathrm{HCl(g)} + \mathrm{H_2O(l)} \rightarrow \mathrm{H_3O^+(aq)} + \mathrm{Cl^-(aq)}
$$

In both cases the solution as a whole is neutral. If the ions of charge number $z_i$ have [concentrations](concentration-and-dilution.md) $c_i$, in $\mathrm{mol/L}$, then

$$
\sum_i z_i\,c_i = 0
$$

This **electroneutrality condition** is a useful check of any list of ions.

## Why water separates ions

Two effects work together.

*Hydration.* The water molecule is polar: its oxygen end carries a partial negative charge and its hydrogen side a partial positive one. Around a cation the molecules turn their oxygen toward the ion; around an anion they point a hydrogen at it. These **ion-dipole attractions** release energy, which pays for much or all of the energy needed to pull the ions out of the crystal. The ion with its layer of attached water is a **hydrated** ion, written $\mathrm{(aq)}$. The layer is not rigid, and its molecules exchange with the rest of the liquid.

*Screening.* Even when they are farther apart, ions in water attract each other much less than in a vacuum, because the molecules in between partly orient themselves and oppose the field. For large distances the reduction is by the factor $\varepsilon_r$, the relative permittivity of the solvent, which for water is $78.4$ at $25^\circ\mathrm{C}$. An estimate shows how much this matters. Two unit charges of opposite sign at a distance of $283\unit{pm}$, the sum of the radii of $\mathrm{Na^+}$ and $\mathrm{Cl^-}$, have in a vacuum an attraction energy of

$$
\frac{N_\text{A}e^2}{4\pi\varepsilon_0 r} = 491\unit{kJ/mol}
$$

where $N_\text{A}$ is the Avogadro constant, $e$ the elementary charge and $\varepsilon_0$ the permittivity of vacuum. Divided by $78.4$ this becomes $6.3\unit{kJ/mol}$, only two or three times the thermal energy $RT = 2.5\unit{kJ/mol}$. (Treating water as a uniform medium at such a short distance is crude, but the order of magnitude is instructive.) In hexane, with $\varepsilon_r$ about $1.9$, the ions would remain firmly bound, and sodium chloride is practically insoluble in it.

Favourable hydration does not make every salt soluble. The result depends on a balance between the crystal, the hydrated ions and the change in disorder, and for silver chloride, for instance, the crystal wins.

![Panel a: a sodium ion surrounded by water molecules with the oxygen toward the ion, and a chloride ion surrounded by molecules that each point one hydrogen at it; a schematic cut, not the true number of neighbours. Panel b: degree of dissociation against concentration on a logarithmic axis. It is 1 for an ideal strong electrolyte; for methanoic acid (dashed) and ethanoic acid (solid) it is small in concentrated solution and grows on dilution.](../../../figures/general-chemistry/chemical-reactions/hydrated-ions-and-degree-of-dissociation.svg)

## Strong and weak electrolytes

The **degree of dissociation** $\alpha$ is the fraction of the dissolved substance that is present as ions. It is a number between 0 and 1.

- A **strong electrolyte** is dissociated practically completely, $\alpha \approx 1$. Most soluble salts belong here, along with strong acids such as $\mathrm{HCl}$ and soluble hydroxides such as $\mathrm{NaOH}$.
- A **weak electrolyte** is dissociated only in part. Weak acids and bases are the typical cases, for instance ethanoic acid (acetic acid) and ammonia:

$$
\mathrm{CH_3COOH(aq)} + \mathrm{H_2O(l)} \rightleftharpoons \mathrm{CH_3COO^-(aq)} + \mathrm{H_3O^+(aq)}
$$

The double arrow says that molecules keep ionising while ions keep recombining. The two processes balance at a definite composition. Why does that composition depend on the concentration $c$ of the acid? Each molecule ionises on its own, so ionisation is proportional to the concentration of molecules, $(1-\alpha)c$. Recombination needs an encounter between two ions, each at concentration $\alpha c$, so it is proportional to $(\alpha c)^2$. When the two rates are equal, the ratio

$$
\frac{(\alpha c)^2}{(1-\alpha)\,c} = \frac{\alpha^2 c}{1-\alpha} = K
$$

is a constant at a given temperature, here in $\mathrm{mol/L}$. It is about $1.8\times10^{-5}\unit{mol/L}$ for ethanoic acid at $25^\circ\mathrm{C}$. This is a simplified argument for dilute solutions; the general basis is [chemical equilibrium](../../thermodynamics/open-and-chemical-systems/chemical-equilibrium.md).

**Limiting cases.** If $c$ is much larger than $K$, then $\alpha$ is small and $\alpha \approx \sqrt{K/c}$. If $c$ is much smaller than $K$, $\alpha$ tends to 1: on dilution ions meet less often, and even a weak electrolyte approaches complete dissociation, as panel (b) shows. At extreme dilution the formula is no longer adequate, because the few ions of water itself begin to count.

## Worked examples

**A mixture of salts.** A solution contains $0.0500\unit{mol/L}$ of $\mathrm{CaCl_2}$ and $0.100\unit{mol/L}$ of $\mathrm{NaCl}$. Treating both as fully dissociated, $[\mathrm{Ca^{2+}}] = 0.0500$, $[\mathrm{Na^+}] = 0.100$ and $[\mathrm{Cl^-}] = 2\times0.0500 + 0.100 = 0.200\unit{mol/L}$. Check: the positive charge is $2\times0.0500 + 0.100 = 0.200$, the negative one $0.200$. The solution holds $0.350\unit{mol/L}$ of ions, although only $0.150\unit{mol/L}$ of formula units was dissolved.

**Weak is not the same as dilute.** For ethanoic acid at $0.100\unit{mol/L}$, solving $\alpha^2c = K(1-\alpha)$ gives $\alpha = 0.0133$, so $[\mathrm{H_3O^+}] = 1.33\times10^{-3}\unit{mol/L}$. Of a hundred molecules about one is ionised. Hydrochloric acid at $0.00100\unit{mol/L}$ is completely ionised and yet contains fewer $\mathrm{H_3O^+}$ ions, $1.00\times10^{-3}\unit{mol/L}$. *Strong* and *weak* refer to the fraction ionised; *concentrated* and *dilute* to the amount dissolved.

## How a solution conducts

In a metal the current is carried by electrons. In a solution it is carried by ions of both signs: under an applied voltage cations drift toward the negative electrode and anions toward the positive one, and both motions contribute to the same current. At the electrodes a chemical reaction has to exchange electrons with the metal if a steady current is to flow. For this reason conductivity is measured with alternating voltage, which avoids a build-up of products.

The conductivity $\kappa$, in siemens per metre, grows with the number of ions, their charge and the ease with which they move. In dilute solution the contributions add: $\kappa = \sum_i c_i\lambda_i$, with $\lambda_i$ the molar conductivity of each ion. At $25^\circ\mathrm{C}$ and very low concentration, $\lambda$ is $5.01\unit{mS\,m^2/mol}$ for $\mathrm{Na^+}$, $7.63$ for $\mathrm{Cl^-}$ and $34.98$ for $\mathrm{H^+}$. A $1.00\unit{mmol/L}$ solution, that is $1.00\unit{mol/m^3}$, should therefore have

$$
\kappa(\mathrm{NaCl}) = 5.01 + 7.63 = 12.6\unit{mS/m}, \qquad \kappa(\mathrm{HCl}) = 34.98 + 7.63 = 42.6\unit{mS/m}
$$

The two solutions have equal numbers of ions, but the acid conducts more than three times better. Equal concentrations of ions do not mean equal conductivities. For scale, typical drinking water has 20 to $80\unit{mS/m}$, and sea water about $5000\unit{mS/m}$.

## A check by counting particles

The lowering of the freezing point depends on the number of dissolved particles, so it can count them. The van 't Hoff factor $i$ is the number of particles found per formula unit dissolved. In solutions of $0.050\unit{mol/kg}$, measurements give $1.0$ for sucrose, $1.9$ for $\mathrm{NaCl}$ (2 expected) and $2.7$ for $\mathrm{MgCl_2}$ (3 expected). The picture of separate ions is confirmed. For $\mathrm{MgSO_4}$, however, $i$ is $1.3$ instead of 2. The shortfall does not come from undissociated molecules like those of ethanoic acid. Ions, above all those with multiple charges, still attract one another in water; they influence each other's motion and form temporary **ion pairs**. "Completely dissociated, independent ions" is thus an ideal that is approached on dilution.

## Common mistakes

- **Equating strong with soluble.** The little silver chloride that dissolves is almost entirely present as ions, while ethanoic acid mixes with water in all proportions and is a weak electrolyte.
- **Saying that ionic solids conduct.** At ordinary temperatures the ions of most such crystals are locked in place. They conduct when molten or dissolved.
- **Imagining electrons travelling through the solution.** The carriers are ions.
- **Splitting polyatomic ions.** $\mathrm{Na_2SO_4}$ gives $2\,\mathrm{Na^+}$ and one $\mathrm{SO_4^{2-}}$, not sulfur and oxygen ions.

## Connections

The page builds on [concentration](concentration-and-dilution.md). *Precipitation reactions and net ionic equations* asks what happens when ions that form an insoluble solid meet, and *Brønsted-Lowry acids and bases* develops the transfer of protons to water. *Conductivity of electrolyte solutions* studies $\lambda$ and its dependence on concentration, *activity and ionic strength* the interactions behind the van 't Hoff factors. The effect of the number of particles is treated under [colligative properties](../../thermodynamics/open-and-chemical-systems/colligative-properties.md).
