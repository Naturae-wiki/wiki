---
id: electromagnetism/maxwells-equations/field-conservation-laws
title: Electromagnetic conservation laws
summary: Conservation of field momentum and angular momentum alongside energy and charge.
prerequisites:
- electromagnetism/maxwells-equations/maxwell-stress-tensor
tags: [electromagnetism, conservation-laws, field-momentum, angular-momentum, poynting-vector, maxwells-equations]
aliases: [leggi di conservazione dell'elettromagnetismo, momento angolare del campo elettromagnetico, quantità di moto del campo]
references:
  - title: "Poynting vector"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Poynting_vector"
    license: "CC-BY-SA-4.0"
    note: "Momentum density S/c^2; circulating energy flow in crossed static fields and the angular momentum it implies; Poynting's theorem as local energy conservation."
  - title: "Maxwell stress tensor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Maxwell_stress_tensor"
    license: "CC-BY-SA-4.0"
    note: "Symmetry of the tensor; momentum conservation derived from the Lorentz force, with a term that is the rate of change of the field's momentum density."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Hang two charged cylinders on a common axis, one inside the other, with a coil between them. A steady current runs in the coil. Nothing moves. Now let the current die away. The cylinders start to turn, in opposite directions but by unequal amounts, so that the system ends up with a net rotation. Nobody has twisted it from outside. Where did the angular momentum come from?

It was there from the start, in the field. A static electric field crossed with a static magnetic field can hold angular momentum, although nothing is seen to move. If we count only the matter, momentum and angular momentum are not conserved in electromagnetism, and even Newton's third law fails. If we count the field too, the accounts balance exactly, at every point of space.

## One pattern, four laws

Every conservation law here has the same form. Some quantity has a **density** $w$ (amount per cubic metre) and a **flux** $\vec j$ (amount per square metre per second), and

$$
\frac{\partial w}{\partial t} + \nabla\cdot\vec j = \text{rate at which matter gives it to the field, per unit volume}
$$

For a fixed volume $V$ with closed boundary $\Sigma$, the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) turns this into a balance. What is inside changes by what crosses the boundary and by what is exchanged with matter.

| Quantity | Density | Flux in direction $j$ | Exchange with matter |
|---|---|---|---|
| Charge | $\rho$ | $J_j$ | none |
| Energy | $u = \frac{\varepsilon_0E^2}{2} + \frac{B^2}{2\mu_0}$ | $S_j$ | $-\vec J\cdot\vec E$ |
| Momentum, component $i$ | $g_i$ | $-T_{ij}$ | $-f_i$ |
| Angular momentum, component $i$ | $(\vec r\times\vec g)_i$ | $-M_{ij}$ | $-(\vec r\times\vec f)_i$ |

Here $\vec E$ and $\vec B$ are the total fields in vacuum, with all charges and currents (bound ones too) in $\rho$ and $\vec J$. $\vec S = \vec E\times\vec B/\mu_0$ is the [Poynting vector](poynting-theorem.md), $\vec g = \varepsilon_0\vec E\times\vec B = \vec S/c^2$ the momentum density in $\mathrm{kg/(m^2\,s)}$, $T_{ij}$ the [Maxwell stress tensor](maxwell-stress-tensor.md) in $\mathrm{N/m^2}$, and $\vec f = \rho\vec E + \vec J\times\vec B$ the force per unit volume on the charges. The position $\vec r$ is measured from a fixed origin. The last line is new. The density

$$
\vec l = \vec r\times\vec g = \varepsilon_0\,\vec r\times(\vec E\times\vec B)
$$

is in $\mathrm{kg/(m\,s)}$, that is $\mathrm{J\,s/m^3}$, and

$$
M_{ij} = \sum_{k,l}\epsilon_{ikl}\,x_k\,T_{lj}
$$

is in $\mathrm{N/m}$, a torque per unit area. The [symbol](../../geometry/vector-and-tensor-calculus/levi-civita-symbol.md) $\epsilon_{ikl}$ is $+1$ for $(1,2,3)$ and its cyclic orders, $-1$ for the other orders and 0 if two indices are equal, so $(\vec a\times\vec b)_i = \sum_{k,l}\epsilon_{ikl}a_kb_l$.

## Deriving the angular momentum law

The stress tensor page proves the momentum balance

$$
f_l = \sum_j\frac{\partial T_{lj}}{\partial x_j} - \frac{\partial g_l}{\partial t}
$$

The torque per unit volume on the charges, about the origin, is $\vec r\times\vec f$. Multiply the balance by $\epsilon_{ikl}x_k$ and sum over $k$ and $l$. Since $x_k$ is a fixed point of space, it passes through $\partial/\partial t$:

$$
(\vec r\times\vec f)_i = \sum_{j,k,l}\epsilon_{ikl}\,x_k\frac{\partial T_{lj}}{\partial x_j} - \frac{\partial l_i}{\partial t}
$$

In the first term use the product rule, with $\partial x_k/\partial x_j = \delta_{kj}$:

$$
x_k\frac{\partial T_{lj}}{\partial x_j} = \frac{\partial(x_kT_{lj})}{\partial x_j} - \delta_{kj}T_{lj}
$$

The last piece contributes $-\sum_{k,l}\epsilon_{ikl}T_{lk}$. For $i = 1$ this is $-(T_{32} - T_{23})$, and it vanishes because the stress tensor is **symmetric**. The same holds for $i = 2, 3$. What is left is

$$
(\vec r\times\vec f)_i = \sum_j\frac{\partial M_{ij}}{\partial x_j} - \frac{\partial l_i}{\partial t}
$$

which is the last line of the table. A stress tensor that was not symmetric would leave an extra torque here, which $\vec r\times\vec g$ and its flux could not account for.

**Global form.** Let $\vec P$ and $\vec L$ be the momentum and angular momentum of the matter in $V$, and suppose that only electromagnetic forces act. Then

$$
\frac{\dd}{\dd t}\left(\vec P + \int_V\vec g\,\dd V\right)_i = \oint_\Sigma\sum_jT_{ij}n_j\,\dd A,\qquad \frac{\dd}{\dd t}\left(\vec L + \int_V\vec l\,\dd V\right)_i = \oint_\Sigma\sum_jM_{ij}n_j\,\dd A
$$

with $\vers n$ the outward normal. If the system is isolated and the surface can be taken so far away that no field reaches it, the right-hand sides vanish. The sums of matter and field are then constant. Radiation that crosses $\Sigma$ carries momentum and angular momentum away, and the surface terms record it.

## Newton's third law is not the general rule

A charge $q$ moves slowly along the $x$ axis towards a second charge $q$, at a distance $d$. The second moves with the same speed $v$ along $y$. By the slow-motion form of the [Biot-Savart law](../magnetostatics/biot-savart-law.md), $\vec B = \frac{\mu_0}{4\pi}\,q\vec v\times\vers r/r^2$, the first produces no magnetic field at the place of the second, because there $\vers r$ is parallel to its velocity. The second produces $B = \mu_0qv/4\pi d^2$ at the first, which feels the magnetic force

$$
F = qvB = \frac{\mu_0q^2v^2}{4\pi d^2} = \frac{v^2}{c^2}\,\frac{q^2}{4\pi\varepsilon_0d^2}
$$

This force is along $-y$, while the electric forces between the two act along the line that joins them, the $x$ axis. Nothing balances it. So $\vec P$ is not constant, and at that instant the momentum in the field changes at the opposite rate (radiation is negligible at low speed). For two electrons at $10^6\unit{m/s}$ the magnetic force is $v^2/c^2 = 1.1\times10^{-5}$ of the electric one: small, which is why the third law works so well in ordinary mechanics.

## Worked example: the cylinders that start to turn

A long solenoid of radius $R$ with $n$ turns per metre carries the current $I$. Inside, $B = \mu_0nI$ along $\uK$; outside, $B = 0$. Two insulating cylinders of length $\ell$, free to turn, share its axis. The inner one, of radius $a < R$, has charge $+Q$ spread uniformly on its surface; the outer one, of radius $b > R$, has $-Q$. The winding is thin and has no net charge, so it does not change $\vec E$ on either side of it. We take $\ell\gg b$ and neglect the ends. By [Gauss's law](../electrostatics-in-vacuum/gauss-law.md), at distance $s$ from the axis,

$$
\vec E = \frac{Q}{2\pi\varepsilon_0\ell s}\,\vers s\quad\text{for } a < s < b
$$

and zero elsewhere.

**Angular momentum in the field.** Both fields are present only for $a < s < R$. There $\vers s\times\uK = -\vers\varphi$, so $\vec g$ circulates clockwise seen from above, and

$$
l_z = s\,g_\varphi = -\varepsilon_0\,s\,\frac{Q}{2\pi\varepsilon_0\ell s}\,\mu_0nI = -\frac{\mu_0nIQ}{2\pi\ell}
$$

the same at every point of the region. Multiplying by the volume $\pi(R^2 - a^2)\ell$,

$$
L_\text{field} = -\tfrac12\mu_0nIQ\,(R^2 - a^2)
$$

**What the cylinders receive.** Let the current fall slowly to zero, so that radiation can be neglected. By [Faraday's law](../induction/faradays-law.md) on a circle of radius $s$, the induced field is

$$
E_\varphi = -\tfrac12\mu_0n\dot I\,s\quad(s < R),\qquad E_\varphi = -\tfrac12\mu_0n\dot I\,\frac{R^2}{s}\quad(s > R)
$$

The torques about the axis are $Q\,a\,E_\varphi(a) = -\tfrac12\mu_0nQ\,a^2\dot I$ and $-Q\,b\,E_\varphi(b) = +\tfrac12\mu_0nQR^2\dot I$. Integrated in time, with $\int\dot I\,\dd t = -I$, they give

$$
L_\text{inner} = +\tfrac12\mu_0nIQ\,a^2,\qquad L_\text{outer} = -\tfrac12\mu_0nIQ\,R^2
$$

The sum is $-\tfrac12\mu_0nIQ(R^2 - a^2)$, exactly what the field held. (We have neglected the weak magnetic field of the turning cylinders themselves.) At each stage of the process the total is the same, as the figure shows.

![Left: cross-section of the solenoid (dashed) between two charged cylinders. The electric field E points outwards, the magnetic field comes out of the page (circled dots), and the momentum density g circulates clockwise between the inner cylinder and the winding. Right: while the current falls to zero, the angular momentum of the field (solid) passes to the inner cylinder (dashed) and the outer one (dash-dotted), and the total (dotted) stays constant](../../../figures/electromagnetism/maxwells-equations/field-angular-momentum-handover.svg)

**Numbers.** Take $B = 0.50\unit T$, $a = 2.0\unit{cm}$, $R = 5.0\unit{cm}$, $b = 6.0\unit{cm}$, $\ell = 0.50\unit m$, and a field of $1.0\times10^6\unit{V/m}$ at the inner cylinder. Then $Q = 2\pi\varepsilon_0a\ell E = 0.56\unit{\mu C}$, at a voltage of $22\unit{kV}$, and

$$
L_\text{field} = -\tfrac12\times0.50\times5.56\times10^{-7}\times(0.050^2 - 0.020^2)\unit{J\,s} = -2.9\times10^{-10}\unit{J\,s}
$$

The outer cylinder receives $-3.5\times10^{-10}\unit{J\,s}$. If it has a mass of $50\unit g$ it turns at $1.9\times10^{-6}\unit{rad/s}$, about one turn in 38 days. The effect is real but tiny, and it takes a careful experiment to see it.

## Checks and limiting cases

- **Dimensions.** $\mu_0nIQR^2$ is in $\mathrm{T\,C\,m^2}$, and since $\mathrm{T = N\,s/(C\,m)}$ this is $\mathrm{N\,m\,s = J\,s}$.
- **No overlap.** For $a\to R$ the region with both fields shrinks to nothing and $L_\text{field}\to0$: the two cylinders then receive opposite amounts.
- **Total momentum.** In the example $\vec g$ circulates, and its integral over the volume is zero. The field has angular momentum without net momentum.
- **Light.** A pulse of energy $W$ travelling in one direction has $g = u/c$, so its momentum is $W/c$: for $1.0\unit J$, $3.3\times10^{-9}\unit{kg\,m/s}$.

## Common mistakes and limits

- **Thinking that field momentum needs motion.** It needs only $\vec E\times\vec B\ne0$. In static fields that do no work on charges ($\vec J\cdot\vec E = 0$) the energy flux has zero divergence: it circulates, and so does the momentum density.
- **Using the fields of one body only.** $\vec g$ is quadratic, and here it comes entirely from the product of one body's $\vec E$ with another's $\vec B$.
- **Changing origin halfway.** $\vec l$ and $M_{ij}$ depend on the origin. If the total momentum is not zero, the total $\int\vec l\,\dd V$ does too.
- **Forgetting the surface term.** "Conserved" for a finite region means balanced, not constant.
- **Forgetting non-electromagnetic forces.** The forces that hold the charges on the cylinders or the coil in place must be added to the balance of matter when they come from outside.
- **Applying the formulas inside matter with free charges only.** They hold with all charges counted. How the momentum divides between field and medium is a separate question.

## Connections

The page gathers [charge conservation](../electrostatics-in-vacuum/electric-charge.md), [Poynting's theorem](poynting-theorem.md) and the [stress tensor](maxwell-stress-tensor.md), and adds the [angular momentum](../../mechanics/angular-momentum/conservation-of-angular-momentum.md) law. In mechanics each conserved quantity goes with a symmetry, by [Noether's theorem](../../mechanics/lagrangian-mechanics/noethers-theorem.md): energy with time, momentum with translations, angular momentum with rotations. The same holds for the field once it has a Lagrangian, and charge goes with gauge symmetry. In relativity the lines for energy and momentum merge into a single equation for the *electromagnetic stress-energy tensor*. The momentum carried off by waves is what makes *radiation reaction* necessary, and light can also carry angular momentum, in particular when it is *circularly polarized*.
