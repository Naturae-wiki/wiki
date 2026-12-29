---
id: structural-engineering/strength-of-materials/thin-walled-pressure-vessels
title: "Thin-walled pressure vessels"
summary: "Hoop and longitudinal stress in cylinders and spheres, and how to choose the wall thickness."
prerequisites: [structural-engineering/strength-of-materials/mohrs-circle, fluid-dynamics/fluid-statics/pressure]
tags: [pressure-vessels, hoop-stress, membrane-stress, plane-stress]
aliases: ["recipienti in pressione a parete sottile", "formula di Mariotte", "tubi sottili in pressione"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Cylinder stress"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cylinder_stress
    license: CC-BY-SA-4.0
    note: "Read for the thin-wall condition (wall at most about one tenth of the radius) and axial stress usually below hoop stress. Formulas were derived here, not checked there."
---

A gas cylinder, a water pipe and an inflated balloon hold their contents in the same way: the pressure pushes the wall outwards, and the wall answers by stretching like a tight skin. If the wall is thin compared with the radius, the tension is almost uniform through the thickness, and it follows from equilibrium alone. Cut the vessel in two in imagination. The pressure tries to separate the halves, and the tension in the cut wall holds them together. Balancing the two forces gives the stress, with no need to know the material.

## Setting and assumptions

A closed vessel has internal radius $r$ and wall thickness $t$ (both in $\mathrm{m}$, or both in $\mathrm{mm}$). The symbol $p$ is the **gauge** [pressure](../../fluid-dynamics/fluid-statics/pressure.md), that is the internal pressure minus the external one, in $\mathrm{Pa}$ or $\mathrm{MPa}$. Stresses are positive in tension. We assume that

- the wall is thin, usually taken as $r/t \ge 10$;
- $p$ is uniform, and the weight of the contents is negligible;
- we look far from ends, nozzles and supports, where the wall also bends.

In a cylinder two stresses act along the wall. The **hoop stress** $\sigma_h$ acts around the circumference, and the **longitudinal stress** $\sigma_\ell$ acts parallel to the axis. By symmetry there is no shear on lengthwise and crosswise cuts, so these are principal stresses.

## Hoop stress in a cylinder

Take a slice of the cylinder of length $\Delta x$ along the axis, and cut it in half with a plane through the axis. Consider one half together with the fluid inside it.

The fluid beyond the cut pushes on the flat rectangle of width $2r$ and length $\Delta x$, with force $p\,(2r\,\Delta x)$. The wall is cut in two places, each of area $t\,\Delta x$, and each pulls back with force $\sigma_h\,t\,\Delta x$. Equilibrium requires

$$
2\,\sigma_h\,t\,\Delta x = p\,(2r\,\Delta x)
\qquad\Longrightarrow\qquad
\sigma_h = \frac{pr}{t} .
$$

Including the fluid in the free body avoids an integral, but the integral gives the same result. On a strip of wall at angle $\theta$ from the cut, the pressure force is $p\,r\,\dd\theta\,\Delta x$, and its component normal to the cut is found by multiplying by $\sin\theta$:

$$
\int_0^\pi p\,r\,\Delta x\,\sin\theta\,\dd\theta = 2pr\,\Delta x .
$$

What counts is the projected area, not the curved one.

![Free bodies used in the derivations, with the wall drawn thicker than a thin wall for clarity. Left: half a slice of the cylinder, seen along the axis; the pressure on the flat cut is balanced by two wall forces. Right: one end of the vessel, seen from the side; the pressure on a disc of radius $r$ is balanced by the stress on the whole ring of wall.](../../../figures/structural-engineering/strength-of-materials/pressure-vessel-free-bodies.svg)

## Longitudinal stress, and the sphere

Now cut the cylinder with a plane perpendicular to the axis and keep one closed end. The pressure acts on a disc of area $\pi r^2$. The wall is cut along a ring whose area, for $t \ll r$, is $2\pi rt$. Hence

$$
\sigma_\ell\,(2\pi r t) = p\,\pi r^2
\qquad\Longrightarrow\qquad
\sigma_\ell = \frac{pr}{2t} = \frac{\sigma_h}{2} .
$$

The shape of the end does not matter, because its projected area is the same disc. The result needs the ends to be carried by the wall. In a pipe that is free to slide between fixed ends, the supports take the end force and $\sigma_\ell$ is close to zero.

A **sphere** cut through its centre gives exactly the same balance, and by symmetry every direction in the wall is equivalent:

$$
\sigma_\text{sphere} = \frac{pr}{2t} .
$$

At the same pressure, radius and thickness, the sphere carries half the largest stress of the cylinder.

In all three formulas $r/t$ is a pure number, so stress and pressure have the same units. The thin wall works as an amplifier: with $r/t = 75$, a pressure of $1.2\unit{MPa}$ becomes a hoop stress of $90\unit{MPa}$. In the limit $t \to 0$ the stress grows without bound, as expected of a wall that has less and less material.

The third normal stress, through the thickness, goes from $-p$ at the inner face to $0$ at the outer one. It is smaller than $\sigma_h$ by a factor of at least $r/t$, which is why the wall can be treated as being in plane stress.

## Shear and choice of thickness

On [Mohr's circle](mohrs-circle.md) the in-plane principal stresses $\sigma_h$ and $\sigma_h/2$ give a maximum in-plane shear of $\sigma_h/4$. The third principal stress is about zero, so a larger shear acts on planes inclined at $45^\circ$ through the thickness:

$$
\tau_\text{max} = \frac{\sigma_h - 0}{2} = \frac{pr}{2t} .
$$

The [yield criteria](yield-criteria.md) follow. Tresca compares $2\tau_\text{max} = \sigma_h$ with the yield strength $\sigma_y$. Von Mises uses

$$
\sigma_\text{vM} = \sqrt{\sigma_h^2 - \sigma_h\sigma_\ell + \sigma_\ell^2} = \frac{\sqrt3}{2}\,\sigma_h \approx 0.866\,\sigma_h ,
$$

which is slightly less severe. With the simpler Tresca condition and a safety factor $n$, the allowable stress is $\sigma_\text{all} = \sigma_y/n$. A welded seam may be weaker than the plate, which is described by a joint efficiency $\eta \le 1$. The required thickness of a cylinder is then

$$
t \ge \frac{pr}{\eta\,\sigma_\text{all}} + t_\text{c} ,
$$

where $t_\text{c}$ is an allowance for metal lost to corrosion. Codes for pressure vessels use refined versions of this formula with their own factors.

## Worked example

A compressed-air tank is a steel cylinder with $r = 300\unit{mm}$ and gauge pressure $p = 1.2\unit{MPa}$ ($12\unit{bar}$). The steel has $\sigma_y = 235\unit{MPa}$. Take, as example values, $n = 1.5$, $\eta = 0.85$ and $t_\text{c} = 1\unit{mm}$.

1. **Allowable stress:** $\sigma_\text{all} = 235/1.5 = 156.7\unit{MPa}$.
2. **Thickness:** $1.2 \times 300/(0.85 \times 156.7) = 2.70\unit{mm}$. Adding the allowance gives $3.70\unit{mm}$, so choose $t = 4\unit{mm}$.
3. **Thin wall?** $r/t = 75$, so the theory applies.
4. **Stresses when new:** $\sigma_h = 1.2 \times 300/4 = 90\unit{MPa}$, $\sigma_\ell = 45\unit{MPa}$ and $\sigma_\text{vM} = 77.9\unit{MPa}$. After losing $1\unit{mm}$ of wall, $\sigma_h$ rises to $120\unit{MPa}$.
5. **Force on each end:** $p\,\pi r^2 = 339\unit{kN}$, roughly the weight of $35$ tonnes.

The wall also grows. With $E = 210\unit{GPa}$ and Poisson's ratio $\nu = 0.3$, [Hooke's law](../../continuum-mechanics/stress-and-constitutive-laws/linear-elasticity-and-hookes-law.md) in two dimensions gives the hoop strain $(\sigma_h - \nu\sigma_\ell)/E = 3.64\times10^{-4}$, so the radius increases by $0.109\unit{mm}$. A hemispherical end of the same thickness would grow by only $0.045\unit{mm}$. The two parts must stay joined, so the wall bends near the junction. This local bending is absent from the formulas above.

## Accuracy, mistakes and limits

The exact elastic solution for a cylinder (Lamé's) has its largest hoop stress at the inner face, $p(r_o^2 + r^2)/(r_o^2 - r^2)$, with outer radius $r_o = r + t$. Compared with it, $pr/t$ is too low by $5.0\%$ at $r/t = 10$, by $1.0\%$ at $r/t = 50$ and by $9.8\%$ at $r/t = 5$. The error is on the unsafe side, but small for thin walls.

- **Swapping the two stresses.** The *hoop* stress is the larger one, and it acts across a *lengthwise* cut. A long tube at excessive pressure therefore tends to split along its length.
- **Using the diameter for the radius,** which doubles the stress. In terms of the diameter $D$, $\sigma_h = pD/(2t)$.
- **Using absolute pressure.** Atmospheric pressure acts on the outside too, and only the difference loads the wall.
- **Forgetting the out-of-plane shear.** The in-plane circle gives half the true $\tau_\text{max}$.
- **Only reversing the sign for external pressure.** The formulas give a compressive stress correctly, but a thin wall under external pressure can collapse by buckling, as in [columns](column-buckling.md), at a far lower pressure than the one that causes yield.

Openings and nozzles raise the stress locally, as explained in [stress concentrations](stress-concentrations.md). Repeated filling and emptying can cause [fatigue](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md), and a crack may grow until [fracture mechanics](../../continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md) decides whether the vessel leaks or breaks.
