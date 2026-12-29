---
id: geology/metamorphism/metamorphic-textures-and-foliation
title: "Metamorphic textures and foliation"
summary: "Recrystallisation, slaty cleavage, schistosity and gneissic banding, and how directed stress aligns minerals."
prerequisites: [geology/metamorphism/types-of-metamorphism]
tags: [metamorphism, foliation, slaty-cleavage, schistosity, recrystallisation]
aliases: ["foliazione", "scistosità", "strutture delle rocce metamorfiche"]
references:
  - title: "Foliation (geology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Foliation_(geology)
    license: CC-BY-SA-4.0
    note: "Checked: definition, slate to gneiss sequence, orientation relative to compression, deflection around rigid bodies, what to record in the field."
  - title: "Cleavage (geology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Cleavage_(geology)
    license: CC-BY-SA-4.0
    note: "Checked: continuous and spaced cleavage, 0.01 mm limit, microlithons, crenulation, the four mechanisms, static recrystallisation to hornfels, axial-planar fans."
  - title: "Schist"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Schist
    license: CC-BY-SA-4.0
    note: "Checked: grain size 0.25 to 2 mm, splitting thickness, share of aligned grains, porphyroblasts, loss of micas towards gneiss."
  - title: "Gneiss"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Gneiss
    license: CC-BY-SA-4.0
    note: "Checked: layering over 5 mm, weak splitting, light and dark bands, origins of banding, augen gneiss."
  - title: "Metamorphism"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Metamorphism
    license: CC-BY-SA-4.0
    note: "Checked: recrystallisation above about half the melting temperature, foam texture, surface energy, mylonite."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A roofing slate splits into thin, flat sheets. The mud from which it formed also had layers, yet the slate often splits *across* those layers, along planes that have nothing to do with how the mud settled. The new planes were made inside the solid rock. While it was being squeezed, millions of microscopic flakes of mica and clay turned, dissolved and regrew until most of them lay flat against the squeezing. A pack of cards dropped in a heap and then pressed between two boards gives the idea.

The size, shape and arrangement of the grains is the **texture** of a rock. In [metamorphic rocks](types-of-metamorphism.md) it records two things: how much the crystals grew, and how the rock was deformed.

## Recrystallisation: new grains from old

**Recrystallisation** changes the size and shape of grains without changing the mineral. Fine calcite in limestone becomes the coarse calcite of marble. As a rule of thumb it starts above about half the melting temperature of the mineral, in kelvin. Two forces drive it.

- **Surface energy.** Atoms at a grain boundary are less well bonded than those inside, so boundaries cost energy. Larger grains mean less boundary, and if the rock is left hot and undisturbed the grains coarsen. They tend towards polygons that meet three at a time, called *foam texture*.
- **Strain energy.** Bent and defective crystals store energy. During deformation they are replaced by new, undistorted, often smaller grains. In a strongly sheared zone this *dynamic* recrystallisation makes a fine-grained **mylonite**.

So metamorphism often coarsens a rock, but not always. Some minerals also grow into crystals much larger than their neighbours, called **porphyroblasts**. Garnet and staurolite are common examples.

## Foliation and its varieties

A **foliation** is a planar fabric that runs through the whole volume of a rock, not just along a few cracks. With rising temperature a mudstone passes through a series of foliated rocks:

| Rock | What you see | Foliation |
|---|---|---|
| slate | grains too small to see, dull flat sheets | slaty cleavage |
| phyllite | still fine-grained, silky sheen | aligned small micas |
| schist | grains of about $0.25$ to $2\unit{mm}$, splits into flakes or slabs less than $5$ to $10\unit{mm}$ thick | schistosity |
| gneiss | coarse, light and dark layers thicker than $5\unit{mm}$, splits poorly | gneissic banding |

**Slaty cleavage** is so closely spaced ($0.01\unit{mm}$ or less) that at least a hundred potential splitting planes fit in a millimetre. In coarser or mixed rocks, cleavage is *spaced*: thin mica-rich seams separate lens-shaped slices called *microlithons*. If an older foliation inside these slices has been crumpled into tiny folds, the new one is a **crenulation cleavage**, a sign that the rock was deformed at least twice.

**Gneissic banding** is different in kind. It is a layering of composition, with quartz and feldspar in the light bands and iron and magnesium minerals in the dark ones. As schist is heated further, its micas lose water and turn into blocky minerals such as feldspar, so the rock becomes less easy to split. Some bands are inherited sedimentary layers, or old bodies stretched into sheets. Others arise by *metamorphic differentiation*, in which chemical migration separates the minerals. That process is not fully understood.

## How directed stress aligns minerals

Uniform pressure cannot choose a direction. Alignment needs a [stress](../structural-geology/stress-in-the-crust.md) that is larger along one axis, and enough [strain](../structural-geology/strain-in-rocks.md) to do the work. Four mechanisms act together:

1. **Rotation.** Flakes turn passively as the rock around them flattens.
2. **Pressure solution.** Grains dissolve where they are pressed together, and the material is deposited where the stress is lower. Quartz is lost from some seams, while the micas left behind become concentrated and aligned.
3. **Dynamic recrystallisation.** Deformed crystals are replaced during the strain by new ones in favoured orientations.
4. **Static recrystallisation.** Heating without deformation can strengthen a fabric, if micas grow along the existing planes. Strong heating can also destroy it, by growing crystals in random directions. The result is a hornfels.

The foliation forms roughly perpendicular to the direction of greatest *shortening*.

## How much flattening makes a slate?

Consider the rotation alone. Let the rock be stretched by a factor $\lambda_x$ along $x$ and shortened by $\lambda_z$ along $z$, and let $R = \lambda_x/\lambda_z$ be the strain ratio. A thin flake seen edge-on makes an angle $\alpha$ with the $x$ axis. Its horizontal extent is multiplied by $\lambda_x$ and its vertical extent by $\lambda_z$, so its new angle $\alpha'$ satisfies

$$
\tan\alpha' = \frac{\tan\alpha}{R}.
$$

If the flakes began with all angles equally likely, the number per unit angle, relative to a random arrangement, is $\dd\alpha/\dd\alpha'$:

$$
n(\alpha') = \frac{R}{\cos^2\alpha' + R^2\sin^2\alpha'}.
$$

**Check.** For $R = 1$ this is $1$ at every angle. Along the foliation, $\alpha' = 0$, it equals $R$; across it, $1/R$.

**Example.** Halve the height of the rock and double its length, so that the volume is kept and $R = 2/0.5 = 4$. A flake at $45^\circ$ ends at $14^\circ$. The share of flakes within $15^\circ$ of the foliation is $\arctan(R\tan15^\circ)/90^\circ$, which rises from $17\%$ to $52\%$. For $R = 9$ it is $75\%$.

![Left and centre: 36 computed flakes, evenly spread in angle, before and after the block is shortened to half its height and doubled in length (strain ratio R = 4); arrows show the shortening. Right: density of flakes against their angle to the foliation for three strain ratios, from the formula in the text](../../../figures/geology/metamorphism/platelet-rotation-foliation.svg)

A tectonic shortening of one half can thus turn a random mud into a strongly oriented rock. If rock is dissolved and carried away instead of flowing sideways ($\lambda_x = 1$, $\lambda_z = 0.5$), then $R$ is only $2$ and the share is $31\%$. The model leaves out new growth and the interference between flakes, and it works in two dimensions.

**Shear zones** need more care. If a rock is sheared like a pack of cards by a shear strain $\gamma$, its direction of greatest stretching makes an angle $\theta$ with the shear plane given by $\tan2\theta = 2/\gamma$. The angle starts at $45^\circ$ and falls to $22.5^\circ$ for $\gamma = 2$ and $5.7^\circ$ for $\gamma = 10$. The foliation rotates towards the shear plane, and its slant shows the sense of movement.

## Observing and interpreting

In the field a geologist records the orientation of the foliation, its spacing and minerals, and its angle to bedding. In folded rocks cleavage commonly lies near the axial plane of the [folds](../structural-geology/folds.md), often fanning slightly from bed to bed because sandstone and mudstone deform differently.

Under the microscope, porphyroblasts give the order of events. A foliation that bends around a garnet suggests that the rock went on deforming after the garnet grew. Rows of inclusions inside the garnet can preserve an older foliation, now erased outside it. Large feldspars wrapped by fine layers give *augen* ("eye") gneiss.

## Common mistakes and limits

- **Foliation is not bedding.** Cleavage may be parallel to sedimentary layers but more often crosses them.
- **Rock cleavage is not mineral cleavage.** The first is a fabric of many grains; the second is a set of weak planes in one crystal lattice.
- **No foliation does not mean no metamorphism.** Marble and quartzite lack abundant platy minerals and often look massive. Contact rocks may have seen little directed stress.
- **Stress is not strain.** A foliation records accumulated shortening. In shear, or near a rigid granite, it need not be perpendicular to the regional compression.
- **Not every foliation is metamorphic.** Flowing magma can also align its crystals.

## Connections

This page follows the [types of metamorphism](types-of-metamorphism.md). Textures supply most of the names in the [classification of metamorphic rocks](metamorphic-rock-classification.md). The timing of crystals and foliations is a key to [pressure-temperature-time paths](pressure-temperature-time-paths.md), and sheared fabrics return in [shear zones](../structural-geology/shear-zones-and-tectonic-fabrics.md). A foliation is also a plane of weakness that matters for slopes and tunnels.
