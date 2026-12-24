---
id: electromagnetism/electrostatics-in-vacuum/coulombs-law
title: Coulomb's law
summary: The inverse-square force between two stationary point charges, along the line joining them.
prerequisites: [electromagnetism/electrostatics-in-vacuum/electric-charge]
tags: [electromagnetism, electrostatics, inverse-square-law, superposition, force]
aliases: [legge di Coulomb, forza di Coulomb, forza elettrostatica]
references:
  - title: Coulomb's law
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Coulomb%27s_law
    license: CC-BY-SA-4.0
    note: Checked the statement, the conditions of validity, the superposition principle, the history (Priestley 1767, Robison 1769, Cavendish, Coulomb 1785) and the tested range of distances.
  - title: Vacuum permittivity
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Vacuum_permittivity
    license: CC-BY-SA-4.0
    note: Checked the CODATA 2022 value of the vacuum permittivity and its unit.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two charged bodies push or pull on each other across empty space. How hard, and in which direction? Coulomb's law answers both questions for the simplest case, two charges at rest that are small compared with the distance between them. The force points along the line joining them, it grows in proportion to each charge, and it weakens with the square of the distance. Together with the rule for adding forces, this one statement contains the whole of electrostatics in vacuum: every later result about fields, potentials and conductors can be traced back to it.

## The idea in words

The picture to keep in mind is a tug (or a shove) along a straight string stretched between the charges. Nothing else in the problem singles out a direction: two points in empty space define one line and no more, so a force that depended on anything sideways would have to prefer one side of the line over the other for no reason.

Double one charge and the force doubles, because by additivity of [charge](electric-charge.md) a doubled charge is just two single charges side by side, each feeling the original force. Double the distance and the force falls to a quarter. Like signs repel, unlike signs attract.

## Precise statement

Let point charges $q_1$ and $q_2$, in coulombs, be at rest in vacuum at positions $\vec r_1$ and $\vec r_2$, in metres. Write $\vec r_{12} = \vec r_2 - \vec r_1$ for the vector from charge 1 to charge 2, $r = |\vec r_{12}|$ for its length and $\vers r_{12} = \vec r_{12}/r$ for its direction. The force that charge 1 exerts on charge 2 is

$$
\vec F_{1\to2} = \frac{1}{4\pi\varepsilon_0}\,\frac{q_1q_2}{r^2}\,\vers r_{12}
$$

in newtons. The constant $\varepsilon_0$ is the **vacuum permittivity**, whose measured value (CODATA 2022) is

$$
\varepsilon_0 = 8.8541878188\times10^{-12}\unit{C^2/(N\,m^2)},\qquad k_e = \frac{1}{4\pi\varepsilon_0} = 8.988\times10^{9}\unit{N\,m^2/C^2}
$$

The combination $k_e$ is called the **Coulomb constant**. The factor $4\pi$ is put in by convention, so that it disappears from *Gauss's law* and from Maxwell's equations.

The signs take care of themselves. If $q_1q_2 > 0$ the force on charge 2 is along $+\vers r_{12}$, away from charge 1: repulsion. If $q_1q_2 < 0$ it points back towards charge 1: attraction.

**Superposition.** When several charges are present, the force between any two of them is not altered by the others. The force on a charge $q$ at $\vec r$ due to charges $q_1, \dots, q_N$ at $\vec r_1, \dots, \vec r_N$ is the [vector sum](../../geometry/vector-algebra/vector-addition.md)

$$
\vec F = \frac{q}{4\pi\varepsilon_0}\sum_{i=1}^{N} q_i\,\frac{\vec r - \vec r_i}{|\vec r - \vec r_i|^3}
$$

The cube in the denominator is not a new law: one factor of the distance turns $\vec r - \vec r_i$ into a unit vector, and the other two are the inverse square. Superposition is a separate experimental fact, not a consequence of the two-charge law.

## Where the law comes from

Coulomb's law is not derived from anything simpler within electrostatics; it is a summary of measurements. Joseph Priestley conjectured the inverse square in 1767, John Robison announced a measured exponent near 2.06 in 1769, and Henry Cavendish found the same dependence in the early 1770s without publishing it. Charles-Augustin de Coulomb published the law in 1785, using a torsion balance: a charged ball on an insulating rod hangs from a thin fibre, a second charged ball is brought near, and the angle of twist measures the force.

What *can* be derived is how much of the form is forced by general requirements, and how little is left to measure.

1. **Direction.** Rotate the whole apparatus about the line joining the charges. Two point charges look exactly the same afterwards, so the force must too. The only vectors unchanged by every such rotation are those along the line. Hence $\vec F_{1\to2} = f\,\vers r_{12}$ for some number $f$.
2. **Dependence on the charges.** Split $q_2$ into two parts at the same place. By superposition the force on the whole is the sum of the forces on the parts, so $f$ is additive in $q_2$, and therefore proportional to it. The same argument applied to the source charges makes it proportional to $q_1$. So $f = q_1q_2\,g(r)$.
3. **Action and reaction.** Exchanging the labels reverses the unit vector, $\vers r_{21} = -\vers r_{12}$, and leaves $q_1q_2\,g(r)$ alone, so $\vec F_{2\to1} = q_2q_1\,g(r)\,\vers r_{21} = -\vec F_{1\to2}$, which is [Newton's third law](../../mechanics/newtonian-dynamics/newtons-laws.md).
4. **Dependence on distance.** Symmetry says nothing about $g(r)$. Experiment supplies it: $g(r) = k_e/r^2$, a form that has been upheld from about $10^{-16}\unit{m}$ to $10^{8}\unit{m}$.

![Left: the forces on a charge of 5 nC due to charges of +3 nC and −2 nC, drawn to scale: the dashed arrows are the two Coulomb forces and the solid arrow is their vector sum. Right: the force between two charges against distance, relative to its value at a reference distance; doubling the distance leaves a quarter, tripling it leaves a ninth](../../../figures/electromagnetism/electrostatics-in-vacuum/coulomb-force-superposition.svg)

## Worked example: three charges

Put $q_1 = +3.0\unit{nC}$ at the origin, $q_2 = -2.0\unit{nC}$ at $x = 4.0\unit{cm}$ on the $x$ axis, and $q_3 = +5.0\unit{nC}$ at $y = 3.0\unit{cm}$ on the $y$ axis, as in the left panel. What is the force on $q_3$?

**From $q_1$.** The distance is $0.030\unit{m}$ and the charges repel, so the force points along $+\uJ$:

$$
F_{1\to3} = 8.988\times10^9\times\frac{(3.0\times10^{-9})(5.0\times10^{-9})}{(0.030)^2}\unit{N} = 1.498\times10^{-4}\unit{N}
$$

**From $q_2$.** The distance is $\sqrt{0.040^2 + 0.030^2}\unit{m} = 0.050\unit{m}$, and the magnitude is

$$
F_{2\to3} = 8.988\times10^9\times\frac{(2.0\times10^{-9})(5.0\times10^{-9})}{(0.050)^2}\unit{N} = 3.595\times10^{-5}\unit{N}
$$

The charges attract, so the force points from $q_3$ towards $q_2$, along the unit vector $(0.040\,\uI - 0.030\,\uJ)/0.050 = 0.80\,\uI - 0.60\,\uJ$.

**Sum by components.**

$$
F_x = 0.80\times3.595\times10^{-5}\unit{N} = 2.88\times10^{-5}\unit{N}
$$

$$
F_y = 1.498\times10^{-4}\unit{N} - 0.60\times3.595\times10^{-5}\unit{N} = 1.282\times10^{-4}\unit{N}
$$

The magnitude is $\sqrt{F_x^2 + F_y^2} = 1.31\times10^{-4}\unit{N}$, at $77^\circ$ above the $x$ axis. Adding the two magnitudes would have given $1.86\times10^{-4}\unit{N}$, which is wrong: forces add as vectors.

## Worked example: measuring a charge with two threads

Two identical small balls, each of mass $m = 0.10\unit{g}$, hang from one point on threads of length $L = 0.50\unit{m}$. Given equal charges $q$, they swing apart until each thread makes an angle $\theta = 10^\circ$ with the vertical. Three forces balance on each ball: the tension $T$, the weight $mg$ and the horizontal electric force $F$. Vertically $T\cos\theta = mg$, horizontally $T\sin\theta = F$; dividing,

$$
F = mg\tan\theta = (1.0\times10^{-4}\unit{kg})(9.81\unit{m/s^2})\tan10^\circ = 1.73\times10^{-4}\unit{N}
$$

The distance between the balls is $r = 2L\sin\theta = 0.174\unit{m}$. Solving Coulomb's law for the charge,

$$
q = r\sqrt{\frac{F}{k_e}} = 0.174\unit{m}\times\sqrt{\frac{1.73\times10^{-4}\unit{N}}{8.988\times10^9\unit{N\,m^2/C^2}}} = 2.4\times10^{-8}\unit{C}
$$

about $24\unit{nC}$, or $1.5\times10^{11}$ elementary charges. The angle does not tell us the sign.

## Checks and orders of magnitude

- **Dimensions.** $q_1q_2/(\varepsilon_0r^2)$ has units $\mathrm{C^2}/[\mathrm{C^2/(N\,m^2)}\cdot\mathrm{m^2}] = \mathrm{N}$.
- **Limits.** As $r \to \infty$ the force vanishes, but slowly, with no distance beyond which it is strictly zero. If either charge goes to zero, so does the force.
- **A coulomb is huge.** Two charges of $1\unit{C}$ a kilometre apart would repel with $k_e/(10^3\unit{m})^2\times1\unit{C^2} \approx 9.0\times10^{3}\unit{N}$, the weight of almost a tonne. The static charges of everyday objects and tabletop experiments are typically nanocoulombs to microcoulombs.
- **Comparison with gravity.** [Universal gravitation](../../mechanics/gravitation-and-central-forces/universal-gravitation.md) has the same inverse-square form, so for a proton and an electron the ratio of the two forces does not depend on distance: $k_ee^2/(Gm_pm_e) \approx 2.3\times10^{39}$. At $5.29\times10^{-11}\unit{m}$, the radius of a hydrogen atom, the electric force is $8.2\times10^{-8}\unit{N}$. Gravity wins on the scale of planets only because planets are almost perfectly neutral.

## Common mistakes and limits of the model

- **Using signs twice.** Either put signed charges in the vector formula, or compute magnitudes and decide the direction from attraction or repulsion. Doing both reverses the answer for unlike charges.
- **Thinking the larger charge pushes harder.** The two forces are equal and opposite whatever the charges; the accelerations differ only through the masses.
- **Forgetting to square the distance**, or using the distance from the origin instead of the distance between the charges.
- **Applying it to extended bodies.** The formula is for points. It also holds exactly between two uniformly charged spheres that do not overlap, with $r$ measured between centres, by the same [shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md) as for gravity. Two metal spheres close together are different: each rearranges the charge on the other, and the force is no longer that of two points at the centres.
- **Applying it to moving charges.** The law is for charges at rest. For slow motion it is a good approximation; for fast or accelerating charges, magnetic forces and the finite speed of light matter.
- **Applying it unchanged inside matter.** In water or glass the molecules respond to the charges and weaken the net force; the law still holds for every charge involved, but there are now very many of them.

## Connections

Coulomb's law builds on [electric charge](electric-charge.md): additivity makes the force proportional to each charge. Dividing the force by the charge that feels it gives the *electric field*, which turns the sum over charges into a property of space. The inverse square is exactly what makes *Gauss's law* true, and because the force is central it is a [conservative force](../../mechanics/work-and-energy/conservative-forces.md), which leads to the *electric potential*. The same force, acting between an alpha particle and a nucleus, produces [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md).
