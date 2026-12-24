---
id: condensed-matter-physics/topological-phases/integer-quantum-hall-effect
title: Integer quantum Hall effect
summary: Quantization of Hall conductance in integer multiples of e squared over h for a two-dimensional electron gas in strong field.
prerequisites:
  - condensed-matter-physics/semiconductors/two-dimensional-electron-gas
  - condensed-matter-physics/electrons-in-solids/hall-effect
  - condensed-matter-physics/topological-phases/chern-number
tags: [condensed-matter, quantum-hall-effect, landau-levels, edge-states, metrology]
aliases: [effetto Hall quantistico intero, effetto Hall quantistico]
references:
  - title: Quantum Hall effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_Hall_effect
    license: CC-BY-SA-4.0
    note: Checked the 1975 and 1978 precursors, von Klitzing's 1980 result and 1985 prize, the value of h/e² after 2019, the role of localized states and the link with Chern numbers.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In a weak magnetic field the Hall resistance of a conductor grows in proportion to the field. In a thin electron layer, at low temperature and in a strong field, it grows in steps. On each step it equals $h/e^2$ divided by an integer, and the agreement has been tested to better than one part in a billion. The value does not depend on the material, the shape or the details of the impurities. On the same steps the ordinary resistance vanishes. Klaus von Klitzing found the exact quantization in 1980 and received the Nobel Prize in 1985.

## The idea in words

In a strong field the electrons of a layer occupy Landau levels, separated by gaps. When a whole number of levels is full, the electrons cannot scatter into nearby empty states. The current then flows without dissipation, at right angles to the electric field, and each full level contributes the same conductance $e^2/h$.

This explains the *values*, not the *steps*. A whole number of full levels occurs only at isolated values of the field, while the resistance stays constant over wide intervals. The missing ingredient is disorder. Impurities broaden each level and trap most of its states in small regions. Filling or emptying trapped states does not change the current. The Hall conductance changes only when the Fermi energy passes the few states that extend across the sample.

## Precise statement

Let $n$ be the number of electrons per unit area, in $\mathrm{m^{-2}}$, and $B$ the field along $+z$, perpendicular to the layer. Each *Landau level* of one spin direction holds $eB/h$ electrons per unit area. The **filling factor** is

$$
\nu = \frac{nh}{eB} ,
$$

a pure number. In a layer the current density $\vec j$ is a current per unit width, in $\mathrm{A/m}$, and resistivities are in ohms. With current along $x$ and no current along $y$, let $\mathcal E_x$ and $\mathcal E_y$ be the components of the electric field. When $\nu$ is near an integer $C$, and the temperature is low enough,

$$
\frac{\mathcal E_y}{j_x} = -\frac{h}{Ce^2},\qquad \frac{\mathcal E_x}{j_x} = 0 .
$$

The sign is that of the [Hall effect](../electrons-in-solids/hall-effect.md) of electrons. In a rectangular bar the Hall voltage is $\mathcal E_y$ times the width $w$ and the current is $I = j_xw$, so the *resistance* $|V_\text H|/I$ equals the resistivity. The geometry drops out. The unit is the **von Klitzing constant**

$$
R_\text K = \frac h{e^2} = 25\,812.807\unit\Omega .
$$

## Without disorder there are no steps

Suppose the layer is perfectly uniform. In crossed fields all electrons drift with velocity $\vec{\mathcal E}\times\vec B/B^2$, for any filling. In the steady state

$$
\vec j = -\frac{ne}B\,\vec{\mathcal E}\times\vers z = -\nu\,\frac{e^2}h\,\vec{\mathcal E}\times\vers z .
$$

The Hall resistance is $B/(ne) = h/(\nu e^2)$. This is the classical straight line. It passes through the quantized values at integer $\nu$ and nothing happens there. An explanation of the plateaus must therefore use a sample that is not uniform.

If $\nu = C$ is an integer, the formula agrees with $\vec j = -\tfrac{e^2}hC\,\vec{\mathcal E}\times\vers z$ from the [Chern number](chern-number.md) page, with $1$ for each full level. The relation is antisymmetric: $\mathcal E_x = 0$ when $j_y = 0$. Both the resistivity and the conductivity along the current vanish. They can vanish together because the current is perpendicular to the field.

## Why the conductance is quantized with disorder

**Laughlin's argument.** Roll the layer into a cylinder of circumference $L_y$, with $B$ perpendicular to its surface everywhere and a voltage $V$ between its two rims. Thread a magnetic flux $\Phi$ along the axis and increase it slowly from $0$ to $h/e$. The vector potential around the cylinder grows by $\Phi/L_y$. Extended states feel it. In a clean layer the centre $x_k$ of each orbit moves by

$$
\Delta x = -\frac{\Phi}{BL_y} = -\frac h{eBL_y}\qquad\text{at }\Phi = h/e ,
$$

which is the distance between neighbouring centres. The set of states is the same as before, but each full level has shifted by one place: one electron per level has passed from one rim to the other.

With disorder the shifts are not uniform. A flux $h/e$ can still be removed by a change of the phases of the wave functions, so the states at the end coincide with those at the start. A localized state does not go around the cylinder and does not notice the flux. If the Fermi energy lies among localized states, the only possible change is that a whole number $C$ of electrons has moved between the rims. The work done is $CeV$. The electromotive force $\dd\Phi/\dd t$ acting on the current $I$ around the cylinder supplies $I\,h/e$. Hence

$$
I\,\frac he = CeV\quad\Longrightarrow\quad I = C\,\frac{e^2}h\,V .
$$

While the Fermi energy moves through localized states, $C$ cannot change. This gives a plateau.

**As a Chern number.** With disorder there is no Brillouin zone. One can instead treat the whole sample as a single cell with phases $\theta_x$ and $\theta_y$ imposed between opposite sides. They play the part of $k_x$ and $k_y$, and the Berry curvature of the state of all electrons, integrated over them, is $2\pi C$.

The left panel of the figure applies this idea to electrons on a lattice of $32\times32$ sites with random energies. The conductance averaged over $40$ samples is exactly $1$ for all computed fillings from $0.75$ to $1.375$. Without disorder it would follow the dashed line.

![Left: Hall conductance against filling factor computed for a small disordered lattice. Points form flat steps at 0, 1 and 2, while the dashed line without disorder rises steadily. Right: energies of three Landau levels against the orbit centre in a strip between two walls. They are flat inside and bend upwards at the walls. Filled parts are thick, and circles mark where the two filled levels cross the Fermi energy at each edge](../../../figures/condensed-matter-physics/topological-phases/hall-plateaus-and-edges.svg)

## Edge channels

At the border of the sample the confining potential bends the levels upwards, as in the right panel. Even when the Fermi energy lies in a gap inside, every filled level crosses it at each edge. A state of energy $E_n(k)$ has velocity $\tfrac1\hbar\partial E_n/\partial k$, with opposite signs at the two edges. For $B$ along $+z$ the electrons at the left edge move towards $+y$ and those at the right edge towards $-y$.

Let the two edges be filled up to energies that differ by $eV_\text H$. The states between contribute, for each level,

$$
I = e\int\frac{\dd k}{2\pi}\,\frac1\hbar\frac{\partial E_n}{\partial k} = \frac eh\,(eV_\text H) = \frac{e^2}hV_\text H .
$$

The slope of the levels cancels between the density of states and the velocity. With $C$ levels, $I = C\,(e^2/h)V_\text H$. To lose momentum an electron would have to reach the other edge, across an insulating region. On a wide sample this does not happen, and there is no voltage drop along an edge.

## Worked example

A layer in gallium arsenide has $n = 3.0\times10^{15}\unit{m^{-2}}$ and effective mass $0.067\,m_\text e$.

| $\nu$ | $B$ | $h/\nu e^2$ | $\hbar\omega_\text c$ |
|---|---|---|---|
| $1$ | $12.41\unit T$ | $25.81\unit{k\Omega}$ | $21.4\unit{meV}$ |
| $2$ | $6.20\unit T$ | $12.91\unit{k\Omega}$ | $10.7\unit{meV}$ |
| $4$ | $3.10\unit T$ | $6.45\unit{k\Omega}$ | $5.4\unit{meV}$ |

At $\nu = 2$ both spin states of the lowest level are full and the gap is close to $\hbar\omega_\text c$. At $4.2\unit K$, $k_\text BT = 0.36\unit{meV}$, thirty times smaller. A current of $10\unit{\mu A}$ gives a Hall voltage of $129\unit{mV}$. The voltage along the bar, in the ideal case, is zero.

At $\nu = 1$ the relevant gap is not $\hbar\omega_\text c$ but the separation between the two spin states of the same level, which is smaller. Odd plateaus in this material need lower temperatures than even ones.

## Checks

**Dimensions.** $h/e^2$ has units $\mathrm{J\,s/C^2} = \mathrm{V\,s/C} = \Omega$.

**Weak field.** When $\omega_\text c\tau\ll1$, with $\tau$ the collision time, or $k_\text BT\gg\hbar\omega_\text c$, the levels overlap or are filled thermally, and the classical line $B/(ne)$ returns.

**Universality.** The quantized resistances of gallium arsenide and of graphene have been compared directly. No difference was found within a relative uncertainty of $8.6\times10^{-11}$, although the sequence of integers in graphene is different.

## Common mistakes

- **Attributing the plateaus to the gaps alone.** In a uniform layer of fixed density the line is straight. The localized states between the levels hold the Fermi energy while $B$ changes.
- **Believing that cleaner samples have wider plateaus.** Less disorder means fewer localized states and narrower integer plateaus.
- **Concluding from zero resistivity that the conductivity is infinite.** The component along the field is zero too.
- **Assigning the current to the edges alone.** The edge argument gives the total for a small voltage difference. How the current is distributed over the width depends on the potential in the sample.
- **Confusing it with superconductivity.** The energy delivered by the source is dissipated at two corners, near the contacts. The two-terminal resistance is $h/Ce^2$, not zero.

## History, use and connections

Ando, Matsumoto and Uemura had obtained integer values in an approximate calculation in 1975, and conductance measurements by Wakabayashi and Kawaji in 1978 had shown related features. Since 2019 the constants $h$ and $e$ have fixed values in the SI. The value of $R_\text K$ is therefore exact, and quantum Hall devices reproduce the ohm.

The page combines the [Hall effect](../electrons-in-solids/hall-effect.md), the [two-dimensional electron gas](../semiconductors/two-dimensional-electron-gas.md) and the [Chern number](chern-number.md). *Topological insulators* have related edge channels without a magnetic field. In very clean samples new plateaus appear at fractions such as $\nu = 1/3$, where independent electrons have no gap. That is the *fractional quantum Hall effect*, which requires the repulsion between electrons.
