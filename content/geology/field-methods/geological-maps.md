---
id: geology/field-methods/geological-maps
title: "Geological maps"
summary: "Reading geological maps: outcrop patterns, the rule of Vs, map symbols, and how folds, faults and unconformities appear."
prerequisites: [geology/field-methods/geological-fieldwork]
tags: [geology, geological-map, outcrop-pattern, rule-of-vs]
aliases: ["carta geologica", "carte geologiche", "regola delle V"]
references:
  - title: "Geological map"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Geological_map
    license: CC-BY-SA-4.0
    note: "Checked: map contents and symbols, the Turin papyrus, the maps of 1771, 1809 and 1815, bedrock and superficial maps, British map scales."
  - title: "Strike and dip"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Strike_and_dip
    license: CC-BY-SA-4.0
    note: "Checked: map symbols for inclined, vertical and horizontal beds, right-hand rule."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A geological map shows which rock lies at the surface, or directly beneath the soil. It is flat, but it describes bodies that extend downwards. The key to reading it is one idea: the line between two colours is where a *surface* inside the Earth meets the *surface* of the ground. If the shape of the ground is known from contour lines, the shape of the line tells how the buried surface is tilted. A good map is therefore a three-dimensional statement, which can be tested by digging or drilling.

It is also an interpretation. Bedrock is seen only at outcrops, and the lines between them are the geologist's best inference from [field observations](geological-fieldwork.md).

## What is on the map

- **Colours and letters** mark rock units, usually [formations](../stratigraphy-and-dating/lithostratigraphy.md). The legend normally lists them in order of age, youngest at the top. Standards for colours differ between national surveys, so the legend must always be read.
- **Contacts** are the lines between units: ordinary depositional contacts, intrusive ones, faults (often drawn thicker), and [unconformities](../stratigraphy-and-dating/unconformities.md). A dashed line commonly means that the position is inferred.
- **Strike and dip symbols** are small T shapes. The long bar is parallel to the strike, the short bar points down the dip, and the number is the dip in degrees. A cross in a circle marks horizontal beds. Vertical beds have a short bar on both sides.
- **An arrow with a number** gives the trend and plunge of a line, such as a fold axis.

Some maps show **bedrock** with loose cover removed, others show the **superficial deposits**, such as river gravel or glacial till, that lie on top. The same valley can look entirely different on the two.

Scale limits what can be shown. A line $0.5\unit{mm}$ wide covers $5\unit{m}$ of ground at 1:10,000 and $25\unit{m}$ at 1:50,000.

The oldest preserved example is an Egyptian papyrus of about 1150 BCE, now in Turin, which locates building stone and gold deposits. William Maclure published a map of the United States in 1809. In 1815 William Smith produced the first geological map of Great Britain, using principles for ordering strata that he had worked out himself.

## Outcrop width

On flat ground a bed of thickness $t$ and dip $\delta$ crops out over a width $w = t/\sin\delta$. A bed $40\unit{m}$ thick makes a band $40\unit{m}$ wide if it is vertical, $150\unit{m}$ wide at a dip of $15.5^\circ$ and $459\unit{m}$ wide at $5^\circ$. A wide band therefore does not mean a thick unit.

## The rule of Vs

Where a contact crosses a valley it bends into a V. The direction and sharpness of the V depend on the dip. The rule can be derived from a simple valley.

Let $y$ be the horizontal distance downstream and $x$ the distance from the stream. The valley floor falls with gradient $g$ and the sides rise with slope $s$, so the ground is at height

$$
z = -g\,y + s\,|x| .
$$

Take a contact that strikes straight across the valley and passes through the origin. If it dips *upstream* by $\delta$, its height is $z = y\tan\delta$, counting $\delta$ as negative for a downstream dip. The contact appears on the map where the two heights are equal:

$$
y = \frac{s}{g + \tan\delta}\,|x| .
$$

This is a V with its tip at the stream. If the coefficient of $|x|$ is positive, the arms run downstream and the tip points upstream. The five cases follow:

- **Horizontal bed** ($\delta = 0$): $y = s|x|/g$. This is exactly the shape of a topographic contour. Horizontal contacts follow the contours.
- **Dip upstream**: the denominator is larger than $g$, so the V is blunter than the contours and still points upstream.
- **Vertical bed**: $\tan\delta\to\infty$ and $y = 0$. The contact is a straight line, whatever the topography.
- **Dip downstream, steeper than the stream**: the denominator is negative and the V points downstream.
- **Dip downstream, gentler than the stream**: the denominator is positive but smaller than $g$. The V points upstream and is sharper than the contours.

![The same valley seen from above with five differently oriented contacts, computed from the formula. The stream flows down the page (dashed arrow), the thin lines are contours every 100 m of height, and the thick line is the contact. The floor falls at 11 degrees and the sides slope at 27 degrees](../../../figures/geology/field-methods/rule-of-vs.svg)

With $g = 0.2$ (a floor falling at $11.3^\circ$) and $s = 0.5$, follow each contact to a point $100\unit{m}$ from the stream. The horizontal bed has moved $250\unit{m}$ downstream. A $30^\circ$ upstream dip gives only $64\unit{m}$. A $30^\circ$ downstream dip gives $133\unit{m}$ in the *upstream* direction, so its tip points downstream. A $5^\circ$ downstream dip gives $444\unit{m}$ downstream. The common shortcut "the V points down the dip" fails in this last case.

## Dip from contours

A **structure contour** joins points of equal height on a buried surface. For a plane these are straight, parallel lines along the strike. If two of them differ in height by $\Delta z$ and lie a horizontal distance $d$ apart, then $\tan\delta = \Delta z/d$.

**Example.** A contact crosses the $300\unit{m}$ topographic contour at two places. The line joining them is the strike, provided the contact is planar. It crosses the $250\unit{m}$ contour at a point $180\unit{m}$ from that line, measured at right angles. The dip is $\arctan(50/180) = 15.5^\circ$, directed towards the lower point. Three points on a plane, not all in one line, are enough. The same method works with three boreholes.

## Folds, faults and unconformities

![Three map patterns computed for flat ground. Left: folds plunging up the page, with the oldest unit in the core of the anticline. Centre: beds dipping 30 degrees, cut by a vertical fault whose right side was raised and then eroded; the bands are shifted sideways although the movement was vertical. Right: tilted units 1 to 5 end against the gently dipping younger unit 6](../../../figures/geology/field-methods/map-patterns.svg)

**[Folds](../structural-geology/folds.md)** repeat the units symmetrically on the two sides of an axis. After erosion, the oldest rocks lie in the core of an anticline and the youngest in the core of a syncline. If the axis is horizontal and the ground is flat, the bands are parallel. If the axis plunges, they close in curves: the nose of an anticline points in the plunge direction, that of a syncline the opposite way. These statements assume that the sequence was not overturned before folding.

**[Faults](../structural-geology/faults.md)** cut and displace the bands. The displacement on the map is not the movement of the fault. Take beds of dip $\delta$ and a vertical fault perpendicular to their strike, with one side raised by $T$ and then eroded to the same level. On the raised side each contact now meets the ground where it was originally $T$ lower, which is a distance

$$
\frac{T}{\tan\delta}
$$

farther down the dip. For $T = 100\unit{m}$ and $\delta = 30^\circ$ the bands shift by $173\unit{m}$. The map looks as if the blocks had slid sideways, although the movement was purely vertical. The real direction must come from other evidence, such as grooves on the fault surface. A fault parallel to strike can instead repeat units or remove them from the map.

**Angular unconformities** appear where one contact cuts across several older ones. The units above it run parallel to it, and those below end against it. A fault can look similar, so the age order, the presence of broken rock and any erosion debris above the contact have to be checked.

Relative ages follow from [cross-cutting](../stratigraphy-and-dating/principles-of-stratigraphy.md): a fault or an intrusion is younger than whatever it cuts.

## Common mistakes and limits

- **Forgetting topography.** A winding contact may be a flat bed on rough ground, not a fold. Compare it with the contours first.
- **Treating a line as certain.** Different geologists can draw different maps from the same outcrops. Dip symbols show where measurements were made.
- **Extrapolating planes too far.** Structure contours are straight only while the surface is planar.

The next step is to draw what lies below the map, in a [geological cross-section](geological-cross-sections.md). Where outcrops are hard to reach, contacts are traced on [images from the air and from space](remote-sensing-in-geology.md). Orientations from the whole map are often gathered on a [stereographic projection](../structural-geology/stereographic-projection.md).
