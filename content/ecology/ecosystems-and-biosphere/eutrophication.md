---
id: ecology/ecosystems-and-biosphere/eutrophication
title: "Eutrophication"
summary: "What excess nutrients do to lakes and coastal seas, from algal blooms to water without oxygen."
prerequisites: [ecology/ecosystems-and-biosphere/decomposition-and-nutrient-cycling]
tags: [eutrophication, algal-blooms, hypoxia, phosphorus, lakes]
aliases: [eutrofizzazione, fioritura algale, zone morte]
references:
  - title: "Biology 2e, Biogeochemical Cycles"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66705/index.cnxml"
    license: "CC-BY-4.0"
    note: "Fertiliser runoff and sewage as sources, phosphorus as frequent limiting nutrient, more than 400 dead zones by 2008, area of the Gulf of Mexico zone, Chesapeake Bay."
  - title: "Biology 2e, Aquatic Biomes"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66417/index.cnxml"
    license: "CC-BY-4.0"
    note: "Algal blooms reduce light, may release toxins, and deplete oxygen when they decompose."
  - title: "Eutrophication"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Eutrophication"
    license: "CC-BY-SA-4.0"
    note: "Trophic states, Lake 226 experiment of 1973, nitrogen limitation in the sea, nitrogen-fixing cyanobacteria, slow recovery, alum treatment."
  - title: "Retention and internal loading of phosphorus in shallow, eutrophic lakes"
    author: "M. Sondergaard, P. J. Jensen, E. Jeppesen"
    url: "https://doi.org/10.1100/tsw.2001.72"
    license: "CC-BY-3.0"
    note: "Abstract read: phosphorus stored in sediment with iron and organic matter, release after load reduction, recovery over decades, turbid and clear states, restoration."
  - title: "Spring and Late Summer Phytoplankton Biomass Impact on the Coastal Sediment Microbial Community Structure"
    author: "Elias Broman et al."
    url: "https://doi.org/10.1007/s00248-018-1229-6"
    license: "CC-BY-4.0"
    note: "Hypoxia below 2 mg/L, hydrogen sulfide from anoxic sediment, Baltic Sea spring and summer blooms, phosphorus recycled from oxygen-poor sediment."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Lakes and coastal seas receive the nutrients that [leak from the land](decomposition-and-nutrient-cycling.md). A moderate supply feeds their food webs. When it grows much larger, the water turns green and turbid, and far below the surface the oxygen can disappear. **Eutrophication** is this enrichment with nutrients, mainly phosphorus and nitrogen, together with the increase in production that follows. The central point is that the fish do not die of poisoning by nutrients. Most of the harm comes through a chain: nutrients feed algae, algae sink and die, and bacteria use up oxygen as they decompose them.

## From clear water to green water

Limnologists place lakes on a scale of **trophic state**: *oligotrophic* (few nutrients, clear water), *mesotrophic*, *eutrophic* (many nutrients, much algal growth). Lakes can also become richer by natural causes, but very slowly, on geological time scales. What people cause is far faster and has recognisable sources: fertiliser and manure washed from fields, sewage, and, for nitrogen, also combustion gases that return with rain.

As nutrients increase, several changes follow.

1. **Blooms.** Phytoplankton multiply to dense populations. In fresh water they are often *cyanobacteria*, and some of these make toxins that affect animals and drinking water.
2. **Shade.** Little light reaches the bottom. Rooted plants, which hold the sediment and shelter young fish, decline.
3. **Loss of oxygen.** Dead cells sink and are decomposed in deep water, where there is no light to make new oxygen.
4. **Change of community.** Sensitive fish and bottom animals leave or die, and tolerant ones take over. Diversity usually falls while total production rises.

## Which nutrient?

Phytoplankton contain carbon, nitrogen and phosphorus in an average atomic ratio close to $106:16:1$, the **Redfield ratio**. Converting to mass, the nitrogen that goes with one gram of phosphorus is

$$
16 \times \frac{14.0}{31.0} = 7.2\unit{g},
$$

and the carbon is $106\times 12.0/31.0 = 41\unit{g}$. One gram of phosphorus can thus support a large amount of algae. If the supply of N to P is well above 7.2 by mass, phosphorus tends to run out first; well below it, nitrogen does. This is a guide, since species differ and cells can store nutrients.

In lakes the usual limiting nutrient is phosphorus. The best-known demonstration was made on a whole lake. In 1973 researchers divided Lake 226 in Ontario, Canada, with a curtain and gave both halves carbon and nitrogen. One half also received phosphorus, and that half alone developed a large bloom. One reason is that when nitrogen is short, some cyanobacteria fix it from dissolved $\mathrm{N_2}$; phosphorus has no such source in the air.

In coastal seas nitrogen is more often limiting, and estuaries may be limited by either or both, depending on place and season. Whether to control phosphorus alone or both elements is still argued for many waters. A practical point favours both: if only phosphorus is removed upstream, unused nitrogen can travel on to the coast.

## How a lake responds to its load

Treat a lake as one mixed volume of mean depth $z$. Phosphorus arrives at a rate $L$ per unit area, leaves with the outflow, and settles to the sediment. With $\tau$ the residence time of the water and $\sigma$ the settling rate constant, the concentration $P$ obeys

$$
\frac{\dd P}{\dd t} = \frac{L}{z} - \left(\frac{1}{\tau} + \sigma\right)P,
\qquad
P^* = \frac{L}{z\left(1/\tau + \sigma\right)} .
$$

Each term has units of $\mathrm{g/(m^3\,yr)}$. The steady concentration $P^*$ is proportional to the load and, for the same $L$, $\tau$ and $\sigma$, higher in shallow lakes.

Take $z = 10\unit{m}$, $\tau = 4\unit{yr}$, $\sigma = 0.5\unit{yr^{-1}}$ and $L = 0.90\unit{g/(m^2\,yr)}$. Then $P^* = 0.90/(10\times0.75) = 0.12\unit{g/m^3}$, or $120\unit{\mu g/L}$, a strongly eutrophic value. If the load is cut by 80%, the final value is $24\unit{\mu g/L}$, approached with a time constant $1/0.75 = 1.3$ years. After five years the model gives $26\unit{\mu g/L}$. Real lakes are often much slower.

## Why recovery is slow

Years of high load leave a store of phosphorus in the sediment. Part is bound to iron(III) minerals. When the bottom water loses its oxygen, microbes reduce the iron to soluble iron(II), and the phosphate is set free. This **internal loading** feeds new blooms, which consume more oxygen: a positive feedback.

Add a sediment store $S$, in $\mathrm{g/m^2}$, which receives what settles, releases a fraction $r$ per year and buries a fraction $b$:

$$
\frac{\dd P}{\dd t} = \frac{L + rS}{z} - \left(\frac{1}{\tau}+\sigma\right)P,
\qquad
\frac{\dd S}{\dd t} = \sigma z P - (r+b)S .
$$

With $r = 0.08$ and $b = 0.04\unit{yr^{-1}}$, start again from a steady $120\unit{\mu g/L}$, which now needs a smaller external load of $0.50\unit{g/(m^2\,yr)}$, and cut it by 80%. The end point is the same, but after five years the lake still has $62\unit{\mu g/L}$, and after twenty years $39$. Observations agree with the time scale: in shallow lakes with much stored phosphorus, internal loading can last for decades after the external load has fallen.

![Two graphs. Left: phosphorus in a model lake after the external load is cut by 80%. Without release from the sediment it falls from 120 to about 24 micrograms per litre within some six years; with release it is still near 39 after twenty years. Right: oxygen in a deep layer 8 m thick. With low demand it falls from 11 to 5.4 mg/L in 150 days; with high demand it passes the hypoxia line of 2 mg/L on day 80 and reaches zero on day 98.](../../../figures/ecology/ecosystems-and-biosphere/lake-recovery-and-deep-oxygen.svg)

## Water without oxygen

In summer the sun warms the surface, and warm water floats on the colder, denser water below. In estuaries and on coasts, fresh river water does the same on top of salt water. This **stratification** cuts the deep layer off from the air. Where too little light arrives for photosynthesis, its oxygen then declines until wind and cooling mix the water again.

Complete decomposition of algae of Redfield composition, including the oxidation of their nitrogen to nitrate, takes about 138 molecules of $\mathrm{O_2}$ per phosphorus atom. By mass that is

$$
138\times\frac{32.0}{31.0} = 142\unit{g}
$$

of oxygen per gram of phosphorus. Consider a deep layer $8\unit{m}$ thick with $11\unit{mg/L}$ of $\mathrm{O_2}$ when stratification begins. It holds $88\unit{g/m^2}$. Algae containing only $88/142 = 0.62\unit{g/m^2}$ of phosphorus are enough to use it all.

Let the oxygen demand be $0.3\unit{g/(m^2\,d)}$ in a poor lake and $0.9$ in a rich one. The concentration falls by $0.3/8 = 0.0375$ and $0.9/8 = 0.1125\unit{mg/L}$ per day. After 150 days the first lake still has $5.4\unit{mg/L}$. The second reaches $2\unit{mg/L}$, a common threshold for **hypoxia**, after $9/0.1125 = 80$ days, and zero, **anoxia**, after 98. The thickness matters too: with the same demand, a deep layer twice as thick would last twice as long. So two lakes with equal production can have different fates.

Fish can swim away if there is somewhere to go; mussels and most worms cannot. In anoxic mud, bacteria that use sulfate release hydrogen sulfide, which is toxic to most animals. Such areas are called **dead zones**, though microbes thrive there. More than 400 had been counted along the world's coasts and in other waters by 2008. The one off the Mississippi, in the Gulf of Mexico, forms seasonally and has covered more than $20\,000\unit{km^2}$. In the Baltic Sea, phosphorus released from oxygen-poor sediment helps the summer blooms of nitrogen-fixing cyanobacteria.

## What helps

The external load has to come down first: phosphorus removal from sewage, less surplus fertiliser, planted strips and wetlands that intercept runoff. After that, the internal load can be shortened by dredging or by adding aluminium or iron salts that bind phosphate; aluminium treatments have lasted about a decade on average, longer in deep lakes. In shallow lakes, removing fish that eat zooplankton lets the grazers clear the water, and rooted plants can then return. Warming works against recovery, because it strengthens stratification and lowers the solubility of oxygen.

## Common mistakes and limits

- **"Algae use up the oxygen."** They add it by day near the surface. They also respire at night, which can cause short crises in shallow water, but most of the lasting deficit comes from the decomposition of dead cells.
- **"Green water means no oxygen."** The surface of a bloom can be supersaturated while the bottom is anoxic.
- **"Every bloom is caused by pollution."** Spring blooms are a normal part of many seas and lakes.
- **"Eutrophication is the same as toxic pollution."** The substances are ordinary nutrients; the quantity is the problem.
- **The box model is coarse.** It mixes the whole lake, ignores seasons and keeps $r$ constant, although release depends on oxygen, temperature and pH.

## Connections

The page follows the leaks of [decomposition and nutrient cycling](decomposition-and-nutrient-cycling.md) downstream, and uses the idea of a limiting nutrient from [primary production](primary-production.md). *Aquatic ecosystems* describes stratification and the zones of lakes and seas in general. The effect of fish on algae through zooplankton is a case of *food webs and trophic cascades*.
