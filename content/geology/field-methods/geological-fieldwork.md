---
id: geology/field-methods/geological-fieldwork
title: "Geological fieldwork and logging"
summary: "Observing outcrops, measuring orientations, sampling, and drawing graphic logs of sedimentary sections."
prerequisites: [geology/structural-geology/orientation-of-planes-and-lines, geology/stratigraphy-and-dating/principles-of-stratigraphy]
tags: [geology, fieldwork, sedimentary-log, outcrop]
aliases: ["rilevamento geologico", "geologia di campo", "log stratigrafico"]
references:
  - title: "Strike and dip"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Strike_and_dip
    license: CC-BY-SA-4.0
    note: "Checked: definitions of strike and dip, right-hand-rule conventions, compass and clinometer, smartphone apps."
  - title: "Brunton compass"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Brunton_compass
    license: CC-BY-SA-4.0
    note: "Checked: 1894 patent by David W. Brunton, declination adjustment, magnetic interference near iron-bearing rock, dip readings unaffected by it."
  - title: "Field research"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Field_research
    license: CC-BY-SA-4.0
    note: "Checked: the role of fieldwork in geological training and research."
  - title: "Geological map"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Geological_map
    license: CC-BY-SA-4.0
    note: "Checked: traditional paper records, and the advantages and drawbacks of digital field recording."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most of what we know about rocks underground starts with somebody looking at rocks above ground. An **outcrop** is a place where bedrock shows through soil and vegetation: a cliff, a stream bed, a road cut. Fieldwork turns such scattered windows into evidence that others can check. The geologist decides what is there, measures how it lies, records where it is, and takes away samples for the questions that cannot be answered on the spot. Fieldwork is regarded as an essential part of a geologist's training, and it remains a component of many research projects.

The most useful habit is to separate **observation** from **interpretation**. "Coarse sandstone with inclined laminae, resting on an uneven surface cut into mudstone" is an observation. "River channel" is an interpretation. If the interpretation is later abandoned, the observation keeps its value, but only if it was written down separately.

## What to record at an outcrop

Work goes from large to small. From a distance, look for the main surfaces: bedding, faults, folds, contacts between rock units. Then go close and describe the rock itself on a freshly broken face, because a weathered surface can hide the true colour and minerals. A useful entry in the notebook contains:

- the position, from a map or satellite receiver, and the date;
- the rock: colour, grain size, minerals, [sedimentary structures](../weathering-and-sedimentary-rocks/bedforms-and-sedimentary-structures.md), fossils;
- the contacts between units: sharp, gradual, eroded or faulted;
- the orientation of each planar or linear structure, saying which structure was measured;
- a sketch with a scale and a compass direction, and the numbers of photographs and samples.

One check comes first: is the rock in place? A large fallen block can look like an outcrop, and its orientation then says nothing about the bedrock. A bed that can be followed into its surroundings, with the same orientation in neighbouring exposures, is a safer choice.

## Measuring orientation

The page on [strike, dip and plunge](../structural-geology/orientation-of-planes-and-lines.md) defines the quantities. The **strike** is the direction of a horizontal line on the plane, and the **dip** $\delta$ is the steepest angle of the plane below the horizontal. The instrument is a compass combined with a **clinometer**, which measures tilt. A well-known model, the Brunton pocket transit, was patented in 1894. Smartphone apps can do the same job with the internal sensors.

Two sources of error need attention.

**Magnetic declination.** The needle points to magnetic north. If declination $D$ is counted positive to the east, the true bearing is the magnetic bearing plus $D$. With $D = +5^\circ$, a reading of $040^\circ$ means a true strike of $045^\circ$. Forgetting this rotates every measurement of a survey by the same amount, a [systematic error](../../experimental-methods/measurement-and-uncertainty/random-and-systematic-errors.md) that repeating the readings cannot reveal.

**Magnetic rocks.** Rock containing magnetite, or other iron-bearing material, can deflect the needle at distances from centimetres to tens of metres. The dip is read against a spirit level, so it is not affected.

A strike line has two ends, $180^\circ$ apart, so the notebook must state the convention. In the common right-hand rule the plane dips to the right of the strike direction, but the opposite rule has also been used in the United Kingdom. Writing the rough dip direction as well, as in 045/30 SE, removes the ambiguity.

Natural beds are not perfect planes. Several readings on different parts of the surface show the real scatter, which is usually more informative than the precision of the instrument.

## From a traverse to a true thickness

A bed crossed on foot looks wider than it is thick, because the ground cuts it obliquely. Suppose the ground is flat and the traverse runs at right angles to strike. Let $w$ be the width between the bottom and top contacts. In the vertical plane of the traverse, $w$ is the hypotenuse of a right triangle whose side opposite the angle $\delta$ is the thickness $t$ measured perpendicular to bedding. So

$$
t = w\sin\delta .
$$

On a slope inclined at angle $\sigma$, with $w$ measured along the ground, the angle between ground and bed changes. It becomes $\delta + \sigma$ if the ground slopes the opposite way to the beds, and $|\delta - \sigma|$ if both descend in the same direction, and that angle replaces $\delta$ in the formula. For $w = 40\unit{m}$ and $\delta = 30^\circ$, flat ground gives $20.0\unit{m}$, while a $10^\circ$ slope gives $25.7\unit{m}$ or $13.7\unit{m}$. Two limits confirm the formula: vertical beds on flat ground give $t = w$, and horizontal beds on flat ground are never crossed at all.

**How good is the answer?** Let the width be uncertain by $1\unit{m}$ and the dip by $2^\circ$ ($0.035\unit{rad}$). [Error propagation](../../experimental-methods/measurement-and-uncertainty/error-propagation.md) gives $\sin\delta\,\Delta w = 0.5\unit{m}$ from the width and $w\cos\delta\,\Delta\delta = 1.2\unit{m}$ from the dip, or $1.3\unit{m}$ combined. Here a better dip is worth more than a better tape measure.

## The graphic log

A **graphic log** compresses a sedimentary section into one column. The vertical axis is true thickness, drawn to scale with the oldest bed at the bottom. The width of the column shows grain size, so mud makes a narrow column and coarse sand a wide one. Symbols beside it mark structures, fossils, samples and current directions.

![Left: a flat traverse, to scale, across beds A to D dipping 30 degrees east; the red arrow is the true thickness of B, 6 m, although B is 12 m wide at the surface. Right: the log built from the same traverse, with thicknesses of 4, 6, 3 and 7 m. The column is wider where the grains are coarser. Invented example](../../../figures/geology/field-methods/traverse-and-graphic-log.svg)

In the figure the contacts lie at $0$, $8$, $20$, $26$ and $40\unit{m}$ along the traverse. Multiplying each width by $\sin30^\circ = 0.5$ gives beds of $4$, $6$, $3$ and $7\unit{m}$. The log then shows a pattern that was hard to see on the ground. Bed B begins on an erosion surface with coarse sand and becomes finer upwards. Bed C is silt with traces of roots. One reasonable reading is a river channel that was abandoned and then covered by a vegetated floodplain. A single log rarely proves it: [other environments](../weathering-and-sedimentary-rocks/sedimentary-environments-and-facies.md) also leave beds that become finer upwards, and neighbouring logs are needed.

The column assumes that the beds are the right way up. In folded regions they can be overturned, so the geologist looks for structures that show the original top, such as cross-bedding cut off by the bed above. The assumption behind stacking the beds is [superposition](../stratigraphy-and-dating/principles-of-stratigraphy.md).

## Samples

A sample answers a stated question, and the question decides what to collect. Dating a lava calls for unaltered rock; a study of weathering needs the altered part as well. Each sample gets a unique number, written on the sample, on the bag and in the notebook, with its position and its height in the log. If the later study depends on direction, for example of magnetisation or of a mineral fabric, the strike and dip of one face are marked on the sample before it is removed.

## Common mistakes and limits

- **Mixing up apparent and true dip.** A vertical rock face shows the true dip only if it is perpendicular to strike. Otherwise the dip seen on it is too gentle. The [page on cross-sections](geological-cross-sections.md) gives the correction.
- **Reading gaps as continuity.** A covered interval belongs in the log as a gap of known thickness.
- **Reading thickness as time.** A few centimetres of mud may represent longer than metres of sand, and an erosion surface may hide a long [missing interval](../stratigraphy-and-dating/unconformities.md).
- **Sampling only what is visible.** Hard rocks often form the outcrops, while soft ones lie under soil. The exposed rock is a biased sample of the bedrock.

Digital recording puts positions and measurements straight into a database, which avoids copying errors. It also has costs: equipment to carry and charge, and a tendency to write shorter descriptions.

Field measurements, plotted at their positions, are the raw material of [geological maps](geological-maps.md). Logs from several places are linked by [stratigraphic correlation](../stratigraphy-and-dating/stratigraphic-correlation.md), and [remote sensing](remote-sensing-in-geology.md) helps to choose where to walk.
