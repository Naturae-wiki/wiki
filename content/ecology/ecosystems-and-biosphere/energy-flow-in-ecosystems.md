---
id: ecology/ecosystems-and-biosphere/energy-flow-in-ecosystems
title: "Energy flow in ecosystems"
summary: "Trophic levels, efficiencies of transfer, and why pyramids of energy never turn upside down."
prerequisites: [ecology/ecosystems-and-biosphere/primary-production, geophysics/climate-and-energy/physics-of-energy]
tags: [energy-flow, trophic-levels, ecological-pyramids, transfer-efficiency, ecosystem-ecology]
aliases: [flusso di energia negli ecosistemi, livelli trofici, piramidi ecologiche]
references:
  - title: "Biology 2e, Energy Flow through Ecosystems"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66702/index.cnxml"
    license: "CC-BY-4.0"
    note: "Silver Springs flows (7618, 3373, 1103 kcal/m2/yr), efficiencies of a caterpillar and a squirrel, inverted pyramids of numbers and biomass, the upright pyramid of energy."
  - title: "Ecological efficiency"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ecological_efficiency"
    license: "CC-BY-SA-4.0"
    note: "Definitions of the three efficiencies and their product, the 10% rule and Lindeman's range of 0.1 to 37.5%, production-to-biomass ratios of phytoplankton and land plants."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Matter goes round in an ecosystem; energy passes through. A nitrogen atom released by a decomposer can be taken up by a root and used again, many times. The chemical energy in a leaf can be used once: when an organism respires it, it ends as heat, and no organism can build sugar from heat at the temperature of its surroundings. An ecosystem therefore needs a continuous supply, usually sunlight, and the amount that [primary producers](primary-production.md) capture sets the budget for all the others. This page follows that budget from one group of organisms to the next, and asks how much is left at each step.

## Trophic levels

A **trophic level** groups organisms by the number of feeding steps that separate them from the original source. Primary producers are level 1, the herbivores that eat them (primary consumers) level 2, the carnivores that eat herbivores (secondary consumers) level 3, and so on. A single line of such steps is a food chain.

The levels are an abstraction. A bear eats berries, insects and fish, and belongs to several levels at once; ecologists then assign its production in proportion to its diet, or give it a fractional level. **Detritivores and decomposers** live on dead matter from every level. In many ecosystems, forests in particular, most plant production is never eaten alive and enters this *detrital* pathway directly.

## The budget of one level

Let $P_n$ be the **production** of level $n$: the energy built into new tissue and offspring per unit area and time, in $\mathrm{kJ/(m^2\,yr)}$. For producers it is the net primary production expressed as energy. What happens to $P_n$ next takes three steps.

1. Consumers **ingest** a part $I_{n+1}$. The rest dies uneaten and goes to detritus.
2. Of the food ingested, a part $A_{n+1}$ is **assimilated**, that is, absorbed through the gut wall. The rest leaves as faeces.
3. Of the energy assimilated, a part is **respired**, $R_{n+1}$, and leaves as heat; some is lost in urine and other excretions, counted here with respiration. What remains is the production $P_{n+1}$.

[Conservation of energy](../../thermodynamics/first-law/first-law-of-thermodynamics.md) links the terms, if $F$ is the energy in faeces:

$$
I_{n+1} = A_{n+1} + F_{n+1}, \qquad A_{n+1} = P_{n+1} + R_{n+1} .
$$

Each step has its own efficiency, a pure number:

$$
\mathrm{CE} = \frac{I_{n+1}}{P_n}, \qquad \mathrm{AE} = \frac{A_{n+1}}{I_{n+1}}, \qquad \mathrm{PE} = \frac{P_{n+1}}{A_{n+1}} .
$$

They are the *consumption* (or exploitation), *assimilation* and *production* efficiencies. Efficiencies in a chain multiply, as in any [energy conversion](../../geophysics/climate-and-energy/physics-of-energy.md), because the intermediate terms cancel. The product is the **trophic transfer efficiency**:

$$
\varepsilon = \frac{P_{n+1}}{P_n} = \mathrm{CE}\times\mathrm{AE}\times\mathrm{PE} .
$$

## What sets the efficiencies

**Consumption** is often low on land, where much plant tissue is wood or tough, defended leaves, and higher in open water, where zooplankton can swallow whole cells. **Assimilation** depends on the food: cellulose and lignin are hard to digest, animal flesh is easy, so carnivores usually assimilate a larger share than herbivores.

**Production efficiency** depends strongly on how the animal regulates its temperature. Birds and mammals spend most of what they assimilate on keeping warm and active, and only a few per cent, sometimes less, becomes new tissue. Many ectotherms, such as insects and fish, turn a much larger share into growth. *Biology 2e* reports 18% for a caterpillar and 1.6% for a squirrel, a factor of about 11.

## A worked example: a grassland

Take a grassland with a net primary production of $10\,000\unit{kJ/(m^2\,yr)}$ and a chain of grasshoppers, spiders and insect-eating birds. The efficiencies are illustrative.

| Level | CE | AE | PE | Ingested | Assimilated | Respired | Production |
|---|---|---|---|---|---|---|---|
| Grasshoppers | 0.10 | 0.40 | 0.40 | 1000 | 400 | 240 | 160 |
| Spiders | 0.50 | 0.80 | 0.40 | 80 | 64 | 38.4 | 25.6 |
| Birds | 0.30 | 0.80 | 0.02 | 7.68 | 6.14 | 6.02 | 0.12 |

The transfer efficiencies are $0.10\times0.40\times0.40 = 0.016$ for grasshoppers, $0.16$ for spiders and $0.0048$ for birds. The birds produce about one part in $80\,000$ of the plant production.

Where has the rest gone? The three consumers respire $240 + 38.4 + 6.0 = 284\unit{kJ/(m^2\,yr)}$. All the uneaten tissue and faeces, together with the birds' own production, amount to $9716\unit{kJ/(m^2\,yr)}$ and go to decomposers. The sum is $10\,000$, as it must be. If dead matter does not pile up, the decomposers and the animals that feed on them respire the $9716$ as well: in this grassland they handle 97% of the energy, and the visible chain of animals only 3%.

![Above: 10 000 kJ of plant production per square metre per year narrows to 1000 ingested, 400 assimilated and 160 produced by grasshoppers, with exits to uneaten tissue, faeces and heat. Below: for one plankton community, the energy pyramid is upright, 5000, 1000 and 100, while the biomass pyramid is inverted, 25, 67 and 100, because the ratio of production to biomass falls from 200 to 15 to 1 per year.](../../../figures/ecology/ecosystems-and-biosphere/energy-budget-and-pyramids.svg)

## Why the pyramid of energy stays upright

Draw one bar per level, as wide as its production, and stack them. Suppose that each level feeds on the level below and nothing else, and that stocks are the same at the start and end of the period. Consumers cannot eat more than is produced, so $I_{n+1} \le P_n$. They cannot absorb more than they eat, so $A_{n+1} \le I_{n+1}$. And every living animal respires, so $P_{n+1} = A_{n+1} - R_{n+1} < A_{n+1}$. Together,

$$
P_{n+1} < A_{n+1} \le I_{n+1} \le P_n .
$$

Each bar is narrower than the one below. The first two limits are conservation of energy. The last, strict one comes from metabolism, an irreversible process that releases heat, in keeping with the [second law](../../thermodynamics/second-law/entropy-and-irreversibility.md). Thermodynamics says that $\varepsilon$ is below 1; it does not say that it is near 0.1. That is a matter of biology.

The conditions matter too. A shaded stream receives leaves from the forest around it, and its animals can produce more than its algae do. The pyramid seems inverted only because part of the base, the imported leaves, was left out. Likewise, over one week animals can live on food produced earlier.

## Why the other pyramids can turn over

A **pyramid of numbers** counts individuals: one oak feeds thousands of caterpillars, so it can be narrow at the base. A **pyramid of biomass** shows the stock $B$ present at one moment. Stock and flow are linked by the ratio $P/B$, the number of times the biomass is replaced per year:

$$
B_n = \frac{P_n}{(P/B)_n}, \qquad \frac{B_{n+1}}{B_n} = \varepsilon\,\frac{(P/B)_n}{(P/B)_{n+1}} .
$$

The consumers outweigh their food when it is replaced faster than they are by a factor above $1/\varepsilon$. In the plankton of the figure, phytoplankton have $P/B = 200$ per year and zooplankton $15$, with $\varepsilon = 0.20$: the ratio of biomasses is $0.20\times200/15 = 2.7$. The published range for phytoplankton is about 100 to 300 per year. For land plants it is 0.5 to 2, which makes inversion much less likely on land.

## Comparison with a measured ecosystem

In the classic study of Silver Springs, a spring-fed river in Florida, plants had a net production of $7618\unit{kcal/(m^2\,yr)}$, or $31.9\unit{MJ/(m^2\,yr)}$. Herbivores used $3373$ of it and produced $1103\unit{kcal/(m^2\,yr)}$. The first step therefore has $\varepsilon = 1103/7618 = 14\%$.

The familiar **10% rule** is a rough average of such values. Raymond Lindeman, whose 1942 paper is a classic of this approach, listed efficiencies from 0.1% to 37.5%.

With a constant $\varepsilon$, production falls geometrically: $P_n = P_1\,\varepsilon^{\,n-1}$. At 10%, the fourth level has a thousandth of the base. This is one reason why food chains are short, but not the only one proposed: the size of the ecosystem and how often it is disturbed also matter, and their relative weight is debated.

## Common mistakes

- **"90% is lost as heat at each step."** Much of it is uneaten tissue and faeces, which still hold chemical energy and feed decomposers. It becomes heat later, when they respire it.
- **"Energy is recycled by decomposers."** They recycle nutrients; the energy leaves as heat.
- **"An inverted biomass pyramid breaks the laws of energy."** It compares stocks, not flows.
- **Using 10% as a constant.** In the grassland above, the three transfers differ by a factor of 33.

## Connections

This page takes its starting budget from [primary production](primary-production.md) and its bookkeeping from the [physics of energy](../../geophysics/climate-and-energy/physics-of-energy.md). The large flow to dead matter is the subject of *decomposition and nutrient cycling*. Real feeding links form networks, and predators can control the levels below them: see *food webs and trophic cascades*.
