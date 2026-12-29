---
id: signals-and-systems/communications/antenna-arrays-and-beamforming
title: "Antenna arrays and beamforming"
summary: "The array factor of regularly spaced antennas, steering a beam with phase shifts, and grating lobes."
prerequisites: [electromagnetism/radiation/antennas]
tags: [antenna-array, beamforming, array-factor, grating-lobes, phased-array]
aliases: ["schiere di antenne", "allineamento di antenne", "fattore di schiera"]
references:
  - title: "Phased array"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Phased_array
    license: CC-BY-SA-4.0
    note: "Checked in words: steering by a progressive phase shift per element, array factor as magnitude of the summed phasors, grating lobes at integer solutions, tapering to reduce side lobes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

One small antenna sends its power over a wide range of directions. To concentrate it, one can build a large dish and turn it with motors. There is another way: place many small antennas in a row and feed all of them with the same signal. In front of the row the waves arrive in step and add up. To the sides they arrive with different delays and largely cancel. If each antenna is also given a small delay of its own, the direction in which the waves agree changes, and the beam turns although nothing moves. The row is an **antenna array**, and choosing the delays and amplitudes of its elements is called **beamforming**.

## The array factor

Take $N$ equal [antennas](../../electromagnetism/radiation/antennas.md) on a line, numbered $n=0,\dots,N-1$, with spacing $d$ in $\mathrm{m}$. The wavelength is $\lambda$ and $k=2\pi/\lambda$, in $\mathrm{rad/m}$. Let $\theta$ be the angle from **broadside**, the direction perpendicular to the line, positive towards the element with the highest number. The observer is so far away that the rays from all elements are parallel.

Element $n$ is closer to the observer than element 0 by $nd\sin\theta$, so its wave is ahead by the phase $nkd\sin\theta$. The feed delays the current of each element by a phase $\delta$ with respect to the one before. With $\mathrm{j}$ the imaginary unit and time dependence $e^{\mathrm{j}\omega t}$, the sum of the waves is the field of one element multiplied by the **array factor**

$$
F(\theta) = \sum_{n=0}^{N-1}e^{\mathrm{j}nu} , \qquad u = kd\sin\theta-\delta .
$$

This product rule, element pattern times array factor, assumes that all elements have the same pattern and orientation. The amplitudes are equal here.

The sum is geometric with ratio $e^{\mathrm{j}u}$. For $u$ not a multiple of $2\pi$,

$$
F = \frac{1-e^{\mathrm{j}Nu}}{1-e^{\mathrm{j}u}} = e^{\mathrm{j}(N-1)u/2}\,\frac{\sin(Nu/2)}{\sin(u/2)} ,
$$

where $e^{\mathrm{j}Nu/2}$ was taken out of the numerator and $e^{\mathrm{j}u/2}$ out of the denominator. Therefore

$$
|F(\theta)| = \left|\frac{\sin(Nu/2)}{\sin(u/2)}\right| .
$$

When $u\to0$ this tends to $N$: all waves in step. For $N=2$ the double-angle formula gives $|F| = 2|\cos(u/2)|$, the result for a pair on the page about antennas, where the angle was measured from the line of the array instead.

![Top: parallel rays leaving four elements at the angle theta from broadside. Each element is closer to the wavefront by d sin theta than the element to its left (thick segments). Middle: array factor of 8 elements half a wavelength apart, in decibels below the maximum, without phase shift (dashed) and steered to 30 degrees (solid). Bottom: with a spacing of one wavelength the same steering produces a second beam of equal height, a grating lobe, at minus 30 degrees.](../../../figures/signals-and-systems/communications/array-geometry-and-steered-patterns.svg)

## Steering and beamwidth

The main beam is where $u=0$. To point it at $\theta_0$, choose

$$
\delta = kd\sin\theta_0 = \frac{2\pi d}{\lambda}\sin\theta_0 .
$$

Then $u = kd(\sin\theta-\sin\theta_0)$. As a function of $\sin\theta$, steering only shifts the pattern. As a function of the angle it also distorts it.

**Width.** The first zeros on the two sides of the beam are at $Nu/2=\pm\pi$, that is

$$
\sin\theta-\sin\theta_0 = \pm\frac{\lambda}{Nd} .
$$

The power falls to one half where $\sin(Nu/2)/[N\sin(u/2)] = 1/\sqrt2$. For large $N$ the denominator is close to $Nu/2$, and the numerical solution of $\sin z/z = 1/\sqrt2$ is $z = Nu/2 = 1.392$. Doubling to include both sides, and using $\Delta(\sin\theta)\approx\cos\theta_0\,\Delta\theta$ for a narrow beam, the full width at half power is

$$
\Delta\theta \approx \frac{4\times1.392}{Nkd\cos\theta_0} = 0.886\,\frac{\lambda}{Nd\cos\theta_0} \quad\text{(radians)} .
$$

The width depends on the total length $Nd$ in wavelengths. It grows as $1/\cos\theta_0$ when the beam is turned away from broadside, because the array seen obliquely looks shorter.

**Side lobes.** Between the zeros there are smaller maxima. For equal amplitudes and large $N$ the first is $13.3\unit{dB}$ below the main beam. Giving the outer elements smaller amplitudes lowers the side lobes and widens the beam, the same compromise as with [windows in spectral analysis](../digital-signal-processing/spectral-leakage-and-windows.md). Indeed the array factor is a Fourier sum, over position instead of time.

## Grating lobes

The array factor reaches its full value $N$ not only at $u=0$ but whenever $u = 2\pi m$ with $m$ an integer: neighbouring waves then differ by whole periods and are again in step. The directions satisfy

$$
\sin\theta_m = \sin\theta_0+m\,\frac{\lambda}{d} .
$$

These extra beams, for $m\neq0$, are the **grating lobes**. They send power, or receive interference, in the wrong direction. A lobe exists if $|\sin\theta_m|\le1$. The one that enters first when the beam is steered has the sign opposite to $\theta_0$, and it stays out if $\lambda/d-|\sin\theta_0|>1$:

$$
d<\frac{\lambda}{1+|\sin\theta_0|} .
$$

With $d=\lambda/2$ this holds for every steering angle short of $90^\circ$. The rule is the spatial version of [aliasing](../digital-signal-processing/aliasing-and-reconstruction.md): the elements sample the wave in space, and two samples per wavelength are needed to tell all directions apart.

## Worked example

An array for $10\unit{GHz}$ has $N=16$ elements with $d = 15\unit{mm}$. The wavelength is $\lambda = 30\unit{mm}$, so $d=\lambda/2$.

- **Broadside beam:** $0.886\times30/(16\times15) = 0.111\unit{rad} = 6.3^\circ$. The exact array factor gives $6.4^\circ$.
- **Steering to $30^\circ$:** $\delta = 2\pi\times0.5\times0.5 = \pi/2$. Each element lags the previous one by $90^\circ$, a delay of $25\unit{ps}$.
- **Width there:** $6.3^\circ/\cos30^\circ = 7.3^\circ$. The first zeros are at $\sin\theta = 0.5\pm0.125$, or $22.0^\circ$ and $38.7^\circ$.
- **Wider spacing:** with $d=\lambda=30\unit{mm}$ and the same direction, $\sin\theta_{-1} = 0.5-1 = -0.5$, a full grating lobe at $-30^\circ$. With $d=0.7\lambda$ the beam can be steered up to $\sin\theta_0 = 1/0.7-1 = 0.429$, or $25.4^\circ$, before a grating lobe appears.

**Gain.** On receive, the wanted voltages add in step and the power of their sum is $N^2$ times that of one element. Independent noise of equal power in each channel adds in power, $N$ times. The signal-to-noise ratio improves by $N=16$, or $12.0\unit{dB}$.

**Change of frequency.** Phase shifters keep $\delta$ fixed. If the frequency rises by $5\%$ to $10.5\unit{GHz}$, the beam goes to $\sin\theta = 0.5/1.05$, or $28.4^\circ$. This movement of $1.6^\circ$ is called **beam squint**. True time delays, $d\sin\theta_0/c$ per element, avoid it because their phase grows in proportion to the frequency.

## Digital beamforming

If each receiving element has its own converter, the weights are applied by calculation. With samples $x_n$, the output is $y=\sum_n w_n^*x_n$. A wave from $\theta_0$ gives $x_n\propto e^{\mathrm{j}nkd\sin\theta_0}$, and the choice $w_n = e^{\mathrm{j}nkd\sin\theta_0}$ removes these phases before the sum. It is a [matched filter](../digital-signal-processing/matched-filter.md) in space. The same samples can be combined with several sets of weights, giving several beams at once. Weights can also be chosen to place a zero in the direction of an interfering source.

## Common mistakes and limits

- **"The array creates power."** It redistributes it. Where the waves add, they are missing elsewhere.
- **Forgetting the element pattern.** The full pattern is the product. Elements that radiate little at $70^\circ$ make a beam steered there weak, whatever the array factor says.
- **A larger spacing for a narrower beam.** It works until grating lobes appear. For a wide scanning range the safer way is more elements.
- **Confusing side lobes with grating lobes.** Side lobes are weaker and can be reduced with amplitude weights. A grating lobe has the full height of the array factor, and weights do not remove it on a regular grid.
- **Ignoring mutual coupling.** The elements influence each other's currents and impedance, and this changes with the steering angle.
- **Using the formulas nearby.** Parallel rays need a distance greater than about $2D^2/\lambda$ for an array of length $D$. For $D = 0.24\unit m$ here, that is $3.8\unit m$.

## Connections

The array factor is the same interference sum that describes [diffraction gratings](../../optics/wave-optics/diffraction-gratings.md), where grating lobes are called orders. The gain of the array enters the [link budget](noise-figure-and-link-budget.md), and steered beams let a [radar](radar.md) look in many directions without a turning antenna. In [OFDM](orthogonal-frequency-division-multiplexing.md) systems separate weights for each subcarrier can correct the squint.
