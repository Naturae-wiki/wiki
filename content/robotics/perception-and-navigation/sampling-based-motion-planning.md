---
id: robotics/perception-and-navigation/sampling-based-motion-planning
title: "Sampling-based motion planning"
summary: "Configuration space, probabilistic roadmaps and rapidly exploring random trees for finding a path without collisions."
prerequisites: [robotics/robot-mechanics/robot-arms-and-degrees-of-freedom, robotics/robot-mechanics/inverse-kinematics]
tags: [robotics, motion-planning, configuration-space, prm, rrt]
aliases: ["pianificazione del moto basata su campionamento", "spazio delle configurazioni", "alberi casuali a esplorazione rapida"]
references:
  - title: "Rapidly exploring random tree"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rapidly_exploring_random_tree"
    license: "CC-BY-SA-4.0"
    note: "Checked: connection to the nearest state, growth factor, Voronoi bias, goal bias; plain RRT converges almost surely to a non-optimal cost, RRT* towards an optimum."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Reach for a cup behind a bottle. You do not think about the bottle at every joint of your arm, yet shoulder, elbow and wrist must all miss it during the whole movement. A robot has the same problem, and it is awkward to solve in the room, where the arm is a long body that bends. The useful trick is to move to another space, in which the whole arm is a **single point** and the obstacles become forbidden regions. A motion without collisions is then a curve that avoids these regions. Their exact shape is hard to compute, but it is easy to test one point. **Sampling-based planning** therefore tests many random points and joins the good ones.

## Configuration space

The **configuration** $q$ is the list of joint variables that fixes the position of every point of the robot. For an arm with $d$ [degrees of freedom](../robot-mechanics/robot-arms-and-degrees-of-freedom.md) it has $d$ components, in $\mathrm{rad}$ for revolute joints. The set $\mathcal Q$ of all configurations within the joint limits is the **configuration space**. It splits into two parts:

- $\mathcal Q_\text{obs}$, where the robot touches an obstacle or itself;
- $\mathcal Q_\text{free}$, everything else.

Given $q_\text{start}$ and $q_\text{goal}$ in $\mathcal Q_\text{free}$, the **path planning problem** asks for a continuous curve $q(s)$, $0\le s\le1$, that joins them and stays in $\mathcal Q_\text{free}$, or for a report that none exists. If the goal is given as a pose of the hand, [inverse kinematics](../robot-mechanics/inverse-kinematics.md) must first turn it into a $q_\text{goal}$; there may be several to choose from.

Why not lay a regular grid on $\mathcal Q$ and run a [graph search](../../algorithms-and-data-structures/graph-algorithms/a-star-search.md)? With one point every $5^\circ$ over a full turn, two joints need $72^2=5184$ points. Six joints need $72^6=1.4\times10^{11}$. At $10\unit{\mu s}$ per collision test, checking them all would take 16 days.

## Two algorithms

Both algorithms need only two operations: a test of whether a configuration is free, and a **local planner** that tests the straight segment between two configurations, usually by checking closely spaced points on it.

**Probabilistic roadmap (PRM).** This method builds a map that can be used for many queries.

1. Draw $n$ random configurations and keep the free ones as nodes.
2. For each node, try to connect it to the nodes within a radius $r$. Every free segment becomes an edge.
3. Add start and goal as nodes, connect them in the same way, and find the shortest route in the graph with [Dijkstra's algorithm](../../algorithms-and-data-structures/graph-algorithms/dijkstra-algorithm.md).

**Rapidly exploring random tree (RRT).** This method grows a tree from the start and answers one query.

1. Draw a random configuration $q_\text{rand}$. With a small probability, for example $5\%$, use $q_\text{goal}$ instead (*goal bias*).
2. Find the tree node $q_\text{near}$ closest to it.
3. Move from $q_\text{near}$ towards $q_\text{rand}$ by at most a step $\eta$, reaching $q_\text{new}$.
4. If the segment is free, add $q_\text{new}$ to the tree with $q_\text{near}$ as its parent.
5. Stop when a new node can be joined to the goal, and follow the parents back.

The tree spreads quickly for a simple reason. A node is chosen when the random point falls in its [Voronoi region](../../algorithms-and-data-structures/computational-geometry/voronoi-diagrams-and-delaunay-triangulation.md), the set of points closer to it than to any other node. With uniform sampling the probability is proportional to the volume of that region. Nodes at the edge of unexplored space have large regions, so they are extended most often.

![Left: a planar arm with links of 0.40 m and 0.30 m among three round obstacles, at the start (solid), at the goal (dashed) and at four intermediate postures (dotted). Right: the same problem in configuration space, with forbidden regions shaded. The thin lines are a random tree with 153 nodes, the thick line is the path found and the dashed line the same path after shortening. The arm folds its elbow to pass between the obstacles and its own base.](../../../figures/robotics/perception-and-navigation/arm-configuration-space-rrt.svg)

## How many samples are enough?

Random sampling can fail even when a path exists. For PRM we can bound the probability of that. Suppose a path of length $L$ exists with **clearance** $\delta$: every configuration closer than $\delta$ to a point of the path is free and within the joint limits. Lengths in $\mathcal Q$ are measured here in $\mathrm{rad}$ or degrees.

1. Place points $x_0=q_\text{start},x_1,\dots,x_K=q_\text{goal}$ on the path, with $K=\lceil 2L/\delta\rceil$, so that neighbours are at most $\delta/2$ apart.
2. Around each $x_i$ draw a ball $B_i$ of radius $\delta/2$. Let $a$ be a sample in $B_i$ and $b$ one in $B_{i+1}$. Then $|b-x_i|\le|b-x_{i+1}|+|x_{i+1}-x_i|\le\delta$, and $|a-x_i|\le\delta/2$.
3. Both $a$ and $b$ lie in the ball of radius $\delta$ about $x_i$, which is free. A ball is convex, so the whole segment $ab$ is free. Its length is at most $\delta/2+\delta/2+\delta/2=\tfrac32\delta$, so PRM tries this edge if $r\ge\tfrac32\delta$.
4. Hence PRM succeeds if each of the $K-1$ intermediate balls contains a sample. A uniform sample falls in a given ball with probability $p=\mathrm{vol}(B)/\mathrm{vol}(\mathcal Q)$, and all $n$ samples miss it with probability $(1-p)^n$.
5. The probability that at least one ball is empty is at most the sum of these probabilities:

$$
P_\text{fail}\le(K-1)(1-p)^n .
$$

The bound falls exponentially with $n$, so $P_\text{fail}\to0$. This property is called **probabilistic completeness**. The number $p$ is dimensionless, as it must be. In $d$ dimensions it is proportional to $\delta^d$, so narrow passages in many dimensions are the hard case. As $\delta\to0$, $p\to0$ and the bound says nothing.

## Worked example

Take the arm of the figure. Joint limits are $|\theta_1|\le180^\circ$ and $|\theta_2|\le150^\circ$, so $\mathrm{vol}(\mathcal Q)=360\cdot300=108\,000$ square degrees, of which $82\%$ is free. The start is $(0^\circ,30^\circ)$, the goal $(130^\circ,40^\circ)$. The straight segment between them is $130^\circ$ long and crosses two forbidden bands.

**Bound.** A search on a fine grid finds a path with $L=278^\circ$ and $\delta=15^\circ$. Then $K=\lceil 2\cdot278/15\rceil=38$ and $p=\pi\cdot7.5^2/108\,000=1.64\times10^{-3}$. For $n=5000$,

$$
P_\text{fail}\le37\,(1-0.00164)^{5000}=0.010 .
$$

**Experiment.** Running PRM 200 times for each $n$, with $r=45^\circ$, gave these results.

| Samples $n$ | 50 | 100 | 150 | 200 | 300 | 400 |
|---|---|---|---|---|---|---|
| Runs that found a path | $0.5\%$ | $19\%$ | $65\%$ | $94\%$ | $99\%$ | $100\%$ |

A few hundred samples were enough. The bound is safe but very pessimistic, because it demands samples near one particular path.

**RRT.** With $\eta=12^\circ$ and $5\%$ goal bias, 200 runs needed a median of 340 samples. The median path was $335^\circ$ long. **Shortcutting**, which repeatedly picks two nodes of the path and joins them directly if the segment is free, reduced it to $268^\circ$. In the run of the figure the path went from $291^\circ$ to $242^\circ$.

**Spacing of the collision checks.** When the joints turn by small angles $\Delta\theta_1,\Delta\theta_2$, no point of the arm moves more than $0.70|\Delta\theta_1|+0.30|\Delta\theta_2|$ metres, with angles in radians. For a step of $1^\circ$ in $\mathcal Q$ this is at most $\sqrt{0.70^2+0.30^2}\cdot0.01745=13\unit{mm}$. Any point between two checks is within half a step of one of them, so enlarging the obstacles by $7\unit{mm}$ makes the test safe.

## Common mistakes and limits

- **Planning only for the hand.** A path that is free for the hand can drive the elbow into an obstacle.
- **Reading failure as proof.** If no path is found after $n$ samples, one may still exist. These planners cannot normally report that a problem is impossible.
- **Expecting the shortest path.** Under mild conditions the cost of plain RRT converges almost surely to a value that is *not* optimal, however long it runs. The variant RRT* also rewires nodes near each new one and converges towards the optimum.
- **Too much goal bias.** The tree then pushes repeatedly against the obstacle in front of the goal.
- **Forgetting that angles wrap.** Without joint limits, $179^\circ$ and $-179^\circ$ are $2^\circ$ apart, and the distance function must know it.
- **Mixing units in the distance.** With both sliding and revolute joints, metres and radians need weights. The choice changes which node is nearest.

The result is a path, not yet a motion: [trajectory generation](../robot-mechanics/trajectory-generation.md) adds the clock and rounds the corners, which must then be tested again for collisions. A [wheeled robot](../robot-mechanics/wheeled-mobile-robots.md) that cannot move sideways needs a local planner that respects this, because a straight segment in $\mathcal Q$ may be impossible to follow. The map of obstacles comes from sensors, for example through [simultaneous localisation and mapping](simultaneous-localisation-and-mapping.md).
