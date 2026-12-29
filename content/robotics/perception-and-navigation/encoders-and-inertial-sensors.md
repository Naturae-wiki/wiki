---
id: robotics/perception-and-navigation/encoders-and-inertial-sensors
title: "Encoders and inertial sensors"
summary: "How rotary encoders, accelerometers and gyroscopes measure motion, and how bias and noise grow when they are integrated."
prerequisites: [experimental-methods/instrumentation/sensors-and-transducers, mechanics/kinematics/fictitious-forces]
tags: [robotics, sensors, encoder, inertial-measurement-unit]
aliases: ["encoder e sensori inerziali", "accelerometri e giroscopi", "unità di misura inerziale"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Inertial navigation system"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Inertial_navigation_system
    license: CC-BY-SA-4.0
    note: "Checked: accelerometers sense non-gravitational acceleration; integration drift; 10 micro-g gives about 50 m in 17 minutes; need for periodic correction."
---

Close your eyes in a car. You feel it brake, speed up and turn, and for a few seconds you can guess where you are. After some minutes the guess is worthless, because every small error of judgement has been carried along and added to the next. A robot has the same two sources of knowledge about its own motion. **Encoders** count how far its joints or wheels have turned. **Inertial sensors** feel acceleration and rotation from inside, without looking at the world. Both are fast and work in the dark. The central fact of this page is what happens when an inertial signal is integrated: a tiny constant error becomes a large one.

## Rotary encoders

An **incremental encoder** is a disc with $N$ equal marks per turn, read by two [sensors](../../experimental-methods/instrumentation/sensors-and-transducers.md) A and B. They are placed a quarter of a mark period apart, so their square signals are $90^\circ$ out of phase. This is called **quadrature** and gives two things.

- **Direction.** Turning forward, B rises while A is high. Turning backward, B rises while A is low (left panel of the figure).
- **Resolution.** Each period contains four edges, two of A and two of B, so counting every edge gives

$$
\Delta\theta = \frac{2\pi}{4N} .
$$

With $N = 1024$ there are $4096$ counts per turn and $\Delta\theta = 1.53\times10^{-3}\unit{rad} = 0.088^\circ$. The error of a correct count stays within about one step however long the shaft turns: it does not grow with time. But the count starts from zero at power-on, so the machine must first find a reference mark. An **absolute encoder** has several tracks that spell out the angle directly. They often use a *Gray code*, in which neighbouring positions differ in one bit, so that a reading taken at a transition is wrong by at most one step.

**Speed** is obtained by counting for a time $T_s$, in $\mathrm{s}$. One count more or less changes the result by $\Delta\theta/T_s$. With $T_s = 1\unit{ms}$ this is $1.5\unit{rad/s}$, or $15$ turns per minute, which is useless at low speed. Timing the interval between two edges is better there. At $10\unit{rad/s}$ the edges are $0.15\unit{ms}$ apart, long enough to be timed precisely by a clock of a few megahertz.

## What an accelerometer measures

An accelerometer is a small mass $m$ on a spring inside a case. The case has acceleration $\vec a$ relative to an inertial frame. When the mass moves with the case, the spring supplies the force $\vec F_s$ and gravity supplies $m\vec g$, so $m\vec a = \vec F_s + m\vec g$. The instrument reads the spring force per unit mass, called the **specific force**, in $\mathrm{m/s^2}$:

$$
\vec f = \frac{\vec F_s}{m} = \vec a - \vec g .
$$

Three consequences follow.

- **At rest** it does not read zero. It reads $-\vec g$, that is $9.81\unit{m/s^2}$ *upwards*.
- **In free fall** $\vec a = \vec g$ and it reads zero.
- To obtain $\vec a$, one must add $\vec g$, written along the axes of the sensor. This requires the orientation.

The first property is useful. In a sensor at rest whose $x$ axis is raised by an angle $\alpha$ above the horizontal, $f_x = g\sin\alpha$, so the accelerometer is a tilt meter. It cannot sense a rotation about the vertical.

## What a gyroscope measures

A **rate gyroscope** measures the angular velocity $\Omega$ of its case, in $\mathrm{rad/s}$. The small gyroscopes made of silicon use the [Coriolis force](../../mechanics/kinematics/coriolis-force.md), one of the [fictitious forces](../../mechanics/kinematics/fictitious-forces.md) in the rotating frame of the case. A tiny mass is kept vibrating along $x$ with speed $v(t)$. When the case turns about $z$, the mass feels along $y$ an acceleration of size

$$
a_C = 2\,\Omega\,v ,
$$

and its sideways vibration is a measure of $\Omega$. The effect is small. For an amplitude of $5\unit{\mu m}$ at $20\unit{kHz}$ the peak speed is $2\pi\cdot2\times10^4\cdot5\times10^{-6} = 0.63\unit{m/s}$. At $\Omega = 1^\circ/\mathrm{s}$ this gives $a_C = 0.022\unit{m/s^2}$, about $g/450$. Optical gyroscopes work on another principle, the difference in travel time of light sent both ways around a loop.

Three accelerometers and three gyroscopes at right angles form an **inertial measurement unit** (IMU).

## How errors grow under integration

Write each reading as true value plus a **bias** $b$, constant or slowly varying, plus a random **noise** $n(t)$. Orientation needs one integration of the gyroscope. Position needs two of the accelerometer.

**Accelerometer bias.** A constant $b_a$ integrates to $b_at$ in velocity and to

$$
\delta x = \tfrac12\,b_a\,t^2 .
$$

**Gyroscope bias.** A constant $b_g$ gives an angle error $\delta\theta = b_gt$. If this is an error of tilt, gravity is subtracted along a wrong direction, and a false horizontal acceleration $g\,\delta\theta = g\,b_gt$ remains. Integrating twice,

$$
\delta x = \tfrac16\,g\,b_g\,t^3 .
$$

**Noise.** Let $n_a$ be white noise with zero mean, whose correlation is $\langle n_a(t')\,n_a(t'')\rangle = S\,\delta(t'-t'')$, where $\delta(t'-t'')$ is the Dirac delta and $S$ the two-sided spectral density. The velocity error $\int_0^t n_a\,\dd t'$ has variance

$$
\sigma_v^2 = \int_0^t\!\!\int_0^t S\,\delta(t'-t'')\,\dd t'\,\dd t'' = S\,t ,
$$

a [random walk](../../probability-and-statistics/stochastic-processes/random-walks.md). A kick at time $t'$ shifts the position at time $t$ by $(t-t')$ times its size, so

$$
\sigma_x^2 = S\int_0^t (t-t')^2\,\dd t' = \frac{S\,t^3}{3} , \qquad \sigma_x = \sqrt{\frac S3}\;t^{3/2} .
$$

In the same way the angle from a noisy gyroscope wanders as $\sqrt{S_gt}$, where $S_g$ is its own spectral density. Noise partly averages out; bias does not.

## Worked example

Take a small IMU with accelerometer bias $b_a = 2\unit{mg}$, meaning two thousandths of $g$, or $0.0196\unit{m/s^2}$; gyroscope bias $b_g = 10^\circ$ per hour, or $4.85\times10^{-5}\unit{rad/s}$; and accelerometer noise $\sqrt S = 100\unit{\mu g/\sqrt{Hz}} = 9.81\times10^{-4}\unit{m/s^{3/2}}$. The robot starts from a known position and stands still. The errors in its computed position are:

| Time | accelerometer bias | gyroscope bias | noise (rms) |
|---|---|---|---|
| $1\unit{s}$ | $9.8\unit{mm}$ | $0.08\unit{mm}$ | $0.6\unit{mm}$ |
| $10\unit{s}$ | $0.98\unit{m}$ | $7.9\unit{cm}$ | $1.8\unit{cm}$ |
| $60\unit{s}$ | $35\unit{m}$ | $17\unit{m}$ | $0.26\unit{m}$ |
| $600\unit{s}$ | $3.5\unit{km}$ | $17\unit{km}$ | $8.3\unit{m}$ |

The two bias errors are equal when $\tfrac12b_at^2 = \tfrac16gb_gt^3$, that is at $t = 3b_a/(gb_g) = 124\unit{s}$. These formulas treat $\vec g$ as a constant vector, which is fair for minutes but not for hours of navigation around the curved Earth. After $124\unit{s}$ the gyroscope decides, although its angle error is then only about a third of a degree.

![Left: the two signals of an incremental encoder and the count. In forward motion B rises while A is high; after the reversal (dotted line) B rises while A is low, and the count goes down. Right: position error of a motionless inertial unit against time, on logarithmic scales. The slopes are 2 for the accelerometer bias, 3 for the gyroscope bias and 1.5 for the noise.](../../../figures/robotics/perception-and-navigation/quadrature-and-inertial-drift.svg)

## Checks, mistakes and connections

- **Dimensions.** $g\,b_gt^3$ has units $\mathrm{(m/s^2)(1/s)\,s^3 = m}$. $S$ is in $\mathrm{m^2/s^3}$, so $\sqrt{St^3}$ is a length.
- **A far better sensor.** A bias of $10\unit{\mu g}$ still gives $\tfrac12\cdot9.81\times10^{-5}\cdot1020^2 = 51\unit{m}$ after $17\unit{min}$. Better sensors delay the drift without removing it.
- **"An accelerometer at rest reads zero."** It reads $9.81\unit{m/s^2}$ upwards. A tilt error of $0.1^\circ$ in removing it leaves $0.017\unit{m/s^2}$, close to the whole bias of the example.
- **Using the accelerometer as a tilt meter while accelerating.** The formula $f_x = g\sin\alpha$ needs $\vec a = 0$, or accelerations that average out.
- **Trusting wheel encoders blindly.** The count is exact for the shaft, not for the ground. Slip and a wrong wheel radius make the [odometry](../robot-mechanics/wheeled-mobile-robots.md) drift with distance.
- **Treating the bias as a fixed number.** It can be measured at rest and subtracted, but it changes with temperature and time. What remains is what matters. The small sensors also feel vibration and need calibration of scale and axes.

The remedy for drift is to combine sensors whose errors are of different kinds. The gyroscope is good over short times, and the direction of gravity over long times. A filter that takes fast changes from the first and the slow average from the second gives a steady tilt. The [Kalman filter](../../control-engineering/state-space-control/kalman-filter.md) does this systematically and can estimate the biases too. Heading and position need an outside reference, such as satellites, [cameras](pinhole-camera-model.md) or [lidar](stereo-vision-and-lidar.md), as in [simultaneous localisation and mapping](simultaneous-localisation-and-mapping.md). Attitude estimates of this kind close the inner loop of [multirotor drones](../robot-mechanics/multirotor-drones.md), and encoders close the joint loops of [robot arms](../robot-mechanics/robot-motion-and-force-control.md).
