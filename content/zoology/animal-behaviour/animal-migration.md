---
id: zoology/animal-behaviour/animal-migration
title: "Animal migration"
summary: "Why animals travel, and how they find the way with the sun, the stars, the magnetic field and memory."
prerequisites: [zoology/animal-behaviour/proximate-and-ultimate-causes-of-behaviour, zoology/comparative-physiology/animal-senses]
tags: [zoology, animal-behaviour, migration, navigation, magnetoreception]
aliases: [migrazione animale, orientamento e navigazione degli animali]
references:
  - title: "Magnetoreception in birds"
    author: "Roswitha Wiltschko, Wolfgang Wiltschko"
    url: "https://doi.org/10.1098/rsif.2019.0295"
    license: "CC-BY-4.0"
    note: "Inclination compass, light needed, map learned on the first journey, innate programme, pulse effect on adults only, simulated displacements, turtles 340 km from the test site."
  - title: "Biology 2e, Behavioral Biology: Proximate and Ultimate Causes of Behavior"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66699/index.cnxml"
    license: "CC-BY-4.0"
    note: "Migration as a response to variation in resources; obligate, facultative and incomplete migration; tundra owls, wildebeest, salmon."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In autumn a young warbler that has never left its birthplace takes off at night and heads for another continent. In many species it travels without its parents. Two questions arise. What does it gain from a journey on which many birds die? And how does it know where to go?

They are an ultimate and a proximate question, in the sense of [the four questions about behaviour](proximate-and-ultimate-causes-of-behaviour.md). The first is answered by weighing costs and benefits, the second by finding which senses and which memories steer the animal.

## What counts as migration

**Migration** is a long-range movement, usually seasonal, between areas that offer different conditions. It differs from the daily search for food and from *dispersal*, a one-way move to a new home, most often by the young leaving their place of birth. Often there is a return, but not always by the same individual: in some insects the round trip takes several generations.

Migration may be **obligate**, happening every year, or **facultative**, depending on conditions: some tundra owls leave only in years when rodents are scarce. In **partial** migration some members of a population go and others stay. Birds, wildebeest, salmon, sea turtles and butterflies all include migrants, and the habit has arisen many times.

## Why travel

Resources move with the seasons. High latitudes offer long days and a burst of insects in summer, then almost nothing in winter. Grass on tropical plains follows the rain. An animal that moves can use each place at its best. Other gains are a safer place to breed, or fewer parasites and competitors.

The costs are energy, time, and the risk of storms, predators and exhaustion. Let $S_\text{r}$ be the probability that a resident survives the winter and $B_\text{r}$ the number of young it raises; let $S_\text{m}$ and $B_\text{m}$ be the values for a migrant, with $S_\text{m}$ including the dangers of both journeys. In the simplest account, migration is favoured when

$$
S_\text{m} B_\text{m} > S_\text{r} B_\text{r} .
$$

With invented values $S_\text{r} = 0.3$, $B_\text{r} = 4$ and $S_\text{m} = 0.5$, $B_\text{m} = 3$, the products are $1.2$ and $1.5$: migrants do better. If milder winters raise $S_\text{r}$ to $0.45$, the resident's product becomes $1.8$ and staying wins. A change in climate can therefore turn migrants into residents, if there is inherited variation to select or if behaviour is flexible.

## Fuel: how far can a bird fly?

Before a long flight many birds store fat, which releases about $e = 39\unit{MJ/kg}$, more than twice as much as carbohydrate. How far does it take them?

A bird of mass $m$ in level flight must hold up its weight $mg$. The drag it has to overcome is the weight divided by the *lift-to-drag ratio* $L/D$. Flying a distance $\dd x$ thus requires mechanical work $\frac{mg}{L/D}\,\dd x$. Muscles turn a fraction $\eta$ of the chemical energy into this work, so burning a mass $-\dd m$ of fat supplies $-\eta e\,\dd m$. Setting the two equal,

$$
\frac{mg}{L/D}\,\dd x = -\eta e\,\dd m
\quad\Rightarrow\quad
\dd x = -\frac{\eta e\,(L/D)}{g}\,\frac{\dd m}{m} .
$$

Integrating from take-off mass $m_0$ to final mass $m_1$, with $L/D$ and $\eta$ constant,

$$
x = K \ln\frac{m_0}{m_1}, \qquad K = \frac{\eta e\,(L/D)}{g} .
$$

**Worked example.** Take plausible values $\eta = 0.23$ and $L/D = 12$. Then $K = 0.23 \times 39\times10^6 \times 12/9.81 = 1.10\times10^7\unit{m}$, about $11\,000\unit{km}$. A bird of $12\unit{g}$ without fat that carries $8\unit{g}$ of fat has $m_0/m_1 = 20/12 = 1.67$ and a range of $11\,000 \times 0.511 \approx 5600\unit{km}$ in still air.

**Check.** The units are right: $\unit{J/kg}$ divided by $\unit{m/s^2}$ gives metres. For a small fuel fraction $f = 1 - m_1/m_0$, the range tends to $Kf$, as if the weight did not change. The result is an upper estimate: it ignores the energy of basic body functions, the protein also consumed, and headwinds. It still shows that crossing a sea or a desert without a meal is physically possible for a bird of a few grams, provided it fattens first. Many migrants stop to refuel, so the loss of a stopover site can matter as much as the loss of a destination.

![Left: computed range against the fat carried as a fraction of take-off mass; the solid curve rises faster than the dashed straight line because the bird gets lighter as it burns fuel, and the example with fraction 0.4 reaches about 5600 km. Right: the clock-shift test at true noon; a bird with a correct clock flies south towards the Sun, one whose clock is six hours slow treats the same Sun as the morning Sun in the east and flies west](../../../figures/zoology/animal-behaviour/flight-range-and-sun-compass.svg)

## Compasses: holding a direction

A **compass** tells an animal which way is south, but not where it is. Birds have at least three.

**The Sun.** The Sun's azimuth changes through the day, on average by $15^\circ$ an hour, so the Sun is a compass only for an animal with a clock. The *circadian clock* supplies it. The test is to shift the clock by keeping the animal under artificial days. Suppose the clock is six hours slow, at an equinox. At true noon the Sun is in the south, at azimuth $180^\circ$ in northern middle latitudes, but the bird's clock says six in the morning, when the Sun should be at $90^\circ$. To go south ($180^\circ$) it flies $90^\circ$ clockwise from the Sun, and so heads for $180^\circ + 90^\circ = 270^\circ$, west. Clock-shifted homing pigeons do err in the predicted sense, though often by less than the full angle, which suggests that they consult other cues too. Under partial cloud, the polarisation of the sky can reveal where the Sun is.

**The stars.** The night sky turns about a fixed point, near the Pole Star in the north. Experiments in planetaria indicate that some songbirds learn this centre of rotation when young, and then recognise the star patterns around it. They need no clock for this, because the centre does not move.

**The magnetic field.** The compass of birds responds to the *inclination* of the field lines, not to their polarity. It distinguishes "towards the pole" from "towards the equator", and it needs light of short wavelength. The candidates for the receptor are discussed in [animal senses](../comparative-physiology/animal-senses.md). Other animals differ: the compass of sea turtles works without light.

The compasses are calibrated against one another, and which one prevails can depend on species, age and place.

## Map and memory: knowing where one is

Imagine that birds are caught on their way and released far to one side. An animal with only a compass will keep its heading and miss the goal by the same displacement. One with a **map** will correct its course.

Experiments of this type often separate the ages. Young birds on their first journey tend to follow an inherited programme: a direction to hold and roughly a time for which to hold it. Experienced birds can correct. On the first trip they learn how cues vary from place to place, and later they navigate towards a known goal. The map probably has several components: landmarks, smells, and the intensity and other features of the magnetic field.

Magnetic evidence supports the distinction. A brief strong magnetic pulse, able to alter particles of magnetite, deflects experienced migrants for some days but not young ones on their first journey. Green turtles (*Chelonia mydas*), tested in fields like those found about $340\unit{km}$ north or south of the test site, swam in the direction that would have corrected the apparent displacement.

In other animals the route is passed on socially. Young geese and cranes travel with their elders. Salmon are thought to combine a magnetic sense at sea with memory for the smell of their home stream.

## Common mistakes and limits

- **"Birds leave because they are cold."** Food is usually the more important factor. The immediate trigger is often day length, which predicts the season before food runs short.
- **"A compass is enough to navigate."** It gives a heading; after a displacement a map is needed as well.
- **"All migration is innate"**, or "all is learned". Direction, timing, experience and company have different weights in different species.
- **"One sense guides the journey."** Cues are redundant, so an animal deprived of one may still find its way. A negative result does not show that the cue is never used.
- The survival inequality ignores differences between ages and sexes and the effect of crowding, which can allow migrants and residents to coexist.
- The nature of the magnetic receptors and the full content of the map remain open.

## Connections

The page applies [proximate and ultimate causes](proximate-and-ultimate-causes-of-behaviour.md) and the [senses beyond our own](../comparative-physiology/animal-senses.md) to one large behaviour. The Sun compass also underlies the honey bee dance, in *animal communication*. The choice of when to leave a stopover resembles the problem of leaving a patch in *optimal foraging*.
