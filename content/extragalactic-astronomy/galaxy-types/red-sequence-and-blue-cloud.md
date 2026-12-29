---
id: extragalactic-astronomy/galaxy-types/red-sequence-and-blue-cloud
title: The red sequence and blue cloud
summary: The bimodal distribution of galaxy colours, star-forming and quiescent galaxies and the green valley between them.
prerequisites: [extragalactic-astronomy/galaxy-types/stellar-population-synthesis]
tags: [extragalactic-astronomy, galaxies, galaxy-colours, quenching, green-valley]
aliases: [sequenza rossa, nube blu, valle verde, bimodalità dei colori delle galassie]
references:
  - title: "A Review of Galaxy Quenching, Part I: Defining the Problem and Observational Results"
    author: A. F. L. Bluck
    url: https://arxiv.org/abs/2608.07221
    license: CC-BY-4.0
    note: Checked the history of the bimodality, morphology link, main sequence fit and scatter, quiescence limits, UVJ diagram, Dn(4000), green valley, post-starbursts, mass and environment trends.
  - title: "Astronomy 2e, Observations of Distant Galaxies"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59970/index.cnxml
    license: CC-BY-4.0
    note: Checked that blue galaxies have recent star formation, red ones mostly old stars, and that spirals hold gas and young stars while ellipticals hardly form stars.
  - title: "Early-Type Galaxies: Elliptical and S0 Galaxies, or Fast and Slow Rotators"
    author: Michele Cappellari
    url: https://arxiv.org/abs/2503.02746
    license: CC-BY-4.0
    note: Checked that early types sit mainly on the red sequence, are metal-rich at high velocity dispersion and poorer in metals at low, and that colour and morphology are not equivalent.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Measure the colour of many thousands of nearby galaxies and the values do not spread around one average. They pile up around two. One group is red and contains mostly old stars; the other is blue and is forming new ones. In a diagram of colour against stellar mass or luminosity the red group makes a narrow, slightly tilted band, the **red sequence**, and the blue group a broader patch, the **blue cloud**. The thinly populated gap between them is the **green valley**.

The diagram resembles the Hertzsprung-Russell diagram of stars, and it plays a similar role: the crowded regions show where galaxies spend a long time, and the empty ones show what is rare or quick.

## The diagram

The bimodality became clear with the Sloan Digital Sky Survey. In 2001 I. Strateva and collaborators separated red from blue galaxies in its data, and later work showed that both groups persist over a wide range of luminosity and stellar mass.

![Schematic diagram of colour against stellar mass for nearby galaxies, drawn with invented points. Red-sequence galaxies (squares) form a narrow band and are on average more massive. Blue-cloud galaxies (circles) scatter more widely. A few galaxies (open squares) lie in the green valley between them.](../../../figures/extragalactic-astronomy/galaxy-types/colour-mass-diagram-schematic.svg)

Three features need an explanation.

- **The two groups differ in mass.** Red galaxies are on average more massive, and the red fraction rises with stellar mass. It also rises with the density of the surroundings.
- **They differ in shape, but not perfectly.** Early types, that is [ellipticals](elliptical-galaxies.md) and lenticulars, are mostly on the red sequence. Late types with prominent discs are mostly in the blue cloud, yet some are red. Colour and [Hubble type](hubble-sequence.md) are different classifications.
- **Both bands tilt.** More massive galaxies are redder even within one group. For the red sequence the main cause is thought to be metallicity: massive galaxies hold on to their metals better, and metal-rich stars are cooler and redder. In the blue cloud dust and older average ages add to the effect.

## Star-forming and quiescent galaxies

Colour stands in for a more physical quantity, the **specific star formation rate**: the star formation rate divided by the stellar mass, $\text{sSFR} = \dot M_\star/M_\star$. Its inverse is the time the galaxy would need to form its present stellar mass at its present rate.

Galaxies that form stars follow a relation of their own, the *star-forming main sequence*, with a scatter of only $0.2$ to $0.3$ dex. A fit to nearby galaxies from the Sloan survey is

$$
\log_{10}\frac{\dot M_\star}{M_\odot\,\mathrm{yr^{-1}}} = 0.76\,\log_{10}\frac{M_\star}{M_\odot}-7.64 .
$$

A nearby galaxy is commonly called **quiescent**, or *quenched*, when its sSFR is below $10^{-11}\unit{yr^{-1}}$, or when its star formation rate is at least ten times below this relation. These are conventions. The measured rates of many quiescent galaxies are only upper limits, so the exact shape of the low peak in star formation rate is uncertain.

## Why there are two peaks

Two groups in colour do not require two kinds of origin. The [stellar population models](stellar-population-synthesis.md) show how one process can produce them.

While a galaxy forms stars steadily, hot young stars are replaced as fast as they die, and the colour changes very slowly. The galaxy stays blue for billions of years. When star formation stops, the bluest stars vanish within some hundred million years and the colour changes fast. Later the light comes from stars that evolve ever more slowly, and the colour nearly stops changing.

This can be made quantitative. Let $n(C)\,\dd C$ be the number of galaxies with colour between $C$ and $C+\dd C$, and suppose that $R$ galaxies per unit time pass through this colour, all reddening at the rate $\dot C$. Those now inside the interval entered it during the last $\dd C/\dot C$, so

$$
n(C) = \frac{R}{\dot C} .
$$

Galaxies are numerous where their colour changes slowly. In the toy model of the previous page an ageing burst reddens by $0.37$ magnitudes in $B-V$ between 1 and 10 Gyr, a factor of ten in age, so there $C \approx C_0+0.37\log_{10}t$. Then

$$
\dot C = \frac{0.37}{t\ln 10} = \frac{0.16\unit{mag}}{t} .
$$

At an age of $1\unit{Gyr}$ this is $0.16$ magnitudes per Gyr, and at $10\unit{Gyr}$ ten times less. Old populations crowd together at almost one colour, which helps to keep the red sequence narrow.

![Left: colour of a toy galaxy that forms stars steadily for 8 billion years and then declines, abruptly or as an exponential with time constant tau. Right: the colours of a toy sample seen at an age of 13 billion years, in which 40 percent of the galaxies never stopped and 60 percent stopped at times spread evenly over 11 billion years. Two peaks appear with a sparse valley (shaded) between them.](../../../figures/extragalactic-astronomy/galaxy-types/colour-tracks-and-bimodality.svg)

## Worked example: leaving the blue cloud

**Star formation rate.** Take $M_\star = 10^{10.5}\,M_\odot = 3.2\times10^{10}\,M_\odot$. The relation gives $\log_{10}\dot M_\star = 0.76\times10.5-7.64 = 0.34$, so the galaxy forms $2.2\,M_\odot$ per year and has $\text{sSFR} = 6.9\times10^{-11}\unit{yr^{-1}}$. Now let the rate fall as $e^{-t/\tau}$ while the mass hardly changes. It crosses the limit of $10^{-11}\unit{yr^{-1}}$ after

$$
t = \tau\ln 6.9 = 1.9\,\tau ,
$$

which is $1.9\unit{Gyr}$ for $\tau = 1\unit{Gyr}$ and $0.6\unit{Gyr}$ for $\tau = 0.3\unit{Gyr}$.

**Number in the valley.** In the toy sample of the figure, 60 percent of the galaxies stop at times spread over $11\unit{Gyr}$, a flow of $60/11 = 5.5$ percent per Gyr. With $\tau = 0.3\unit{Gyr}$, a galaxy seen at an age of $13\unit{Gyr}$ has a model colour between $0.70$ and $0.80$ if its decline began $0.35$ to $0.95\unit{Gyr}$ ago. The valley therefore contains $5.5\times0.60 = 3.3$ percent of the sample. Another $55$ percent are redder and $42$ percent bluer. Observers use the argument in reverse: a count and a crossing time give the rate at which galaxies are quenched. The crossing time, however, depends on $\tau$ and must come from a model.

## Dust, and how galaxies are sorted in practice

A star-forming disc seen edge-on can look red because its [dust](../../astrophysics/interstellar-medium-and-star-formation/interstellar-dust-and-extinction.md) absorbs blue light. One colour cannot tell it from an old galaxy. A second colour can. In the **UVJ diagram**, rest-frame $U-V$ spans the spectral break near $400\unit{nm}$, which is strong in old populations, while $V-J$ covers a longer range of wavelengths. An old, dust-free galaxy is red in $U-V$ but only moderately so in $V-J$. A dusty one is red in both.

Spectra give independent tests. The strength of the $400\unit{nm}$ break is measured by the ratio $D_n(4000)$ of the flux just above it to the flux just below, and quiescent galaxies usually exceed $1.4$ to $1.5$. Emission lines from gas ionised by young stars are weak or missing.

All colours must refer to the same emitted wavelengths. Redshift moves the light of a distant galaxy to longer wavelengths, so observed magnitudes need a model-dependent change of band, the *K-correction*, before galaxies at different redshifts can share a diagram.

## What the green valley contains

It is tempting to read the valley as a road from blue to red. For some galaxies it is. *Post-starburst* galaxies, with strong hydrogen absorption from A-type stars and little or no line emission, stopped forming stars within about the last billion years, and in the local Universe they are only about one percent of galaxies. The rest of the valley is a mixture: galaxies fading slowly, galaxies fading fast, dusty spirals, and red galaxies that have received new gas and are temporarily bluer. Its limits also vary from one study to another. A position in the diagram gives neither the direction nor the speed of travel.

## Common misconceptions

- **"Red galaxies are redshifted galaxies."** The colours are corrected to the rest frame. Red here says something about the stars and the dust, not about the distance.
- **"Blue galaxies are young."** They form stars now, but most contain old stars as well.
- **"Quenched galaxies have run out of all gas."** Many massive ones sit in halos of hot gas. The question is why it does not cool and form stars.
- **"Green galaxies look green."** Their spectra are intermediate between those of the two groups; the name comes from the position in the diagram.

A check on the two-peak argument is to remove its ingredient. If no galaxy ever stopped forming stars, the model would leave the blue peak alone. A red sequence that remains after correcting for dust is thus evidence that star formation ends, and stays low, in many galaxies.

## Connections

This page applies [stellar population synthesis](stellar-population-synthesis.md) to whole samples. Counting each group by brightness gives separate [luminosity functions](../galaxy-evolution-and-surveys/galaxy-luminosity-function.md) for red and blue galaxies. What shuts star formation down, through internal processes linked to mass or through the surroundings, is the subject of *galaxy evolution and quenching* and *environmental effects on galaxies*.
