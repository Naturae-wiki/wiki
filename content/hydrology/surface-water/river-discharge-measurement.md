---
id: hydrology/surface-water/river-discharge-measurement
title: "River discharge measurement"
summary: "Velocity-area gauging with current meters and acoustic profilers, weirs and flumes, stage recorders and rating curves."
prerequisites: [structural-engineering/geotechnical-and-hydraulic-engineering/open-channel-flow, energy-engineering/fluid-machinery/flow-measurement]
tags: [hydrology, discharge, stream-gauging, rating-curve, adcp]
aliases: [misura della portata dei fiumi, scala delle portate, idrometria]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Discharge Measurements at Gaging Stations (Techniques and Methods 3-A8)"
    author: "D. P. Turnipseed and V. B. Sauer, U.S. Geological Survey"
    url: "https://pubs.usgs.gov/publication/tm3A8"
    license: "public-domain"
    note: "Midsection method, 25-30 sections with about 5% and at most 10% of the flow each, 0.6-depth and two-point methods with their depth limits. Read in a mirrored copy."
  - title: "Rating curve"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rating_curve"
    license: "CC-BY-SA-4.0"
    note: "Power-law rating, meaning of its constants, usual ranges of the exponent, section and channel control, shifting control."
  - title: "Stream gauge"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stream_gauge"
    license: "CC-BY-SA-4.0"
    note: "Stage as surrogate, stilling wells and pressure gauges, index velocity, weirs and flumes, float method."
  - title: "Weir"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Weir"
    license: "CC-BY-SA-4.0"
    note: "Discharge over a weir, exponents 3/2 for a horizontal crest and 5/2 for a V-notch, formula for the V-notch."
  - title: "Acoustic Doppler current profiler"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Acoustic_Doppler_current_profiler"
    license: "CC-BY-SA-4.0"
    note: "Doppler principle, bottom tracking, discharge from a moving boat."
---

You cannot put a river through a water meter. What can be watched all day long is the height of its surface: a float or a pressure sensor records it every few minutes, in flood and drought. The flow itself has to be measured by hand, by going out with an instrument and adding up the water that crosses a section. River gauging joins the two. A few dozen laborious measurements teach us how much water corresponds to each height, and from then on the height tells the flow.

## Discharge as a sum of velocities

The **discharge** $Q$ is the volume of water crossing a section per unit time, in m³/s:

$$
Q = \int_A u\,\dd A = \bar u\,A ,
$$

where $u$ is the velocity component perpendicular to the section, $A$ the wetted area and $\bar u$ the mean velocity. The **velocity-area method** replaces the integral by a sum. At positions $x_i$ across the river the depth $d_i$ and the mean velocity $\bar u_i$ over that vertical are measured. In the **midsection** rule each vertical represents the strip reaching halfway to its two neighbours:

$$
Q = \sum_i \bar u_i\, d_i\, \frac{x_{i+1} - x_{i-1}}{2} .
$$

The US Geological Survey recommends about 25 to 30 strips, ideally with some 5% of the flow in each and no more than 10%.

**Example.** To keep the arithmetic short, take a 12 m wide stream with only five verticals, 2 m apart.

| $x$ (m) | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|
| depth (m) | 0.80 | 1.40 | 1.60 | 1.20 | 0.60 |
| mean velocity (m/s) | 0.45 | 0.72 | 0.80 | 0.62 | 0.35 |
| partial discharge (m³/s) | 0.72 | 2.02 | 2.56 | 1.49 | 0.42 |

The total is 7.20 m³/s through an area of $5.6 \times 2 = 11.2$ m², so $\bar u = 0.64$ m/s, which lies between the smallest and largest measured values. The central strip carries 36% of the flow. An error in that single vertical would dominate the result, and this is why real gaugings use many more.

## Why measure at six tenths of the depth

A current meter, whether a rotor or an acoustic point sensor, gives the velocity at one depth. Where should it be placed to give the mean of the vertical? Assume steady uniform flow over a rough bed with the logarithmic profile of turbulent [boundary layers](../../fluid-dynamics/viscous-fluids/boundary-layer.md),

$$
u(z) = \frac{u_*}{\kappa}\,\ln\frac{z}{z_0} ,
$$

with $z$ the height above the bed, $u_*$ the friction velocity, $\kappa$ the von Kármán constant and $z_0$ the roughness length. The average over a depth $d \gg z_0$ is

$$
\bar u = \frac{1}{d}\int_{z_0}^{d} u\,\dd z
\approx \frac{u_*}{\kappa}\left(\ln\frac{d}{z_0} - 1\right)
= \frac{u_*}{\kappa}\,\ln\frac{d/e}{z_0} .
$$

So $\bar u$ equals the velocity at $z = d/e = 0.37\,d$, that is, at a depth of $0.63\,d$ below the surface. The **0.6-depth method** rounds this. The **two-point method** averages the readings at $0.2\,d$ and $0.8\,d$ below the surface. For the same profile their mean contains $\tfrac12(\ln 0.8 + \ln 0.2) = -0.92$ in place of $-1$, again very close, and it is less sensitive to departures from the ideal shape. The Survey prefers two points where the depth is at least 2.5 ft (0.76 m) for a standard rotor meter, and one point in shallower water.

![Left: a logarithmic velocity profile, with the depth-averaged velocity (dashed) and the points used by the one-point and two-point methods. Right: a rating curve of the form used in the text, with synthetic gaugings that scatter by a few per cent and the dashed extrapolation above the highest one.](../../../figures/hydrology/surface-water/velocity-profile-and-rating-curve.svg)

## Acoustic profilers

An **acoustic Doppler current profiler** (ADCP) sends sound pulses along inclined beams and listens to the echo from particles drifting with the water. A particle receding along the beam at speed $v_b$ shifts the frequency twice, on the way out and on the way back ([Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md)), so for $v_b$ much smaller than the speed of sound $c$

$$
\Delta f \approx -\frac{2 f v_b}{c} .
$$

With $f = 1.2$ MHz, $c = 1480$ m/s and $v_b = 1$ m/s the shift is about 1.6 kHz. The delay of the echo gives the distance, so one pulse yields a whole profile, and several beams give the horizontal components.

Mounted on a boat, the instrument also tracks the bed and hence its own motion. During a time $\dd t$ the boat moves by $\vec v^{\,\text{boat}}\,\dd t$ and sweeps a vertical strip. The flow through it is the component of the water velocity $\vec u$ normal to the track:

$$
Q = \int_0^T\!\!\int_0^{d} \bigl(\vec u \times \vec v^{\,\text{boat}}\bigr)\cdot\hat z \;\dd z\,\dd t .
$$

The sign depends on the bank from which the boat starts, and the magnitude is what matters. The path need not be straight, because only the crossing counts. Layers next to the instrument and next to the bed, and the shallow edges, cannot be measured directly and are filled by extrapolation. If the bed itself is moving in a flood, bottom tracking is biased and satellite positioning is needed.

## Weirs and flumes

In small streams a structure can force a unique relation between height and flow. Over a sharp-crested weir, neglecting the approach velocity and the contraction of the jet, [Bernoulli's principle](../../fluid-dynamics/ideal-fluids/bernoullis-principle.md) gives a speed $\sqrt{2g\eta}$ at a depth $\eta$ below the upstream surface. For a V-shaped notch of angle $\theta$ and head $h$ above its vertex, the width at that depth is $2(h-\eta)\tan(\theta/2)$. Then

$$
Q = C\int_0^h 2(h-\eta)\tan\tfrac{\theta}{2}\,\sqrt{2g\eta}\;\dd\eta
= \frac{8}{15}\,C\sqrt{2g}\,\tan\tfrac{\theta}{2}\;h^{5/2} ,
$$

where the coefficient $C < 1$, found by calibration, corrects for what was neglected. A horizontal crest gives $h^{3/2}$ instead. The notch suits low flows, because its width shrinks with the flow and the head stays large enough to read. The high exponent still demands care: with $h = 20$ cm, a 5 mm error in $h$ changes $Q$ by $2.5 \times 5/200 \approx 6\%$. A flume narrows the channel instead of blocking it, so it lets sediment pass. The two are compared with other instruments in [flow measurement](../../energy-engineering/fluid-machinery/flow-measurement.md), and critical flow, on which many of them rely, belongs to [open-channel flow](../../structural-engineering/geotechnical-and-hydraulic-engineering/open-channel-flow.md).

## Stage and rating curve

**Stage** $G$ is the height of the water surface above a fixed datum. It is recorded by a float in a **stilling well**, which damps the waves, or by pressure and ultrasonic sensors. The **rating curve** converts it to discharge. A common form is

$$
Q = C_r\,(G - a)^{\beta} ,
$$

where $a$ is the stage of zero flow. Taking logarithms, $\ln Q = \ln C_r + \beta \ln(G-a)$, so for the right $a$ the gaugings fall on a straight line of slope $\beta$. Typical exponents are 2 to 3 when a section such as a bar or natural sill controls the level, and 1 to 2 when the friction of the channel does. A break in slope marks the passage from one to the other.

**Example.** With $C_r = 7.5$, $a = 0.40$ m and $\beta = 1.7$, a stage of 1.50 m gives $Q = 7.5 \times 1.10^{1.7} = 8.8$ m³/s, and 2.60 m gives 29 m³/s. Differentiating, $\Delta Q/Q = \beta\,\Delta G/(G-a)$: an error of 1 cm means 1.5% at the first stage, but 5.7% at $G = 0.70$ m. Low flows need precise stage readings.

## Common mistakes

- **Extrapolating blindly.** Floods are rarely gauged at their peak, and above bankfull the river spreads onto its floodplain, so the exponent changes. The largest values in a [flood series](flood-frequency-analysis.md) are often the least certain.
- **Treating the curve as permanent.** Scour, deposition and weeds shift it. Regular gaugings are needed to detect this; rock sills and weirs are more stable.
- **Ignoring slope.** Where the gradient is gentle, tides, a downstream confluence or a passing [flood wave](flood-routing.md) alter the discharge at a given stage. A second gauge for the slope, or a fixed velocity sensor (*index velocity*), helps.
- **Calling discharge data "measured".** Most published values are stages passed through a curve.

Discharge records feed the study of [hydrographs](hydrographs-and-baseflow.md), floods and water resources.
