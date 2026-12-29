---
id: robotics/perception-and-navigation/particle-filter
title: "Particle filter and localisation"
summary: "Following a robot's position with many weighted guesses, moved, compared with the measurements and resampled."
prerequisites: [control-engineering/state-space-control/kalman-filter, robotics/robot-mechanics/wheeled-mobile-robots]
tags: [robotics, localisation, particle-filter, state-estimation]
aliases: ["filtro particellare", "localizzazione Monte Carlo", "filtro a particelle"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Monte Carlo localization"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Monte_Carlo_localization"
    license: "CC-BY-SA-4.0"
    note: "Checked: motion update, sensor weights, resampling in proportion to weight, multimodal beliefs with identical doors, loss of particles near the true state, cost linear in their number."
---

You wake up in a hotel corridor in the dark and touch a door. You have a map with three doors, so you could be at any of them, and your belief has three separate peaks. You walk four metres and touch a door again. Only one pair of doors is four metres apart, so now you know where you are. No single "best guess with an error bar" could have described your state after the first door. A **particle filter** can: it represents the belief by a crowd of guesses, called **particles**. Each one is moved as the robot moves, judged by how well it explains the measurement, and then copied or dropped.

## The belief and its recursion

Let $x_k$ be the state at step $k$, for a wheeled robot its pose $(x, y, \theta)$; $u_k$ the motion reported by [odometry](../robot-mechanics/wheeled-mobile-robots.md) between steps $k-1$ and $k$; and $z_k$ the measurement. The map is known. Finding $x_k$ in it is the problem of **localisation**. Two models are needed:

- the **motion model** $p(x_k \mid x_{k-1}, u_k)$, the probability density of the new state given the old one;
- the **measurement model** $p(z_k \mid x_k)$, the probability of the reading if the robot were at $x_k$. As a function of $x_k$ it is called the likelihood.

The **belief** $b_k(x_k)$ is the density of $x_k$ given all the data so far. Assume that $x_k$ depends on the past only through $x_{k-1}$ and $u_k$, and that $z_k$ depends only on $x_k$. First **predict**, by adding up all the ways of arriving at $x_k$:

$$
b_k^-(x_k) = \int p(x_k \mid x_{k-1}, u_k)\,b_{k-1}(x_{k-1})\,\dd x_{k-1} .
$$

Then **correct**, with [Bayes' theorem](../../probability-and-statistics/probability/bayes-theorem.md):

$$
b_k(x_k) = \frac{p(z_k \mid x_k)\,b_k^-(x_k)}{\int p(z_k \mid x)\,b_k^-(x)\,\dd x} .
$$

If both models are linear with Gaussian noise, the belief stays Gaussian and these two lines become the [Kalman filter](../../control-engineering/state-space-control/kalman-filter.md). In general the integrals have no closed form, and the particle filter approximates them by random sampling.

## The algorithm

The belief is represented by $N$ states $x^{(i)}$, $i = 1, \dots, N$. The fraction of particles in a region approximates the probability that the robot is there. One step of the filter is:

1. **Move.** For each particle draw a new state from $p(x_k \mid x_{k-1}^{(i)}, u_k)$. For a wheeled robot, add random errors to the measured $\Delta s$ and $\Delta\theta$, *different for each particle*, and advance its pose.
2. **Weight.** Give each particle the weight $w^{(i)} = p(z_k \mid x_k^{(i)})$, then divide all weights by their sum.
3. **Resample.** Draw $N$ particles from the present ones, each with probability equal to its weight, and give them equal weights again.

**Why it works.** If the old particles follow $b_{k-1}$, step 1 draws from the joint density inside the prediction integral, and ignoring where each particle came from is the same as integrating over $x_{k-1}$. So the moved particles follow $b_k^-$. Now take any function $h$ of the state. By the correction formula its mean over the new belief is

$$
\int h\,b_k\,\dd x = \frac{\int h\,p(z_k \mid x)\,b_k^-\,\dd x}{\int p(z_k \mid x)\,b_k^-\,\dd x} \approx \frac{\sum_i h(x^{(i)})\,p(z_k \mid x^{(i)})}{\sum_i p(z_k \mid x^{(i)})} = \sum_i w^{(i)}h(x^{(i)}) .
$$

Both integrals are means over $b_k^-$, and a mean is estimated by averaging over samples, as in any [Monte Carlo method](../../numerical-analysis/core-algorithms/monte-carlo-methods.md). The weight is therefore exactly the likelihood. Resampling replaces each weight by a number of copies that is proportional to it on average. The error falls as $1/\sqrt N$, slowly, but the method does not care about the shape of the belief.

**Effective number.** If a few particles hold nearly all the weight, the others are useless. With normalised weights, a measure of this is

$$
N_\text{eff} = \frac{1}{\sum_i \left(w^{(i)}\right)^2} .
$$

It equals $N$ when all weights are $1/N$ and $1$ when one particle has all the weight. Many programs resample only when $N_\text{eff}$ falls below a threshold such as $N/2$, and otherwise keep the weights and multiply them by the next likelihood.

**Resampling with one random number.** Lay the weights end to end on a segment of length $1$. Choose a random start between $0$ and $1/N$ and step along by $1/N$, taking the particle found at each stop. For five particles with weights $0.05, 0.40, 0.10, 0.15, 0.30$ the segments end at $0.05, 0.45, 0.55, 0.70, 1$. With the start at $0.08$ the stops are $0.08, 0.28, 0.48, 0.68, 0.88$. Particle 1 disappears, particle 2 is taken twice and the others once. Here $N_\text{eff} = 1/0.285 = 3.5$.

## Worked example: a corridor with three doors

A corridor is $20\unit{m}$ long, with doors $1\unit{m}$ wide centred at $3$, $7$ and $14\unit{m}$. The sensor says "door" with probability $0.8$ in front of a door and, by mistake, $0.1$ elsewhere. The robot starts anywhere, with uniform belief, and the sensor says "door".

**First correction.** The doors cover $3/20 = 0.15$ of the corridor. The probability of the reading is $0.15\cdot0.8 + 0.85\cdot0.1 = 0.205$. After it, the probability of being at a door is

$$
\frac{0.15\cdot0.8}{0.205} = 0.585 ,
$$

or $0.195$ for each door. The three are equal, because nothing distinguishes them. The mean position of this belief would be of little use, since it need not be near any door.

The effective number follows from the unnormalised weights: a fraction $0.15$ of the particles has weight $0.8$ and the rest $0.1$, so

$$
\frac{N_\text{eff}}{N} \approx \frac{0.205^2}{0.15\cdot0.8^2 + 0.85\cdot0.1^2} = 0.40 .
$$

**Move.** The robot advances $4\unit{m}$ with a standard deviation of $0.3\unit{m}$. The peaks shift to $7$, $11$ and $18\unit{m}$ and become wider and lower. The probability of being within half a metre of $7\unit{m}$ is now $0.154$.

**Second correction.** The sensor says "door" again. Of the three peaks only the one at $7\unit{m}$ is at a door. Its probability rises to $0.57$. The door at $14\unit{m}$ gets $0.09$: it is explained by a false first reading. The metre-wide surroundings of $11$ and $18\unit{m}$ are explained by a false second reading.

![Belief in the corridor example at three moments, with different vertical scales. Shaded bars: histogram of 2000 particles. Line: the exact solution computed on a fine grid, averaged over the same bars. Thick marks on the axis: the doors at 3, 7 and 14 m. After the second door one peak dominates.](../../../figures/robotics/perception-and-navigation/corridor-particle-filter.svg)

These probabilities come from an exact calculation on a grid of $1\unit{cm}$ cells, with guesses beyond the end of the corridor excluded at the second correction. In the simulation of the figure, $2000$ particles gave $0.56$ instead of $0.57$ at the door. The expected statistical error of a fraction near one half, for $2000$ independent samples, is $\sqrt{0.5\cdot0.5/2000} = 0.011$.

## Checks, mistakes and limits

- **No information.** If the likelihood is the same everywhere, all weights are equal and $N_\text{eff} = N$. The belief is then only moved.
- **Dimensions.** A density over position has unit $\mathrm{m^{-1}}$. The likelihood may have any unit, because it cancels when the weights are divided by their sum.
- **Moving all particles with the same error.** Then copies made by resampling stay identical for ever. Independent noise is what separates them again.
- **Resampling without need.** Each resampling discards some particles at random. A robot that stands still and resamples at every reading can lose correct hypotheses, although it learns little that is new.
- **A sensor model that is too precise.** With a very narrow likelihood it can happen that no particle is close enough to the truth, and the weights are decided by the least bad ones. Treating the sensor as somewhat noisier than it is helps, as does using more particles.
- **Trusting many readings as independent.** Neighbouring lidar beams share the same errors of the map. Multiplying hundreds of likelihoods makes the filter overconfident.
- **No particle where the robot is.** The filter cannot copy a guess that does not exist. If the robot is carried elsewhere, it may never recover, unless a few random particles are added at each step.

The main cost is the number of particles. The computing time grows in proportion to $N$, and the $N$ needed to fill a space grows very quickly with its number of dimensions. Three coordinates for a robot on a floor are manageable; a pose in space together with velocities, or a whole map, is not, if it is treated in this direct way. The usual choice is therefore a Kalman filter when the belief has one narrow peak, and particles when it may have several.

The measurements often come from [stereo vision or lidar](stereo-vision-and-lidar.md): the predicted distance to the nearest wall in the map is compared with the measured one. When there is no map to compare with, the robot must build it on the way, which is [simultaneous localisation and mapping](simultaneous-localisation-and-mapping.md).
