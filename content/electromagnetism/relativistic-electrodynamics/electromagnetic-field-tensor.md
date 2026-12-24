---
id: electromagnetism/relativistic-electrodynamics/electromagnetic-field-tensor
title: Electromagnetic field tensor
summary: The antisymmetric tensor that unifies the electric and magnetic fields and shows how they mix under boosts.
prerequisites:
- electromagnetism/maxwells-equations/maxwells-equations
- electromagnetism/magnetostatics/lorentz-force
tags: [electromagnetism, relativity, field-tensor, lorentz-transformations, lorentz-invariants, lorentz-force]
aliases: [tensore del campo elettromagnetico, tensore elettromagnetico, tensore di Faraday]
references:
- title: Electromagnetic tensor
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Electromagnetic_tensor
  license: CC-BY-SA-4.0
  note: Checked that the tensor is antisymmetric of rank two, the signature (+,-,-,-), the two invariants and the determinant as the square of the second, and the roles of Minkowski and Sommerfeld.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A charge flies past a magnet and is deflected. In the laboratory the cause is the magnetic force $q\vec v\times\vec B$. Now ride along with the charge. For you it is at rest, and a magnetic field does nothing to a charge at rest. Yet it starts to move sideways. In your frame there must be an *electric* field, where the laboratory saw only a magnetic one.

So "electric" and "magnetic" are not two things present in space, on which everyone agrees. They are two aspects of one thing, seen in different proportions by observers in relative motion, as width and depth of a box change when we walk round it. The box is described by one object with six components, the **electromagnetic field tensor**. This page finds it from the [Lorentz force](../magnetostatics/lorentz-force.md), and with it the rule for passing from one observer to another.

## What we need from relativity

By the [postulates of special relativity](../../relativity/special-relativity/postulates-of-special-relativity.md) the laws of physics have the same form in all inertial frames. The tool that makes this visible is the *four-vector*: four components $a^\mu$, with $\mu = 0$ for time and $1, 2, 3$ for $x, y, z$, that change like $(ct, x, y, z)$. For a frame $S'$ that moves at velocity $v = \beta c$ along $x$,

$$
a'^0 = \gamma(a^0 - \beta a^1),\quad a'^1 = \gamma(a^1 - \beta a^0),\quad a'^2 = a^2,\quad a'^3 = a^3,\qquad \gamma = \frac{1}{\sqrt{1 - \beta^2}}
$$

In short $a'^\mu = \Lambda^\mu{}_\nu a^\nu$, where an index that appears twice, once up and once down, is summed. The upper numbers are indices, not powers. Lowering an index changes the sign of the space components: $a_0 = a^0$, $a_i = -a^i$ for $i = 1, 2, 3$. This is the *signature* $(+,-,-,-)$. The combination $a^\mu b_\mu = a^0b^0 - \vec a\cdot\vec b$ is the same in all frames.

Two four-vectors describe a particle of mass $m$ and velocity $\vec u$. The *four-velocity* is $u^\mu = \gamma_u(c, \vec u)$ and the *four-momentum* is $p^\mu = mu^\mu = (\mathcal E/c, \vec p)$, with $\mathcal E$ the energy including the rest energy, and $\gamma_u = 1/\sqrt{1 - u^2/c^2}$. The *proper time* $\tau$, shown by a clock on the particle, satisfies $\dd t = \gamma_u\,\dd\tau$.

## Finding the tensor from the force

For a charge $q$ experiment gives

$$
\frac{\dd\vec p}{\dd t} = q(\vec E + \vec u\times\vec B),\qquad \frac{\dd\mathcal E}{\dd t} = q\vec E\cdot\vec u
$$

(the magnetic force does no work). Multiply both by $\gamma_u$ to pass to $\dd\tau$, and divide the second by $c$:

$$
\frac{\dd p^0}{\dd\tau} = \frac qc\,\gamma_u\vec u\cdot\vec E,\qquad \frac{\dd\vec p}{\dd\tau} = q\left(\gamma_u\vec E + \gamma_u\vec u\times\vec B\right)
$$

The right-hand sides are linear in the components of the four-velocity. So they can be written

$$
\frac{\dd p^\mu}{\dd\tau} = q\,F^{\mu\nu}u_\nu,\qquad u_\nu = \gamma_u(c, -u_x, -u_y, -u_z)
$$

with sixteen coefficients $F^{\mu\nu}$ that depend on the fields but not on the velocity. Read them off.

- $\mu = 0$: we need $\sum_iF^{0i}(-\gamma_uu_i) = \gamma_u\vec u\cdot\vec E/c$, and no term in $c$. So $F^{00} = 0$ and $F^{0i} = -E_i/c$.
- $\mu = 1$: we need $\gamma_u(E_x + u_yB_z - u_zB_y)$. The term with $u_0 = \gamma_uc$ gives $F^{10} = E_x/c$, the one with $u_2 = -\gamma_uu_y$ gives $F^{12} = -B_z$, the one with $u_3$ gives $F^{13} = B_y$. There is no term in $u_x$, so $F^{11} = 0$.
- $\mu = 2, 3$ follow by exchanging the axes in cyclic order.

The result, with $\mu$ as the row and $\nu$ as the column, is

$$
F^{\mu\nu} = \begin{pmatrix} 0 & -E_x/c & -E_y/c & -E_z/c\\ E_x/c & 0 & -B_z & B_y\\ E_y/c & B_z & 0 & -B_x\\ E_z/c & -B_y & B_x & 0\end{pmatrix}
$$

All entries are in tesla, since $\mathrm{(V/m)/(m/s) = T}$.

**Why it is antisymmetric.** $F^{\nu\mu} = -F^{\mu\nu}$, and this is no accident. The rest mass is constant, so $p^\mu p_\mu = m^2c^2$ does not change, and $u_\mu\,\dd p^\mu/\dd\tau = 0$. Hence $F^{\mu\nu}u_\mu u_\nu = 0$ for every possible $u$, which forces the symmetric part of $F$ to vanish. An antisymmetric $4\times4$ array has six independent entries: just enough for $\vec E$ and $\vec B$.

## How the fields transform

The charge $q$ is the same for all observers, and $p^\mu$ and $u^\mu$ are four-vectors. If the force law is to hold in every inertial frame and for every velocity, $F$ must transform with one factor $\Lambda$ for each index:

$$
F'^{\mu\nu} = \Lambda^\mu{}_\alpha\Lambda^\nu{}_\beta F^{\alpha\beta}
$$

This is what it means to be a **tensor** of rank two. For the boost along $x$ the non-zero coefficients are $\Lambda^0{}_0 = \Lambda^1{}_1 = \gamma$, $\Lambda^0{}_1 = \Lambda^1{}_0 = -\gamma\beta$ and $\Lambda^2{}_2 = \Lambda^3{}_3 = 1$. Three examples show the pattern:

$$
\frac{E'_x}{c} = F'^{10} = \gamma^2F^{10} + \gamma^2\beta^2F^{01} = \gamma^2(1 - \beta^2)\frac{E_x}{c} = \frac{E_x}{c}
$$

$$
\frac{E'_y}{c} = F'^{20} = \gamma F^{20} - \gamma\beta F^{21} = \gamma\left(\frac{E_y}{c} - \beta B_z\right)
$$

$$
B'_z = F'^{21} = \gamma F^{21} - \gamma\beta F^{20} = \gamma\left(B_z - \frac{\beta E_y}{c}\right)
$$

(In the first, the terms with $F^{00}$ and $F^{11}$ are zero.) The other components go in the same way. For a frame moving at $\vec v$ in any direction, with $\parallel$ and $\perp$ referring to $\vec v$,

$$
\vec E'_\parallel = \vec E_\parallel,\qquad \vec E'_\perp = \gamma\left(\vec E + \vec v\times\vec B\right)_\perp
$$

$$
\vec B'_\parallel = \vec B_\parallel,\qquad \vec B'_\perp = \gamma\left(\vec B - \frac{\vec v\times\vec E}{c^2}\right)_\perp
$$

Lengths shrink *along* the motion; fields change *across* it.

## What all observers agree on

Combinations with no free index are the same in every frame. With $F_{\mu\nu}$ obtained by lowering both indices (the entries with $E$ change sign, those with $B$ don't), the sum of the products of corresponding entries is

$$
F_{\mu\nu}F^{\mu\nu} = 2\left(B^2 - \frac{E^2}{c^2}\right)
$$

Each $B$ component appears twice with a plus sign, each $E$ component twice with a minus. A second invariant is $\vec E\cdot\vec B$. Its square is contained in the determinant, $\det F = (\vec E\cdot\vec B)^2/c^2$, which is invariant because $\det\Lambda = 1$. The sign is preserved too, since a boost can be built up continuously from $\beta = 0$.

Consequences follow without calculation:

- If $E > cB$ in one frame, it is so in all: no observer sees a purely magnetic field.
- If $\vec E\perp\vec B$ and $E \ne cB$, there is a frame where the smaller of $E$ and $cB$ is zero.
- In a plane light wave $E = cB$ and $\vec E\perp\vec B$. Both invariants vanish, for everyone. No boost turns light into a static field.

![Left: for crossed fields with E equal to half of cB, the fields seen from a frame moving at speed beta c along the direction of E cross B. The electric field (dashed) vanishes at beta = 0.5, where the magnetic field (solid) is smallest. Right: the same states as points in the plane of E'/c and B'. A change of frame moves the point along a hyperbola, on which the difference of the squares is constant](../../../figures/electromagnetism/relativistic-electrodynamics/boost-of-crossed-fields.svg)

## Worked examples

**Walking past a wire.** At $5.0\unit{cm}$ from a long wire with $10\unit A$, $B = \mu_0I/2\pi r = 40\unit{\mu T}$, and $\vec E = 0$ in the laboratory if the wire is neutral there. An observer moving parallel to it at $100\unit{m/s}$ finds an electric field $E' = \gamma vB = 4.0\unit{mV/m}$ as well, perpendicular to the velocity. $B'$ differs from $B$ by the factor $\gamma$, about $1 + 6\times10^{-14}$.

**Removing the electric field.** Let $\vec E = E\,\uJ$ with $E = 3.0\times10^5\unit{V/m}$ and $\vec B = B\,\uK$ with $B = 2.0\unit{mT}$. Then $cB = 6.0\times10^5\unit{V/m} > E$. $E'_y = \gamma(E - vB)$ vanishes for

$$
v = \frac EB = 1.5\times10^8\unit{m/s},\qquad \beta = 0.50
$$

along $+x$. The magnetic field there is $\gamma(B - vE/c^2) = \gamma B(1 - \beta^2) = B/\gamma = 1.73\unit{mT}$. The invariant confirms it: $\sqrt{B^2 - E^2/c^2} = 1.73\unit{mT}$. In that frame a charge moves on circles or helices. Seen from the laboratory, the circles drift at $1.5\times10^8\unit{m/s}$.

**The field of a fast charge.** In the rest frame of a proton there is only the Coulomb field, $1.44\times10^9\unit{V/m}$ at $1.0\unit{nm}$. Let it fly past at $0.90c$, so $\gamma = 2.29$. At the moment when it is nearest to a point $1.0\unit{nm}$ to the side of its path, the distance is transverse and the same in both frames. The field there is $E = \gamma\times1.44\times10^9 = 3.3\times10^9\unit{V/m}$, and there is a magnetic field $B = vE/c^2 = 9.9\unit T$.

## Checks

- **Low speed.** For $v\ll c$, $\vec E' \approx \vec E + \vec v\times\vec B$: the field that a slow moving observer must find in order to explain the Lorentz force as a push on a charge at rest.
- **Force on a charge at rest.** With $u_\nu = (c, 0, 0, 0)$, $\dd p^i/\dd\tau = qF^{i0}c = qE_i$.
- **Return.** Changing $\vec v$ into $-\vec v$ and transforming the primed fields gives back the original ones.

## Common mistakes

- **Transforming $\vec E$ as the space part of a four-vector.** It isn't one. The component *along* the motion is unchanged, the opposite of what happens to a displacement.
- **Forgetting that the fields must be compared at the same event.** $\vec E'$ at $(t', \vec r\,')$ corresponds to $\vec E$ and $\vec B$ at the matching $(t, \vec r)$.
- **Copying signs between books.** With the signature $(-,+,+,+)$ or another order of indices, some entries change sign. The transformation of $\vec E$ and $\vec B$ doesn't depend on such choices.
- **Saying that magnetism is "only" an effect of relativity on electricity.** If $cB > E$, no frame removes $\vec B$. Neither field is more fundamental.

Hermann Minkowski introduced the four-dimensional formulation of relativity, on which this description rests, and Arnold Sommerfeld developed it further.

## Connections

The page takes the Lorentz force and asks that it hold in all frames. The other half of the theory, [Maxwell's equations](../maxwells-equations/maxwells-equations.md), becomes two short tensor equations for $F^{\mu\nu}$ in the *covariant formulation of Maxwell's equations*. The invariant $F_{\mu\nu}F^{\mu\nu}$ is the core of the *Lagrangian of the electromagnetic field*, and products of two $F$ give the *electromagnetic stress-energy tensor*.
