---
id: inorganic-chemistry/main-group-elements/alkali-metals
title: "Alkali metals"
summary: "The group 1 elements, their low ionisation energies and strong reducing power, reactions with water and oxygen, flame colours and main compounds."
prerequisites: [general-chemistry/chemical-reactions/redox-reactions, general-chemistry/chemical-bonding/ionic-bonding]
tags: [main-group-elements, alkali-metals, reducing-agents, hydration-enthalpy, flame-tests]
aliases: [metalli alcalini, elementi del gruppo 1, primo gruppo]
references:
  - title: "Chemistry 2e, Periodicity"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68829/index.cnxml"
    license: "CC-BY-4.0"
    note: "General properties of group 1, storage, reaction with water, large-scale use of sodium as a reducing agent, flame colours."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Formation enthalpies and Gibbs energies of the aqueous ions, atoms, water and hydroxide. The rubidium and caesium ions are taken from the CODATA key values instead: the entries here are off."
  - title: "Alkali metal"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Alkali_metal"
    license: "CC-BY-SA-4.0"
    note: "Principal flame wavelengths, products of burning, lithium nitride, solutions in liquid ammonia, two-stage explosion with water, francium half-life."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Sodium is a metal that can be cut with a knife, floats on water and reacts with it violently. None of this fits the everyday idea of a metal, and all of it has one origin: a single, loosely held electron outside a closed core. The six elements of group 1, lithium, sodium, potassium, rubidium, caesium and francium, share this structure, and their chemistry is almost entirely the chemistry of losing that electron.

This makes the group the best place to learn how trends work. The configuration stays the same and only the size changes. Yet size acts on several quantities at once, sometimes in opposite directions, and lithium will show that the obvious guess can fail.

## One electron outside a closed core

The atoms have the configuration of a noble gas plus $ns^1$. The core screens most of the nuclear charge, so the [first ionisation energy](../../general-chemistry/atoms-and-amounts/periodic-trends.md) $I_1$ is the lowest of each period. The second electron would have to come from the core, and costs far more: for sodium $47.3\unit{eV}$ against $5.14\unit{eV}$. In ordinary compounds the metals are therefore found as $\mathrm{M^+}$, at oxidation number $+1$.

| | Li | Na | K | Rb | Cs |
|---|---|---|---|---|---|
| $I_1$ / (kJ/mol) | 520 | 496 | 419 | 403 | 376 |
| Radius of $\mathrm{M^+}$ / pm (six neighbours) | 76 | 102 | 138 | 152 | 167 |
| Melting point / °C | 181 | 98 | 64 | 39 | 29 |
| Density / (g/cm³) | 0.53 | 0.97 | 0.89 | 1.53 | 1.87 |

With one valence electron for each atom and large distances between the ions, *metallic bonding* is weak. That explains the softness, the low melting points and the low densities. Francium has no long-lived isotope (the best known has a half-life of $22$ minutes), so little of its chemistry has been observed directly.

## Strong reducing agents, and the puzzle of lithium

A metal that loses electrons easily is a strong [reducing agent](../../general-chemistry/chemical-reactions/redox-reactions.md). In water its strength is measured by the *standard electrode potential* $E^\circ$ of the couple $\mathrm{M^+/M}$: the more negative it is, the stronger the reductant. From the ionisation energies one expects caesium to be far ahead of lithium. In fact all five values lie near $-3\unit{V}$, and lithium has the most negative, $-3.04\unit{V}$.

The reason is that an ionisation energy describes an isolated atom, while the reaction in water starts from a solid and ends with a hydrated ion. Split it in three steps:

$$
\mathrm{M(s)} \xrightarrow{\ \Delta H_\text{sub}\ } \mathrm{M(g)} \xrightarrow{\ I_1\ } \mathrm{M^+(g)} \xrightarrow{\ \Delta H_\text{hyd}\ } \mathrm{M^+(aq)}
$$

The first two cost energy. The third returns it, because water molecules turn their oxygen atoms towards the ion. The return is larger for a small ion, whose charge can be approached more closely.

Take lithium and caesium with measured values.

- **Cost of the gaseous ion.** Lithium: $159.3 + 520.2 = 679.5\unit{kJ/mol}$. Caesium: $76.5 + 375.7 = 452.2\unit{kJ/mol}$. Caesium is cheaper by $227\unit{kJ/mol}$.
- **Whole reaction.** The formation enthalpies of the aqueous ions, on the usual scale where $\mathrm{H^+(aq)}$ counts zero, are $-278.5$ for lithium and $-258.0\unit{kJ/mol}$ for caesium. Lithium ends $20.5\unit{kJ/mol}$ lower.
- **Hydration, by difference.** The hydration of $\mathrm{Li^+}$ must release $227.3 + 20.5 \approx 248\unit{kJ/mol}$ more than that of $\mathrm{Cs^+}$.

So what lithium loses in the gas it more than regains in water. The figure repeats the calculation for all five metals: two large opposite trends nearly cancel, and the small remainder is not smooth.

![Left: enthalpies compared with lithium, in kJ/mol. Going down the group the gaseous ion becomes cheaper (dashed line, down to minus 227), while the enthalpy released on hydration falls by a similar amount (dotted line, up to plus 248). The sum, solid line, stays between 0 and 38. Right: standard potentials computed from tabulated Gibbs energies, all between minus 2.71 and minus 3.04 V, with sodium the least negative.](../../../figures/inorganic-chemistry/main-group-elements/alkali-metal-reduction-cycle.svg)

**Check.** The potential follows from the Gibbs energy of formation of the ion, $E^\circ = \Delta_\mathrm{f}G^\circ(\mathrm{M^+,aq})/F$, with $F = 96\,485\unit{C/mol}$. For lithium $-293.3\times10^3/96\,485 = -3.04\unit{V}$, and for sodium $-2.71\unit{V}$, equal to the tabulated potentials. For rubidium and caesium this gives $-2.94$ and $-3.02\unit{V}$, whereas other tables list values such as $-2.98\unit{V}$ for rubidium. Discrepancies of a few hundredths of a volt are comparable with the differences between some of the metals, so the order of close values should not be taken too seriously.

## Reaction with water

All the alkali metals reduce water:

$$
\mathrm{2\,M(s) + 2\,H_2O(l) \rightarrow 2\,M^+(aq) + 2\,OH^-(aq) + H_2(g)}
$$

The solution becomes strongly basic, which gave the group its name. Lithium fizzes steadily. Sodium melts into a ball that races over the surface; potassium usually sets the hydrogen on fire; rubidium and caesium react explosively. Lithium, sodium and potassium are less dense than water and float.

It is tempting to say that the heavier metals release more energy. Per mole of metal the opposite is nearer the truth: from formation enthalpies the reaction gives $223\unit{kJ}$ for lithium, $184$ for sodium, $197$ for potassium and $202$ for caesium. What grows down the group is the **rate**. Lower melting points help, because a liquid metal keeps exposing fresh surface, and electrons leave the heavier metals more easily. The fast start of the explosion appears to have an electrical cause: electrons escape into the water so quickly that the positively charged liquid metal bursts apart. Burning hydrogen adds to it afterwards. For the same reasons the metals are kept away from air and moisture, usually under mineral oil.

**Example.** If $0.50\unit{g}$ of sodium has reacted completely, how much gas was formed? The amount is $0.50/22.99 = 0.0217\unit{mol}$, which gives half as much hydrogen, $0.0109\unit{mol}$, or $0.27\unit{L}$ at $25\unit{^\circ C}$ and $1\unit{bar}$. If the final solution has a volume of $1.0\unit{L}$, then $[\mathrm{OH^-}] = 0.0217$ and the pH is about $12.3$.

## Three different oxides

Burnt in an excess of oxygen at ordinary pressure, the metals do not give the same kind of product:

$$
\mathrm{4\,Li + O_2 \rightarrow 2\,Li_2O} \qquad \mathrm{2\,Na + O_2 \rightarrow Na_2O_2} \qquad \mathrm{K + O_2 \rightarrow KO_2}
$$

These are the main products. Lithium gives the **oxide** ($\mathrm{O^{2-}}$), sodium mostly the **peroxide** ($\mathrm{O_2^{2-}}$), and potassium, rubidium and caesium the **superoxide** ($\mathrm{O_2^-}$), which has one unpaired electron. In all of them the metal is $+1$; it is oxygen that changes, from $-2$ to $-1$ to $-\tfrac12$.

The size of the cation decides. The energy of an [ionic crystal](../../general-chemistry/chemical-bonding/ionic-bonding.md) varies roughly as the inverse of the distance $r_+ + r_-$ between neighbouring ions. If a large anion breaks up into a smaller one, $r_-$ falls from $a$ to $b$ and the crystal gains an amount proportional to

$$
\frac{1}{r_+ + b} - \frac{1}{r_+ + a} = \frac{a-b}{(r_+ + a)(r_+ + b)}
$$

The gain is large when $r_+$ is small and shrinks as $r_+$ grows. Small lithium ions therefore favour the compact oxide ion, while large cations leave the bulky superoxide with little reason to decompose. The argument compares only one term of the energy, but the rule it suggests, *large cations stabilise large anions*, works in many places, among them the carbonates of the *alkaline earth metals*.

## Flame colours

A trace of an alkali metal salt colours a flame: lithium crimson, sodium yellow, potassium violet, rubidium red-violet, caesium blue. The heat produces some free atoms, lifts the outer electron of a few of them to a higher level, and light is emitted when it falls back. For sodium the jump is $3p \rightarrow 3s$, at $589\unit{nm}$, with photons of energy

$$
E = \frac{hc}{\lambda} = \frac{1240\unit{eV\,nm}}{589\unit{nm}} = 2.10\unit{eV}
$$

This is well below the $5.14\unit{eV}$ needed to ionise the atom, as it must be. At a flame temperature of $2000\unit{K}$, $k_\mathrm{B}T = 0.172\unit{eV}$, and the fraction of atoms excited at thermal equilibrium is about $3\,\mathrm{e}^{-2.10/0.172} \approx 1.5\times10^{-5}$ (the $3p$ level has three times as many states as $3s$). Hardly one atom in $70\,000$ is excited at a given instant, yet each can emit millions of times per second, so the yellow is brilliant. It easily hides the violet of potassium, whose strongest lines, near $767\unit{nm}$, lie at the red edge of vision; the violet impression comes from weaker lines near $404\unit{nm}$.

## Main compounds and uses

The metals occur in nature as salts. Because they are such strong reductants, sodium and lithium are made by electrolysis of molten chlorides; in water, hydrogen would form at the cathode instead.

Most of their salts are colourless and dissolve well in water. *Sodium chloride* is the starting material for sodium hydroxide and chlorine; sodium carbonate goes into glass and detergents; potassium salts are fertilisers. Living cells keep potassium ions inside and sodium ions outside, and nerve signals use the difference. Lithium has the lightest electron to offer: one gram can deliver $F/(6.94\unit{g/mol}) = 1.39\times10^4\unit{C}$, more than three times as much as sodium, which is one reason for its place in batteries.

Lithium is also the odd member. Its tiny ion attracts anions strongly and polarises them, so its fluoride and carbonate are poorly soluble, it burns in nitrogen to $\mathrm{Li_3N}$, and its bonds to carbon have marked covalent character. In these points it resembles magnesium, its neighbour along the diagonal of the table.

In liquid ammonia the metals dissolve without at once reacting. The dilute solutions are deep blue, whatever the metal, because the colour belongs to the electron itself, set free and surrounded by ammonia molecules.

## Common mistakes

- **Reading reducing power in water from $I_1$ alone.** Sublimation and hydration matter as much.
- **Confusing rate with energy.** Caesium reacts faster than lithium, not more exothermically per mole.
- **Assigning $-2$ to oxygen everywhere.** In $\mathrm{KO_2}$ that would make potassium $+4$.
- **Saying that the atom "wants" to lose its electron.** Ionising any of these atoms costs energy; the crystal or the water repays it.
- **Expecting only cations.** In special solvents and with cage-like ligands even $\mathrm{Na^-}$ can be made. It is a curiosity, but it shows that $+1$ is a rule about ordinary conditions.

## Connections

The page applies [redox reactions](../../general-chemistry/chemical-reactions/redox-reactions.md) and [ionic bonding](../../general-chemistry/chemical-bonding/ionic-bonding.md) to a whole group. The *alkaline earth metals* repeat the pattern with two valence electrons and doubly charged ions, where lattice and hydration energies become much larger. The potentials return in *standard electrode potentials*, the electrolysis of salt solutions in the *chlor-alkali process*, and the argument on the size of anions in *lattice energy and the Born-Haber cycle*.
