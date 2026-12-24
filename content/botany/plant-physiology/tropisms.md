---
id: botany/plant-physiology/tropisms
title: "Tropisms"
summary: "Growth toward light and with or against gravity, and the experiments that led from Darwin's coleoptiles to auxin."
prerequisites: [botany/plant-physiology/plant-hormones]
tags: [tropisms, phototropism, gravitropism, auxin, plant-movement]
aliases: ["tropismi", "fototropismo", "gravitropismo"]
references:
  - title: "Biology 2e, Plant Sensory Systems and Responses"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66601/index.cnxml
    license: CC-BY-4.0
    note: "Darwin 1880, Boysen-Jensen 1913 with gelatin and mica, phototropins, amyloplasts, opposite effect of auxin in roots and shoots, thigmotropism."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A seedling on a windowsill leans toward the glass. No muscle pulls it over: one side of the stem has grown longer than the other, and a strip whose two sides differ in length must curve. This is the idea behind tropisms. A direction in the environment is turned into a difference in growth across an organ, and the difference turns the organ.

## What counts as a tropism

A **tropism** is a growth response whose direction depends on the direction of the stimulus. It is *positive* when the organ turns toward the stimulus and *negative* when it turns away.

- **Phototropism** is a response to the direction of light. Shoots are usually positive; many roots are weakly negative.
- **Gravitropism** is a response to gravity. Main roots are typically positive and main shoots negative. Side branches and side roots often settle at an angle in between.
- **Thigmotropism** is a response to contact, as when a tendril curls around a support.

A **nastic movement** differs because its direction is set by the structure of the organ. A Venus flytrap closes in the same way wherever the insect touches its trigger hairs.

## How unequal growth makes a bend

Take a growing zone of length $L$ and width $w$, lit from one side. Let the shaded side elongate at relative rate $g_\text{s}$ and the lit side at $g_\text{l}$ (fraction of length per hour). After a short time $\Delta t$ the sides have lengths $L(1+g_\text{s}\Delta t)$ and $L(1+g_\text{l}\Delta t)$.

If the zone curves into a circular arc of angle $\Delta\theta$ in radians, with inner radius $r$, the inner side measures $r\,\Delta\theta$ and the outer side $(r+w)\,\Delta\theta$. Their difference is $w\,\Delta\theta$, whatever the radius. Setting it equal to the difference in length gives

$$
w\,\Delta\theta = L(g_\text{s}-g_\text{l})\,\Delta t
\qquad\Rightarrow\qquad
\frac{\dd\theta}{\dd t} = \frac{L}{w}\,(g_\text{s}-g_\text{l})
$$

The ratio $L/w$ has no dimension, so the bending rate has the unit of a relative growth rate, radians per hour. If the sides grow equally, the rate is zero.

**Example.** Take illustrative values: $L = 6\unit{mm}$, $w = 1.2\unit{mm}$, $g_\text{s} = 0.06\unit{h^{-1}}$ and $g_\text{l} = 0.04\unit{h^{-1}}$. Then $\dd\theta/\dd t = 5 \times 0.02 = 0.10\unit{rad/h}$, or $5.7^\circ$ per hour. In five hours the organ turns by about $29^\circ$. A modest difference in growth is enough because the organ is slender. The mean rate, $0.05\unit{h^{-1}}$, is that of a straight seedling with both sides at $0.05\unit{h^{-1}}$: bending can come from redistributed growth, with no change in the total.

## From Darwin to a chemical signal

The classic experiments used the **coleoptile**, the closed sheath that covers the first leaves of a grass seedling. In 1880 Charles Darwin and his son Francis reported that light is perceived near the tip, while the bend appears lower down. Something must therefore travel from the tip to the growing zone.

What travels? In 1913 Peter Boysen-Jensen separated the tip from the stump in different ways.

![Six coleoptiles lit from the left. The intact one, the one with gelatin under the tip and the one with mica on the lit side bend toward the light. The one without a tip, the one with mica across the whole width and the one with mica on the shaded side stay straight.](../../../figures/botany/plant-physiology/coleoptile-tip-experiments.svg)

Read the cases as an argument:

1. With *gelatin* under the tip, the seedling still bends. The signal can cross a layer without living cells, so it is probably a substance that diffuses.
2. With a sheet of *mica*, which solutes cannot cross, there is no bend. The signal needs a permeable path.
3. With mica on the *shaded* side only, there is again no bend; with mica on the *lit* side, the bend appears. The signal that matters descends on the shaded side.

Since the shaded side is the one that lengthens more, the substance must *promote* growth. An inhibitor descending on the lit side would have predicted the opposite result in case 3. Later work collected the substance from tips and named it **auxin**; the main natural one is indole-3-acetic acid (IAA).

## The mechanism in light

The usual explanation, called the **Cholodny–Went hypothesis**, is that a stimulus from one side makes auxin move sideways, and that unequal auxin causes unequal growth.

1. **Perception.** Blue light is absorbed by **phototropins**, membrane-associated proteins that carry a flavin pigment. Tissue absorbs and scatters light, so phototropins are activated more on the lit side.
2. **Redistribution.** Auxin accumulates on the shaded side. The [PIN carriers](plant-hormones.md) that export auxin are thought to take part, with other transporters, but how the receptor steers them is not fully understood.
3. **Growth.** In shoot cells more auxin leads to a more acidic, more extensible wall, and turgor stretches it faster. The shaded side becomes the outer side of the curve.

Red light alone, which phototropins hardly absorb, is generally a poor stimulus for bending. That is a check on step 1: the colours that work match the pigment.

## The mechanism in gravity

In gravitropism the sensor is mechanical. Certain cells, in the central root cap and in a layer around the vascular tissue of many shoots, contain **amyloplasts** full of dense starch. When the organ is tilted, these sink to the new lower side of the cell. The settled position leads, through steps that are still studied, to more auxin on the *lower* side of the organ.

The same auxin gradient has opposite results in the two organs. In a shoot, extra auxin speeds elongation: the lower side grows faster and the shoot turns up. In a root, the extra auxin slows elongation: the upper side now grows faster and the root turns down. In the equation above, only the sign of the growth difference has changed.

Plants with little starch often still respond, though weakly. Sinking amyloplasts thus explain much of the sensitivity, but perhaps not all of it.

**A model for the return.** Let $\theta$ be the angle between a shoot and the vertical, and suppose that the correction is proportional to $\sin\theta$, the component of gravity across the organ:

$$
\frac{\dd\theta}{\dd t} = -k\sin\theta
$$

Separating variables, and using $\int \dd\theta/\sin\theta = \ln\tan(\theta/2)$, gives

$$
\tan\frac{\theta}{2} = \tan\frac{\theta_0}{2}\;e^{-kt}
$$

For a shoot laid flat, $\theta_0 = 90^\circ$ and $\tan 45^\circ = 1$. With an illustrative $k = 0.5\unit{h^{-1}}$, it reaches $10^\circ$ after $t = -\ln(\tan 5^\circ)/k = 4.9\unit{h}$. The limits are sensible: a vertical shoot does not turn, and the correction fades as the vertical is approached. The model treats the organ as if it had one angle. A real shoot bends first along much of its length, may overshoot, and then straightens from the tip downward, which also requires it to sense its own curvature.

## Common mistakes

- **"Light destroys auxin on the lit side."** The evidence mainly supports redistribution, although growth may also change in other ways.
- **"The plant bends toward light to photosynthesise."** That is a consequence which can help explain why the trait persists, not the cause of the bend.
- **"Auxin promotes growth."** This depends on tissue and concentration, as roots show.
- **"The tip bends."** In a coleoptile the tip perceives, but the curve forms in the elongating zone below. A mature zone that no longer elongates cannot bend in this way.
- **Treating coleoptiles as all plants.** In many other seedlings the regions of perception and growth overlap more.

## Connections

This page puts to work the polar transport of auxin described in [plant hormones](plant-hormones.md). The cell expansion behind every bend is set by turgor and wall yielding. *Photoperiodism* treats another use of light, in which the length of the night matters and its direction does not.
