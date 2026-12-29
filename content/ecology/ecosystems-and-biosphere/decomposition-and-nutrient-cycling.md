---
id: ecology/ecosystems-and-biosphere/decomposition-and-nutrient-cycling
title: "Decomposition and nutrient cycling"
summary: "How dead matter returns its nutrients: decomposers, the rate of decay, and leaks from ecosystems."
prerequisites: [ecology/ecosystems-and-biosphere/primary-production]
tags: [decomposition, nutrient-cycling, litter, nitrogen, ecosystem-ecology]
aliases: [decomposizione della sostanza organica, ciclo dei nutrienti, mineralizzazione]
references:
  - title: "Biology 2e, Biogeochemical Cycles"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66705/index.cnxml"
    license: "CC-BY-4.0"
    note: "Ammonification, nitrification and denitrification; nitrogen fixation; phosphate from rock weathering; leaching of nitrogen and phosphate by water."
  - title: "Biology 2e, Aquatic Biomes"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66417/index.cnxml"
    license: "CC-BY-4.0"
    note: "Slow decomposition in bogs, where water is stagnant, short of oxygen and acidic."
  - title: "Faster N Release, but Not C Loss, From Leaf Litter of Invasives Compared to Native Species in Mediterranean Ecosystems"
    author: "Guido Incerti et al."
    url: "https://doi.org/10.3389/fpls.2018.00534"
    license: "CC-BY-4.0"
    note: "One-year litterbag study of 32 species: exponential decay model, decay slower with lignin and C:N, faster with nitrogen; release and immobilisation of nitrogen."
  - title: "Simulated atmospheric nitrogen deposition inhibited the leaf litter decomposition of Cinnamomum migao H. W. Li in Southwest China"
    author: "Xiao-Long Huang et al."
    url: "https://doi.org/10.1038/s41598-021-81458-3"
    license: "CC-BY-4.0"
    note: "Abstract read: added nitrogen slowed litter decay in one forest; lignin matters in the later stage."
  - title: "Plant litter"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Plant_litter"
    license: "CC-BY-SA-4.0"
    note: "Thin litter layer in tropical rainforest and thick one in boreal forest; litter animals; mesh bags to follow decay; exponential description."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Plants build tissue from carbon dioxide and mineral nutrients. Most of the nitrogen and phosphorus they take up in a year is not new to the ecosystem: it was in some other organism a short time before. The link between the two is **decomposition**, the breakdown of dead organic matter into simpler substances. Its end products are carbon dioxide, water and mineral ions such as ammonium and phosphate. Picture two loops with one shared step. Carbon goes back to the air, nutrients go back to the roots, and the same organisms drive both by feeding on the dead.

## Who does the work

Dead leaves, wood, roots, faeces and carcasses are together called **detritus**; plant remains on the ground are **litter**. Three processes act on them at once.

- **Leaching.** Rain dissolves and washes out sugars and loose ions, potassium in particular, often within days or weeks.
- **Fragmentation.** Earthworms, woodlice, millipedes, mites, springtails and other *detritivores* chew litter into small pieces. They digest only part of it, but expose new surface to microbes.
- **Chemical breakdown.** Fungi and bacteria secrete enzymes that cut cellulose, proteins and other polymers outside the cell, then absorb the small molecules. Fungi do much of this in leaf litter and wood, since hyphae can penetrate solid tissue. Lignin, an irregular polymer of aromatic units, is attacked effectively by rather few organisms, mainly certain fungi.

These organisms do not work for the plants. They oxidise carbon compounds to obtain energy, and keep the nutrients they need. What reaches the soil solution is the surplus.

## The rate of decay

The simplest description assumes that a constant fraction of the remaining mass $m$ disappears per unit time:

$$
\frac{\dd m}{\dd t} = -k\,m, \qquad m(t) = m_0\,e^{-kt},
$$

where $k$ is the **decay constant**, in $\mathrm{yr^{-1}}$. It is measured with **litterbags**: weighed litter is enclosed in mesh, left on the ground, and collected and weighed again later.

Suppose a bag held $10.0\unit{g}$ of dry leaves and holds $6.4\unit{g}$ after one year. Then

$$
k = \frac{1}{t}\ln\frac{m_0}{m} = \ln\frac{10.0}{6.4} = 0.45\unit{yr^{-1}} .
$$

Half is gone after $\ln 2/k = 1.6$ years, and the mean residence time of a gram is $1/k = 2.2$ years.

Now let litter fall continuously at a rate $L$ on ground that starts bare. The stock of dead matter $X$ follows

$$
\frac{\dd X}{\dd t} = L - kX, \qquad X(t) = \frac{L}{k}\left(1 - e^{-kt}\right).
$$

The first term is constant while the second grows with $X$, so the stock levels off at $X^* = L/k$. It reaches 95% of this value after $\ln 20/k \approx 3/k$. With $L = 400\unit{g/m^2}$ of carbon per year, the stock tends to $100\unit{g/m^2}$ for $k = 4\unit{yr^{-1}}$ and to $1600\unit{g/m^2}$ for $k = 0.25\unit{yr^{-1}}$. The input is the same and the layer sixteen times larger. This matches a familiar contrast: tropical rainforests produce much litter and have a thin litter layer, while boreal forests produce less and have a thick one.

![Two graphs against time. Left: dead matter building up from bare ground with the same litter input; for k = 0.25 per year it climbs slowly towards 1600 g of carbon per square metre, for k = 1 it levels at 400, for k = 4 at 100. Right: nitrogen left in litter. With C:N 100 it first rises to 1.7 times the initial amount, with C:N 50 to 1.1 times, then falls; with C:N 20 it falls from the start. Dots mark the change from uptake to release.](../../../figures/ecology/ecosystems-and-biosphere/litter-build-up-and-nitrogen-release.svg)

## What sets the rate

- **Climate.** Microbes work faster when it is warm, as long as they are moist. If the rate doubles for every 10 °C, a common rough rule, then soil at 25 °C has four times the $k$ of soil at 5 °C. Drought stops the process, and in Mediterranean climates most decay happens in the wet seasons.
- **Oxygen.** In waterlogged soil oxygen is used up faster than it diffuses in. Anaerobic breakdown is slower and lignin hardly decays. Bogs, which are also acidic and cold in many cases, therefore accumulate peat.
- **Litter quality.** Litter rich in nitrogen usually decays faster; litter rich in lignin decays more slowly. In a one-year study of 32 Mediterranean plant species, $k$ fell with lignin content and with the C:N ratio, and rose with nitrogen content.

## When nutrients are released, and when they are taken

Dead leaves can *gain* nitrogen while they lose mass. The reason is a mismatch in composition. Let the litter have a mass ratio of nitrogen to carbon $n$, and the microbes a ratio $n_\text{B}$. Of each gram of carbon taken up, microbes keep a fraction $e$ in new cells and respire $1 - e$. With that gram they obtain $n$ grams of nitrogen and need $e\,n_\text{B}$. The difference is

$$
\text{net release per gram of carbon taken up} = n - e\,n_\text{B} .
$$

If it is positive, the surplus is excreted as ammonium: **net mineralisation**. If it is negative, microbes draw ammonium or nitrate from the soil: **net immobilisation**. The balance is zero at the critical ratio

$$
(\mathrm{C{:}N})_\text{crit} = \frac{1}{e\,n_\text{B}} = \frac{(\mathrm{C{:}N})_\text{B}}{e}.
$$

For microbes with C:N of 10 and $e = 0.3$ this is $10/0.3 = 33$. Tree leaves fall with ratios from below 20 to above 100, because the tree withdraws part of the nitrogen before shedding them, and wood is far higher. So much litter starts on the immobilising side.

It does not stay there. Suppose dead microbes rejoin the litter, and let $c$ be the fraction of the initial carbon that remains. Respiration removes $1 - e$ of carbon per gram taken up, so for the nitrogen $N$ and carbon $C$ in the bag

$$
\frac{\dd N}{\dd C} = \frac{n - e\,n_\text{B}}{1 - e}, \qquad N = nC .
$$

Since $\dd N/\dd C = n + C\,\dd n/\dd C$, this becomes

$$
C\,\frac{\dd n}{\dd C} = \frac{e}{1-e}\,(n - n_\text{B}) \quad\Rightarrow\quad n = n_\text{B} + (n_0 - n_\text{B})\,c^{\,e/(1-e)} .
$$

As carbon is respired, $n$ rises towards the microbial value. For an initial C:N of 100, the critical ratio is reached when $c = 0.56$; until then the nitrogen in the litter grows to 1.7 times its initial amount, and only afterwards does it decline. With $k = 0.7\unit{yr^{-1}}$ this takes ten months. For an initial ratio of 20, release starts at once. Gardeners meet the same effect: straw dug into soil can starve a crop of nitrogen for a time, while clover feeds it.

The values of $e$ and $n_\text{B}$ vary with species and conditions, so 33 is a guide and not a constant of nature.

## The cycle and its leaks

The ammonium has several possible fates. Roots and their fungal partners may absorb it, and microbes may take it back. *Nitrifying* microbes may oxidise it to nitrite and then nitrate, and in wet, oxygen-poor soil *denitrifying* bacteria turn nitrate into nitrogen gas. Phosphate has no comparable gaseous path. It binds to iron, aluminium and calcium minerals, and is lost mainly with eroded particles.

No ecosystem is closed. Inputs come from rain, dust, nitrogen fixation and rock weathering; losses go by streams, gases, fire and harvest. Nitrate leaks most easily, because most temperate soils carry negative charge and hold ammonium but not nitrate.

Take illustrative numbers for a forest in a steady state: plants take up $U = 80$ and the losses are $O = 6\unit{kg}$ of nitrogen per hectare per year, balanced by equal inputs. Each time an atom becomes available, the chance that it leaks is $p = O/(U+O) = 0.070$. The mean number of uptakes before loss is

$$
\frac{1-p}{p} = \frac{U}{O} = 13 .
$$

An average atom goes round thirteen times. In the limit $O \to 0$ the cycle closes; when $U \to 0$ everything available is lost.

The second limit is approached when a forest is felled. Decay continues, often faster on the warmer and wetter ground, but uptake almost stops. In our example up to $80\unit{kg}$ is then released each year with few roots to catch it. How much of it reaches the stream varies: it depends on immobilisation, on denitrification and on how fast plants return. Regrowth closes the leak. The nutrients in the stream become an input to the waters below.

## Common mistakes and limits

- **"Decomposers recycle energy."** They recycle elements. The energy of the litter leaves as heat.
- **"Decomposition always frees nutrients."** Litter poor in nitrogen ties up nutrients first.
- **"One $k$ describes the whole decay."** Soluble compounds go first and lignin-rich remains last, so $k$ usually falls with time. A small part becomes soil organic matter that can persist for decades or centuries, protected by minerals as well as by its chemistry.
- **"More nitrogen means faster decay."** This often holds between species. Fertilising is different: in a forest in south-west China, added nitrogen slowed the decay of leaf litter.
- **Litterbags are not the forest floor.** Fine mesh keeps out larger animals and alters moisture.

## Connections

Litter is the part of [primary production](primary-production.md) that nobody ate alive, and nutrient supply in turn limits that production. The energy side of the detrital path is treated in [energy flow in ecosystems](energy-flow-in-ecosystems.md). What happens when too many nutrients leak into lakes and seas is the subject of *Eutrophication*. The partnerships that bring nutrients back into roots belong to *Plant mineral nutrition*.
