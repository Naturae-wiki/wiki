---
id: condensed-matter-physics/semiconductors/pn-junction
title: p-n junction
summary: Interface between p-type and n-type material with a depletion region, a built-in potential and rectifying current-voltage behavior.
prerequisites:
  - condensed-matter-physics/semiconductors/doping
tags: [condensed-matter, semiconductors, p-n-junction, depletion-region, diode]
aliases: [giunzione p-n, giunzione pn]
references:
  - title: P–n junction
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/P%E2%80%93n_junction
    license: CC-BY-SA-4.0
    note: "Checked the abrupt-junction assumptions, bias conventions, the value 0.59 V for 1e15 per cubic cm on both sides, breakdown mechanisms and history."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Take one crystal of silicon and dope one half with acceptors and the other with donors. The boundary between the halves is a **p-n junction**. It lets current through easily in one direction and almost blocks it in the other. This property, called rectification, comes from an electric field that the crystal builds by itself. This page finds that field, the width of the region it occupies and the current that flows when a voltage is applied.

## The idea in words

The n side is rich in electrons and the p side in holes. Electrons near the boundary diffuse into the p side, holes into the n side, and there they recombine. The carriers disappear, but the ions that supplied them stay: positive donors on the n side, negative acceptors on the p side. These two layers of charge create a field pointing from n to p, which pushes electrons back to the n side and holes back to the p side. Diffusion continues until the field balances it.

The result is a layer almost empty of carriers, the **depletion region**, with a potential step across it. For a majority carrier the step is a hill to climb. A voltage that lowers the hill lets many more carriers climb it, because their energies follow a Boltzmann distribution. A voltage that raises it stops them. What remains is the small flow of minority carriers, for which the step is downhill.

![Left: charge density, electric field and band edges of a silicon junction against position. The depletion region extends mainly into the lightly doped n side; the field is strongest at the interface; the bands bend by eV_bi while the chemical potential, dashed, is flat. Right: ideal current density on a logarithmic scale; forward current grows tenfold every 60 mV, reverse current, dashed, saturates](../../../figures/condensed-matter-physics/semiconductors/junction-electrostatics-and-current.svg)

## Precise statement

The junction is at $x = 0$, with $N_a$ acceptors per unit volume for $x<0$ and $N_d$ donors for $x>0$, changing abruptly. The applied voltage $V$ is positive when the p side is made positive (**forward bias**) and negative in **reverse bias**. Define the thermal voltage $V_T = k_\text{B}T/e$, equal to $25.85\unit{mV}$ at $300\unit K$, and let $\varepsilon = \varepsilon_r\varepsilon_0$ be the permittivity of the crystal.

- **Built-in potential:** $V_\text{bi} = V_T\ln\dfrac{N_aN_d}{n_i^2}$.
- **Depletion width:** $W = \sqrt{\dfrac{2\varepsilon(V_\text{bi}-V)}e\left(\dfrac1{N_a}+\dfrac1{N_d}\right)}$.
- **Ideal diode equation**, for the current density $J$ from p to n:

$$
J = J_0\left(e^{V/V_T}-1\right),\qquad J_0 = en_i^2\left(\frac{D_n}{L_nN_a}+\frac{D_p}{L_pN_d}\right) .
$$

Here $D_n$ and $D_p$, in $\mathrm{m^2/s}$, are the diffusion coefficients of the minority electrons on the p side and of the minority holes on the n side. The diffusion lengths $L_n$ and $L_p$ are the average distances they travel before recombining.

## Derivation: the built-in potential

In equilibrium the [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md) $\mu$ has one value throughout the crystal. The electric potential $\varphi(x)$ shifts the band edge, $E_c(x) = E_c^0-e\varphi(x)$. With $n = N_c\,e^{-(E_c-\mu)/k_\text{B}T}$ from the page on [doping](doping.md), the density at two points differs by

$$
\frac{n(x_2)}{n(x_1)} = e^{[\varphi(x_2)-\varphi(x_1)]/V_T} .
$$

Deep in the n side $n = N_d$. Deep in the p side $n = n_i^2/N_a$. The ratio is $N_aN_d/n_i^2$, and its logarithm gives $V_\text{bi}$.

## Derivation: field and width

Assume that the region $-x_p<x<x_n$ contains no carriers at all and that the crystal outside it is neutral. This is the **depletion approximation**. The [Poisson equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md) in one dimension, written for the field $\mathcal E = -\dd\varphi/\dd x$, reads

$$
\frac{\dd\mathcal E}{\dd x} = \begin{cases}-eN_a/\varepsilon & -x_p<x<0\\ +eN_d/\varepsilon & 0<x<x_n\end{cases}
$$

with $\mathcal E = 0$ at both ends. Integrating, $\mathcal E = -eN_a(x+x_p)/\varepsilon$ on the p side and $\mathcal E = -eN_d(x_n-x)/\varepsilon$ on the n side. The field is continuous at $x=0$, so

$$
N_ax_p = N_dx_n .
$$

The two charges are equal and opposite, and the region extends further into the *less* doped side. The potential step is the area of the triangle under the field, $\frac12W|\mathcal E(0)|$ with $W = x_p+x_n$. Since $x_p = WN_d/(N_a+N_d)$,

$$
V_\text{bi}-V = \frac{e}{2\varepsilon}\,\frac{N_aN_d}{N_a+N_d}\,W^2 .
$$

Solving for $W$ gives the stated formula. Almost all the applied voltage falls across the depletion region, because the neutral regions conduct far better. That is why the step becomes $V_\text{bi}-V$.

## Derivation: the current

**Densities at the edges.** At moderate bias the net current is a tiny difference between large opposite flows of drift and diffusion. The Boltzmann ratio above therefore still holds across the depletion region, with step $V_\text{bi}-V$. The electron density at the p edge becomes

$$
n(-x_p) = N_d\,e^{-(V_\text{bi}-V)/V_T} = \frac{n_i^2}{N_a}\,e^{V/V_T} .
$$

Forward bias multiplies the minority density by $e^{V/V_T}$: this is **injection**.

**Diffusion.** In the neutral p region there is almost no field, and the excess $\Delta n = n-n_i^2/N_a$ diffuses and recombines with lifetime $\tau_n$. In the steady state

$$
D_n\frac{\dd^2\Delta n}{\dd x^2} = \frac{\Delta n}{\tau_n}\quad\Rightarrow\quad\Delta n(x) = \Delta n(-x_p)\,e^{(x+x_p)/L_n},\qquad L_n = \sqrt{D_n\tau_n} .
$$

The solution that vanishes far from the junction was chosen. The electron current density at the edge is

$$
eD_n\frac{\dd\Delta n}{\dd x}\Big|_{-x_p} = \frac{eD_n}{L_n}\,\frac{n_i^2}{N_a}\left(e^{V/V_T}-1\right) .
$$

The holes injected into the n side give the same expression with $D_p$, $L_p$ and $N_d$. If no carriers recombine inside the depletion region, the total current is the sum of the two, which is the diode equation.

## Worked example: a silicon junction

Take $N_a = 10^{23}\unit{m^{-3}}$, $N_d = 10^{22}\unit{m^{-3}}$, $n_i = 10^{16}\unit{m^{-3}}$ and $\varepsilon_r = 11.7$ at $300\unit K$.

**Statics.** $V_\text{bi} = 0.02585\ln10^{13} = 0.774\unit V$. At zero bias $W = 332\unit{nm}$, of which $x_n = 302\unit{nm}$ and $x_p = 30\unit{nm}$. The maximum field is $2V_\text{bi}/W = 4.7\times10^6\unit{V/m}$. At $V = -5\unit V$ the width grows to $906\unit{nm}$.

**Current.** Assume $D_n = 2.6\times10^{-3}\unit{m^2/s}$, $D_p = 1.16\times10^{-3}\unit{m^2/s}$ and lifetimes of $1\unit{\mu s}$. Then $L_n = 51\unit{\mu m}$ and $L_p = 34\unit{\mu m}$, over a hundred times $W$ at zero bias. The result is $J_0 = 6.3\times10^{-8}\unit{A/m^2}$, mostly holes entering the lightly doped side. At $+0.6\unit V$, $J = 750\unit{A/m^2}$, or $0.75\unit{mA}$ through $1\unit{mm^2}$. At $-0.6\unit V$ the ideal current is $-J_0$, smaller by a factor $1.2\times10^{10}$.

**A rule of thumb.** A tenfold increase of current needs $V_T\ln10 = 60\unit{mV}$. This is why the voltage across a conducting silicon diode changes little and is often quoted as "about $0.7\unit V$". It is not a threshold: the curve has no kink there.

## Checks

**Dimensions.** $\varepsilon V/eN$ has units $\mathrm{(F/m)\,V/(C\,m^{-3})} = \mathrm{m^2}$, since $\mathrm{F\,V = C}$. In $J_0$, $\mathrm{C\cdot m^{-6}\cdot(m^2/s)/(m\cdot m^{-3})} = \mathrm{A/m^2}$.

**Small bias.** For $|V|\ll V_T$, $J\approx J_0V/V_T$: the junction is an ordinary resistor, with no preferred direction.

**Depletion approximation.** The carrier densities do not drop abruptly. Integrating the Poisson equation with the Boltzmann densities included gives, for this example, a maximum field of $4.53\times10^6\unit{V/m}$. The approximation is $3\%$ too high.

## Common mistakes and limits

- **Expecting the built-in potential to drive a current or to show on a voltmeter.** In equilibrium $\mu$ is uniform and the contacts have their own potential steps, which cancel $V_\text{bi}$ around the circuit.
- **Calling the depletion region neutral.** It lacks mobile carriers, not charge. The two halves are charged oppositely, and their sum is zero.
- **Trusting $J_0$ in silicon in reverse.** Thermal generation inside the depletion region adds a current of order $en_iW/2\tau$. Here that is $3\times10^{-4}\unit{A/m^2}$, thousands of times $J_0$, and it grows with $W$.
- **Extending the exponential without limit.** Near $0.7\unit V$ the injected holes in this example approach $N_d$, and the derivation fails. At larger currents the resistance of the neutral regions matters.
- **Forgetting breakdown.** At a large enough reverse voltage the current rises steeply. Either carriers gain enough energy to create new pairs (avalanche), or electrons tunnel from the valence to the conduction band (Zener). Neither is destructive unless the heat is.

## Connections

The junction combines the densities found in [doping](doping.md) with electrostatics and diffusion. The diffusion with recombination used here is the steady state of a [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) with a loss term. The discovery of the p-n junction is usually credited to Russell Ohl of Bell Laboratories, in 1939 or 1940 depending on the account; William Shockley worked out the theory about a decade later. *Semiconductor devices* uses the junction to make transistors, light-emitting diodes and solar cells, and *heterostructures* joins two different semiconductors.
