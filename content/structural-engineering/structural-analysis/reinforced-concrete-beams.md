---
id: structural-engineering/structural-analysis/reinforced-concrete-beams
title: "Reinforced concrete beams"
summary: "How steel carries the tension that concrete cannot, the moment capacity of a section, and why under-reinforced beams are safer."
prerequisites: [materials-engineering/ceramics-polymers-composites/concrete, structural-engineering/strength-of-materials/stresses-in-beams]
tags: [reinforced-concrete, bending, ductility, ultimate-strength]
aliases: [travi in cemento armato, calcestruzzo armato, momento resistente]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Reinforced concrete"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Reinforced_concrete
    license: CC-BY-SA-4.0
    note: "Checked in words: under-reinforced, balanced and over-reinforced failure and their warning; similar thermal expansion of steel and concrete; bond; alkaline protection."
---

Press on a block of concrete and it carries a large load. Pull on it and it cracks at roughly a tenth of that stress. A beam has to do both, because bending squeezes one side and stretches the other. A plain concrete beam therefore breaks from its stretched side while its squeezed side is hardly working. The remedy is to place steel bars where the tension is. The concrete cracks there, as it would have done anyway, but the bars cross the cracks and take over the pull. A **reinforced concrete beam** is a partnership: concrete pushes at the top, steel pulls at the bottom, and the pair of forces resists the bending moment.

## Why the partnership works

Three facts about the materials make it possible.

- **Bond.** Ribs on the bars lock into the [concrete](../../materials-engineering/ceramics-polymers-composites/concrete.md), so between cracks the two stretch together, and force passes from one to the other.
- **Similar thermal expansion.** Both expand by about $10^{-5}$ of their length per kelvin, so changes of temperature cause little stress between them.
- **Protection.** Sound concrete is strongly alkaline, and in that environment a thin film protects the steel from [corrosion](../../physical-chemistry/electrochemistry/corrosion.md). The concrete outside the bars, called the **cover**, must be thick and dense enough to keep it so.

Hairline cracks in the tension zone are normal in service. Design limits their width; it does not forbid them.

## The section at failure

Take a rectangular section of width $b$ under a sagging moment. The bars have total area $A_s$, and their centre lies at the **effective depth** $d$ below the compressed face. Tension is positive for the steel; for concrete we quote the size of the compression. The material properties are the compressive strength of concrete $f_c$ and the yield stress $f_y$ and modulus $E_s$ of the steel, all in $\mathrm{MPa}$.

The elastic formula of [stresses in beams](../strength-of-materials/stresses-in-beams.md) does not apply here, because the section is cracked and the stresses are no longer proportional to strain. Four assumptions replace it:

1. Plane sections stay plane, so strain varies linearly over the depth.
2. Steel and concrete at the same level have the same strain.
3. Concrete in tension carries nothing.
4. The section fails when the strain at the compressed edge reaches a limit $\varepsilon_{cu}$, about $0.0035$ for ordinary concrete.

The true compressive stress follows a curve. Only the size and the position of its resultant matter, so it is common to replace it with a uniform stress $0.85f_c$ over a depth $a = 0.8x$, where $x$ is the depth of the neutral axis. Codes use this idea with slightly different coefficients.

![Top: section, strains and forces at failure, drawn to scale for the beam of the example. Bottom: moment against curvature for the same section with two amounts of steel. With 942 square millimetres the steel yields first and the beam bends a long way at nearly constant moment. With 6000 the concrete crushes at the cross while the steel is still elastic.](../../../figures/structural-engineering/structural-analysis/reinforced-section-and-ductility.svg)

## Moment capacity

Suppose that the steel yields before the concrete crushes. The forces are

$$
T = A_s f_y, \qquad C = 0.85 f_c\, b\, a .
$$

With no axial load the horizontal forces balance, $C = T$, which fixes the depth of the compressed block:

$$
a = \frac{A_s f_y}{0.85 f_c\, b} .
$$

$C$ acts at the middle of the block, $a/2$ below the top. The two equal and opposite forces form a couple with lever arm $d - a/2$, so the **moment capacity** is

$$
M_u = A_s f_y\left(d - \frac a2\right) .
$$

The assumption about yielding must now be checked. By similar triangles in the strain diagram, with $x = a/0.8$, the steel strain is

$$
\varepsilon_s = \varepsilon_{cu}\,\frac{d - x}{x} .
$$

The steel has yielded if $\varepsilon_s \ge f_y/E_s$. If it has not, its stress is $E_s\varepsilon_s$, and the balance $C = T$ becomes a quadratic equation for $x$.

## Under- and over-reinforced beams

At one particular area of steel, both limits are reached together: the concrete arrives at $\varepsilon_{cu}$ just as the steel arrives at $f_y/E_s$. Setting $\varepsilon_s = f_y/E_s$ above and solving for $x$ gives this **balanced** neutral axis,

$$
x_b = \frac{\varepsilon_{cu}}{\varepsilon_{cu} + f_y/E_s}\,d .
$$

**Less steel than this: under-reinforced.** The steel yields first. It stretches by many times its yield strain at almost constant force, cracks open and the beam sags visibly. The top of the concrete crushes only at the end. People have warning, and in a continuous structure the moment has time to move to other sections, which is the basis of [plastic analysis](plastic-analysis-of-structures.md).

**More steel: over-reinforced.** The concrete crushes while the steel is still elastic. The failure is sudden, with little deflection beforehand.

The over-reinforced beam in the figure is stronger. It is "less safe" in a precise sense: if an overload or an error brings it to its limit, it gives no notice. Codes therefore keep $x/d$ well below the balanced value. There is a lower limit too. With very little steel, the bars can be weaker than the uncracked concrete was, and the beam breaks as soon as it cracks.

## Worked example

A beam has $b = 300\unit{mm}$, total height $h = 550\unit{mm}$ and $d = 500\unit{mm}$, with three bars of diameter $20\unit{mm}$, so $A_s = 942\unit{mm^2}$. Take $f_c = 30\unit{MPa}$, $f_y = 500\unit{MPa}$ and $E_s = 200\unit{GPa}$. No safety factors are included yet.

**Forces.** $T = 942\times500 = 471\unit{kN}$, and

$$
a = \frac{471\times10^3}{0.85\times30\times300} = 61.6\unit{mm}, \qquad x = \frac{61.6}{0.8} = 77.0\unit{mm} .
$$

**Capacity.** The lever arm is $500 - 30.8 = 469.2\unit{mm}$, and

$$
M_u = 471\unit{kN} \times 0.4692\unit{m} = 221\unit{kN\,m} .
$$

**Check of yielding.** $\varepsilon_s = 0.0035\times(500 - 77)/77 = 0.0192$. Yield begins at $500/200\,000 = 0.0025$, so the steel is far beyond it and the assumption holds.

**Comparison with plain concrete.** With a tensile strength of $2.9\unit{MPa}$, the uncracked section cracks at $M = 2.9\,bh^2/6 = 43.9\unit{kN\,m}$, ignoring the bars. Three bars, about $0.6\%$ of the area $bd$, have raised the capacity five times.

**More steel.** The balanced depth is $x_b = 0.583d = 292\unit{mm}$, which corresponds to $A_s = 3570\unit{mm^2}$ and $M_u = 684\unit{kN\,m}$. Doubling the steel from $942$ to $1885\unit{mm^2}$ gives $413\unit{kN\,m}$, a gain of $87\%$: a little less than double, because the lever arm shrinks. Doubling the balanced amount, to $7140\unit{mm^2}$, gives only $771\unit{kN\,m}$, a gain of $13\%$, because the extra steel never reaches yield.

## Checks, mistakes and limits

**Dimensions.** $A_s f_y$ is $\mathrm{mm^2\times N/mm^2 = N}$, and times a length it is a moment.

**Limiting case.** For small $A_s$, $a \to 0$ and $M_u \to A_s f_y d$: the capacity is proportional to the steel, and the concrete strength hardly matters. In the example the lever arm is $94\%$ of $d$.

Mistakes to avoid:

- **Using $h$ instead of $d$.** The concrete below the bars adds nothing to the bending strength.
- **Putting the bars on the wrong side.** They belong on the stretched side: at the bottom at midspan, but at the *top* over the inner supports of a continuous beam and along a cantilever. The [moment diagram](../strength-of-materials/shear-and-moment-diagrams.md) decides.
- **Assuming that stronger concrete gives a much stronger beam.** In an under-reinforced section it only shortens $a$.
- **Skipping the strain check.** $M_u = A_sf_y(d - a/2)$ is wrong for an over-reinforced section, and errs on the unsafe side.

Bending is not the only way to fail. Near the supports, shear produces inclined cracks, which vertical loops of steel called **stirrups** must cross. The bars also need enough length beyond the point where they are used to be anchored by bond. In design, the strengths are divided and the loads multiplied by partial factors, as explained in [structural loads and safety](structural-loads-and-safety.md). Under sustained load concrete creeps, so deflections grow for years.

Reinforcement accepts cracks and controls them. [Prestressed concrete](prestressed-concrete.md) takes the next step and uses steel to prevent them in service.
