---
id: thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds
title: "Distribution of molecular speeds"
summary: "The Maxwell speed distribution and its most probable, mean and rms speeds."
prerequisites: [thermodynamics/kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy]
tags: [kinetic-theory, probability, maxwell-distribution]
aliases: [distribuzione delle velocità molecolari, distribuzione di Maxwell-Boltzmann]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In a gas at equilibrium the molecules do not all have the same speed. Maxwell (1860) found the distribution of speeds, later derived more generally by Boltzmann.

## The Maxwell speed distribution

The fraction of molecules with speed between $v$ and $v + \dd v$ is $f(v)\,\dd v$ with

$$
f(v) = 4\pi\left(\frac{m}{2\pi k_\text{B}T}\right)^{3/2}v^2\exp\left(-\frac{mv^2}{2k_\text{B}T}\right)
$$

normalized so that $\int_0^\infty f(v)\,\dd v = 1$.

The two factors have a simple origin. Each velocity component is distributed as a Gaussian, $\propto e^{-mv_x^2/(2k_\text{B}T)}$, and the three components are independent; the number of velocity vectors with magnitude near $v$ grows as the area of a sphere, $4\pi v^2$.

![Maxwell speed distribution of nitrogen at three temperatures: the peak moves to higher speeds and the curve broadens as the temperature rises.](../../../figures/thermodynamics/kinetic-theory-of-gases/maxwell-distribution.svg)

## Characteristic speeds

$$
v_\text{p} = \sqrt{\frac{2k_\text{B}T}{m}}, \qquad \bar v = \sqrt{\frac{8k_\text{B}T}{\pi m}}, \qquad v_\text{rms} = \sqrt{\frac{3k_\text{B}T}{m}}
$$

the most probable, mean and root-mean-square speeds, in the ratio $1 : 1.128 : 1.225$. For nitrogen at $300\unit{K}$: $422$, $476$ and $517\unit{m/s}$.

## The high-speed tail

The exponential factor makes very fast molecules rare but not absent. The fraction faster than a few times $v_\text{p}$ is tiny, yet it controls processes that need a high energy: chemical reactions (whose rates grow with temperature roughly as $e^{-E_a/(k_\text{B}T)}$, the Arrhenius law), evaporation of liquids, and the slow escape of light gases from planetary atmospheres ([escape velocity](../../mechanics/gravitation-and-central-forces/escape-velocity.md)).

## Experimental verification

Molecular-beam experiments (Stern, 1920; Zartman and Ko, 1930–34; Miller and Kusch, 1955) let molecules escape from an oven through a slit and select their speed with rotating slotted discs. The measured distribution agrees with Maxwell's prediction (corrected for the fact that faster molecules escape more often).

## Energy distribution

In terms of kinetic energy $E = \frac12mv^2$, the distribution is $f(E) = \frac{2}{\sqrt\pi}(k_\text{B}T)^{-3/2}\sqrt E\,e^{-E/(k_\text{B}T)}$, with mean $\frac32k_\text{B}T$, consistent with [temperature and molecular kinetic energy](temperature-and-molecular-kinetic-energy.md).
