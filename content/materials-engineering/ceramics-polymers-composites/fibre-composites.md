---
id: materials-engineering/ceramics-polymers-composites/fibre-composites
title: "Fibre-reinforced composites"
summary: "Rule of mixtures along and across the fibres, load transfer from the matrix, critical length and failure."
prerequisites: [materials-engineering/mechanical-behaviour/classes-of-engineering-materials, materials-engineering/mechanical-behaviour/tensile-test]
tags: [composites, fibres, rule-of-mixtures, critical-length, anisotropy]
aliases: ["materiali compositi fibrorinforzati", "regola delle miscele", "compositi a fibre lunghe"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Fiber-reinforced composite"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fiber-reinforced_composite
    license: CC-BY-SA-4.0
    note: "Compared: both modulus formulas, shear force balance on a fibre, critical length, mean stress in a short fibre, matrix stress at the fracture strain in the strength formula, pull-out."
  - title: "Rule of mixtures"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Rule_of_mixtures
    license: CC-BY-SA-4.0
    note: "Compared: equal-strain and equal-stress derivations, their role as upper and lower bounds, and why the rule does not hold for strengths reached at different strains."
---

A bundle of carbon fibres is very strong when pulled, but it is as limp as a rope when pushed or bent. A block of epoxy keeps its shape but is neither stiff nor strong. Embed the fibres in the epoxy and each part supplies what the other lacks. The **fibres** carry most of the load. The **matrix** holds them in place, protects their surface and passes load from one fibre to the next. The result is a **fibre-reinforced composite**, one of the [classes of engineering materials](../mechanical-behaviour/classes-of-engineering-materials.md). Its properties depend strongly on direction: the fibres control its response when it is pulled along them, the matrix when it is pulled across them.

## Stiffness along and across the fibres

Consider a layer with continuous, parallel fibres. The **fibre volume fraction** $V_f$ is the volume of fibres divided by the total volume. Without voids, the matrix fraction is $V_m = 1 - V_f$. Both phases are taken as linear elastic, with Young's moduli $E_f$ and $E_m$ in $\mathrm{GPa}$, and perfectly bonded. Tension is positive.

**Load along the fibres.** Fibres and matrix are bonded side by side, so they stretch by the same strain $\varepsilon$. The force on a cross-section of area $A$ is the sum of the two parts. For parallel fibres the area fractions equal the volume fractions, so

$$
\sigma_1A = \sigma_fV_fA + \sigma_mV_mA .
$$

Divide by $A$, insert $\sigma_f = E_f\varepsilon$ and $\sigma_m = E_m\varepsilon$, and divide by $\varepsilon$:

$$
E_1 = V_fE_f + (1 - V_f)E_m .
$$

This is the **rule of mixtures**. It neglects a very small effect of the different Poisson ratios. The fibres carry the fraction $V_fE_f/E_1$ of the load.

**Load across the fibres.** Now picture the material as slabs of fibre and matrix stacked in the load direction. The same stress $\sigma_2$ passes through each slab, and the elongations add. The mean strain is therefore

$$
\varepsilon_2 = V_f\frac{\sigma_2}{E_f} + (1 - V_f)\frac{\sigma_2}{E_m}
\quad\Rightarrow\quad
\frac{1}{E_2} = \frac{V_f}{E_f} + \frac{1 - V_f}{E_m} .
$$

The first case is like springs in parallel, the second like springs in series. The second is less accurate, because real fibres are round and the stress around them is not uniform. For isotropic phases it is a lower bound, and measured values are usually higher.

**Checks.** Both formulas give $E_m$ at $V_f = 0$ and $E_f$ at $V_f = 1$. If the fibres were infinitely stiff, $E_1$ would grow without limit, but $E_2$ would only reach $E_m/(1 - V_f)$. The matrix controls the transverse stiffness.

![Left: modulus along (solid) and across (dashed) the fibres against fibre volume fraction, from the two mixture formulas with 230 GPa for the fibre and 3 GPa for the matrix; the markers show the layer of the worked example. Right: highest tensile stress that a matrix with constant interface shear stress can build up along fibres of length $l_c/2$, $l_c$ and $3l_c$, divided by the fibre strength. A fibre shorter than $l_c$ does not reach its strength.](../../../figures/materials-engineering/ceramics-polymers-composites/fibre-moduli-and-load-transfer.svg)

## Load transfer and critical length

A short fibre inside the matrix is not gripped at its ends. Load enters through **shear stress** $\tau$ on its side surface, as the matrix tries to stretch more than the fibre. Take a round fibre of diameter $d$ and length $l$, and a slice of length $\dd x$ at distance $x$ from one end. The increase of the tensile force balances the shear force on the side:

$$
\frac{\pi d^2}{4}\,\dd\sigma_f = \tau\,\pi d\,\dd x
\quad\Rightarrow\quad
\frac{\dd\sigma_f}{\dd x} = \frac{4\tau}{d} .
$$

Assume that $\tau$ is constant, as when the matrix yields in shear or the interface slides, and that no load enters through the end face. Then

$$
\sigma_f(x) = \frac{4\tau x}{d} .
$$

The stress rises from both ends and is greatest at the middle, $x = l/2$, where it can reach $2\tau l/d$. The **critical length** $l_c$ is the length at which this equals the tensile strength of the fibre $\sigma_f^*$:

$$
l_c = \frac{\sigma_f^*\,d}{2\tau} .
$$

The units agree: stress cancels and a length remains. A fibre shorter than $l_c$ is pulled out before it breaks. A longer one can be broken, but its two ends, each of length $l_c/2$, are not fully loaded. At the moment of fracture the mean stress along it is

$$
\bar\sigma_f = \frac{1}{l}\left[\sigma_f^*(l - l_c) + \tfrac12\sigma_f^*\,l_c\right] = \sigma_f^*\left(1 - \frac{l_c}{2l}\right) \qquad (l \ge l_c) .
$$

As $l$ becomes much larger than $l_c$ the mean tends to $\sigma_f^*$, the result for continuous fibres.

## Tensile strength along the fibres

In many polymer composites the fibres break at a smaller strain than the matrix. Suppose that they all break at $\varepsilon_f^* = \sigma_f^*/E_f$. At that strain the matrix carries only $\sigma_m' = E_m\varepsilon_f^*$, not its own strength $\sigma_m^*$. If there are enough fibres, the matrix cannot carry the load they release, and the composite fails at

$$
\sigma_1^* = V_f\,\sigma_f^* + (1 - V_f)\,\sigma_m' .
$$

With very few fibres the matrix may survive their fracture and carry $(1 - V_f)\,\sigma_m^*$ alone. The fibres improve on the bare matrix when $\sigma_1^* > \sigma_m^*$, that is, when

$$
V_f > \frac{\sigma_m^* - \sigma_m'}{\sigma_f^* - \sigma_m'} .
$$

Other directions fail in other ways. Tension across the fibres opens cracks in the matrix or at the interface, at a stress often below the strength of the bare matrix. Compression along the fibres can make them buckle together in a narrow band, called a kink band.

## Worked example

The data are typical of a carbon-epoxy layer: $E_f = 230\unit{GPa}$, $\sigma_f^* = 3500\unit{MPa}$, $d = 7\unit{\mu m}$, $E_m = 3\unit{GPa}$, $\sigma_m^* = 80\unit{MPa}$, $\tau = 50\unit{MPa}$ and $V_f = 0.60$.

**Stiffness.** Along the fibres

$$
E_1 = 0.60\cdot230 + 0.40\cdot3 = 139\unit{GPa} ,
$$

and the fibres carry $138/139.2 = 99\%$ of the load. Across them the formula gives $E_2 = 7.4\unit{GPa}$, about 19 times less. Carbon fibres are themselves anisotropic, and much softer across their axis. With a transverse fibre modulus of $15\unit{GPa}$ the same formula gives $5.8\unit{GPa}$.

**Stresses in service.** At a strain of $0.30\%$ the layer carries a mean stress of $418\unit{MPa}$. The fibres are at $690\unit{MPa}$ and the matrix at only $9\unit{MPa}$.

**Strength.** The fibres break at $\varepsilon_f^* = 3500/230\,000 = 1.52\%$. The matrix stress is then $\sigma_m' = 45.7\unit{MPa}$, and

$$
\sigma_1^* = 0.60\cdot3500 + 0.40\cdot45.7 = 2118\unit{MPa} .
$$

The matrix term contributes $18\unit{MPa}$, less than $1\%$. The minimum fibre fraction is $(80 - 45.7)/(3500 - 45.7) = 1.0\%$, far below practical values.

**Critical length.** The formula gives

$$
l_c = \frac{3500\cdot7}{2\cdot50} = 245\unit{\mu m} ,
$$

which is 35 fibre diameters. The efficiency $\bar\sigma_f/\sigma_f^*$ then depends on length:

| Fibre length | Mean stress at fracture / strength |
|---|---|
| $0.245\unit{mm}$ ($l_c$) | 0.50 |
| $1\unit{mm}$ | 0.88 |
| $3\unit{mm}$ | 0.96 |
| $10\unit{mm}$ | 0.99 |

Aligned fibres a few millimetres long are therefore almost as effective in strength as continuous ones, if they are well bonded.

## Common mistakes and limits

- **Using $E_1$ in every direction.** A single layer is stiff in one direction. In a [tensile test](../mechanical-behaviour/tensile-test.md) a misalignment of a few degrees already changes the result.
- **Adding the two strengths.** $V_f\sigma_f^* + V_m\sigma_m^*$ assumes that both phases reach their maximum at the same strain, which is generally false.
- **Confusing mass and volume fractions.** The formulas need volumes. Convert with the densities.
- **Raising $V_f$ without limit.** Equal round fibres can fill at most $\pi/(2\sqrt3) = 91\%$ of the volume. Well below that value it becomes difficult to wet every fibre with resin, and voids appear.
- **"A stronger interface is always better."** It shortens $l_c$, but in brittle matrices a moderate bond lets cracks turn along the fibres and fibres pull out. Both processes absorb energy.
- **Treating strength as exact.** Fibre strengths scatter and depend on length, because long fibres are more likely to contain a serious flaw. Fibres break one after another, so $\sigma_1^*$ is an estimate. Stiffness is predicted much more reliably.

To carry load in several directions, layers are stacked at different angles in [composite laminates](composite-laminates.md). The matrix brings its own limits, such as softening near the glass transition of [engineering polymers](engineering-polymers.md). Fibres in brittle matrices also improve the toughness of [engineering ceramics](engineering-ceramics.md), and steel bars in [concrete](concrete.md) use the same idea of load transfer by bond. High stiffness at low density makes these materials attractive for [aircraft structures](../../aerospace-engineering/flight-mechanics/aircraft-structures-and-flutter.md).
