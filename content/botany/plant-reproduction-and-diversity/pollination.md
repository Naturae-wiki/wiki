---
id: botany/plant-reproduction-and-diversity/pollination
title: "Pollination"
summary: "How pollen travels by wind, water and animals, how plants avoid pollinating themselves, and the traits that go with each way."
prerequisites: [botany/plant-structure/flowers]
tags: [pollination, pollen, self-incompatibility, pollination-syndromes, plant-reproduction]
aliases: ["impollinazione", "autoincompatibilità"]
references:
  - title: "Biology 2e, Pollination and Fertilization"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66608/index.cnxml
    license: CC-BY-4.0
    note: "Self- and cross-pollination, heterostyly, S locus and ribonuclease, traits of flowers visited by insects, birds and bats, wind, water, deception."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A plant cannot walk to a mate. Its sperm travel inside pollen grains, and something else has to carry the grains: moving air, moving water or an animal. **Pollination** is this delivery, from an anther to a receptive stigma in flowering plants. It comes before fertilisation and does not guarantee it: a delivered grain must still germinate, grow a tube through the style and reach an ovule. Two questions organise the subject. How is pollen moved, and whose pollen is accepted?

## Self, neighbour and stranger

The parts involved are those described in [flowers](../plant-structure/flowers.md). Three cases must be separated:

- **Autogamy**: pollen reaches the stigma of the same flower.
- **Geitonogamy**: pollen reaches another flower of the same plant. An insect may have carried it, but genetically it is still selfing.
- **Cross-pollination**: pollen comes from a different individual of the same species.

Selfing has a clear advantage: one isolated plant can set seed without a partner or a pollinator. Its cost is genetic. If a plant is heterozygous $Aa$ at a gene, a quarter of its selfed offspring are $AA$, half are $Aa$ and a quarter are $aa$. Heterozygosity therefore halves with each generation of complete selfing:

$$
H_t = H_0 \left(\tfrac{1}{2}\right)^{t}.
$$

After five generations only $1/32$, about 3%, of the initial heterozygosity is left. Harmful recessive alleles that were hidden are exposed, and offspring are often weaker, an effect called inbreeding depression. Many species nevertheless self regularly, and many combine both routes.

## Wind: many grains, little aim

Grasses, oaks and most conifers are wind-pollinated. How far can a grain drift? A small sphere of diameter $d$ and density $\rho$ falls through air of viscosity $\mu$ at the steady speed at which weight equals Stokes drag, $3\pi\mu d v = \tfrac{\pi}{6} d^3 \rho g$ (the buoyancy of air is negligible). Hence

$$
v = \frac{\rho g d^2}{18 \mu}.
$$

Take $d = 30$ micrometres, $\rho = 1000\ \unit{kg/m^3}$ and $\mu = 1.8\times10^{-5}\ \unit{Pa.s}$. Then $v = 0.027\ \unit{m/s}$. Released at a height of $2\ \unit{m}$, the grain stays in the air for about $73\ \unit{s}$, and a steady wind of $3\ \unit{m/s}$ carries it about $220\ \unit{m}$. A grain twice as wide falls four times faster and travels a quarter as far, about $55\ \unit{m}$. Real air is turbulent: gusts lift some grains much farther, and leaves catch many others early.

![Left: the distance a grain drifts in a steady, non-turbulent wind falls with the square of its diameter (release at 2 m, wind 3 m/s). Right: with gametophytic self-incompatibility the share of pollen a stigma accepts rises with the number of equally common S alleles, following 1 − 2/n.](../../../figures/botany/plant-reproduction-and-diversity/pollen-fall-and-s-alleles.svg)

Distance is not the main difficulty; dilution is. Suppose a plant sheds ten million grains and they settle evenly over a disc of radius $100\ \unit{m}$, an area of $31\,400\ \unit{m^2}$. That gives about $320$ grains per square metre. A stigma that sweeps an area of $5\ \unit{mm^2}$ would receive on average $0.0016$ of them. Successful wind pollination therefore goes with huge pollen output, large feathery stigmas and dense stands of the same species, whose contributions add up. Petals, scent and nectar bring no benefit from the wind, and wind-pollinated flowers usually have little of them. Many temperate trees flower before their leaves open, when fewer surfaces intercept pollen.

## Water: a rare route

Pollination by water occurs in a small number of aquatic plants, including some seagrasses and pondweeds. In some the pollen drifts on the surface; in others it moves below it. Living in water does not imply this route: water lilies hold their flowers at or above the surface and are visited by insects.

## Animals: fewer grains, better addressed

An animal that visits one flower after another carries pollen along a path that leads to stigmas. The plant pays for this, usually with nectar or surplus pollen, and advertises with colour, shape and scent. The visitor is usually feeding, and the transfer is a by-product; a few insects, such as yucca moths, place pollen on the stigma actively. Because different animals differ in senses, size and hours of activity, unrelated plants visited by similar animals often share a set of traits, a **pollination syndrome**.

| Visitor | Traits often found |
| --- | --- |
| Bees | blue, violet or yellow; scented; open by day; ultraviolet nectar guides |
| Butterflies | bright, clustered flowers; open by day |
| Moths | pale; scented in the evening or at night |
| Carrion flies | brown or purple; smell of decay |
| Birds | sturdy, often red and tubular; much nectar; little scent |
| Bats | large, pale, open at night; strong smell; much nectar |

The syndromes are tendencies, not laws. Many flowers receive several kinds of visitor, and a frequent visitor may touch neither anthers nor stigma. Nor is every flower honest. Some orchids look or smell rewarding but give no food, and others imitate a female insect, so that males carry the pollen.

Insect pollination is also older than flowers. Fossils indicate that insects already visited several gymnosperm lineages before flowering plants became associated with them.

## How selfing is prevented

Several arrangements reduce selfing:

1. **Separation in time** (dichogamy). Anthers and stigma of a flower mature at different moments. This stops autogamy, but not geitonogamy if other flowers on the plant are at another stage.
2. **Separation in space.** In primroses some plants have a long style and low anthers (pin), others a short style and high anthers (thrum). Pollen picked up on one part of an insect's body tends to meet the stigma of the other form.
3. **Separate sexes.** Unisexual flowers on one plant exclude autogamy only. Separate male and female plants exclude selfing altogether.
4. **Self-incompatibility.** The pistil recognises and rejects pollen with a matching type at the S locus. In cabbage and its relatives rejection happens on the stigma surface; in other families the tube stops within the style, in some of them because a ribonuclease from the pistil destroys its RNA.

In the **gametophytic** form, the haploid pollen grain's own allele decides. A plant $S_1S_2$ rejects pollen carrying $S_1$ or $S_2$. Its own pollen carries one or the other, so it rejects all of it. From a plant $S_1S_3$ it accepts half the grains, those with $S_3$; from $S_3S_4$, all.

If $n$ alleles are equally common, pollen from the population matches one of the two alleles of the stigma with probability $2/n$, so the accepted share is $1 - 2/n$. With three alleles it is 33%, with twenty it is 90%. A check at the limit: with $n = 2$ every plant is $S_1S_2$ and nothing is accepted, so the system cannot work. A new, rare allele is rejected by almost nobody. Selection therefore favours rare alleles, which explains why such populations usually keep many of them. In the **sporophytic** form, as in cabbage, the diploid parent's genotype sets the pollen's type, and this count does not apply.

## Common mistakes

- **Treating pollination as fertilisation.** Incompatible pollen that lands on a stigma has pollinated the flower, but it fertilises nothing.
- **Calling any insect visit cross-pollination.** Movement between flowers of one plant is selfing.
- **Predicting the pollinator from colour alone.** A syndrome suggests a hypothesis; observing visits and pollen deposition tests it.
- **Saying that flowers changed in order to attract bees.** Variants that exported or received more pollen left more descendants.

## Connections

The page builds on the floral organs of [flowers](../plant-structure/flowers.md). What follows a successful delivery, from the pollen tube to double fertilisation, belongs to *angiosperms*, and the wind-borne pollen of cones to *gymnosperms*. The ovule that is reached becomes the subject of *seeds and germination*.
