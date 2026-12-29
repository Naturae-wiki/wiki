---
id: materials-engineering/mechanical-behaviour/hardness-testing
title: "Hardness testing"
summary: "Brinell, Vickers and Rockwell indentation, what they measure and how hardness relates to strength."
prerequisites: [materials-engineering/mechanical-behaviour/tensile-test]
tags: [hardness, indentation, brinell, vickers, rockwell]
aliases: ["prove di durezza", "durezza Brinell", "durezza Vickers"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Vickers hardness test"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Vickers_hardness_test
    license: CC-BY-SA-4.0
    note: "Compared, Vickers only: 136° angle, area of the mark, factor 0.1891, depth d/7, projected area, HV30 notation, tensile strength near HV/3 in MPa, load independence, size effect."
  - title: "Hardness"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hardness
    license: CC-BY-SA-4.0
    note: "Compared: hardness as resistance to local plastic deformation, conversion by tables, numbers that depend on the test, and strength estimates that are empirical and specific to alloy types."
---

Press a hard ball or a pointed diamond into a metal with a known force, take it away, and look at the mark. In a soft metal the mark is large, in a hard one it is small. **Indentation hardness** turns the size of that mark into a number: it tells how strongly the material resists permanent local deformation. The test takes a short time, needs only a small flat area, and usually leaves the part usable. This is why it is a standard check of heat treatment and welds, and a quick substitute for the [tensile test](tensile-test.md) when no specimen can be cut. The number is not a basic property like a density. It depends on the shape of the indenter and on the method, so it always carries the name of the scale.

## Three ways to measure the mark

Let $F$ be the test force in newtons. Lengths are in millimetres.

**Brinell.** A hard-metal ball of diameter $D$ leaves a round mark of diameter $d$. Brinell hardness (symbol HBW) is force divided by the area $S$ of the curved surface of the mark. The depth $h$ follows from the right triangle formed by the ball radius $D/2$, the radius $d/2$ of the mark and the distance $D/2 - h$ from the ball centre to the surface:

$$
\left(\frac D2 - h\right)^2 + \left(\frac d2\right)^2 = \left(\frac D2\right)^2
\quad\Rightarrow\quad
h = \frac{D - \sqrt{D^2 - d^2}}{2} .
$$

A spherical cap of depth $h$ on a sphere of diameter $D$ has area $S = \pi Dh$. Hence

$$
\mathrm{HBW} = 0.102\,\frac FS = 0.102\,\frac{2F}{\pi D\left(D - \sqrt{D^2 - d^2}\right)} .
$$

The factor $0.102 = 1/9.807$ is historical: the scales were defined with the force in kilograms-force. The number is given without a unit, but it corresponds to $\mathrm{kgf/mm^2}$.

**Vickers.** A square diamond pyramid has an angle of $136^\circ$ between opposite faces, so each face makes $68^\circ$ with the axis. It leaves a square mark whose two diagonals are measured and averaged to $d$. The side of the square is $a = d/\sqrt2$. Each of the four faces of the mark is a triangle with base $a$ and height $(a/2)/\sin68^\circ$, so

$$
S = 4\cdot\frac12\,a\,\frac{a/2}{\sin68^\circ} = \frac{a^2}{\sin68^\circ} = \frac{d^2}{2\sin68^\circ} ,
$$

$$
\mathrm{HV} = 0.102\,\frac FS = 0.102\,\frac{2F\sin68^\circ}{d^2} \approx 0.189\,\frac{F}{d^2} .
$$

**Rockwell.** Here the depth is measured directly, with no microscope. A small preload seats the indenter and fixes the zero. The full load is applied and removed, and the remaining depth $h$ is read with the preload still acting. On the C scale the indenter is a diamond cone of $120^\circ$ with a rounded tip, the preload is $98.07\unit{N}$ and the total load $1471\unit{N}$. With $h$ in $\mathrm{mm}$,

$$
\mathrm{HRC} = 100 - \frac{h}{0.002\unit{mm}} .
$$

The subtraction makes a harder metal have a higher number. The B scale, for softer metals, uses a ball of $1.5875\unit{mm}$, a total load of $980.7\unit{N}$, and $130$ in place of $100$.

![Left: section of a Brinell ball of diameter D and its mark of diameter d, drawn for D = 10 mm and d = 5.18 mm. Centre: Vickers pyramid in section through the middle of two opposite faces, and its square mark from above with diagonal d. The thick lines are the contact surfaces. Right: sketch of depth against time in a Rockwell C test, where the remaining depth h = 0.160 mm gives 20 HRC.](../../../figures/materials-engineering/mechanical-behaviour/hardness-indent-geometry.svg)

## Why hardness follows strength

The mean pressure under the indenter is the force divided by the *projected* area of the mark. For Vickers the projected area is $a^2 = d^2/2$, so $p_m = 2F/d^2$, in $\mathrm{MPa}$.

In a tensile bar the metal yields when the stress reaches the yield strength, because it is free to become thinner. Under an indenter the deforming metal is surrounded by metal that is still elastic. To make room, it must be pushed sideways and up against this constraint. A large part of the pressure is then equal in all directions, and such pressure does not cause yielding. Plasticity theory and experiments on ductile metals agree on a factor of about three:

$$
p_m \approx 3\,\sigma_f ,
$$

where $\sigma_f$ is the **flow stress**, the true stress at which the metal goes on deforming. This is Tabor's relation.

Which flow stress? The indenter itself deforms and hardens the metal, so it is not the initial yield strength. The strain varies from point to point, but a single representative value works well: about $0.08$ for the Vickers pyramid, and about $0.2\,d/D$ for a ball.

Now insert $p_m$ in the Vickers formula, using $2F/d^2 = p_m$:

$$
\mathrm{HV} = 0.102\,p_m\sin68^\circ \approx 0.102\cdot3\cdot0.927\,\sigma_f = 0.284\,\sigma_f
\quad\Rightarrow\quad
\sigma_f \approx 3.5\,\mathrm{HV} ,
$$

with $\sigma_f$ in $\mathrm{MPa}$. For many steels the tensile strength $R_m$ is close to the flow stress at such strains, which explains the workshop rule

$$
R_m \approx 3.4\,\mathrm{HBW}\ \text{or}\ 3.4\,\mathrm{HV} \qquad (R_m\ \text{in}\ \mathrm{MPa}) .
$$

The coefficient varies by several percent between steels, and other alloy families need their own.

## Worked example

Take the model steel of the tensile test page, with $\sigma_t = 800\,\varepsilon_t^{\,0.20}\unit{MPa}$ and $R_m = 475\unit{MPa}$.

**Prediction.** At a strain of $0.08$, $\sigma_f = 800\cdot0.08^{0.20} = 483\unit{MPa}$. Then $p_m \approx 1448\unit{MPa}$ and $\mathrm{HV} \approx 0.284\cdot483 = 137$.

**Vickers test.** With $F = 294.2\unit{N}$ (scale HV30, from $30\unit{kgf}$) suppose the average diagonal is $0.640\unit{mm}$. Then

$$
\mathrm{HV} = \frac{0.1891\cdot294.2}{0.640^2} = 136 ,
$$

written 136 HV30. The estimate $R_m \approx 3.4\cdot136 = 462\unit{MPa}$ is $3\%$ below the tensile value. The mark is only $d/(2\sqrt2\tan68^\circ) = d/7.0 = 0.091\unit{mm}$ deep.

**Brinell test.** With $D = 10\unit{mm}$ and $F = 29\,420\unit{N}$ ($3000\unit{kgf}$), suppose $d = 5.18\unit{mm}$. The depth is $h = (10 - \sqrt{100 - 26.83})/2 = 0.723\unit{mm}$, the area $S = \pi\cdot10\cdot0.723 = 22.7\unit{mm^2}$, and $\mathrm{HBW} = 0.102\cdot29\,420/22.7 = 132$. The estimate is $R_m \approx 449\unit{MPa}$, $5\%$ low. Both methods identify the steel, but neither replaces the tensile test.

**Sensitivity.** Since $\mathrm{HV} \propto d^{-2}$, a diagonal read $1\%$ too long lowers the hardness by $2\%$.

## Checks

*Scaling with load.* A pyramid makes marks of the same shape at every depth, so the strain is the same and $p_m$ does not depend on load. Then $d \propto \sqrt F$ and HV stays constant. A ball does not have this property: the angle of contact grows with $d/D$. Brinell results are comparable when $F/D^2$ is the same, because then $d/D$ is the same.

*Small marks.* For $d \ll D$, $\sqrt{D^2 - d^2} \approx D - d^2/(2D)$ and $S \to \pi d^2/4$, the flat circle, as expected.

## Common mistakes and limits

- **Comparing numbers from different scales.** 60 HRC is much harder than 60 HBW. Conversions come from tables measured for one class of material, not from a formula valid for all.
- **Omitting the test conditions.** A bare "hardness 200" is incomplete. The scale must be given, and for Vickers and Brinell the force too.
- **Testing thin parts or edges.** The deformed zone reaches well below the mark. A common Vickers rule for steel asks for a thickness of at least $1.5\,d$, here $0.96\unit{mm}$. Marks must also be far from edges and from each other.
- **Choosing a mark smaller than the structure.** A tiny Vickers mark can fall in one grain. A Brinell mark averages over many, which suits cast iron. At loads that give marks of a few micrometres the measured hardness often rises, so the constant-HV argument fails.
- **Using Rockwell C on soft steel.** The scale is normally used from about $20$ to $70$. The steel above needs the B scale.
- **Estimating the strength of brittle materials.** In ceramics and glass the hardness reflects resistance under strong compression. In tension they break from flaws at a much lower stress, so dividing the indentation pressure by three does not give their tensile strength.

Hardness gives no direct information on ductility or on [impact toughness](impact-toughness.md). It does follow quickly the effects of the mechanisms in [strengthening of metals](../microstructure-and-metals/strengthening-of-metals.md). It is also the usual way to check the result of the [heat treatment of steel](../microstructure-and-metals/heat-treatment-of-steel.md), including how the hardness falls with depth below a quenched surface.
