---
id: robotics/perception-and-navigation/simultaneous-localisation-and-mapping
title: "Simultaneous localisation and mapping"
summary: "Building a map while finding one's place in it: why errors are correlated, loop closure and pose graphs."
prerequisites: [robotics/perception-and-navigation/particle-filter, robotics/perception-and-navigation/stereo-vision-and-lidar]
tags: [robotics, slam, mapping, pose-graph, state-estimation]
aliases: ["localizzazione e mappatura simultanee", "SLAM"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Simultaneous localization and mapping"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Simultaneous_localization_and_mapping"
    license: "CC-BY-SA-4.0"
    note: "Checked: definition of the problem, filter methods and graph optimisation with sparse information matrices, loop closure as recognising a visited place, moving objects as a difficulty."
---

To place an object on a map, a robot must know where it stands. To know where it stands, it compares what it sees with a map. In an unknown building it has neither. **Simultaneous localisation and mapping** (SLAM) solves both problems together. The way out of the circle is that the robot measures the same things several times. Each measurement ties two unknowns to each other, a pose to a pose or a pose to an object, and with enough ties the whole structure becomes rigid. Picture a chain of rods with slightly loose joints: its far end wanders, until you hook the end back to the beginning.

## The problem and its unknowns

The unknowns are the poses of the robot $x_0, x_1, \dots, x_n$ at successive moments and the map, for instance the positions $m_1, m_2, \dots$ of recognisable objects called **landmarks**. The data are the motions $u_i$ measured by [odometry](../robot-mechanics/wheeled-mobile-robots.md) between successive poses, and the observations of landmarks relative to the robot, made with [cameras or lidar](stereo-vision-and-lidar.md).

All these data are *relative*. Shifting and turning the whole path together with the whole map changes none of them. The absolute position is therefore undetermined, and one pose must be fixed by choice, usually $x_0 = 0$. With one moving camera and no other sensor, even the overall scale is free.

This differs from the [localisation](particle-filter.md) problem, where the map is given and does not change.

## Why the errors are correlated

Take one dimension. The robot is at $x$, known with variance $\sigma_x^2$. From there it measures the distances to two landmarks, $z_1$ and $z_2$, with independent errors of variance $\sigma_z^2$. It places them at $m_1 = x + z_1$ and $m_2 = x + z_2$. The errors obey

$$
\delta m_1 = \delta x + \delta z_1, \qquad \delta m_2 = \delta x + \delta z_2 .
$$

The same $\delta x$ enters both. Since the three errors are independent with zero mean, the variances and the [covariance](../../probability-and-statistics/probability/joint-distributions-and-covariance.md) are

$$
\operatorname{Var}(m_1) = \operatorname{Var}(m_2) = \sigma_x^2 + \sigma_z^2, \qquad \operatorname{Cov}(m_1, m_2) = \langle\delta m_1\,\delta m_2\rangle = \sigma_x^2 .
$$

With $\sigma_x = 0.30\unit{m}$ and $\sigma_z = 0.05\unit{m}$, each landmark has standard deviation $0.304\unit{m}$, and the correlation coefficient is $0.0900/0.0925 = 0.973$. The *distance* between the landmarks is known much better, because $\delta x$ cancels: its variance is $2\sigma_z^2$, a standard deviation of $0.071\unit{m}$. A program that ignored the covariance would claim $\sqrt{2\cdot0.0925} = 0.43\unit{m}$.

So a map can be accurate in its shape and wrong as a whole. The correlation also carries information. If the true position of $m_1$ later becomes known to $0.02\unit{m}$, a [Kalman filter](../../control-engineering/state-space-control/kalman-filter.md) that stores the covariance also corrects $m_2$, whose standard deviation falls from $0.304$ to $0.073\unit{m}$, although $m_2$ was not observed again.

## Pose graphs

One way to solve SLAM is to put the current pose and all landmarks into one Kalman filter. For $M$ landmarks its covariance matrix has a number of entries proportional to $M^2$, nearly all of them different from zero, and every observation changes them all.

The other way keeps the whole path. In a **pose graph** each node is a pose and each edge is a measured relative pose between two nodes. Successive poses are joined by odometry edges. A **loop closure** is an edge between two poses far apart in time but close in space: the robot recognises a place it has seen before and measures where it now stands relative to its earlier self.

Write $z_{ij}$ for the measured pose of node $j$ seen from node $i$, $\Sigma_{ij}$ for its covariance, and $e_{ij}$ for the difference between the relative pose computed from $x_i$ and $x_j$ and the measured one. For independent Gaussian errors the probability of all the data is a product of factors $\exp(-\tfrac12 e_{ij}^\top\Sigma_{ij}^{-1}e_{ij})$. Its logarithm is a sum, so the most probable path minimises

$$
J(x_1, \dots, x_n) = \sum_{\text{edges}} e_{ij}^\top\,\Sigma_{ij}^{-1}\,e_{ij} .
$$

This is a [least-squares](../../experimental-methods/statistics-for-physics/least-squares-fitting.md) problem. Because of the headings, $e_{ij}$ is not linear in the poses. The solution is found by iteration: linearise the errors about the present estimate, $e_{ij} \approx e_{ij}^0 + A_{ij}\,\delta x$, and solve the linear system

$$
H\,\delta x = -g, \qquad H = \sum A_{ij}^\top\Sigma_{ij}^{-1}A_{ij}, \qquad g = \sum A_{ij}^\top\Sigma_{ij}^{-1}e_{ij}^0 ,
$$

update, and repeat. The block of $H$ for poses $i$ and $j$ is zero unless an edge joins them. $H$ is therefore **sparse**, and large graphs can be solved quickly. Its inverse, the covariance of the poses, is not sparse: poses without a common edge are still correlated.

## Worked example: closing a loop

A robot moves along a line in four steps, out and back. Odometry gives $+5.2$, $+4.9$, $-4.8$ and $-4.9\unit{m}$, each with variance $q = 0.040\unit{m^2}$ (standard deviation $0.20\unit{m}$). Starting at $x_0 = 0$, the last pose would be $D = 0.40\unit{m}$. But the robot recognises its starting point, and measures $x_4 - x_0 = 0$ with variance $r = 0.0025\unit{m^2}$ (standard deviation $0.05\unit{m}$).

Let $e_i = x_i - x_{i-1} - u_i$ be the correction of step $i$. Then $x_4 = D + \sum e_i$, and we minimise

$$
J = \sum_{i=1}^4\frac{e_i^2}{q} + \frac{x_4^2}{r} .
$$

Setting the derivative with respect to each $e_i$ to zero gives $e_i/q + x_4/r = 0$. All four corrections are equal, $e_i = -(q/r)\,x_4$. Inserting this in $x_4 = D + 4e_i$,

$$
x_4 = \frac{r}{4q + r}\,D = \frac{0.0025}{0.1625}\cdot0.40 = 0.006\unit{m}, \qquad e_i = -\frac{q}{4q + r}\,D = -0.098\unit{m} .
$$

The discrepancy is shared among all measurements in proportion to their variances. The path becomes $x_1 = 5.10$, $x_2 = 9.90$, $x_3 = 5.00$ and $x_4 = 0.01\unit{m}$. The intermediate poses are corrected too, although the loop closure said nothing about them directly.

**Uncertainty.** Before closure $x_k$ is a sum of $k$ steps, with variance $kq$. Its covariance with $x_4$ is also $kq$, since they share the first $k$ steps. The scalar Kalman correction for a measurement of $x_4$ then gives

$$
\operatorname{Var}(x_k) = kq - \frac{(kq)^2}{4q + r} .
$$

The standard deviations change from $0.20$, $0.28$, $0.35$, $0.40\unit{m}$ to $0.17$, $0.20$, $0.18$, $0.05\unit{m}$. The least certain pose is now the one in the middle of the loop, farthest from both ends.

The figure shows the same effect in the plane, where errors of heading matter most.

![Left: a simulated robot drives once round a rectangle of 12 m by 8 m in 40 steps. The path from odometry (dashed) ends at the cross, 1.4 m from the start. After one loop closure and optimisation of the pose graph (solid, every fourth pose marked) it closes. Right: standard deviation of the position for each pose, computed from the inverse of H, before and after the closure.](../../../figures/robotics/perception-and-navigation/loop-closure-pose-graph.svg)

In this simulation each step has errors of $0.03\unit{m}$ and $2^\circ$. The closure reduces the error at the end from $1.41$ to $0.05\unit{m}$. The largest error left along the path is $0.48\unit{m}$: a closed loop is not yet a correct one.

## Checks, mistakes and limits

- **Limiting cases.** For $r \to \infty$ the closure carries no information, $e_i \to 0$, and odometry is unchanged. For $r \to 0$ the loop closes exactly and each step takes $-D/4$.
- **Dimensions.** $q/(4q + r)$ is a pure number, so corrections are lengths. Each term of $J$ is a pure number.
- **A false loop closure.** Two similar corridors can be taken for one. In the example, claiming $x_2 = x_0$ with the same precision would contradict odometry by $10.1\unit{m}$, or $35$ standard deviations, while the true closure disagrees by only $1.0$. Programs test each candidate in this way, and use cost functions that limit the influence of an edge that fits badly. A single false edge with full weight can fold the whole map.
- **Treating landmarks as independent.** This throws away the correlations and makes the filter overconfident when the same place is seen repeatedly.
- **Expecting the map to improve without revisits.** While the robot only moves into new territory, its uncertainty relative to the start tends to grow, however good the sensors.
- **Moving objects.** People and vehicles violate the assumption of a fixed world and must be recognised and removed, or tracked separately.

Because $J$ is not quadratic in the headings, the iteration can stop at a wrong local minimum if the first guess is poor. Particles offer another route: if the path were known, landmarks observed with independent errors would be independent of each other, so each particle can carry one path and its own simple map. The finished map is what the robot needs to plan its way through the building, for example with [sampling-based motion planning](sampling-based-motion-planning.md).
