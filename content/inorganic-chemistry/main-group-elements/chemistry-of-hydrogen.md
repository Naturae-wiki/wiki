---
id: inorganic-chemistry/main-group-elements/chemistry-of-hydrogen
title: "Chemistry of hydrogen"
summary: "The position of hydrogen in the periodic table, its isotopes, the ionic, covalent and metallic hydrides, and its production and uses."
prerequisites: [general-chemistry/chemical-reactions/redox-reactions, general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures]
tags: [main-group-elements, hydrogen, hydrides, isotopes, steam-reforming]
aliases: [chimica dell'idrogeno, idrogeno e idruri, idruri ionici, covalenti e metallici]
references:
  - title: "Chemistry 2e, Occurrence, Preparation, and Compounds of Hydrogen"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68833/index.cnxml"
    license: "CC-BY-4.0"
    note: "Isotopes, steam reforming and shift reaction, electrolysis, ionic hydrides with water, main uses (two thirds for ammonia)."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Formation enthalpies, Gibbs energies and entropies behind the lithium hydride cycle and the reforming balance."
  - title: "Hydride"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hydride"
    license: "CC-BY-SA-4.0"
    note: "Classes of hydrides; palladium takes up to 900 times its volume of hydrogen, limit near PdH0.7, partly filled octahedral holes; embrittlement."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A hydrogen atom has one electron and one place left in its shell. It can give the electron away, share it, or take a second one, and it does all three, depending on its partner. In hydrogen chloride hydrogen is the positive end of the bond; in lithium hydride it is the negative ion; dissolved in palladium it is neither a molecule nor an ordinary ion. This is why hydrogen has no natural family in the periodic table and forms compounds with most of the other elements.

The picture to keep in mind is a very small atom without an inner shell. Take away its electron and a bare nucleus is left, about a hundred thousand times smaller than an atom. No other element does that in ordinary chemistry, and much of what is peculiar in hydrogen follows from it.

## Where to put hydrogen in the table

Its configuration $1s^1$ resembles that of the alkali metals, and it is one electron short of a noble gas, like the halogens. Neither comparison goes far.

- **Against group 1.** The ionisation energy of hydrogen is $1312\unit{kJ/mol}$ ($13.60\unit{eV}$), that of lithium $520\unit{kJ/mol}$. No shell of inner electrons screens the nucleus. Under ordinary conditions hydrogen is therefore not a metal but a gas of $\mathrm{H_2}$ molecules, and free $\mathrm{H^+}$ does not occur in condensed matter: in water it is bound to the solvent, and written $\mathrm{H_3O^+}$ or $\mathrm{H^+(aq)}$.
- **Against group 17.** Hydrogen can form the **hydride ion** $\mathrm{H^-}$, but reluctantly. The electron affinity (energy released on adding an electron) is $73\unit{kJ/mol}$, against $328\unit{kJ/mol}$ for fluorine, and its single bond, $436\unit{kJ/mol}$, must be broken first.

The cost of making one mole of gaseous anions from the element combines the two numbers, with $D$ the bond enthalpy of $\mathrm{X_2}$ and $A$ the electron affinity:

$$
\tfrac12\,\mathrm{X_2(g)} + \mathrm{e^-} \rightarrow \mathrm{X^-(g)}, \qquad \Delta H = \tfrac12 D - A
$$

For hydrogen this is $218.0 - 72.8 = +145\unit{kJ/mol}$, for fluorine $79.4 - 328.2 = -249\unit{kJ/mol}$. The left panel of the figure shows that all the halogens gain energy in this step, while hydrogen pays. An ionic hydride can form only if something else repays the bill.

![Left: enthalpy of making one mole of gaseous anions from the element, about minus 188 to minus 249 kJ/mol for the halogens but plus 145 for hydrogen. Right: the same balance continued to a crystal, for lithium hydride and lithium fluoride. The gaseous ions of the hydride lie higher (825 against 431 kJ/mol) and its lattice returns less (915 against 1047), so its formation enthalpy is only minus 90.5 kJ/mol.](../../../figures/inorganic-chemistry/main-group-elements/hydride-and-halide-ion-energies.svg)

## Three isotopes

Natural hydrogen is almost all **protium**, $\mathrm{^1H}$, with one proton as nucleus. About one atom in $7000$ is **deuterium**, $\mathrm{^2H}$ or D, which also has a neutron; the fraction varies slightly between natural waters. **Tritium**, $\mathrm{^3H}$ or T, with two neutrons, is radioactive with a half-life of $12.3$ years and occurs in minute traces.

Isotopes of an element have nearly the same chemistry, but here the masses differ by factors of two and three, more than for any other element, and the differences can be seen. They come from vibration. A bond cannot be at rest: even in its lowest state it keeps the **zero-point energy**, $\tfrac12 hc\tilde\nu$ in the harmonic approximation, where $\tilde\nu$ is the wavenumber of the vibration. The bonding electrons are the same in $\mathrm{H_2}$ and $\mathrm{D_2}$, so the spring is the same, but $\tilde\nu$ is proportional to $1/\sqrt\mu$, where $\mu$ is the [reduced mass](../../mechanics/gravitation-and-central-forces/reduced-mass.md), which doubles. With [$\tilde\nu = 4401\unit{cm^{-1}}$](../../atomic-molecular-optical-physics/molecules/born-oppenheimer-approximation.md) for $\mathrm{H_2}$,

$$
E_0(\mathrm{H_2}) = 26.3\unit{kJ/mol}, \qquad E_0(\mathrm{D_2}) = \frac{26.3}{\sqrt2} = 18.6\unit{kJ/mol}
$$

The molecule $\mathrm{D_2}$ starts lower in the same well, so its bond costs almost $8\unit{kJ/mol}$ more to break. For the same reason a reaction whose slow step breaks a bond to H commonly goes more slowly with D, a *kinetic isotope effect*. Small differences of this kind also make the electrolysis of water release H in preference to D, which leaves the remaining water richer in deuterium.

## Ionic, covalent and metallic hydrides

Compounds of hydrogen with another element are called hydrides in the broad sense. Three classes cover most of them, with gradual borders.

**Ionic (saline) hydrides** form with the alkali metals and with calcium, strontium and barium. They are crystals of metal cations and $\mathrm{H^-}$; lithium hydride has the structure of sodium chloride. Hydride is a very strong base, stronger than hydroxide, and a strong reducing agent. With water it reacts at once:

$$
\mathrm{CaH_2(s) + 2\,H_2O(l) \rightarrow Ca(OH)_2(s) + 2\,H_2(g)}
$$

Half of the hydrogen released was at oxidation number $-1$ and half at $+1$; both end at $0$. One can call this an acid-base reaction ($\mathrm{H^-}$ takes a proton from water) or a redox reaction, and both descriptions are right.

**Covalent (molecular) hydrides** form with the elements of groups 14 to 17 and with boron. The partial charge on hydrogen follows the [electronegativity](../../general-chemistry/atoms-and-amounts/electronegativity.md) of its partner, $2.20$ being the value of hydrogen on the Pauling scale. In $\mathrm{HCl}$ and $\mathrm{H_2O}$ hydrogen is the positive end; in silane, $\mathrm{SiH_4}$, the negative one. They can also be sorted by [counting electrons](../../general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures.md). $\mathrm{CH_4}$ has exactly the electrons its four bonds need; $\mathrm{NH_3}$, $\mathrm{H_2O}$ and $\mathrm{HF}$ have lone pairs left over, which make them bases and allow *hydrogen bonding*; the simplest boron hydride, $\mathrm{B_2H_6}$, has too few for ordinary two-electron bonds, a problem treated in *Boron group*. Beryllium and magnesium hydrides lie between the ionic and the covalent class.

**Metallic (interstitial) hydrides** form with many transition metals, lanthanides and actinides. The $\mathrm{H_2}$ molecule splits on the surface and atoms enter the holes between the metal atoms. The composition often varies continuously with the pressure of hydrogen, and the solid usually keeps a metallic look and conductivity. In steels the entry of hydrogen is harmful, because it makes the metal brittle.

## Worked example 1: why lithium hydride is only just stable

Follow the formation of $\mathrm{LiH}$ from the elements at $25\unit{^\circ C}$, per mole.

1. Vaporise lithium: $+159.3\unit{kJ}$.
2. Ionise it: $+520.2\unit{kJ}$.
3. Make $\mathrm{H^-(g)}$: $+145.2\unit{kJ}$.

The gaseous ions lie $824.7\unit{kJ}$ above the elements. The measured formation enthalpy is $-90.5\unit{kJ/mol}$, so when the ions assemble they release

$$
824.7 + 90.5 = 915.2\unit{kJ/mol}
$$

The same steps for $\mathrm{LiF}$ (step 3 gives $-248.8\unit{kJ}$, formation enthalpy $-616.0\unit{kJ/mol}$) put the ions at $430.8\unit{kJ}$ and the lattice at $1046.8\unit{kJ/mol}$. The two lattices differ by $132\unit{kJ/mol}$, but the anions differ by $394\unit{kJ/mol}$. The hydride is much less stable than the fluoride mainly because $\mathrm{H^-}$ is expensive to make. It also explains why hydrides are such vigorous reagents: for $\mathrm{LiH(s) + H_2O(l) \rightarrow LiOH(s) + H_2(g)}$ the tabulated values give $\Delta H^\circ = -111\unit{kJ/mol}$ and $\Delta G^\circ = -136\unit{kJ/mol}$.

## Worked example 2: hydrogen inside palladium

At ordinary pressure and temperature palladium takes up hydrogen to a composition near $\mathrm{PdH_{0.7}}$. How much gas is that? One mole of palladium ($106.4\unit{g}$, density $12.0\unit{g/cm^3}$) occupies $8.87\unit{cm^3}$ and holds $0.35\unit{mol}$ of $\mathrm{H_2}$. As a gas at $25\unit{^\circ C}$ and $1\unit{bar}$, at $24.8\unit{L/mol}$, this would fill $8.68\unit{L}$, or

$$
\frac{8680\unit{cm^3}}{8.87\unit{cm^3}} \approx 980
$$

times the volume of the metal. Reported values are about $900$, in fair agreement for a composition that is only approximate. Yet the hydrogen makes up only $0.66\%$ of the mass, which is why a palladium tank would be a poor way to carry fuel.

## Production and uses

Hydrogen is abundant on Earth only in compounds, above all water, so it must be made, and the energy has to come from somewhere.

**Steam reforming** of natural gas over a nickel catalyst, followed by the **water-gas shift**, is the main industrial route:

$$
\mathrm{CH_4(g) + H_2O(g) \rightleftharpoons CO(g) + 3\,H_2(g)} \qquad \Delta H^\circ = +206\unit{kJ/mol}
$$

$$
\mathrm{CO(g) + H_2O(g) \rightleftharpoons CO_2(g) + H_2(g)} \qquad \Delta H^\circ = -41\unit{kJ/mol}
$$

The first reaction absorbs heat and raises the entropy by $215\unit{J/(mol\,K)}$, so $\Delta G^\circ$ changes sign near $206\,000/215 \approx 960\unit{K}$, taking both values as constant. Reformers do run hot, and the shift is done at lower temperature because it is exothermic. In total each methane gives four $\mathrm{H_2}$ and one $\mathrm{CO_2}$: at least $5.5\unit{kg}$ of carbon dioxide per kilogram of hydrogen, and more in practice, because fuel is burnt to supply the heat.

**Electrolysis of water** gives purer hydrogen, but the bill of $286\unit{kJ}$ per mole of $\mathrm{H_2}$ must be paid, mostly as electricity. Its climate benefit depends on how that electricity is made.

By one textbook estimate two thirds of the hydrogen produced goes into *ammonia synthesis*. Other large uses are the refining of petroleum, methanol, and the hydrogenation of organic compounds. Hydrogen also reduces heated metal oxides, as in $\mathrm{CuO + H_2 \rightarrow Cu + H_2O}$. As a fuel it is light but bulky: burning it to liquid water releases $142\unit{MJ/kg}$, against $56\unit{MJ/kg}$ for methane, but at equal temperature and pressure only $11.5$ against $35.9\unit{kJ/L}$. That is why it is compressed or liquefied. Mixtures with air ignite very easily over a wide range of compositions.

## Common mistakes and limits

- **Giving hydrogen $+1$ in every compound.** With less electronegative metals it is $-1$.
- **Calling every hydride basic.** $\mathrm{HCl}$ and $\mathrm{NaH}$ are both compounds of hydrogen, and behave in opposite ways.
- **Taking hydrogen as an energy source.** On the scale of industry it is a carrier: it returns at most the energy spent in making it.
- **Treating the classes as sharp.** The charge on hydrogen varies continuously, and "ionic" means mostly ionic.
- **Reading reactivity from enthalpy alone.** A mixture of $\mathrm{H_2}$ and $\mathrm{O_2}$ can sit unchanged at room temperature for a very long time, since the strong H–H bond makes the first step slow. A spark or a catalyst changes that.

## Connections

The page uses the electron bookkeeping of [redox reactions](../../general-chemistry/chemical-reactions/redox-reactions.md) and the shared pairs of [covalent bonding](../../general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures.md). The comparison of the cycles for $\mathrm{LiH}$ and $\mathrm{LiF}$ is developed in *Lattice energy and the Born-Haber cycle*. The *alkali metals* continue the story of the $s^1$ configuration, the *boron group* explains the bridging hydrogens of diborane, and *ammonia synthesis* shows what most of the hydrogen is for.
