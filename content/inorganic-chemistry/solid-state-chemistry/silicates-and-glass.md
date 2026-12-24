---
id: inorganic-chemistry/solid-state-chemistry/silicates-and-glass
title: "Silicates and glass"
summary: "Silicon-oxygen tetrahedra joined into chains, sheets and frameworks, and the disordered network of glass with its modifiers."
prerequisites: [inorganic-chemistry/main-group-elements/carbon-group]
tags: [solid-state-chemistry, silicates, glass, silica, network-modifiers]
aliases: ["silicati", "vetro", "silicati e vetri"]
references:
  - title: "Chemistry 2e, Structure and General Properties of the Metalloids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68831/index.cnxml"
    license: "CC-BY-4.0"
    note: "Corner-sharing tetrahedra, abundance of silicon in the crust, silica glass on cooling the melt, low expansion, borosilicate glass, action of HF and hot base."
  - title: "Soda–lime glass"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Soda%E2%80%93lime_glass"
    license: "CC-BY-SA-4.0"
    note: "Typical composition range, glass transition of 564 to 573 °C, viscosity near 500 °C (1e14 poise), roles of soda and lime, green colour from iron."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Sand, granite, clay, asbestos, talcum powder and the window in front of you have one building block in common: a silicon atom surrounded by four oxygen atoms. Oxygen and silicon are the two most abundant elements of the Earth's crust, and most of the crust is made of these small tetrahedra, linked in different ways and with metal ions in between.

Two ideas are enough to find one's way among hundreds of minerals. The first is that tetrahedra are joined through their corners, by sharing oxygen atoms. The second is a count: *how many of its four oxygens does each silicon share?* That number, from zero to four, fixes the formula and the charge of the silicate, and tells us much about whether the material is fibrous, flaky or hard. The same count describes glass, in which the links are the same but the regular order is missing.

## The tetrahedron and the bridge

In nearly all silicates silicon has four oxygen neighbours at the corners of a tetrahedron, at about $161\unit{pm}$. As the page on the [carbon group](../main-group-elements/carbon-group.md) shows, silicon gains more from four single Si–O bonds than from two double ones, so it does not form small molecules like $\mathrm{CO_2}$.

An oxygen atom can belong to one silicon or to two:

- a **bridging oxygen** forms the link Si–O–Si and carries no net charge in the usual count;
- a **non-bridging oxygen** is bonded to one silicon and carries, formally, a charge $-1$, balanced by a metal ion nearby.

Silicate tetrahedra share corners, very rarely edges and not faces. Sharing an edge would bring two strongly positive silicon atoms too close together.

## From the number of bridges to the formula

Let $b$ be the number of bridging oxygens around a silicon atom, or its average if not all silicons are alike. Each bridging oxygen is shared by two silicons and counts one half; the other $4-b$ count fully. The number of oxygens per silicon is

$$
\frac{N_\mathrm{O}}{N_\mathrm{Si}} = \frac b2 + (4-b) = 4 - \frac b2 .
$$

With silicon counted as $+4$ and oxygen as $-2$, the charge per silicon is $4 - 2(4-b/2) = -(4-b)$: one negative charge for each non-bridging oxygen, as it must be. The general unit is $\mathrm{SiO}_{4-b/2}$ with charge $-(4-b)$.

| $b$ | Unit | Shape of the anion | Example |
|---|---|---|---|
| 0 | $\mathrm{SiO_4^{4-}}$ | separate tetrahedra | forsterite, $\mathrm{Mg_2SiO_4}$ |
| 1 | $\mathrm{Si_2O_7^{6-}}$ | pairs | thortveitite, $\mathrm{Sc_2Si_2O_7}$ |
| 2 | $\mathrm{SiO_3^{2-}}$ | rings or endless chains | beryl (ring), $\mathrm{Be_3Al_2Si_6O_{18}}$; diopside (chain), $\mathrm{CaMgSi_2O_6}$ |
| 2.5 | $\mathrm{Si_4O_{11}^{6-}}$ | double chains | the amphiboles |
| 3 | $\mathrm{Si_2O_5^{2-}}$ | sheets | talc, $\mathrm{Mg_3Si_4O_{10}(OH)_2}$ |
| 4 | $\mathrm{SiO_2}$ | three-dimensional framework | quartz |

![Top: silicate anions seen from above, one triangle for each tetrahedron; oxygens shared by two silicons are filled, the others open, and chains and sheets continue beyond the drawing. Bottom left: the average number of bridging oxygens per silicon falls from 4 for pure silica to 3, 2 and 0 as metal oxides are added; the window glass of the example lies at 3.17. Bottom right: sodium oxide turns one bridge into two non-bridging oxygens.](../../../figures/inorganic-chemistry/solid-state-chemistry/silicate-anions-and-glass-network.svg)

**Reading a formula.** The calculation also runs backwards. In diopside there are $6/2 = 3$ oxygens per silicon, so $b = 2(4-3) = 2$. In talc two of the twelve oxygens belong to hydroxide ions that are not bonded to silicon; the remaining $10/4 = 2.5$ give $b=3$, a sheet. The formula alone cannot tell a ring from a chain, since $b=2$ for both. That needs a structure determination by X-ray diffraction.

**From structure to properties.** Bonds within the silicate anion are strong, while the forces between anions, through the metal ions, are usually weaker. Minerals with double chains can split into fibres; some forms of asbestos are of this kind. In talc the layers are electrically neutral and held together weakly, which makes it one of the softest minerals. In mica the layers are charged and potassium ions hold them together, so it is harder, but it still splits into thin sheets. Quartz, with links in all directions, is hard and has no easy plane of cleavage.

## Aluminium in place of silicon

Aluminium is similar enough in size to replace silicon at the centre of some tetrahedra. It brings one unit of nuclear charge less, so each $\mathrm{AlO_4}$ unit in a framework adds a charge of $-1$, which must be balanced by a metal ion in a nearby cavity:

$$
\mathrm{Si_4O_8} \;\longrightarrow\; \mathrm{[AlSi_3O_8]^-} \;\longrightarrow\; \mathrm{KAlSi_3O_8} .
$$

The last formula is potassium feldspar. All its tetrahedra share four corners, like those of quartz, although the formula looks like that of a salt. Here $b$ must be computed with silicon and aluminium together: $8$ oxygens for $4$ tetrahedral atoms give $b = 4$. The feldspars are the most abundant minerals of the crust. When the framework is open enough for the ions to move in and out, the result is a *zeolite*.

## Glass: the same bridges without the order

Quartz melts to a very viscous liquid. To crystallise again, the tetrahedra would have to break bridges and rearrange, which is slow. If the melt is cooled at an ordinary rate it becomes more and more viscous and finally rigid, with the disorder of the liquid frozen in. The solid is a **glass**.

Short-range order survives: each silicon still has four oxygens at nearly the same distance. What varies is the angle at the bridging oxygen and the way tetrahedra are turned, so that after a few links the position of an atom can no longer be predicted. X-ray diffraction shows it: a glass gives a few broad haloes instead of sharp spots.

A glass has no melting point. It passes gradually from solid to liquid around the **glass transition temperature** $T_\mathrm{g}$, about $570\unit{^\circ C}$ for window glass. This interval of softness lets glass be blown and drawn, which a crystal with a sharp melting point does not allow.

Oxides are classified by their role:

- **Network formers** can build a glass by themselves: $\mathrm{SiO_2}$, $\mathrm{B_2O_3}$, $\mathrm{P_2O_5}$.
- **Network modifiers**, such as $\mathrm{Na_2O}$ and $\mathrm{CaO}$, supply oxide ions that cut the bridges:

$$
\mathrm{{\equiv}Si{-}O{-}Si{\equiv} + Na_2O \rightarrow 2\,{\equiv}Si{-}O^-\,Na^+} .
$$

Every unit of $\mathrm{Na_2O}$ removes one bridge and creates two non-bridging oxygens. With fewer links the melt flows more easily, and glass can be made at a much lower temperature than pure silica requires. Sodium alone goes too far, giving a glass that water attacks. Part of it is therefore replaced by calcium oxide, whose doubly charged ion is less mobile and holds two non-bridging oxygens. This is **soda-lime glass**, the material of windows and bottles.

## Worked example: how connected is window glass?

Take $100\unit{g}$ of a glass with $72\unit{g}$ of $\mathrm{SiO_2}$, $15\unit{g}$ of $\mathrm{Na_2O}$, $10\unit{g}$ of $\mathrm{CaO}$ and $3\unit{g}$ of $\mathrm{MgO}$, a composition close to common ones. Dividing by the molar masses ($60.08$, $61.98$, $56.08$ and $40.30\unit{g/mol}$) gives $1.198$, $0.242$, $0.178$ and $0.074\unit{mol}$. The modifiers add up to $0.495\unit{mol}$ of oxide.

Each mole of modifier gives two moles of non-bridging oxygen:

$$
4 - b = \frac{2\times0.495}{1.198} = 0.83, \qquad b = 3.17 .
$$

On average each silicon still has more than three bridges, more than in a sheet silicate, although $29\%$ of the oxide units are modifiers. The network runs through the whole piece, which is why the glass is rigid. In general, for a mole fraction $x$ of modifier, $b = 4 - 2x/(1-x)$. This is the curve in the figure. Its limits are right: $b=4$ for $x = 0$, and $b=0$ for $x=\tfrac23$, the composition $\mathrm{2\,M_2O\cdot SiO_2}$ of separate tetrahedra.

**Does window glass flow?** A liquid responds to a stress in a time of about $\tau = \eta/G$, with $\eta$ the viscosity and $G$ the shear modulus, about $3\times10^{10}\unit{Pa}$ for glass. A little above $500\unit{^\circ C}$ the viscosity is about $10^{13}\unit{Pa\,s}$, so

$$
\tau \approx \frac{10^{13}}{3\times10^{10}} \approx 3\times10^2\unit{s},
$$

a few minutes. This is why glass objects are kept near this temperature after shaping, to let internal stresses relax. Toward room temperature the viscosity rises so steeply that no flow is visible on any human time scale. Old panes that are thicker at one edge were made that way.

## Changing the recipe

- **Borosilicate glass** contains $\mathrm{B_2O_3}$ and less modifier. It expands less when heated and withstands sudden changes of temperature better.
- **Silica glass**, almost pure $\mathrm{SiO_2}$, expands even less and transmits ultraviolet light, but needs very high temperatures to be worked.
- **Colour** usually comes from small amounts of transition metal ions. The green tint of thick window glass is due to iron.
- **Chemical resistance.** Glass resists most acids. Hydrofluoric acid attacks it, because silicon forms very strong bonds with fluorine. Strong bases also attack it slowly, breaking the bridges with hydroxide ions.

## Common mistakes and limits

- **Reading $\mathrm{SiO_3^{2-}}$ as an ion like carbonate.** It is the repeat unit of a chain or ring, and each silicon has four oxygen neighbours, not three.
- **Taking the charges literally.** The Si–O bond is polar covalent. Charges of $+4$ and $-2$ are a device for counting.
- **Calling glass "amorphous" in the sense of structureless.** The tetrahedra are nearly perfect; the disorder is in how they are arranged.
- **Calling glass a slow liquid.** Below $T_\mathrm{g}$ it behaves as an elastic solid.
- **Using the average $b$ as if every silicon had it.** A real glass contains silicons with 2, 3 and 4 bridges. The formula also needs a correction when the glass contains much aluminium, which enters the network and uses up part of the modifier.

## Connections

The page follows the silicon branch of the [carbon group](../main-group-elements/carbon-group.md), as *allotropes of carbon* follows the carbon branch. *Zeolites and metal-organic frameworks* takes up the aluminosilicate framework and opens it into channels. The interplay of slow motion and temperature that freezes a glass appears again in *polymers*, which have a glass transition of their own. Coloured ions in glass are explained by *crystal field theory*.
