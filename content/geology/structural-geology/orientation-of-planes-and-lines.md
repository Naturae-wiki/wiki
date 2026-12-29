---
id: geology/structural-geology/orientation-of-planes-and-lines
title: Strike, dip and plunge
summary: How geologists record the orientation of planes such as bedding and faults with strike and dip or dip direction, and of lines such as lineations with trend and plunge, with apparent dip, rake and the compass-clinometer.
prerequisites: []
tags: [geology, structural-geology, field-methods]
aliases: [direzione e immersione, giacitura, inclinazione]
references:
  - title: "Strike and dip"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Strike_and_dip
    license: CC-BY-SA-4.0
    note: Checked the definitions of strike, dip and dip direction, the right-hand rule, the map symbol and the apparent dip relation.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A tilted layer of rock is a plane in space, and two numbers are enough to fix its orientation: which way it runs across the ground and how steeply it leans. Strike and dip are those two numbers for planes, and trend and plunge do the same job for lines. They are the shared vocabulary of every geological map, fault study and borehole log, because they let one geologist write down in a notebook exactly how a surface sits, and another reconstruct it years later in three dimensions. The ideas are pure geometry, but a few conventions and one or two traps make them worth learning carefully.

## Planes: strike, dip and dip direction

Imagine a tilted bed of sandstone partly flooded by a still lake. The waterline on the bed is a horizontal line lying in the plane. Its compass direction, measured clockwise from north as an *azimuth* between $000°$ and $360°$, is the **strike**. A horizontal line has two opposite ends, so a strike of $030°$ and one of $210°$ describe the same line.

The **dip** is the angle between the plane and the horizontal, measured in the vertical section that is perpendicular to strike. It runs from $0°$ for a horizontal bed to $90°$ for a vertical one. The direction in which the plane goes down, which is always at right angles to strike, is the **dip direction**. Strike and dip angle alone are ambiguous, because a plane striking $030°$ and dipping $40°$ could go down towards the south-east or the north-west. Geologists remove the ambiguity in one of three ways: by adding the quadrant ($030/40\,\mathrm{SE}$); by the *right-hand rule*, which chooses the strike so that the plane dips to the right when you face along it ($030/40$ then means a south-east dip, and the north-west dipping plane would be written $210/40$); or by giving dip direction and dip instead ($120/40$). The last form, preferred by many geologists, has the advantage that each plane has exactly one description.

On a geological map a plane is shown by a short line drawn along the strike, with a tick on the down-dip side and the dip angle written beside it.

## Lines: trend, plunge and rake

Many structures are lines rather than planes: fold hinges, striations on a fault surface, aligned minerals, the intersection of two planes. A line is described by its **trend**, the azimuth of its vertical projection onto the horizontal, taken in the direction in which the line goes down, and its **plunge**, the angle it makes with the horizontal, measured in the vertical plane that contains it. A line plunging $30°$ towards $072°$ is written $30 \to 072$ or $072/30$, with the convention stated.

When a line lies in a known plane, such as a striation on a fault, it is often easier to measure its **rake** (or pitch): the angle within the plane between the strike line and the lineation. The rake is converted to trend and plunge by the geometry in the next section.

## Deriving apparent dip and plunge

Set up axes with $y$ along strike, $x$ horizontal in the dip direction and $z$ measured downward. The plane contains the strike line and sinks by $\tan\delta$ for every unit of horizontal distance in the dip direction, where $\delta$ is the true dip, so its depth below the strike line is $z = x\tan\delta$.

Now cut a vertical section along a horizontal direction that makes an angle $\beta$ with strike. Moving a horizontal distance $s$ along this section takes us $x = s\sin\beta$ in the dip direction and therefore to a depth $z = s\sin\beta\tan\delta$. The inclination of the bed's trace in that section, the **apparent dip** $\alpha$, obeys $\tan\alpha = z/s$:

$$
\tan\alpha = \tan\delta\,\sin\beta .
$$

For a line lying in the plane at a rake $r$ from strike, write its unit vector as $\cos r$ times the strike direction plus $\sin r$ times the unit vector straight down the dip. The down-dip unit vector has a vertical component $\sin\delta$ and a horizontal component $\cos\delta$. The line's vertical component is therefore $\sin r\sin\delta$, and since the plunge $p$ is the angle whose sine is that vertical component,

$$
\sin p = \sin r\,\sin\delta .
$$

Its horizontal projection has components $\cos r$ along strike and $\sin r\cos\delta$ across it, so the trend is measured from the strike direction by an angle $\phi$ with $\tan\phi = \tan r\cos\delta$.

![Map view and two vertical sections of a bed striking 030 and dipping 40 degrees to the south-east: the map symbol has a long strike line and a short tick towards the dip direction 120, and a section line runs at 060, 30 degrees from strike; in the section perpendicular to strike the bed dips at the true 40 degrees, while in the oblique section it appears to dip at only 22.8 degrees.](../../../figures/geology/structural-geology/strike-and-dip.svg)

## Checking the formulas

Limiting cases confirm both results. If the section runs perpendicular to strike, $\beta = 90°$ and $\sin\beta = 1$, so the apparent dip equals the true dip; no section shows a steeper inclination, because $\sin\beta \le 1$. If the section runs along strike, $\beta = 0$ and the bed's trace is horizontal, as the definition of strike demands. For the line, a rake of $90°$ points straight down dip and gives $p = \delta$, while a rake of $0$ is the strike line itself, with zero plunge. A vertical plane, $\delta = 90°$, makes $\cos\delta = 0$ and so every line in it trends along the strike, with a plunge equal to its rake, which is what one sees on a vertical wall.

## A worked example from the field

A geologist measures a sandstone bed as $030/40$ by the right-hand rule, so the dip direction is $030° + 90° = 120°$. A road cutting runs at azimuth $060°$, at $\beta = 30°$ to strike. The bed's trace in the cutting has

$$
\tan\alpha = \tan 40° \times \sin 30° = 0.839 \times 0.500 = 0.420, \qquad \alpha = 22.8° .
$$

A geologist who measured the bed only in the cutting face would underestimate its dip by about seventeen degrees.

On the same bedding surface there are ripple crests with a rake of $50°$ from the north-eastern end of strike. Their plunge and trend follow from the formulas above:

```python
import numpy as np
d, r, strike = np.radians(40), np.radians(50), 30.0
plunge = np.degrees(np.arcsin(np.sin(r) * np.sin(d)))
trend = strike + np.degrees(np.arctan(np.tan(r) * np.cos(d)))
print(f"plunge {plunge:.1f} deg towards {trend:.0f}")
```

```output
plunge 29.5 deg towards 72
```

So the ripple crests plunge $29.5°$ towards $072°$. As a sanity check, the trend lies between the strike, $030°$, and the dip direction, $120°$, and the plunge is less than the true dip, as it must be for any line other than the dip line.

## Measuring in the field

The traditional instrument is a compass-clinometer, a magnetic compass with a pivoting needle or level that reads angles from the horizontal. Strike is found by holding the compass edge horizontal against the surface, levelling it with its bubble, and reading the azimuth. Dip is read by standing the clinometer on its edge on the plane, perpendicular to the strike line, and turning it until it reads the largest angle. Some compasses designed for geology measure dip direction and dip in one placement by laying a hinged lid on the plane. In each case the compass reads magnetic bearings, which must be corrected for the local magnetic declination to give true azimuths. Smartphone applications now make the same measurements with the phone's magnetometer and accelerometers, and are convenient but sensitive to nearby steel and to calibration.

A rough surface makes a single reading unreliable, so geologists often lay a notebook or clipboard on the outcrop to average its irregularities, and take several measurements.

## Common mistakes

The most frequent error is to measure an apparent dip and record it as the true dip, as in the road cutting above. Another is to write strike and dip without saying which side the plane dips to, or to mix the right-hand rule with quadrant notation in one notebook. Trend is sometimes given towards the upper end of a line instead of the lower; the convention is the plunging end. Forgetting magnetic declination introduces a systematic error of several degrees in some regions. Finally, a dip of $0°$ has no defined strike, and a near-horizontal bed has a strike that changes wildly with small irregularities, so its strike should be reported with caution.

## Connections

This page needs only school trigonometry. Later structural geology pages use it constantly: *stereographic projection in structural geology* plots planes and lines on nets so that intersections and rotations can be found without computation, and the pages on *folds*, *faults and Anderson's theory of faulting* and *joints and fractures* describe their structures in these terms. [Stress in the crust](stress-in-the-crust.md) uses the same language to describe the orientation of the principal stresses.
