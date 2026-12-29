---
id: structural-engineering/structural-analysis/prestressed-concrete
title: "Prestressed concrete"
summary: "Compressing concrete in advance with tendons so that service loads do not crack it, and the losses of prestress."
prerequisites: [structural-engineering/structural-analysis/reinforced-concrete-beams]
tags: [prestressed-concrete, tendons, bending, creep, load-balancing]
aliases: [calcestruzzo armato precompresso, cemento armato precompresso, precompressione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Prestressed concrete"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Prestressed_concrete
    license: CC-BY-SA-4.0
    note: "Checked in words: purpose of prestressing, pre-tensioning and post-tensioning, bonded and unbonded tendons. The losses and the numbers were not checked there."
---

Pick up a row of books by pressing the two end books together. The row spans the gap between your hands like a beam, although nothing glues the books to each other. The squeeze keeps every joint closed. If you press below mid-height the row is better still, because its own weight tends to open the joints at the bottom. **Prestressed concrete** uses the same trick. Before the loads arrive, stretched steel **tendons** squeeze the concrete, above all on the side where the loads will later pull. The loads must first use up this compression before any tension appears, so in service the concrete can stay free of cracks.

This is a different idea from ordinary [reinforced concrete](reinforced-concrete-beams.md), where the steel waits passively until the concrete has cracked.

## Two ways to apply it

**Pre-tensioning.** The tendons are stretched between fixed blocks, and concrete is cast around them. When it has hardened, the tendons are released. They try to shorten, and bond transfers their force to the concrete. This suits repeated elements made in a factory.

**Post-tensioning.** The concrete is cast with empty ducts. After it hardens, tendons in the ducts are stretched by jacks that push against the ends of the beam, and are then locked with anchorages. The ducts can be curved. Filling them with grout gives *bonded* tendons; leaving greased tendons free to slide in a sheath gives *unbonded* ones.

## Stresses in a prestressed section

Consider a section of area $A$ (in $\mathrm{m^2}$), symmetric about mid-height, with elastic section modulus $S$ (in $\mathrm{m^3}$). The tendon pulls with force $P$ (in $\mathrm{N}$) at a distance $e$ below the centroid, the **eccentricity**. While the concrete is uncracked it is nearly elastic, and the formulas for [stresses in beams](../strength-of-materials/stresses-in-beams.md) apply. Tension is positive.

The tendon pushes on the concrete with a force $P$ at depth $e$. Move this force to the centroid: it becomes an axial compression $P$ plus a moment $Pe$ that bends the beam *upwards*, opposite to a sagging moment $M$ from the loads. Adding the three contributions at the top and bottom faces,

$$
\sigma_\text{top} = -\frac PA + \frac{Pe}{S} - \frac MS, \qquad
\sigma_\text{bot} = -\frac PA - \frac{Pe}{S} + \frac MS .
$$

No tension at the bottom means $\sigma_\text{bot} \le 0$, that is

$$
P \ge \frac{M/S}{1/A + e/S} .
$$

The eccentricity helps greatly. For a rectangle of height $h$, $S/A = h/6$, so with $e = h/4$ the denominator is $2.5$ times $1/A$: the required force is $40\%$ of that for a centred tendon.

![Top: a post-tensioned beam with a parabolic tendon, vertical scale enlarged. The curved tendon pushes the concrete upwards. Bottom: midspan stresses in the worked example, tension hatched and to the right, compression shaded and to the left. Compression from the tendon and its eccentricity cancels the tension from the loads at the bottom face.](../../../figures/structural-engineering/structural-analysis/prestressed-beam-stresses.svg)

## The tendon as an upward load

A curved tendon can be seen in another way. A stretched cable that changes direction presses sideways on whatever bends it. For a shallow parabola with eccentricity $e(x) = 4e\,x(L-x)/L^2$, zero at the ends and $e$ at midspan, the moment due to the tendon is $-P\,e(x)$. A uniform upward load $w_b$ on a simply supported span gives the moment $-w_b\,x(L-x)/2$. The two are the same function if

$$
w_b = \frac{8Pe}{L^2} .
$$

So the tendon acts like a uniform upward load plus the axial compression. This is **load balancing**. If $w_b$ equals the permanent load, the beam under that load is in pure axial compression and hardly bends. It also explains why tendons are often curved: near the supports of a simple span $M$ is small, and a low tendon there would put the top face into tension.

## Worked example

A post-tensioned beam spans $L = 12\unit{m}$. Its section is $300\times600\unit{mm}$, so $A = 0.18\unit{m^2}$ and $S = 0.018\unit{m^3}$, ignoring the small effect of duct and tendon. The tendon is a parabola with $e = 150\unit{mm}$ at midspan. The beam weighs $4.5\unit{kN/m}$ and carries another $12\unit{kN/m}$. The midspan moments are $wL^2/8 = 81$ and $216\unit{kN\,m}$, in total $297\unit{kN\,m}$.

**Force needed.** The loads give $M/S = 16.5\unit{MPa}$, and

$$
P \ge \frac{16.5\times10^3\unit{kN/m^2}}{1/0.18 + 0.15/0.018} = 1188\unit{kN} .
$$

**At transfer.** Choose $P_0 = 1400\unit{kN}$ at midspan, to allow for losses. Just after stressing, only the weight acts, with $M/S = 4.5\unit{MPa}$:

$$
\sigma_\text{top} = -7.8 + 11.7 - 4.5 = -0.6\unit{MPa}, \qquad \sigma_\text{bot} = -7.8 - 11.7 + 4.5 = -14.9\unit{MPa}
$$

(rounded after adding). Both faces are compressed. This stage must be checked: the force is at its largest, the load at its smallest, and the concrete is young.

**In service.** After the losses computed below, $P = 1194\unit{kN}$. Then $P/A = 6.6\unit{MPa}$ and $Pe/S = 9.9\unit{MPa}$, so

$$
\sigma_\text{top} = -13.2\unit{MPa}, \qquad \sigma_\text{bot} = -0.1\unit{MPa} .
$$

The beam is entirely in compression under full load. With a tensile strength of $2.9\unit{MPa}$, the same section without prestress would crack at $2.9\times10^3\times0.018 = 52\unit{kN\,m}$, less than the moment of its own weight. With prestress it cracks at about $351\unit{kN\,m}$.

**Balanced load.** $w_b = 8\times1194\times0.15/12^2 = 9.9\unit{kN/m}$, about $60\%$ of the total load of $16.5\unit{kN/m}$.

## Losses of prestress

The tendon keeps its force only as long as it stays stretched, and several effects shorten it or relax it.

- **Friction** along a curved duct, during stressing. A tendon turning through a small angle $\dd\theta$ presses on the duct with $P\,\dd\theta$, so friction with coefficient $\mu$ takes away $\mu P\,\dd\theta$. Hence $P = P_\text{jack}\,\mathrm{e}^{-\mu\theta}$. Accidental waviness of the duct adds to $\theta$.
- **Anchorage slip**, a few millimetres as the wedges grip.
- **Elastic shortening** of the concrete, which slackens pre-tensioned tendons, and those already anchored when others are stressed.
- **Shrinkage** of concrete as it dries, over months and years.
- **Creep**, the slow extra shortening of concrete under sustained stress.
- **Relaxation**, the slow fall of stress in steel held at constant length.

The last three depend on time. Estimate them for the example, starting from $P_0 = 1400\unit{kN}$ after anchoring. The tendon has area $1050\unit{mm^2}$, so its stress is $1333\unit{MPa}$. Its modulus is $195\unit{GPa}$, and that of concrete $34\unit{GPa}$. The assumed long-term data are a shrinkage strain of $3.0\times10^{-4}$, a creep coefficient of $1.5$ (creep strain divided by elastic strain) and a relaxation of $3\%$.

At the level of the tendon the sustained concrete stress has size $11.4\unit{MPa}$, from $P_0$, its moment and the beam's weight. The losses of steel stress are

$$
\begin{aligned}
\text{shrinkage:}\quad & 3.0\times10^{-4}\times195\,000 = 59\unit{MPa}, \\
\text{creep:}\quad & 1.5\times\frac{11.4}{34\,000}\times195\,000 = 98\unit{MPa}, \\
\text{relaxation:}\quad & 0.03\times1333 = 40\unit{MPa} .
\end{aligned}
$$

The total is $196\unit{MPa}$, or $14.7\%$, which leaves $1194\unit{kN}$. This simple sum overestimates slightly, because the stress that drives creep and relaxation falls as the losses occur.

**Why strong steel is essential.** Shrinkage and creep shorten the tendon by a fixed strain, whatever its strength. Here they cost $156\unit{MPa}$. A mild steel bar stretched to $250\unit{MPa}$ would lose more than $60\%$ of its force under the same strains. High-strength steel, stretched to $0.7\%$, loses a modest fraction.

## Checks, mistakes and limits

**Dimensions.** $P/A$ and $Pe/S$ are both $\mathrm{N/m^2}$. In $8Pe/L^2$ the units are $\mathrm{N\,m/m^2 = N/m}$.

**Limiting case.** For $P = 0$ the formulas reduce to $\pm M/S$, the ordinary beam.

Mistakes to avoid:

- **Checking only full load.** Too much prestress can crack the *top* of an unloaded beam. A straight tendon at $e = 150\unit{mm}$ would give $+3.9\unit{MPa}$ at the top near the supports at transfer.
- **Thinking that prestress adds much bending strength.** It delays cracking. At failure the section works like a reinforced one, and the capacity depends mainly on the strength of the steel and its lever arm.
- **Forgetting the losses**, or counting them as an advantage. The larger force governs at transfer, the smaller one in service.

The formulas hold for uncracked, statically determinate beams. In continuous beams the tendon also changes the support reactions, and this adds moments of its own ([statically indeterminate structures](statically-indeterminate-structures.md)). Stretched tendons store much elastic energy and corrosion can break them, so anchorages and grouting deserve great care. The gain is a stiffer, lighter beam, and this is why prestressing is common in the concrete girders of [bridges](bridges.md).
