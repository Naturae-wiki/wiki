---
id: geology/structural-geology/stress-in-the-crust
title: Stress in the crust
summary: The state of stress inside the Earth's crust, from the weight of overlying rock and tectonic forces, described by principal stresses and the Mohr circle, with the effect of pore fluid pressure and the ways in-situ stress is measured.
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/stress-tensor, structural-engineering/strength-of-materials/mohrs-circle]
tags: [geology, structural-geology, geomechanics]
aliases: [stato di sforzo nella crosta, sforzo litostatico, pressione dei pori]
references:
  - title: "Earth's Crust"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59826/index.cnxml
    license: CC-BY-4.0
    note: Checked that crustal rocks have densities of about 3 g/cm3 and that mantle density rises with depth under the weight of overlying rock.
  - title: "Stress (mechanics)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Stress_(mechanics)
    license: CC-BY-SA-4.0
    note: Checked the principal stresses as eigenvalues with no shear on their planes, isotropic stress as pressure, and the Mohr circle as the transformation of the stress tensor.
  - title: "A new True Triaxial Apparatus with pore fluid system for rock deformation under representative crustal stress conditions"
    author: "Stanton-Yonge, Mitchell, Meredith et al."
    url: https://arxiv.org/abs/2503.16725
    license: CC-BY-4.0
    note: Checked the naming of crustal principal stresses as sigma1 > sigma2 > sigma3, the compression-positive convention of rock mechanics and that pore fluid lowers the effective stress.
  - title: "Overburden pressure"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Overburden_pressure
    license: CC-BY-SA-4.0
    note: "Checked: weight integral for the vertical stress, about 27 MPa/km in the crust, ratio nu/(1-nu) for blocked sideways strain, measured range of K, overpressure in sealed layers."
  - title: "Effective stress"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Effective_stress
    license: CC-BY-SA-4.0
    note: "Checked: effective stress as total normal stress minus pore pressure, and frictional strength falling as pore pressure rises."
  - title: "Pore water pressure"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pore_water_pressure
    license: CC-BY-SA-4.0
    note: "Checked: pore pressure in aquifers is generally close to hydrostatic."
  - title: "Fracking"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fracking
    license: CC-BY-SA-4.0
    note: "Checked: hydraulic fractures open across the least principal stress, so those in boreholes show the orientation of the stresses."
  - title: "Focal mechanism"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Focal_mechanism
    license: CC-BY-SA-4.0
    note: "Checked: focal mechanisms give the fault plane, up to a choice of two, the slip direction and the associated compression axes."
  - title: "Stress concentration"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Stress_concentration
    license: CC-BY-SA-4.0
    note: "Checked: factor 3 at the wall of a circular hole under stress along one axis, used here for borehole breakouts."
  - title: "Exfoliation joint"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Exfoliation_joint
    license: CC-BY-SA-4.0
    note: "Checked: erosion relieves the vertical stress while horizontal stresses can remain in the confined rock."
  - title: "Anderson's theory of faulting"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Anderson%27s_theory_of_faulting
    license: CC-BY-SA-4.0
    note: "Checked: the ground as a plane without shear, one vertical principal stress, and the three regimes set by which stress is vertical."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Every piece of rock underground carries the weight of the rock above it, and many are also squeezed or stretched by the slow motion of tectonic plates. The result is a state of stress that varies from place to place and with depth, and that decides whether faults slip, which way fractures open, whether a tunnel wall spalls and how a borehole should be drilled. Geologists describe it with the same [stress tensor](../../continuum-mechanics/stress-and-constitutive-laws/stress-tensor.md) used for steel beams, but with two habits of their own: compressive stress is counted as positive, because almost all stresses in the crust are compressive, and the fluid in the pores of the rock is treated as a separate pressure that pushes back against the grains.

## Principal stresses in the Earth

At any point the stress state is fully described by three principal stresses acting on three mutually perpendicular planes on which there is no shear. In geology they are named by size: $\sigma_1 \ge \sigma_2 \ge \sigma_3$, with $\sigma_1$ the most compressive. Their directions are the principal axes.

The Earth's surface simplifies matters. Air exerts almost no shear on the ground, so the surface is a principal plane, and where the ground is level one principal axis is vertical. Near the surface, and in many regions to considerable depths, the stress field is therefore described by one vertical stress $\sigma_v$ and two horizontal ones, the larger $\sigma_H$ and the smaller $\sigma_h$. Which of the three is $\sigma_1$ depends on the tectonic setting. Where $\sigma_v$ is the largest the crust is being extended; where it is the smallest the crust is being shortened; and where it is intermediate the crust is typically shortened along one horizontal direction and stretched along the other. This ordering is the basis of Anderson's classification of [faults](faults.md).

## The vertical stress from the overburden

Consider a column of rock of unit horizontal area reaching from the surface down to depth $z$. If the column is in equilibrium and the shear on its sides is negligible, the vertical stress at its base supports its weight:

$$
\sigma_v(z) = \int_0^z \rho(z')\,g\,\dd z' ,
$$

which for a constant density reduces to $\sigma_v = \rho g z$. This is the *lithostatic* or *overburden* stress. The units check: $\mathrm{kg\,m^{-3}} \times \mathrm{m\,s^{-2}} \times \mathrm{m} = \mathrm{N\,m^{-2}} = \mathrm{Pa}$. Crustal rocks have densities of roughly $3000\unit{kg/m^3}$; taking a slightly lower value of $2700\unit{kg/m^3}$ for illustration, as befits lighter sedimentary and granitic rocks near the surface, the gradient is $\rho g \approx 26.5\unit{MPa}$ per kilometre. Densities increase downwards, because deeper rocks are compressed and richer in dense minerals, so the integral form matters at great depth.

If all three principal stresses equalled $\sigma_v$, the state would be *lithostatic* in the strict sense, like the pressure in a still fluid. Rocks have strength, so they can sustain differences between the principal stresses, and the horizontal stresses depart from $\sigma_v$.

## Horizontal stress and tectonic stress

What sets the horizontal stresses? A simple reference case is a layer of elastic rock that is loaded by its overburden but not allowed to expand sideways, because it is hemmed in by the rock around it. With Young's modulus $E$ and Poisson's ratio $\nu$, the horizontal strain is

$$
\varepsilon_h = \frac{1}{E}\left[\sigma_h - \nu(\sigma_h + \sigma_v)\right] ,
$$

using the fact that both horizontal stresses are equal by symmetry. Setting $\varepsilon_h = 0$ and solving gives

$$
\sigma_h = \frac{\nu}{1-\nu}\,\sigma_v .
$$

For $\nu = 0.25$ the horizontal stress is a third of the vertical. This *uniaxial strain* model is a useful baseline, not a law: measured horizontal stresses are often larger, above all at shallow depth, where they can exceed the vertical stress by a wide margin. Compiled measurements of the ratio $K$ of the mean horizontal stress to $\sigma_v$ fall roughly between $100/z + 0.3$ and $1500/z + 0.5$, with $z$ in metres: from $0.5$ to $3.5$ at $500\unit{m}$, but from $0.33$ to $1.0$ at $3\unit{km}$. The difference between the actual stress and this reference state is loosely called *tectonic stress*. It comes from forces at plate boundaries, such as the push from mid-ocean ridges and the pull of sinking slabs, from the bending of the lithosphere under loads, from changes in temperature and from erosion, which removes overburden faster than the horizontal stresses can relax.

## Pore pressure and effective stress

Most crustal rocks contain fluid, usually water, in pores and fractures. If the pores connect up to the surface, the fluid pressure follows a hydrostatic gradient $p = \rho_w g z$, about $9.8\unit{MPa}$ per kilometre for water. The fluid pushes outward on the grains equally in all directions, so it carries part of the load. What controls deformation and failure of the rock skeleton is the **effective stress**

$$
\sigma'_{ij} = \sigma_{ij} - p\,\delta_{ij} ,
$$

so each principal stress is reduced by $p$ while the shear stresses are unchanged. On the Mohr diagram this moves the whole circle to the left by $p$ without changing its size. Because frictional sliding on a plane depends on the ratio of shear stress to normal stress across it, high pore pressure brings a rock closer to failure without any change in the tectonic forces. Where fluid is trapped beneath impermeable layers, pore pressure can exceed hydrostatic and approach the lithostatic value, a condition called *overpressure* that drillers must anticipate.

## A worked example at three kilometres

Take a point at $z = 3.00\unit{km}$ in rock of density $2700\unit{kg/m^3}$ with $g = 9.81\unit{m/s^2}$. The vertical stress is

$$
\sigma_v = 2700 \times 9.81 \times 3000 = 7.95\times10^{7}\unit{Pa} = 79.5\unit{MPa} .
$$

Suppose, for illustration, that this is an extensional setting with $\sigma_1 = \sigma_v = 79.5\unit{MPa}$ and $\sigma_3 = 45.0\unit{MPa}$ horizontal. Consider a plane whose normal makes $\theta = 60°$ with $\sigma_1$, which means the plane itself dips at $60°$. The [Mohr circle](../../structural-engineering/strength-of-materials/mohrs-circle.md) has centre $C = (\sigma_1+\sigma_3)/2 = 62.2\unit{MPa}$ and radius $R = (\sigma_1 - \sigma_3)/2 = 17.2\unit{MPa}$. The stresses on the plane are

$$
\sigma_n = C + R\cos 2\theta = 62.2 - 0.5 \times 17.2 = 53.6\unit{MPa}, \qquad \tau = R\sin 2\theta = 0.866\times 17.2 = 14.9\unit{MPa}.
$$

With a hydrostatic pore pressure $p = 1000 \times 9.81 \times 3000\unit{Pa} = 29.4\unit{MPa}$, the effective normal stress drops to $53.6 - 29.4 = 24.2\unit{MPa}$ while the shear stress stays at $14.9\unit{MPa}$. The ratio $\tau/\sigma_n$ rises from $0.28$ on total stress to $0.62$ on effective stress, more than twice as large. Many rock surfaces slide at a ratio of about $0.6$ to $0.85$, as explained under [rock failure and friction](rock-failure-criteria.md), so a plane that looks safe on total stress is in fact close to slipping. The uniaxial strain model with $\nu = 0.25$, applied to effective stresses, would predict $\sigma_h = p + (\sigma_v - p)/3 = 46.1\unit{MPa}$, close to the value assumed here.

![Mohr circles for the worked example at three kilometres depth: the solid circle uses total stresses between 45.0 and 79.5 MPa; the dashed circle is the same circle moved 29.4 MPa to the left by the pore pressure, so the plane whose normal is 60 degrees from the greatest stress keeps its shear stress of 14.9 MPa but its normal stress falls from 53.6 to 24.2 MPa.](../../../figures/geology/structural-geology/mohr-circle-pore-pressure.svg)

## Measuring stress in place

Stress cannot be seen, so it is inferred from how rock responds when it is disturbed. In **hydraulic fracturing** tests a sealed section of borehole is pressurised with fluid until the rock cracks. The crack opens against the least principal stress, so the pressure that just holds it open after pumping stops, the shut-in pressure, gives an estimate of $\sigma_3$, and the plane of the crack shows its direction. In **overcoring** a small strain gauge is cemented in a short borehole and then a larger core is drilled around it; freed from the surrounding stress, the core expands elastically, and the measured strains give the stress through the elastic constants. **Borehole breakouts** are elongations of a borehole's cross-section where the wall has spalled, because a round hole concentrates stress. In a vertical, elastic hole the squeeze along the wall, before the fluid pressure in the hole is subtracted, is $3\sigma_H - \sigma_h$ at the two points in the direction of $\sigma_h$ and only $3\sigma_h - \sigma_H$ at the points in the direction of $\sigma_H$. The wall therefore fails first in the direction of $\sigma_h$, and an image of the hole gives both directions. **Earthquake focal mechanisms** record the slip direction on faults at depth and constrain the orientations of the principal stresses there. One mechanism gives only a rough direction, because an old fault can slip even when it is not ideally oriented, so many earthquakes are combined.

## Pitfalls and limits

Sign conventions cause the most confusion: engineering texts usually take tension as positive and geology texts compression, so formulas copied across must be checked. Lithostatic stress is not the same as stress in general: the overburden fixes only $\sigma_v$, and the horizontal stresses can be smaller or larger. Effective stress applies only where pores are connected and fluid can carry load; in a dense crystalline rock with isolated pores, the full pore-pressure correction may overstate the effect. And the elastic uniaxial strain formula ignores tectonic forces, creep and the stress history of the rock, so it should be treated as a reference, not a prediction.

## Connections

This page applies the stress tensor and the Mohr circle to rocks, describing directions in the language of [strike, dip and plunge](orientation-of-planes-and-lines.md). The next pages ask when rock gives way under these stresses: [rock failure and friction](rock-failure-criteria.md) introduces the Mohr-Coulomb criterion and rock friction, [brittle and ductile deformation](brittle-and-ductile-deformation.md) covers how temperature and strain rate change the response, and [faults and Anderson's theory](faults.md) shows how the ordering of $\sigma_v$, $\sigma_H$ and $\sigma_h$ selects normal, thrust or strike-slip faults.
