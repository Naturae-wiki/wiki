---
id: geology/geomorphology/karst-and-caves
title: "Karst and caves"
summary: "Landscapes made by dissolution of limestone: sinkholes, caves, speleothems, disappearing streams and tower karst."
prerequisites: [geology/weathering-and-sedimentary-rocks/chemical-weathering, geology/weathering-and-sedimentary-rocks/carbonate-sedimentary-rocks]
tags: [karst, caves, limestone, speleothems, geomorphology]
aliases: ["carsismo", "paesaggio carsico", "grotte e speleotemi"]
references:
  - title: "Karst"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Karst
    license: CC-BY-SA-4.0
    note: "Checked: dissolution reactions, conditions favouring karst, dolines, poljes, towers, tracer speeds of 0.8 to 11.3 km per day, sulfuric acid caves, name and Cvijic 1893."
  - title: "Cave"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Cave
    license: CC-BY-SA-4.0
    note: "Checked: solutional caves, passage patterns, lava tubes, Mammoth Cave 675.9 km, Veryovkina 2204 m, Lechuguilla and Carlsbad formed by rising hydrogen sulfide."
  - title: "Speleothem"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Speleothem
    license: CC-BY-SA-4.0
    note: "Checked: degassing reaction, types of speleothem, uranium-thorium and radiocarbon dating, oxygen and carbon isotopes as climate records over about 500,000 years."
  - title: "Calcite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Calcite
    license: CC-BY-SA-4.0
    note: "Checked: calcite dissolves in water with carbon dioxide, precipitates when the gas is lost, and is less soluble in warmer water."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

On a limestone plateau it may rain heavily all year and yet there is hardly a stream to be seen. The water vanishes into cracks and pits, runs through the rock in tunnels and comes out, sometimes kilometres away, as a river already fully grown. Such a landscape, shaped by dissolving rock rather than by grinding it, is called **karst**, after the plateau between Italy and Slovenia. Its two signs are drainage that runs underground and closed hollows at the surface. The key is a weak acid made from water and carbon dioxide, and the fact that it can both take limestone away and put it back.

## The chemistry: carbon dioxide is the control

Rain takes up a little carbon dioxide from the air. Water passing through soil takes up far more, because roots and microbes make soil air rich in the gas. It then dissolves calcite, the mineral of limestone:

$$
\mathrm{CaCO_3(s) + CO_2(g) + H_2O(l) \rightleftharpoons Ca^{2+}(aq) + 2\,HCO_3^-(aq)} .
$$

The arrow runs both ways. More $\mathrm{CO_2}$ pushes it to the right and dissolves rock. Loss of $\mathrm{CO_2}$ pushes it to the left and deposits calcite.

How much can water hold? The equilibrium constant is a combination of four others: the [solubility product](../../general-chemistry/equilibrium-acids-and-bases/solubility-equilibria.md) of calcite $K_{sp}$, the two [acid constants of carbonic acid](../../general-chemistry/equilibrium-acids-and-bases/polyprotic-acids.md) and Henry's constant $K_\text H$ for the gas. At $25\unit{^\circ C}$,

$$
K = \frac{K_{sp}K_{a1}K_\text H}{K_{a2}} = \frac{3.3\times10^{-9}\times4.3\times10^{-7}\times0.034}{4.7\times10^{-11}} = 1.03\times10^{-6} .
$$

(The table value $K_{sp} = 8.7\times10^{-9}$ used on the solubility page is an older one. It would raise the results below by a factor of 1.4.) Each $\mathrm{Ca^{2+}}$ comes with two $\mathrm{HCO_3^-}$, so if $c$ is the dissolved calcium in $\mathrm{mol/L}$ and $p$ the pressure of $\mathrm{CO_2}$ in $\mathrm{bar}$, then $c\,(2c)^2 = Kp$ and

$$
c = \left(\frac{Kp}{4}\right)^{1/3} .
$$

Water in contact with open air, $p = 4.25\times10^{-4}\unit{bar}$, reaches $4.8\times10^{-4}\unit{mol/L}$, or $48\unit{mg}$ of $\mathrm{CaCO_3}$ per litre. Water in contact with soil air at $p = 0.02\unit{bar}$ reaches $173\unit{mg/L}$, 3.6 times more. These are ideal values. Cold water holds more, because calcite is one of the salts that become *less* soluble on warming.

## How cracks become caves

Solid limestone lets almost no water through. The water uses joints and the planes between beds, and every crack it follows is slowly enlarged. The flow through a narrow slot, at a given pressure gradient, grows as the cube of its width ([Poiseuille flow](../../fluid-dynamics/viscous-fluids/poiseuille-and-couette-flow.md)). A crack twice as wide as its neighbour carries eight times as much fresh, unsaturated water and so grows faster still. A few routes win and become **conduits**, while thousands of cracks stay narrow. This selection is why dense, fractured limestone makes good karst. Chalk, whose fine pores spread the flow, generally does not.

Water that is already saturated can become aggressive again. The curve of $c$ against $p$ bends downwards. When two saturated waters with different $\mathrm{CO_2}$ mix, the mixture lies on the straight line between them, below the curve, and can dissolve more. This **mixing corrosion** helps to explain large cavities deep in the rock.

![Left: sketch of a karst plateau in section, not to scale. A stream sinks into the limestone and returns at a spring; the upper passage was left dry when the water table fell and now fills with speleothems. Right: calcite that water can hold at 25 degrees Celsius against the pressure of carbon dioxide, computed from the formula in the text. Below the curve water dissolves limestone, above it calcite is deposited; an equal mixture of the two saturated waters (square) falls below the curve](../../../figures/geology/geomorphology/karst-section-and-calcite-solubility.svg)

Passages below the water table are full and are dissolved on all sides, giving rounded tubes. When a valley nearby deepens, the water table drops. The stream cuts down as a canyon or finds a lower route, and the old passage is left dry. Stacked levels in a cave can thus record steps in the lowering of the valley.

Not all caves are made from above. Lechuguilla Cave and Carlsbad Cavern in New Mexico were dissolved by sulfuric acid, formed where hydrogen sulfide rising from below met oxygenated groundwater. Gypsum and rock salt also form karst, without needing an acid.

## Landforms above

- **Karren** are grooves and runnels on bare rock. A *limestone pavement* is a flat surface cut into blocks by widened joints.
- **Dolines**, or sinkholes, are closed hollows. Some form gently, as the rock dissolves from the surface down. Others are sudden, when the roof of a cavity or the soil above it collapses. Coalescing dolines form an *uvala*.
- **Poljes** are large, flat-floored closed plains, often flooded in the wet season.
- **Sinking streams** enter the ground at a *ponor* and reappear at karst springs.
- **Tower and cone karst** are steep residual hills, left when more rock has gone than remains. The best known are in southern China and South-East Asia, where rain is heavy and vegetation supplies much $\mathrm{CO_2}$.

## How fast? Two estimates

**Lowering of a plateau.** Suppose $0.5\unit{m}$ of water per year drains through limestone and leaves saturated at $173\unit{g/m^3}$. Each square metre loses $86\unit{g}$ per year. Divided by a rock density of $2700\unit{kg/m^3}$ this is $0.032\unit{mm}$ per year, or $32\unit{m}$ in a million years. Water saturated only against open air would remove $9\unit{m}$. The result is proportional to the runoff, so wet regions lose limestone faster, and it is an average: part of the loss occurs at the surface and part underground.

**Growth of a stalagmite.** The same water drips into a ventilated cave whose air is close to the open atmosphere. It loses $\mathrm{CO_2}$ and can deposit up to $173 - 48 = 125\unit{mg/L}$. The cause is this escape of gas, not evaporation, since cave air is usually nearly saturated with vapour. One drop of $0.05\unit{mL}$ every $10\unit{s}$ brings $158\unit{L}$ per year and at most $20\unit{g}$ of calcite, or $7.3\unit{cm^3}$. Spread over a disc $10\unit{cm}$ across, that is $0.9\unit{mm}$ per year. It is an upper limit, because much of the calcite stays in the water or settles elsewhere. Under these conditions a stalagmite $1\unit{m}$ tall needs more than a thousand years.

## Speleothems as archives

Cave deposits are together called **speleothems**. *Stalactites* hang from the ceiling and start as thin hollow straws, *stalagmites* rise where drops land, and the two may join in a *column*. *Flowstone* coats walls and floors under sheets of water.

Stalagmites grow layer on layer in a protected place, so they keep a record. Uranium dissolves in water and thorium hardly does. New calcite therefore contains uranium but almost no thorium, and the thorium-230 that later grows in by [radioactive decay](../../nuclear-physics/decays/radioactive-decay-law.md) gives the age, provided the crystal has stayed closed. Oxygen and carbon isotopes in the dated layers trace changes in rainfall, temperature and vegetation over about the last 500 ka. The same isotopic value can have more than one cause, so interpretation needs care.

## Water, hazards and evidence

Underground routes are found by putting dye into a sinking stream and watching the springs. In the Edwards Aquifer in Texas such tests gave $0.8$ to $11.3\unit{km}$ per day, far quicker than flow through sand. Pollution arrives just as fast and almost unfiltered. Exploration gives the scale of the conduits: Mammoth Cave in Kentucky has $676\unit{km}$ of surveyed passages, and Veryovkina Cave in Abkhazia is about $2200\unit{m}$ deep. Collapse sinkholes are the main ground hazard, and there may be little warning.

## Common mistakes and limits

- **"Rain is acid enough by itself."** It does dissolve limestone, but the soil supplies most of the $\mathrm{CO_2}$ where there is a plant cover.
- **"Every cave is karst."** Lava tubes, sea caves and gaps between fallen blocks form in other ways.
- **Assuming one water table.** In karst neighbouring wells can stand at different levels, and models that assume uniform porosity are not suitable.
- **Reading age from size.** Growth depends on drip rate and chemistry. A date needs a measurement.
- **Taking the equilibrium value as reached.** Fast water in wide conduits often leaves before it is saturated.

## Connections

The dissolving reaction is one case of [chemical weathering](../weathering-and-sedimentary-rocks/chemical-weathering.md), acting on [carbonate rocks](../weathering-and-sedimentary-rocks/carbonate-sedimentary-rocks.md). Flow and storage are treated in [karst hydrogeology](../../hydrology/groundwater/karst-hydrogeology.md), climate records in [tree rings, corals and speleothems](../../climate-science/paleoclimate/tree-rings-corals-and-speleothems.md), and other ways of lowering the land in [landscape evolution](landscape-evolution.md).
