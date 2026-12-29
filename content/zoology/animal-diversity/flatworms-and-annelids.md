---
id: zoology/animal-diversity/flatworms-and-annelids
title: "Flatworms and annelids"
summary: "Two very different ways to be a worm: a flat body without cavity, and a segmented one with a fluid skeleton."
prerequisites: [zoology/animal-diversity/animal-body-plans]
tags: [zoology, platyhelminthes, annelida, hydrostatic-skeleton, segmentation, peristalsis]
aliases: ["Platelminti e anellidi", "Vermi piatti e anellidi", "Platelminti"]
references:
  - title: "Biology 2e, Superphylum Lophotrochozoa: Flatworms, Rotifers, and Nemerteans"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66396/index.cnxml"
    license: "CC-BY-4.0"
    note: "Flatworm anatomy, flame cells, branched gut, limits set by diffusion, turbellarians paraphyletic, flukes and tapeworms and their hosts."
  - title: "Biology 2e, Superphylum Lophotrochozoa: Mollusks and Annelids"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66397/index.cnxml"
    license: "CC-BY-4.0"
    note: "Segments, septa, chaetae, vessels, metanephridia, nerve cord, clitellum; polychaetes paraphyletic; leeches."
  - title: "Annelid"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Annelid"
    license: "CC-BY-SA-4.0"
    note: "Action of circular and longitudinal muscles on a segment, growth zone, missing septa in leeches, unsegmented echiurans and sipunculans, gutless tube worms, over 22,000 species."
  - title: "Body size-dependent energy storage causes Kleiber's law scaling of the metabolic rate in planarians"
    author: "Albert Thommen, Steffen Werner, Olga Frank, Jenny Philipp, Oskar Knittelfelder, Yihui Quek, Karim Fahmy, Andrej Shevchenko, Benjamin M Friedrich, Frank Jülicher, Jochen C Rink"
    url: "https://doi.org/10.7554/eLife.38187"
    license: "CC-BY-4.0"
    note: "Schmidtea mediterranea grows when fed and shrinks when starved, reversibly, between about 0.5 and 20 mm in length."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
"Worm" is the name of a shape, not of a group. A planarian gliding under a stone and an earthworm pushing through soil are both long, soft and legless, yet they are built on different principles. The flatworm is a thin sheet of solid tissue: no part of it is far from the surface, so it manages without blood. The earthworm is a tube within a tube, with fluid between gut and body wall. That fluid works as a skeleton, and blood vessels serve the tissues that the surface cannot reach.

Both belong to the Spiralia, within the protostomes. In the terms of [animal body plans](animal-body-plans.md), both are bilateral and have three germ layers. They differ in the body cavity and in segmentation.

## The flatworm plan

In the phylum **Platyhelminthes** the space between epidermis and gut is filled with muscle and a loose tissue called *parenchyma*. There is no coelom, no blood system and no gill or lung.

- **Gut.** In most species it is a sac with one opening, used as mouth and as exit. In larger free-living species it is branched, so that it distributes food as well as digesting it.
- **Fluid balance.** Fine tubules end in **flame cells**, whose beating cilia drive fluid along. The tubules open at pores on the surface.
- **Nerves.** Two ganglia in the head are joined to lengthwise cords with cross-links. Many species have simple eyes and chemical sense organs in front.
- **Reproduction.** Most are hermaphrodites with internal fertilisation; some also divide and regrow the missing half.

Small free-living species glide on cilia over a film of mucus.

## Why flat?

Oxygen must diffuse through solid tissue, which uses it on the way. Take a wide sheet of thickness $h$ with oxygen pressure $P_0$ on both faces. The tissue consumes $M$ per unit volume and time, and the *permeability* of tissue to oxygen is $K$. Measure $x$ from the middle plane. In a steady state, what crosses the plane at $x$ is what the tissue between $0$ and $x$ consumes:

$$
K\frac{\dd P}{\dd x} = M x \quad\Longrightarrow\quad P_0 - P(0) = \frac{M}{2K}\left(\frac h2\right)^2 .
$$

The middle just receives oxygen when $P(0) = 0$, so

$$
h_\text{max} = 2\sqrt{\frac{2 K P_0}{M}} .
$$

With assumed values for a sluggish animal, $M = 0.1\unit{mL}$ of oxygen per $\mathrm{cm^3}$ per hour, $K = 1.4\times10^{-5}\unit{cm^2/(min\,atm)}$ and $P_0 = 0.21\unit{atm}$, this gives $h_\text{max} \approx 1.2\unit{mm}$.

Compare a ball. The same argument with spheres gives a largest radius $\sqrt{6KP_0/M} \approx 1.0\unit{mm}$, hence a largest volume of about $4.6\unit{mm^3}$. A sheet $20\unit{mm}$ long, $5\unit{mm}$ wide and $1\unit{mm}$ thick stays within its limit and holds $100\unit{mm^3}$, some 22 times more. The sheet can go on growing in length and width, because only its thickness is limited. This fits the planarian *Schmidtea mediterranea*, which grows and, when starved, shrinks reversibly between about $0.5$ and $20\unit{mm}$ in length while remaining a thin animal.

Flatness is thus one way to be large without circulation. A thin thread is another, and flatworms that live inside a host face different conditions, so the argument gives a limit and not the history of the group.

## Parasitic flatworms

Free-living flatworms used to be called "turbellarians", but this is not a clade: the main parasitic groups form a single branch that arose among them.

- **Monogeneans** live mostly on the skin or gills of fish and usually need one host.
- **Trematodes**, or flukes, usually multiply asexually in a mollusc and reproduce sexually in a vertebrate. In *Schistosoma*, larvae released by freshwater snails enter people through the skin. Much of the disease is caused by eggs trapped in the tissues.
- **Cestodes**, or tapeworms, have no gut and absorb food digested by the host. Behind the attachment organ, or *scolex*, new units called **proglottids** form continually. The oldest, at the far end, are filled with eggs.

A chain of proglottids resembles a segmented body, but it grows from just behind the front, while annelid segments are added near the rear, and it is not regarded as the same kind of segmentation.

## The annelid plan

**Annelida** includes earthworms, leeches and a great variety of marine bristle worms, over 22,000 described species. Behind a small head region comes a series of **segments**, followed by an end piece with the anus. New segments form at a growth zone just in front of that piece.

A typical segment is a fluid-filled compartment of the coelom, separated from its neighbours by walls called **septa**. It has its own ganglion on the ventral nerve cord, a pair of excretory tubules (**metanephridia**) that open into the coelom through a ciliated funnel, and bristles of chitin, the **chaetae**. Gut, main blood vessels and nerve cord run through the whole series, so segments are not independent animals.

Most annelids have a closed circulation, with blood flowing forward above the gut and backward below it. The need is clear from the time to diffuse a distance $x$, about $x^2/2D$. With $D = 2\times10^{-9}\unit{m^2/s}$ for oxygen in water, one millimetre takes about 4 minutes and ten centimetres about 29 days. Earthworms take up oxygen through a moist skin, and the blood carries it inward; many marine species have gills.

## A skeleton made of fluid

The fluid in a segment can change shape but hardly volume. Treat the segment as a cylinder of radius $r$ and length $L$:

$$
V = \pi r^2 L = \text{constant} \quad\Longrightarrow\quad L \propto \frac{1}{r^2}.
$$

**Circular** muscles squeeze the segment, making it thin and long. If the radius falls by $10\%$, the length rises by a factor $1/0.9^2 = 1.23$. **Longitudinal** muscles shorten it and make it thick, which stretches the circular ones again. Muscles can only pull, and here each set lengthens the other through the fluid, as opposed muscles do across a joint. Septa confine the pressure, so one region can be thin while another is thick.

In crawling by **peristalsis**, thick, short segments press against the soil and grip it with their chaetae, while thin ones advance. To find the speed, label points of the body by their distance $s$ from the head at rest, and let the local stretch be $\lambda(s-ct)$, a wave that runs towards the tail at speed $c$. With $x$ measured forward, $\partial x/\partial s = -\lambda$, so the velocity $v = \partial x/\partial t$ obeys

$$
\frac{\partial v}{\partial s} = -\frac{\partial \lambda}{\partial t} = c\,\lambda' \quad\Longrightarrow\quad v = c\,(\lambda - \lambda_\text{min}),
$$

where the constant was fixed by requiring that the shortest segments do not slip. No part moves backward, and the average speed is $c(\bar\lambda - \lambda_\text{min})$. If $\lambda$ varies between $0.7$ and $1.3$ and $c = 20\unit{mm/s}$, both assumed, the worm advances at $20\times0.3 = 6\unit{mm/s}$.

![Top: a flatworm in section is a thin solid body with gut branches, an earthworm a tube around a fluid-filled coelom and gut, with two muscle layers in the body wall. Bottom: five instants of a computed crawling cycle of period T. Shaded thick segments grip the soil; their position shifts towards the tail from one line to the next, while the dashed line shows the head advancing in steps.](../../../figures/zoology/animal-diversity/flatworm-earthworm-and-peristalsis.svg)

**Checks.** With no change of shape, $\lambda = \lambda_\text{min}$ everywhere and the speed is zero. If the wave ran towards the head with the short segments still anchored, $c$ would change sign and the worm would go backward. In a crawling earthworm one can indeed see the thick rings travel towards the tail as the animal moves forward.

## Variations on the segmented plan

Marine bristle worms often carry paired flaps, **parapodia**, used for walking, swimming and gas exchange. Others live in tubes and filter food. Deep-sea tube worms lack a working gut as adults and live on bacteria inside their bodies. Earthworms and leeches share the **clitellum**, a glandular region that secretes the cocoon for the eggs. Leeches usually have no chaetae and no septa: they move by attaching suckers in turn, and an undivided body can swell with a large meal.

Earthworms and leeches are nested *within* the bristle worms, so "polychaetes" without them are paraphyletic. The spoon worms and peanut worms, which show no obvious segments, also belong to the annelids or very near them according to molecular data.

## Common mistakes

- **"Flatworms are the ancestors of annelids."** They are relatives with an equally long history, and their lack of a coelom may be a loss.
- **"All flatworms are parasites."** Many live freely, mostly in the sea.
- **"An earthworm cut in two becomes two worms."** Many annelids regrow a tail and some a head, but the outcome depends on the species and the cut.
- **"Every annelid moves by peristalsis."** Many swim or walk with parapodia, and several families lack circular muscles.

## Connections

This page builds on [animal body plans](animal-body-plans.md). *Gas exchange in animals* and *circulation in animals* extend the diffusion argument, *animal locomotion* compares crawling with other gaits, and *regeneration* explains the stem cells of planarians. *Molluscs* are close relatives without segments; *nematodes* use a fluid skeleton with longitudinal muscles only.
