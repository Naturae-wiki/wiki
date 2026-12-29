---
id: materials-engineering/mechanical-behaviour/tensile-test
title: "Tensile test"
summary: "The stress-strain curve of a metal: elastic modulus, yield strength, necking, ductility, and engineering against true stress."
prerequisites: [materials-engineering/mechanical-behaviour/classes-of-engineering-materials, continuum-mechanics/stress-and-constitutive-laws/elastic-moduli]
tags: [tensile-test, yield-strength, necking, ductility, true-stress]
aliases: ["prova di trazione", "curva sforzo-deformazione", "strizione"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Tensile testing"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Tensile_testing
    license: CC-BY-SA-4.0
    note: "Checked: engineering stress uses the nominal cross-section, strain the initial gauge length; gauge ratios L0/D0 = 5.00 and L0/sqrt(A0) = 5.65; standards ISO 6892-1 and ASTM E8."
---

Pull a metal bar slowly until it breaks, and record the force and the elongation all the way. At first the bar stretches like a very stiff spring and would return to its original length if released. Then it begins to stretch permanently, and the force needed to continue rises more slowly. At some point the force reaches a maximum, one short part of the bar becomes visibly thinner, and the bar breaks there. This is the **tensile test**. One specimen gives the stiffness of the metal, the stress at which it deforms permanently, the largest load it carries, and how far it stretches before breaking. It is the usual first measurement for comparing the metals described in [classes of engineering materials](classes-of-engineering-materials.md).

## From force to stress and strain

The specimen has a uniform middle part with initial cross-section $A_0$ and wider ends for the grips. On the uniform part a **gauge length** $L_0$ is marked, and an extensometer measures its elongation $\Delta L = L - L_0$ under the force $F$. To remove the size of the specimen, define the **engineering stress** and the **engineering strain**

$$
\sigma = \frac{F}{A_0}, \qquad \varepsilon = \frac{L - L_0}{L_0} .
$$

Stress is in $\mathrm{MPa}$, with $1\unit{MPa} = 1\unit{N/mm^2}$ and tension positive. Strain has no unit. Both use the *initial* dimensions, which is convenient but becomes misleading at large strain. The **true stress** and **true strain** use the current area $A$ and length $l$:

$$
\sigma_t = \frac FA, \qquad \varepsilon_t = \int_{L_0}^{L}\frac{\dd l}{l} = \ln\frac{L}{L_0} = \ln(1 + \varepsilon) .
$$

The integral adds up small elongations, each divided by the length at that moment.

Plastic deformation of a dense metal leaves its volume almost unchanged. If the strain is also uniform along the gauge length, $AL = A_0L_0$, so $A = A_0/(1 + \varepsilon)$ and

$$
\sigma_t = \frac{F}{A_0}\,(1 + \varepsilon) = \sigma\,(1 + \varepsilon) .
$$

For small strain, $\varepsilon \to 0$, true and engineering values coincide, which is why elastic design does not distinguish them.

## Reading the curve

- **Young's modulus** $E$ is the slope $\sigma/\varepsilon$ of the initial straight part, as defined in [elastic moduli](../../continuum-mechanics/stress-and-constitutive-laws/elastic-moduli.md).
- **Yield strength** marks the start of permanent deformation. In many metals the curve bends gradually, so a convention is needed. The **proof strength** $R_{p0.2}$ is the stress where the curve meets a line of slope $E$ shifted by a strain of $0.002$. Unloading from that point leaves a permanent strain of about $0.2\%$. Low-carbon steels often show instead a sharp yield point followed by a plateau.
- **Tensile strength** $R_m = F_\text{max}/A_0$ is the maximum of the engineering stress.
- **Ductility** is given by the **elongation after fracture**, $(L_u - L_0)/L_0$, and by the **reduction of area**, $(A_0 - A_u)/A_0$. Here $L_u$ is the gauge length measured with the broken halves fitted together, and $A_u$ is the smallest area at the break.

Between yield and maximum load the metal undergoes [work hardening](../microstructure-and-metals/strengthening-of-metals.md): dislocations multiply and obstruct each other, so more stress is needed to go on.

![Stress-strain curves of the model steel used in this page. Left: engineering stress against engineering strain, and true stress against true strain, drawn up to the start of necking. The dashed part after the maximum is a sketch between the maximum and the measured fracture point. Right: the start of the engineering curve, with the offset line that defines the proof strength of 253 MPa.](../../../figures/materials-engineering/mechanical-behaviour/tensile-curve-engineering-true.svg)

## Why the bar necks

After the maximum the engineering stress falls, although the metal has not become weaker. Two effects compete. Stretching hardens the metal, which raises the force it can carry, and also thins the bar, which lowers it. While hardening wins, deformation is stable: a section that becomes slightly thinner is also harder, so the next deformation happens elsewhere. When thinning wins, the thinner section keeps deforming alone and a **neck** grows.

The change occurs at maximum force. From $F = \sigma_tA$,

$$
\dd F = A\,\dd\sigma_t + \sigma_t\,\dd A = 0
\quad\Rightarrow\quad
\frac{\dd\sigma_t}{\sigma_t} = -\frac{\dd A}{A} .
$$

At constant volume $Al$ is constant, so $A\,\dd l + l\,\dd A = 0$ and $-\dd A/A = \dd l/l = \dd\varepsilon_t$. Therefore

$$
\frac{\dd\sigma_t}{\dd\varepsilon_t} = \sigma_t .
$$

This is **Considère's criterion**: necking starts when the hardening rate has fallen to the value of the true stress.

Many metals follow approximately the **Hollomon law** $\sigma_t = K\varepsilon_t^{\,n}$ in the plastic range, with a strength coefficient $K$ in $\mathrm{MPa}$ and a dimensionless hardening exponent $n$. Here the small elastic strain is included in $\varepsilon_t$. Its derivative is $nK\varepsilon_t^{\,n-1} = n\sigma_t/\varepsilon_t$, and setting this equal to $\sigma_t$ gives

$$
\varepsilon_t = n .
$$

A metal that hardens more strongly stretches further before it necks. The tensile strength follows from $\sigma = \sigma_t/(1+\varepsilon) = \sigma_te^{-\varepsilon_t}$ at $\varepsilon_t = n$:

$$
R_m = K n^n e^{-n} .
$$

As a limiting case, $n \to 0$ gives $n^n \to 1$ and $R_m \to K$: a metal without hardening necks as soon as it yields.

## Worked example

A round steel specimen has diameter $d_0 = 10.0\unit{mm}$ and gauge length $L_0 = 50\unit{mm}$, so $A_0 = \pi d_0^2/4 = 78.5\unit{mm^2}$. The numbers below are invented but realistic, and follow Hollomon's law with $K = 800\unit{MPa}$ and $n = 0.20$.

**Modulus.** At $F = 10.0\unit{kN}$ the extensometer reads $0.0303\unit{mm}$. Then $\sigma = 10\,000/78.54 = 127\unit{MPa}$, $\varepsilon = 0.0303/50 = 6.06\times10^{-4}$, and $E = 210\unit{GPa}$. An error of only $0.003\unit{mm}$ in the elongation would change $E$ by about $10\%$.

**Proof strength.** The offset line meets the curve at $F = 19.85\unit{kN}$, so $R_{p0.2} = 253\unit{MPa}$. The total strain there is $0.002 + 253/210\,000 = 0.0032$.

**Tensile strength.** The largest force is $37.28\unit{kN}$, so $R_m = 475\unit{MPa}$. The formula agrees: $800\cdot0.20^{0.20}\cdot e^{-0.20} = 475\unit{MPa}$. The engineering strain there is $e^{0.20} - 1 = 0.221$, and the true stress is $475\cdot1.221 = 580\unit{MPa}$, already $22\%$ above the engineering value.

**Fracture.** The bar breaks at $24.0\unit{kN}$ with final gauge length $66.0\unit{mm}$ and neck diameter $6.0\unit{mm}$. The elongation is $16.0/50 = 32\%$ and the reduction of area is $1 - (6.0/10.0)^2 = 64\%$. The engineering stress has dropped to $306\unit{MPa}$, but the neck has an area of only $28.3\unit{mm^2}$ and carries an average true stress of $849\unit{MPa}$. The metal at the neck was still hardening when it broke.

**Strain at the neck.** The length gives $\ln(66.0/50) = 0.28$, an average over the gauge length. The area gives the local value, $\ln(A_0/A_u) = \ln(78.5/28.3) = 1.02$, more than three times larger.

## Common mistakes and limits

- **"The metal weakens after the maximum."** The force falls because the neck shrinks faster than the metal hardens.
- **Using $\sigma(1+\varepsilon)$ after necking.** The formula needs uniform strain. Afterwards the area of the neck must be measured. Even $F/A$ is then only an average, because the curved neck adds sideways tension inside; Bridgman's correction estimates this effect.
- **Comparing elongations of different gauge lengths.** Uniform stretching contributed $11.1\unit{mm}$ above and the neck $4.9\unit{mm}$. On a gauge length of $100\unit{mm}$ the same neck would give $(22.1 + 4.9)/100 = 27\%$ instead of $32\%$. For this reason standards such as ISO 6892-1 use proportional specimens, commonly with $L_0 = 5.65\sqrt{A_0}$, which is $L_0 = 5d_0$ for a round bar.
- **Finding $E$ from the movement of the grips.** That movement includes the stretch of the machine and the specimen ends, so $E$ comes out too low.
- **Treating the results as constants of the metal.** They depend on temperature, strain rate and heat treatment. For most metals $E$ changes much less with heat treatment than $R_{p0.2}$ and $R_m$ do.

The test uses one slow, steadily increasing load in one direction. Yielding under combined stresses needs the criteria of [plasticity](../../continuum-mechanics/stress-and-constitutive-laws/plasticity.md). Repeated loads can break a part well below $R_m$ ([fatigue](fatigue-of-materials.md)), and at high temperature a constant load can deform it slowly ([creep](creep-of-materials.md)). When a specimen cannot be cut from the part, [hardness testing](hardness-testing.md) gives a quick estimate of its strength.
