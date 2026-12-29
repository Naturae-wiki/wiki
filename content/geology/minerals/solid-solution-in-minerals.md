---
id: geology/minerals/solid-solution-in-minerals
title: "Solid solution in minerals"
summary: "Substitution of ions of similar size and charge, end-members, exsolution and binary phase diagrams such as the plagioclase loop."
prerequisites: [geology/minerals/silicate-mineral-structures, thermodynamics/thermodynamic-phase-transitions/phase-diagrams]
tags: [solid-solution, plagioclase, exsolution, phase-diagram, mineralogy]
aliases: ["soluzioni solide nei minerali", "vicarianza isomorfa", "miscele isomorfe"]
references:
  - title: "Plagioclase"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Plagioclase
    license: CC-BY-SA-4.0
    note: "Checked: coupled Ca-Al for Na-Si substitution, formula, names by anorthite content, specific gravity, zoning, solid richer in anorthite than the melt, exsolution in labradorite."
  - title: "Solid solution"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Solid_solution
    license: CC-BY-SA-4.0
    note: "Checked: definition, substitutional and interstitial types, 15 percent size rule and other conditions, Vegard's law, olivine series, exsolution of alkali feldspar into perthite."
  - title: "Lever rule"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lever_rule
    license: CC-BY-SA-4.0
    note: "Checked: the rule and its derivation from conservation of mass."
  - title: "Feldspar"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Feldspar
    license: CC-BY-SA-4.0
    note: "Checked: alkali feldspar and plagioclase series, limited mixing of K-feldspar with anorthite, scales of perthite, slow unmixing of plagioclase."
  - title: "Olivine"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Olivine
    license: CC-BY-SA-4.0
    note: "Checked: forsterite and fayalite end-members, melting near 1900 and 1200 degrees Celsius, the Fo notation."
  - title: "Magma"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Magma
    license: CC-BY-SA-4.0
    note: "Checked: melting point of pure anorthite, 1553 degrees Celsius."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two crystals of olivine from two lavas look alike, have the same structure and carry the same name, yet a chemical analysis finds much more iron in one than in the other. Neither is impure. In olivine, magnesium and iron sit in the same positions of the crystal, and either ion can fill any of them. Most rock-forming minerals behave like this: the framework is fixed, while the occupants of some positions vary. The proportions depend on the composition and temperature of the surroundings in which the crystal grew.

## Sites, ions and end-members

A **solid solution** is a single crystalline phase whose composition can vary because different ions share the same kind of site at random, or nearly so. The pure compositions at the limits are the **end-members**. For olivine they are forsterite, $\mathrm{Mg_2SiO_4}$, and fayalite, $\mathrm{Fe_2SiO_4}$. A comma in a formula, as in $\mathrm{(Mg,Fe)_2SiO_4}$, means that the two ions share a site. A composition is given in mole per cent of an end-member: $\mathrm{Fo_{70}}$ has $70\%$ of its sites for magnesium and iron filled by magnesium.

Which ions can replace each other? In the [silicate structures](silicate-mineral-structures.md) each cation sits in a cage of oxygen ions. A substitute must fit the cage without straining it much, and the crystal must stay electrically neutral. This gives three working rules.

- **Size.** Radii that differ by less than about $15\%$ usually allow extensive mixing. For six oxygen neighbours, $\mathrm{Mg^{2+}}$ has a radius of $72\unit{pm}$ and $\mathrm{Fe^{2+}}$ of $78\unit{pm}$, a difference of $8\%$: the olivine series is complete. $\mathrm{Na^+}$ ($102\unit{pm}$) and $\mathrm{K^+}$ ($138\unit{pm}$) differ by $35\%$, and mix freely only when hot.
- **Charge.** The total charge must be conserved. If one ion is replaced by another of different charge, a second substitution must compensate it.
- **Structure and temperature.** The end-members should have the same structure if the series is to be complete. High temperature favours mixing, because the [entropy of mixing](../../thermodynamics/open-and-chemical-systems/entropy-of-mixing.md) counts for more.

**Coupled substitution** is the way round the charge rule. In plagioclase feldspar, $\mathrm{Ca^{2+}}$ ($100\unit{pm}$) replaces $\mathrm{Na^+}$, which has almost the same size. The extra positive charge is cancelled in the framework, where $\mathrm{Al^{3+}}$ replaces $\mathrm{Si^{4+}}$:

$$
\mathrm{Na^+ + Si^{4+} \rightleftharpoons Ca^{2+} + Al^{3+}}
$$

The charges add to $5$ on both sides. The end-members are albite, $\mathrm{NaAlSi_3O_8}$ (Ab), and anorthite, $\mathrm{CaAl_2Si_2O_8}$ (An). With $x$ the mole fraction of anorthite, the formula is $\mathrm{Na}_{1-x}\mathrm{Ca}_x\mathrm{Al}_{1+x}\mathrm{Si}_{3-x}\mathrm{O_8}$. Check the charge: $(1-x)+2x+3(1+x)+4(3-x)=16$ for any $x$, which balances eight $\mathrm{O^{2-}}$. The series is divided by convention at 10, 30, 50, 70 and $90\%$ of anorthite into albite, oligoclase, andesine, labradorite, bytownite and anorthite.

## The plagioclase loop

A pure mineral melts at one temperature. A solid solution melts over a range, because melt and crystals in equilibrium have different compositions. On a [phase diagram](../../thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md) of temperature against composition, at constant pressure, two curves join the melting points of the end-members. Above the **liquidus** all is melt; below the **solidus** all is crystal; between them both are present. A horizontal line across the gap, a **tie line**, joins the compositions of coexisting melt and crystals.

The shape can be estimated. Suppose that melt and crystal are both ideal solutions, with anorthite fractions $x^\text{l}$ and $x^\text{s}$. The same argument as for [metal alloys](../../physical-chemistry/mixtures-and-interfaces/solid-liquid-phase-diagrams.md) gives, for each end-member $i$ with melting temperature $T_i$ and molar enthalpy of fusion $\Delta H_i$,

$$
\frac{x_i^\text{l}}{x_i^\text{s}} = K_i,\qquad
K_i=\exp\left[-\frac{\Delta H_i}{R}\left(\frac1T-\frac1{T_i}\right)\right].
$$

Since the fractions of albite are $1-x^\text{l}$ and $1-x^\text{s}$, the two equations have the solution

$$
x^\text{s}=\frac{1-K_\text{Ab}}{K_\text{An}-K_\text{Ab}},\qquad x^\text{l}=K_\text{An}\,x^\text{s}.
$$

Take $1553\unit{^\circ C}$ and $133\unit{kJ/mol}$ for anorthite, and $1118\unit{^\circ C}$ and $62.8\unit{kJ/mol}$ for albite. The left panel shows the result. Anorthite melts at the higher temperature, so the crystals are always richer in anorthite than the melt beside them.

![Left: melting loop of dry plagioclase at atmospheric pressure, calculated for ideal melt and crystals. The tie line at 1400 degrees Celsius joins melt L to crystals S, and the dotted line is a mixture with 50 percent anorthite. Right: a simplified symmetric model of unmixing in alkali feldspar with its top set at 650 degrees Celsius; inside the curve one feldspar splits into the two compositions at the ends of a tie line.](../../../figures/geology/minerals/plagioclase-loop-and-solvus.svg)

## Cooling a melt, slowly and fast

**Example.** Cool a melt with $50\%$ anorthite.

1. At about $1454\unit{^\circ C}$ it reaches the liquidus. The first crystals have $83\%$ anorthite.
2. At $1400\unit{^\circ C}$, $K_\text{An}=0.449$ and $K_\text{Ab}=2.50$. The equations give crystals with $x^\text{s}=0.73$ and melt with $x^\text{l}=0.33$. The amounts follow from conservation of anorthite: if $f$ is the fraction of crystals, $0.50=f x^\text{s}+(1-f)x^\text{l}$. This is the **lever rule**,

$$
f=\frac{0.50-x^\text{l}}{x^\text{s}-x^\text{l}}=\frac{0.50-0.328}{0.731-0.328}=0.43 .
$$

3. At $1300\unit{^\circ C}$ the crystals have $54\%$ anorthite, the melt $13\%$, and $91\%$ is solid.
4. At about $1283\unit{^\circ C}$ the last melt, with only $11\%$ anorthite, disappears. The crystals now have $50\%$ anorthite, as they must.

Along this path every crystal has to change its composition right through, again and again. That requires calcium and aluminium to be exchanged for sodium and silicon by [diffusion in the solid](../../materials-engineering/microstructure-and-metals/solid-state-diffusion.md), which is very slow. In real magmas the older core often survives and each new layer grows with the composition in equilibrium with the present melt. The result is **normal zoning**: a calcium-rich core and a sodium-rich rim.

The cores no longer react, so the melt evolves further. In the extreme case nothing already solid reacts. Conservation of anorthite as a small amount of melt freezes gives $\dd F/F=\dd x^\text{l}/(x^\text{s}-x^\text{l})$, where $F$ is the fraction still molten. Integrated numerically along the loop, it leaves $39\%$ of melt at $1300\unit{^\circ C}$, against $9\%$ at equilibrium, and some melt remains almost down to the melting point of albite. This is why separating crystals from melt can make sodium-rich magmas, the subject of [Bowen's reaction series](../igneous-rocks-and-volcanism/bowens-reaction-series.md) and [magmatic differentiation](../igneous-rocks-and-volcanism/magmatic-differentiation.md).

## Exsolution: unmixing in the solid

Below the solidus a solid solution can still change. If unlike neighbours strain the crystal, mixing costs enthalpy, and only entropy keeps the ions mixed. On cooling, the term $T\Delta S$ shrinks, and at some temperature two crystals of different composition become more stable than one. The splitting is called **exsolution**, and the curve that bounds the region where two crystals coexist is the **solvus**.

Alkali feldspar, $\mathrm{(K,Na)AlSi_3O_8}$, is the standard case. The right panel uses the [regular solution](../../physical-chemistry/mixtures-and-interfaces/regular-solutions.md), the simplest model, with interaction parameter $\Omega=2RT_c$. For $T_c=923\unit{K}$, $\Omega=15.4\unit{kJ/mol}$. At $400\unit{^\circ C}$ it predicts feldspars with $10\%$ and $90\%$ of the potassium end-member. A crystal with $30\%$ would become $25\%$ potassium feldspar and $75\%$ sodium feldspar by the lever rule. The real solvus is not symmetric and moves with pressure, so these numbers show the principle rather than measured compositions.

The ions move only short distances, so the products grow as thin parallel sheets, or lamellae, inside the old crystal. Streaks of sodium feldspar in potassium feldspar form **perthite**. In many granites they are visible to the naked eye. Potassium feldspar and anorthite, which differ in both size and charge, hardly mix at all.

Plagioclase unmixes too, but the exchange involves aluminium and silicon in the framework and is much slower, so the intergrowths are usually too fine for a light microscope. In some labradorite the lamellae are about as thick as a wavelength of visible light, and [interference](../../optics/wave-optics/thin-film-interference.md) between reflections gives its play of colours.

## How composition is measured

Many properties vary smoothly along a series. The specific gravity of plagioclase rises from $2.62$ in albite to $2.76$ in anorthite. If the change is taken as linear, a crystal with $2.69$ has $(2.69-2.62)/(2.76-2.62)=50\%$ anorthite. An error of $0.01$ in specific gravity shifts the answer by $7$ percentage points. Refractive index and the extinction angle seen with [polarised light](optical-mineralogy.md) do better. X-ray diffraction measures the size of the unit cell, which often changes nearly in proportion to composition (*Vegard's law*). An electron microprobe analyses spots a few micrometres wide and maps zoning directly.

## Common mistakes and limits

- **"The first crystals have the composition of the melt."** They lie at the other end of the tie line. The two coincide only for a pure end-member, or at a special composition where the curves touch.
- **"The crystal follows the liquidus."** The melt follows the liquidus; crystals in equilibrium follow the solidus.
- **Using the loop as a thermometer for lavas.** The diagram describes dry melts of pure plagioclase. In a real magma the other components, and above all dissolved water, lower the temperatures strongly and change the composition of the crystals.
- **"A uniform crystal is at equilibrium."** Rapid cooling can preserve a mixed crystal far below its solvus, as in the alkali feldspars of many lavas.
- **The model.** Ideal mixing ignores the partial ordering of aluminium and silicon, so the calculated loop is an estimate, not a fit to experiments.

## Connections

Solid solution explains the range of compositions in [feldspars](feldspars-and-quartz.md) and in the [olivines, pyroxenes, amphiboles and micas](ferromagnesian-silicates.md). In metamorphic rocks, the way iron and magnesium divide between garnet and biotite depends on temperature, which helps to reconstruct [pressure-temperature-time paths](../metamorphism/pressure-temperature-time-paths.md).
