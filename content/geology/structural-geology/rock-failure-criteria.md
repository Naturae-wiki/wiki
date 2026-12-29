---
id: geology/structural-geology/rock-failure-criteria
title: "Rock failure and friction"
summary: "The Mohr-Coulomb and Griffith criteria, Byerlee's law of rock friction, and the effect of pore fluid pressure on failure."
prerequisites: [geology/structural-geology/stress-in-the-crust, structural-engineering/geotechnical-and-hydraulic-engineering/soil-shear-strength]
tags: [structural-geology, rock-mechanics, friction, pore-pressure, failure]
aliases: ["criteri di rottura delle rocce", "legge di Byerlee", "criterio di Mohr-Coulomb"]
references:
  - title: "Mohr–Coulomb theory"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Mohr%E2%80%93Coulomb_theory
    license: CC-BY-SA-4.0
    note: "Checked: the linear criterion, cohesion and friction angle, form in terms of mean stress and radius, Coulomb 1776, Mohr at the end of the 19th century."
  - title: "Byerlee's law"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Byerlee%27s_law
    license: CC-BY-SA-4.0
    note: "Checked: slope 0.85 below 200 MPa, slope 0.6 above, weak dependence on rock type, 1978. The constant is taken as 50 MPa, needed for continuity, not 0.5."
  - title: "Fracture (geology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Fracture_(geology)
    license: CC-BY-SA-4.0
    note: "Checked: Griffith's energy argument, Coulomb's law with fluid pressure, existing cracks slip before new faults form, tensile fracture when fluid pressure exceeds the least stress."
  - title: "Hoek–Brown failure criterion"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hoek%E2%80%93Brown_failure_criterion
    license: CC-BY-SA-4.0
    note: "Checked: form of the criterion, 1980 origin, purpose of allowing for joints in a rock mass."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Squeeze a cylinder of granite from its ends and it breaks at a certain load, usually along a slanting plane. Squeeze its sides as well and it bears far more. Pump water into its pores and the extra strength disappears again. These three observations hold the main ideas of rock failure. Shear stress breaks the rock, pressure across the fracture plane resists breaking, and fluid pressure cancels part of that resistance.

One more fact matters in the Earth. The crust is already full of cracks, and sliding on an old crack is easier than making a new one. So the strength of the upper crust is often set by friction, not by the strength of intact rock.

On this page **compression is positive**, as is usual in geology. The [principal stresses](stress-in-the-crust.md) are $\sigma_1 \ge \sigma_2 \ge \sigma_3$, and $p$ is the pressure of the fluid in the pores.

## Shear failure: the Mohr-Coulomb criterion

Coulomb proposed in 1776 that shear resistance has a constant part and a part proportional to the normal stress. Mohr generalised the idea around the end of the 19th century. For an intact rock, failure occurs when on some plane

$$
\tau = c + \mu_i\,\sigma_n',\qquad \sigma_n' = \sigma_n - p .
$$

Here $\tau$ and $\sigma_n$ are the shear and normal stress on the plane, $c$ is the **cohesion** (in $\mathrm{MPa}$) and $\mu_i = \tan\varphi$ is the **coefficient of internal friction**. The difference $\sigma_n'$ is the [effective stress](../../structural-engineering/geotechnical-and-hydraulic-engineering/effective-stress.md).

This is the law used for [the shear strength of soils](../../structural-engineering/geotechnical-and-hydraulic-engineering/soil-shear-strength.md), with a cohesion about a thousand times larger: megapascals instead of kilopascals. That page derives its form in principal stresses:

$$
\sigma_1' = N\sigma_3' + 2c\sqrt N,\qquad N = \left(\sqrt{1 + \mu_i^2} + \mu_i\right)^2 .
$$

Take $c = 20\unit{MPa}$ and $\mu_i = 0.6$, so $\varphi = 31^\circ$ and $N = 3.12$. Without side pressure the rock breaks at $\sigma_1' = 71\unit{MPa}$. With $\sigma_3' = 50\unit{MPa}$ it breaks at $227\unit{MPa}$.

The fracture plane contains the direction of $\sigma_2$ and makes an angle $45^\circ - \varphi/2 = 29.5^\circ$ with $\sigma_1$. It is not at $45^\circ$, where shear stress is greatest, because there the normal stress is larger too. Two such planes exist, one on each side of $\sigma_1$. They explain the typical dips of [faults](faults.md).

## Tensile failure: the Griffith criterion

A straight line describes tension badly. Griffith's idea was that brittle solids contain small cracks, which concentrate stress at their tips and grow when this releases enough energy ([fracture mechanics](../../continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md)). Applied to a solid with cracks in every direction under two-dimensional stress, it gives a curved envelope, quoted here:

$$
\tau^2 = 4T_0\,(\sigma_n' + T_0),
$$

where $T_0$ is the **tensile strength**, counted as a positive number.

To express it in principal stresses, let $s = (\sigma_1' + \sigma_3')/2$ and $t = (\sigma_1' - \sigma_3')/2$ be the centre and radius of [Mohr's circle](../../structural-engineering/strength-of-materials/mohrs-circle.md).

1. Put the envelope into the circle $(\sigma_n' - s)^2 + \tau^2 = t^2$. The result is a quadratic equation in $\sigma_n'$.
2. The curves touch when it has a double root. Its discriminant vanishes if $(2T_0 - s)^2 = s^2 + 4T_0^2 - t^2$, that is, $t^2 = 4T_0s$.
3. The contact is at $\sigma_n' = s - 2T_0$. The curve begins at $-T_0$, so this holds only for $s > T_0$, which is the same as $\sigma_1' + 3\sigma_3' > 0$.

Therefore

$$
(\sigma_1' - \sigma_3')^2 = 8T_0(\sigma_1' + \sigma_3')\quad\text{if } \sigma_1' + 3\sigma_3' > 0,\qquad \sigma_3' = -T_0\quad\text{otherwise.}
$$

In the second case the circle touches the tip of the parabola, and the rock opens on a plane perpendicular to $\sigma_3$. This is a [joint](joints-and-fractures.md), not a fault. It requires $\sigma_1 - \sigma_3 \le 4T_0$: large stress differences lead to shear instead.

**Check.** Setting $\sigma_3' = 0$ gives a compressive strength of $8T_0$. Rocks are indeed much weaker in tension than in compression, but the factor differs from rock to rock, so the criterion is a guide rather than a law.

## Friction on existing fractures

James Byerlee collected laboratory experiments on sliding rock surfaces in 1978. At low pressure the results depend on the rock and its roughness. At high pressure they become nearly independent of rock type:

$$
\tau = 0.85\,\sigma_n'\quad(\sigma_n' < 200\unit{MPa}),\qquad
\tau = 50\unit{MPa} + 0.6\,\sigma_n'\quad(\sigma_n' > 200\unit{MPa}).
$$

Both give $170\unit{MPa}$ at $200\unit{MPa}$. This is **Byerlee's law**. Some clay minerals are an important exception and slide more easily.

For a surface without cohesion and with friction coefficient $\mu$, the principal-stress form reduces to $\sigma_1' \le N\sigma_3'$, for the most favourably oriented plane. With $\mu = 0.6$ and $\sigma_3' = 50\unit{MPa}$, sliding starts at $\sigma_1' = 156\unit{MPa}$, well before the intact rock above breaks at $227\unit{MPa}$. Old faults that are poorly oriented may stay locked while a new one forms.

## Worked example: raising the fluid pressure

At $4\unit{km}$ depth, in rock of density $2700\unit{kg/m^3}$, the vertical stress is $\sigma_1 = 106\unit{MPa}$. Let the least stress be horizontal, $\sigma_3 = 65\unit{MPa}$. The circle has centre $85.5$ and radius $20.5\unit{MPa}$. Water connected to the surface has $p = 39\unit{MPa}$.

- **Existing faults, $\mu = 0.6$.** The circle touches the friction line when $s = t/\sin\varphi = 39.8\unit{MPa}$, so $p = 85.5 - 39.8 = 45.7\unit{MPa}$. An increase of only $6$ to $7\unit{MPa}$ above the natural pressure makes a well-oriented fault slip.
- **Intact rock, $T_0 = 10\unit{MPa}$.** Griffith gives $s = t^2/4T_0 = 10.5\unit{MPa}$, so $p = 75\unit{MPa}$. The fluid pressure must exceed $\sigma_3$ by about the tensile strength.

Fluid shifts the circle but does not change its size, because it reduces all normal stresses equally.

![Left: Mohr circles of the worked example for fluid pressures of 0 (A), 46 (B) and 75 MPa (C). Rising pressure moves the circle to the left until it touches first the friction line for a coefficient of 0.6, then the Griffith curve for a tensile strength of 10 MPa. Right: stress difference at which favourably oriented normal faults slide, for dry rock, for water at hydrostatic pressure, and for a fluid pressure of 0.8 times the weight of the rock](../../../figures/geology/structural-geology/mohr-failure-and-pore-pressure.svg)

**How strong is the crust?** Let $\lambda = p/\sigma_v$ be the ratio of fluid pressure to vertical stress. In extension $\sigma_1 = \sigma_v$, and friction limits the stress difference to

$$
\sigma_1 - \sigma_3 = \sigma_v(1 - \lambda)\left(1 - \frac1N\right).
$$

At $10\unit{km}$, $\sigma_v = 265\unit{MPa}$. With $\mu = 0.6$ the limit is $180\unit{MPa}$ for dry rock, $113\unit{MPa}$ for hydrostatic water ($\lambda = 0.37$) and $36\unit{MPa}$ for $\lambda = 0.8$. A coefficient of $0.85$ would raise each value by about $16\%$. As $\lambda \to 1$ the frictional strength vanishes. Strength therefore increases linearly with depth until rocks are hot enough to [flow](brittle-and-ductile-deformation.md).

## Evidence, limits and common mistakes

In the laboratory, jacketed cylinders are loaded under controlled side and pore pressure, and each failure gives one circle. The envelope is the curve that touches them all.

- **"Failure happens where shear stress is greatest."** Pressure matters too, so the plane lies closer to $\sigma_1$ than $45^\circ$.
- **Confusing $\mu_i$ with $\mu$.** Internal friction is the slope of an envelope for intact rock. Sliding friction is measured on a surface that already exists.
- **"Water lubricates faults."** The main effect here is mechanical: pressure carries part of the load.
- **Forgetting scale.** A cliff is weaker than a hand specimen because it contains joints. The empirical **Hoek-Brown criterion** (1980), $\sigma_1' = \sigma_3' + \sqrt{A\sigma_3' + B^2}$ with material constants $A$ and $B$, was built to allow for this. It is used in mining and tunnelling.
- **Ignored factors.** These criteria leave out $\sigma_2$, time and temperature. In a real reservoir, injection also changes the total stresses.

## Connections

The page turns the state of stress in [stress in the crust](stress-in-the-crust.md) into a prediction. Opening failure leads to [joints and veins](joints-and-fractures.md), shear failure to [faults](faults.md) and [earthquakes](../../geophysics/solid-earth/earthquake-seismology.md). The same balance controls [mass wasting](../geomorphology/mass-wasting.md), where rain raises $p$ within a slope.
