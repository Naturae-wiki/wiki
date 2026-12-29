---
id: signals-and-systems/communications/satellite-navigation
title: "Satellite navigation"
summary: "Position and clock offset from the signals of at least four satellites, the sources of error, and the relativistic clock corrections."
prerequisites: [signals-and-systems/digital-signal-processing/matched-filter, mechanics/gravitation-and-central-forces/circular-orbits]
tags: [satellite-navigation, gps, pseudorange, dilution-of-precision, relativity]
aliases: ["navigazione satellitare", "posizionamento satellitare"]
references:
  - title: "Error analysis for the Global Positioning System"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Error_analysis_for_the_Global_Positioning_System
    license: CC-BY-SA-4.0
    note: "Checked: table of range errors in metres, position error as dilution of precision times range error, clock shifts of -7.2 and +45.8 microseconds a day, 10.22999999543 MHz."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A satellite sends a signal that says: "I am here, and my clock reads this." A receiver on the ground notes when the message arrives. The travel time multiplied by the speed of light is the distance to the satellite. Distances to several satellites fix a point. The receiver only listens, so any number of users can share the system. There is one obstacle: light travels $300\unit m$ in a microsecond, and the cheap clock in the receiver is not nearly good enough. The solution is to treat the error of that clock as one more unknown and to observe one more satellite. Three coordinates and one time need **four satellites**.

## Pseudoranges

Let the receiver be at the unknown position $\vec r$ and satellite $i$ at the known position $\vec r_i$, both in $\mathrm m$. The satellite repeats a known binary code. The receiver produces the same code and slides it in time until the correlation is greatest, the operation of a [matched filter](../digital-signal-processing/matched-filter.md). The shift gives the difference between the time of reception, read on the receiver clock, and the time of transmission, read on the satellite clock. Multiplied by $c = 299\,792\,458\unit{m/s}$ it gives the **pseudorange**

$$
\rho_i = |\vec r_i-\vec r|+b+e_i , \qquad b = c\,\Delta t .
$$

Here $\Delta t$ is the advance of the receiver clock, $b$ the same error expressed as a length, and $e_i$ collects the errors that remain after the satellite clock has been corrected with transmitted data. The name says that it is not a true range: all pseudoranges are wrong by the same $b$.

![Top: a plane model with three satellites in the directions of the arrows. The satellites are so distant that lines of equal range are almost straight. With true ranges the three lines (thin) meet at the receiver. If the receiver clock is 1 microsecond fast, every range is 300 m too long and the lines (dashed) do not meet in one point. Bottom: daily gain of a clock in circular orbit over a clock on the ground.](../../../figures/signals-and-systems/communications/satellite-ranging-and-clock-rates.svg)

The upper panel shows why the extra satellite works. In a plane there are two coordinates and a clock error, so three satellites are needed. With a wrong clock the three lines do not cross in one point. A single value of $b$, removed from all ranges, brings them together.

## Solving for position and time

The equations are nonlinear because of the distance. Start from a guess $\vec r_0$, $b_0$ and calculate the pseudoranges it predicts. Let $\Delta\rho_i$ be measured minus predicted, and let $\Delta\vec r$, $\Delta b$ be the corrections sought. Let $\vers u_i$ be the unit vector from the guess towards satellite $i$. A small step $\Delta\vec r$ shortens the distance by its component along $\vers u_i$. To first order

$$
\Delta\rho_i = -\vers u_i\cdot\Delta\vec r+\Delta b .
$$

This is linear in four unknowns. In matrix form $\Delta\rho = \mathbf H\,\xi$, where $\xi = (\Delta\vec r,\Delta b)$ and row $i$ of $\mathbf H$ is $(-\vers u_i,\,1)$. Four satellites give a $4\times4$ system. With more, one takes the [least-squares](../../experimental-methods/statistics-for-physics/least-squares-fitting.md) solution

$$
\xi = (\mathbf H^\mathsf T\mathbf H)^{-1}\mathbf H^\mathsf T\,\Delta\rho .
$$

Move the guess and repeat until the correction is negligible.

## Geometry and errors

If the range errors are independent with equal standard deviation $\sigma$, the covariance matrix of $\xi$ is $\sigma^2(\mathbf H^\mathsf T\mathbf H)^{-1}$. With $Q_{11},\dots,Q_{44}$ the diagonal elements of $(\mathbf H^\mathsf T\mathbf H)^{-1}$, the root-mean-square position error is

$$
\sigma_\text{pos} = \mathrm{PDOP}\,\sigma , \qquad \mathrm{PDOP} = \sqrt{Q_{11}+Q_{22}+Q_{33}} .
$$

The number PDOP, the **position dilution of precision**, depends only on the directions of the satellites. If they are spread over the sky it is small. If they are close together the lines of position cross at small angles and PDOP is large.

The range error itself has several causes. The source gives these typical sizes for the civil GPS signal:

| Cause | Range error (m) |
|---|---|
| Ionosphere | 5 |
| Timing of the code | 3 |
| Satellite position data | 2.5 |
| Satellite clock | 2 |
| Reflections (multipath) | 1 |
| Troposphere | 0.5 |

Independent errors add in squares: $\sqrt{45.5} = 6.7\unit m$. The largest entry can be nearly removed. In the ionosphere free electrons delay the code by an amount proportional to $1/f^2$. Let $\rho$ be the pseudorange without this delay and $\rho_1 = \rho+K/f_1^2$, $\rho_2 = \rho+K/f_2^2$ the values at two frequencies. Multiply by $f_1^2$ and $f_2^2$ and subtract, and $K$ disappears:

$$
\rho = \frac{f_1^2\rho_1-f_2^2\rho_2}{f_1^2-f_2^2} .
$$

For the GPS frequencies $1575.42$ and $1227.60\unit{MHz}$ this is $\rho = 2.546\rho_1-1.546\rho_2$. The price is noise: equal independent errors on the two readings are amplified $2.98$ times.

## Relativistic clocks

The satellite clocks must be corrected for two effects. In a [circular orbit](../../mechanics/gravitation-and-central-forces/circular-orbits.md) of radius $r$ the speed satisfies $v^2 = GM/r$. Compared with a clock at rest at the Earth's surface, at radius $R$, the clock runs slower through its motion by the fraction $v^2/(2c^2)$ ([time dilation](../../relativity/special-relativity/time-dilation.md)). It runs faster because it is higher in the field by $(GM/c^2)(1/R-1/r)$ ([gravitational redshift](../../relativity/solutions/gravitational-redshift.md)). The total relative rate is

$$
\frac{\Delta f}{f} = \frac{GM}{c^2}\left(\frac1R-\frac1r\right)-\frac{GM}{2rc^2} = \frac{GM}{c^2}\left(\frac1R-\frac{3}{2r}\right) .
$$

The rotation of the Earth is neglected here. For GPS $r = 26\,560\unit{km}$ and $v = 3.87\unit{km/s}$. With $GM = 3.986\times10^{14}\unit{m^3/s^2}$ and $R = 6371\unit{km}$ the parts are $-0.835\times10^{-10}$ and $+5.29\times10^{-10}$. Over a day of $86\,400\unit s$ they give $-7.2\unit{\mu s}$ and $+45.7\unit{\mu s}$, in total $+38.5\unit{\mu s}$. Light travels $11.5\unit{km}$ in that time. The clocks are therefore set slow before launch, to $10.22999999543\unit{MHz}$ instead of $10.23\unit{MHz}$, a relative change of $-4.47\times10^{-10}$, in agreement with the calculation.

**Limiting case.** The total vanishes at $r = 3R/2$. Below this radius speed wins and the orbiting clock loses time, as the lower panel shows.

## Worked example

One satellite is at the zenith. Three others are $30^\circ$ above the horizon, at azimuths $0^\circ$, $120^\circ$ and $240^\circ$ measured from the $x$ axis towards $y$. The $z$ axis points up. The differences from the guess are $\Delta\rho_1 = 290\unit m$ for the zenith satellite and $269$, $323$ and $293\unit m$ for the others.

The zenith equation is $290 = -\Delta z+\Delta b$. In the sum of the other three the horizontal parts cancel, so their mean, $295\unit m$, equals $-\Delta z\sin30^\circ+\Delta b$. Subtracting, $5 = \Delta z/2$. Hence $\Delta z = 10\unit m$ and $\Delta b = 300\unit m$: the clock is $1.0\unit{\mu s}$ fast.

For the horizontal part, multiply each low equation by the cosine of its azimuth and add. The constants cancel and $\sum\cos^2 = 3/2$, so

$$
\Delta x = -\frac{2}{3\cos30^\circ}\left(269-\tfrac12\cdot323-\tfrac12\cdot293\right)\unit m = 30\unit m .
$$

With sines, $\Delta y = -\frac{2}{3\cos30^\circ}\cdot\frac{\sqrt3}{2}(323-293)\unit m = -20\unit m$.

**Precision.** The same formulas give the variances. $\Delta z$ is twice a difference between a mean of three readings and a single one, so $Q_{33} = 4(\tfrac13+1) = 5.33$. Each horizontal coordinate has $Q = \frac{4}{9\cos^230^\circ}\cdot\frac32 = 0.889$. Then $\mathrm{PDOP} = \sqrt{7.11} = 2.67$. With $\sigma = 6.7\unit m$ the height error is $15\unit m$ and each horizontal error $6.3\unit m$. Height is worse because no satellite is visible below the horizon to balance those above.

## Common mistakes and limits

- **"Three satellites are enough."** That would need a receiver clock as good as those in orbit, or another known quantity such as the height.
- **"The satellites calculate your position."** They transmit. The receiver does the calculation.
- **"Without relativity the position drifts by 11 km a day."** Each pseudorange would drift by that amount. An error common to all satellites goes into $b$, however, and not into the position. The damage to position comes through the parts that differ, and through satellite positions calculated for the wrong instant. Time transfer would fail directly.
- **Assuming many satellites always give a good fix.** Directions and reflections from buildings matter as well as number.
- **Forgetting the rotation of the Earth.** The receiver moves during the travel time of about $67$ to $86\unit{ms}$, and the calculation must be done in a non-rotating frame or corrected.

**Dimensions.** $GM/(rc^2)$ is a pure number, and every term of the pseudorange is a length.

## Connections

Finding the delay uses the [matched filter](../digital-signal-processing/matched-filter.md) and a long code whose correlation has one sharp peak, the same principle as the coded pulses of [radar](radar.md). A [Kalman filter](../../control-engineering/state-space-control/kalman-filter.md) can combine successive fixes with a model of the motion. The spread of position errors is an application of [error propagation](../../experimental-methods/measurement-and-uncertainty/error-propagation.md).
