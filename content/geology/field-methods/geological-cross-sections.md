---
id: geology/field-methods/geological-cross-sections
title: "Geological cross-sections"
summary: "Constructing cross-sections from maps and boreholes, apparent dip, and balancing sections in deformed regions."
prerequisites: [geology/field-methods/geological-maps, geology/structural-geology/folds]
tags: [geology, cross-section, apparent-dip, balanced-section]
aliases: ["sezioni geologiche", "sezione geologica", "sezioni bilanciate"]
references:
  - title: "Cross section (geology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Cross_section_(geology)
    license: CC-BY-SA-4.0
    note: "Checked: definition, vertical exaggeration, the data used (outcrops, orientations, boreholes, seismic surveys) and the inherent uncertainty."
  - title: "Strike and dip"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Strike_and_dip
    license: CC-BY-SA-4.0
    note: "Checked: formula for apparent dip, and that apparent dip is shallower than true dip."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A geological cross-section shows what would be seen if the ground were cut open along a line and one side removed. It is a vertical counterpart of the [geological map](geological-maps.md), and the two are often printed together. A tunnel engineer uses it to foresee which rocks will be met, a hydrogeologist to follow an aquifer, a structural geologist to test an idea about how a mountain belt formed.

Nobody has seen most of what a section shows. Measurements exist at the surface and in a few boreholes, and the rest is interpolated or extrapolated. A section is thus a hypothesis, drawn so that it can be checked. The rules below make sure that it at least agrees with the data, with geometry, and with the conservation of rock.

## Drawing a section

1. **Choose the line.** Where possible it runs perpendicular to the strike of the beds, or to the fold axes. Dips and thicknesses are then seen with least distortion; if the folds plunge, a vertical section still distorts them somewhat.
2. **Draw the topographic profile** from the contours, with the same scale horizontally and vertically.
3. **Mark the contacts** where the line crosses them on the map, and mark each fault.
4. **Plot the dips** as short lines at the surface, corrected if the section is oblique to the strike. Measurements taken away from the line are projected onto it along the strike or, in plunging folds, along the fold axis.
5. **Add the boreholes** and any seismic reflection data.
6. **Connect the units** at depth, starting with the best constrained contact. Keep the thickness of each unit constant unless there is evidence that it changes. Draw late faults and intrusions cutting older structures, never the reverse.

If beds keep their thickness while being bent into straight limbs, the axial surface of the fold bisects the angle between the limbs. This gives a quick way of joining two regions of different dip.

## Apparent dip

Let a plane have true dip $\delta$, and let the section make an angle $\beta$ with the strike. Move a horizontal distance $L$ along the section. The distance covered at right angles to the strike is $L\sin\beta$. Only this part matters, since the plane is level along its strike, so the plane drops by $L\sin\beta\tan\delta$. The angle $\alpha$ seen in the section is therefore given by

$$
\tan\alpha = \sin\beta\,\tan\delta .
$$

This is the **apparent dip**. For $\beta = 90^\circ$ it equals the true dip. For $\beta = 0$ it is zero, and even a steeply dipping bed looks horizontal. In between it is smaller than $\delta$, except for a vertical bed, which looks vertical in every section not parallel to its strike.

**Example: predicting a borehole.** A contact at the surface dips $25^\circ$. A borehole is planned $400\unit{m}$ away, on level ground, in the dip direction. The contact should be met at a depth of $400\tan25^\circ = 187\unit{m}$. If the borehole lies instead along a line at $40^\circ$ to the strike, the apparent dip is $16.7^\circ$ and the depth only $120\unit{m}$. An uncertainty of $2^\circ$ in the measured dip already moves the first prediction between $170$ and $204\unit{m}$, before asking whether the bed stays planar.

A vertical borehole also crosses inclined beds obliquely. A bed of true thickness $t$ gives a drilled length $t/\cos\delta$. At a dip of $35^\circ$, $40\unit{m}$ of rock becomes $49\unit{m}$ of core.

## Vertical exaggeration

Regional sections are much longer than they are deep, and the vertical scale is often stretched to make thin units visible. Stretching by a factor $V$ multiplies every vertical distance, so a dip $\delta$ is drawn as $\delta'$ with

$$
\tan\delta' = V\tan\delta .
$$

![One section drawn twice, with an invented geology of beds dipping 10 degrees. Top: true scale. Bottom: the vertical scale stretched four times, so that the beds appear to dip 35 degrees and the low hills look like mountains. The vertical bar is a borehole 320 m deep](../../../figures/geology/field-methods/vertical-exaggeration.svg)

With $V = 4$, a dip of $10^\circ$ is drawn at $35^\circ$, while a fault at $60^\circ$ is drawn at $82^\circ$. Gentle slopes are steepened a lot and steep ones cannot become steeper than vertical, so angles between structures are distorted. Bed thickness is distorted too: a constant thickness seems to change wherever the dip changes. Structural sections are for this reason best drawn at true scale, and any exaggeration has to be stated.

## Balanced sections

In a fold-and-thrust belt many drawings can fit the same surface data. A strong further test is to undo the deformation. If the folds are flattened and the faults slid back, the beds should fit together again without gaps or overlaps. A section that passes is called **balanced**, and the undeformed version is the **restored section**.

The test rests on assumptions:

- rock moved only within the plane of the section (plane strain), which must therefore be parallel to the transport direction;
- the area of each unit in that plane was conserved, with no large loss by dissolution or gain by intrusion;
- for strong beds that keep their thickness, area conservation reduces to conservation of **line length**.

Restoration starts from a **pin line**, a place where the beds are taken not to have slipped over one another. The difference between restored length $L_0$ and present length $L_1$ is the **shortening**, $S = L_0 - L_1$.

**Depth to the detachment.** Suppose the beds folded above a weak horizontal layer, the detachment, that lies a height $h$ below a marker bed. Shortening pushes a block of area $S\,h$ into the fold. If area is conserved, this must equal the area $A$ that the marker encloses above its original level:

$$
h = \frac{A}{S} .
$$

![A fold above a detachment, drawn to scale. Top: the restored state; the hatched strip, of width S and height h, is the rock that will be pushed into the fold. Bottom: the deformed state, in which the hatched area under the marker bed equals that strip. Both sections are pinned on the left](../../../figures/geology/field-methods/balanced-detachment-fold.svg)

**Example.** The marker forms an arch $4000\unit{m}$ wide and $1000\unit{m}$ high, with the shape of one wave of a cosine. Its area is half that of the enclosing rectangle, $A = 2.0\times10^6\unit{m^2}$. Its length measured along the curve is $4559\unit{m}$, so $S = 559\unit{m}$, which is 12% of the original length of that segment. Then $h = 2.0\times10^6/559 = 3580\unit{m}$. A weak layer about $3.6\unit{km}$ below the marker would make the section consistent. If $S$ is wrong by $50\unit{m}$, the depth ranges from $3.3$ to $3.9\unit{km}$. The units check: an area divided by a length is a length.

## How sections are tested

New evidence is the real test: a borehole, a tunnel, a seismic line. A well that meets a contact at the wrong depth, or meets the same bed twice, forces a new drawing. Between such tests, the section should reproduce the map at the surface, respect the [age relations](../stratigraphy-and-dating/principles-of-stratigraphy.md), and agree with a second section where the two cross.

## Common mistakes and limits

- **Using true dips in an oblique section.** Beds are then drawn too steep.
- **Taking balance as proof.** A balanced section is possible, not necessarily correct. Several balanced solutions often exist for the same data. An unbalanced one is wrong only if the assumptions hold.
- **Balancing where the rules fail.** Flowing salt, [ductile shear](../structural-geology/shear-zones-and-tectonic-fabrics.md) and strike-slip motion can carry rock through the plane of the section.
- **Hiding uncertainty.** Extrapolated parts should be dashed or marked with a query.

Sections are the usual way of showing [petroleum traps](../resources/petroleum-reservoirs-and-traps.md) and [faults](../structural-geology/faults.md), and restored sections give estimates of the shortening in [mountain belts](../tectonics-and-mountain-building/orogeny.md).
