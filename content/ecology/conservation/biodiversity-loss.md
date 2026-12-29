---
id: ecology/conservation/biodiversity-loss
title: "Biodiversity loss"
summary: "How fast species are disappearing compared with the fossil background, and the main causes."
prerequisites: [ecology/communities/species-diversity, evolutionary-biology/history-of-life/mass-extinctions]
tags: [ecology, conservation, extinction-rate, biodiversity, habitat-loss]
aliases: [perdita di biodiversità, crisi della biodiversità, sesta estinzione di massa]
references:
  - title: "Biology 2e, The Biodiversity Crisis"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66707/index.cnxml"
    license: "CC-BY-4.0"
    note: "Background of 1 E/MSY; 380 vertebrates extinct since 1500, 86 by overhunting or overfishing; birds 26 E/MSY and biases; species-area estimates; cichlids; recovery times."
  - title: "Biology 2e, Threats to Biodiversity"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66709/index.cnxml"
    license: "CC-BY-4.0"
    note: "Habitat loss, overharvesting, exotic species, climate; humid tropical forest loss 2000-2005: 272,000 of 11,564,000 km2; cod; chytrid fungus."
  - title: "Concepts of Biology, Vertebrates"
    author: "Samantha Fowler, Rebecca Roush, James Wise"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m45532/index.cnxml"
    license: "CC-BY-4.0"
    note: "More than 62,000 vertebrate species have been identified."
  - title: "Holocene extinction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Holocene_extinction"
    license: "CC-BY-SA-4.0"
    note: "Current rates put at 100 to 1000 times background; IPBES 2019: about one million species at risk and order of drivers; Barnosky 2011 on the mass extinction question."
  - title: "Species Extinction Curves Under Emergent Spatiotemporal Land-Use Processes and the Role of Protected Areas"
    author: "Nao Takashina, Buntarou Kusumoto"
    url: "https://doi.org/10.1002/ece3.74433"
    license: "CC-BY-4.0"
    note: "Found via PubMed. Extinction debt as delayed extinction, from a few years to 570 years; the species-area relation can overestimate extinctions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Every species eventually dies out, so a list of extinct species does not by itself show that anything unusual is happening. The question is one of *rate*: are species disappearing faster than they did through most of the fossil record, and by how much? The answer is that they are, by a large factor whose exact size is uncertain. This page shows how the rate is estimated, why the estimates differ, and what is causing the losses.

## What is being lost

Biodiversity can decline at several levels, and they should not be confused.

- **Global extinction**: the last individual of a species dies. This cannot be reversed.
- **Local extinction**: a species vanishes from one region but survives elsewhere. The [richness](../communities/species-diversity.md) of that place falls, although the world total does not.
- **Decline in abundance**: a species persists with far fewer individuals. No count of species records this, yet its role in the community may be almost gone.
- **Loss of genetic variety** within a species, and **loss of whole ecosystems**, such as the North American prairie, most of which is now farmland even though many of its species survive elsewhere.

Global extinction is the last step of a long decline. Counting it alone gives a late and incomplete signal.

## Measuring an extinction rate

One hundred extinctions mean something different among a thousand species and among a million, over ten years and over ten thousand. We therefore divide by both. If $X$ extinctions are recorded among $N$ species watched for $t$ years, the amount of watching is $Nt$ **species-years**, and the rate is

$$
R = \frac{X}{N\,t}\times 10^6 ,
$$

in **extinctions per million species-years**, written E/MSY. The formula assumes that $X$ is much smaller than $N$, so that $N$ hardly changes.

This is the constant $\mu$ of the page on [mass extinctions](../../evolutionary-biology/history-of-life/mass-extinctions.md) in other units: 1 E/MSY means that each species has one chance in a million of dying out in a given year, or $\mu = 1\unit{Myr^{-1}}$. The background is commonly put at about 1 E/MSY. That is an order of magnitude; it varies between groups and between methods.

## Worked example: the vertebrates since 1500

One count based on the Red List of the International Union for Conservation of Nature gives $380$ vertebrate species lost since the year 1500. More than $62\,000$ vertebrate species have been identified. Over about $500$ years,

$$
R = \frac{380}{62\,000 \times 500}\times 10^6 = \frac{380}{31} \approx 12\ \text{E/MSY},
$$

about twelve times the background.

**Could this be chance?** The denominator is $31$ million species-years, so the background rate predicts about $31$ extinctions. If extinctions were independent rare events, the number would scatter around $31$ by about $\sqrt{31} \approx 6$. A count of $380$ is far outside that range, and would remain outside it if the background were several times higher.

**Why the result is probably too low.** The calculation treats every species as if it had been under observation since 1500. Most were described much later, and a species that vanished before being described is not in the list. Suppose, for illustration, that the average species has been known for only $200$ years. The same $380$ losses then give $380/(62\,000\times200)\times10^6 \approx 31$ E/MSY. Biologists also hesitate to declare a species extinct while a few individuals might survive. For birds, which are unusually well watched, the simple count gives about $26$ E/MSY, and corrections of this kind raise it to about $100$. For most insects and other small animals there is no comparable record at all.

## A second method: from habitat to species

The other approach starts from the area of habitat destroyed. By the *species–area relation*, an area $A$ holds about $S = kA^z$ species, where $k$ and $z$ are constants and $z$ is less than $1$, usually a few tenths. If a fraction $h$ of the habitat is removed, the area left is $(1-h)A$ and the constant $k$ cancels:

$$
\frac{S_\text{lost}}{S} = 1 - \frac{k\,[(1-h)A]^z}{kA^z} = 1-(1-h)^z .
$$

With $z = 0.30$ and $h = 0.90$ this is $1 - 0.1^{0.30} = 0.50$: losing nine tenths of the habitat eventually costs half the species.

Apply it to the humid tropical forests, of which $272\,000$ of $11\,564\,000\unit{km^2}$ were lost between 2000 and 2005, so $h = 0.0235$. The predicted loss is $1-0.9765^{0.30} = 0.0071$ of the species living only there. Spread over five years this is $0.0071/5\times10^6 \approx 1400$ E/MSY, in line with published figures of about $1000$ E/MSY and more from this method.

Observed extinctions are fewer. One reason is delay: a population cut off in a fragment may take decades or centuries to die out, so species already doomed are still counted as living. This is called an **extinction debt**. Another is that the relation tends to overestimate. A species is lost only when the *whole* of its range is gone, and counting the species confined to the destroyed area gives lower values, nearer $500$ E/MSY for the coming century.

![Left: percentage of species lost against time, on a logarithmic axis, at constant rates of 1000, 100, 12 and 1 extinctions per million species-years; the dotted line marks 75 %, crossed about ten times sooner for each tenfold increase in the rate. Right: percentage of species lost against percentage of habitat lost, from the species–area relation with z = 0.30 (solid) and 0.20 (dashed); the dot marks 90 % of habitat and 50 % of species.](../../../figures/ecology/conservation/extinction-rates-and-habitat-loss.svg)

## Is this a sixth mass extinction?

Current rates are often put at $100$ to $1000$ times the background. The amount lost so far is another matter: $380$ of $62\,000$ vertebrates is $0.6\,\%$, against the roughly $75\,\%$ of species lost in the largest events of the past.

A rate and an amount are linked by time. At a constant rate the fraction lost is $1-e^{-\mu t}$, which reaches $75\,\%$ when $t = \ln 4/\mu$. At $1$ E/MSY that takes $1.4$ million years; at $100$, about $14\,000$ years; at $1000$, about $1400$ years. The conclusion of a well-known comparison published in 2011 was of this kind: the recent loss is serious but does not yet qualify as a mass extinction in the palaeontological sense. How far the poorly recorded invertebrates would change the picture is debated.

Comparing rates also needs care. The fossil background is an average over millions of years, while the modern rate covers five centuries, and an average over a long interval hides short bursts.

## The main causes

1. **Habitat loss.** Clearing, draining, damming or ploughing removes the conditions a species needs. Where many species have small ranges, as on tropical islands, a small area can hold all the individuals of a species.
2. **Overharvesting.** A population declines when it is taken faster than it reproduces, which happens soonest in slow breeders such as whales. Of the $380$ vertebrates above, $86$ were lost to overhunting or overfishing, $23\,\%$.
3. **Introduced species.** Predators, competitors and diseases reach species with no experience of them. A fungus carried around the world by people is one cause of the decline of amphibians.
4. **Climate change**, whose effect so far has been smaller, but which is expected to grow.
5. **Pollution**, including excess nutrients.

An international assessment of 2019 estimated that about one million species are at risk, and ranked the pressures on nature worldwide: change in the use of land and sea first, then direct exploitation, climate change, pollution and invasive species. The order depends on what is counted. On islands, introduced species weigh much more.

Causes also act together. In Lake Victoria perhaps $200$ species of cichlid fish disappeared. The Nile perch, a predator introduced by the early 1960s, was one culprit; murkier, nutrient-rich water from farmed and cleared shores, and heavier fishing, were others. A small population left by one cause is then exposed to the next.

## Common mistakes and limits

- **"New species will make up for it."** Speciation is slow. After the great extinctions of the past, diversity took millions of years to recover.
- **"Few recorded extinctions means few extinctions."** Absence from the list may mean that nobody looked.
- **Mixing up threatened and extinct.** A threatened species is judged to have a high risk of extinction. Many can still recover.
- **Projecting a constant rate.** The figure's curves show what a rate *means*, not a forecast. Rates change with human activity, and vulnerable species go first.
- **Quoting one multiple of the background.** Both numbers in the ratio are uncertain, so only its order of magnitude is meaningful.

## Connections

The measure of what is lost comes from [species diversity](../communities/species-diversity.md), and the background from [mass extinctions](../../evolutionary-biology/history-of-life/mass-extinctions.md). *Island biogeography* derives the species–area relation. The causes have pages of their own: *habitat fragmentation*, *invasive species*, and *climate change and species*. *Extinction of small populations* explains the last stage, when chance alone can finish what the other causes began.
