---
id: condensed-matter-physics/nanostructures-and-mesoscopics/coulomb-blockade
title: Coulomb blockade
summary: Suppression of electron tunneling onto a small island due to the charging energy of a single electron.
prerequisites:
  - condensed-matter-physics/nanostructures-and-mesoscopics/landauer-transport
tags: [condensed-matter, mesoscopics, coulomb-blockade, single-electron-transistor, tunneling]
aliases: [blocco di Coulomb, bloccaggio coulombiano]
references:
  - title: Coulomb blockade
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Coulomb_blockade
    license: CC-BY-SA-4.0
    note: Checked the definition, the conditions on temperature and tunnel resistance, the geometry of a 1 fF junction, the single-electron transistor and the 1986 and 1987 papers.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Electric current usually seems continuous, although it is made of single electrons. The charge of one electron matters if the conductor that receives it is very small. Adding it then costs a noticeable electrostatic energy, and if no source supplies that energy the electron stays out. This is the **Coulomb blockade**. It lets us hold a definite number of electrons on a piece of metal or semiconductor, and move them one at a time.

## The idea in words

Consider a small conducting **island** between two contacts, the source and the drain. Thin insulating barriers separate it from them, and electrons cross these barriers by tunnelling. A third electrode, the **gate**, is close to the island but exchanges no electrons with it. This device is a **single-electron transistor**.

The island is a capacitor. Its charge changes in steps of $e$, while the charge that would minimize its energy is set by the gate voltage and varies continuously. For most gate voltages one whole number of electrons is clearly the best. Adding or removing one costs energy, and no current flows. At particular voltages two consecutive numbers cost the same. Then an electron can enter from one side and leave to the other, one after another, and the device conducts.

![Left: conductance at small bias against gate charge, from the rates of tunnelling. Peaks separate regions with 0, 1, 2 and 3 extra electrons; they are sharp at low temperature, solid, broader at higher temperature, dashed, and nearly merged, dotted. Right: in the shaded diamonds of gate voltage and bias the number N of electrons is fixed and no current flows](../../../figures/condensed-matter-physics/nanostructures-and-mesoscopics/coulomb-peaks-and-diamonds.svg)

## Precise statement

Let $C_S$, $C_D$ and $C_G$ be the capacitances between the island and the source, drain and gate, in farads, and $C = C_S+C_D+C_G$. The island has $N$ extra electrons, counted from the neutral state. The voltages are $V$ on the source, $0$ on the drain and $V_G$ on the gate. The electrostatic energy, up to terms that do not depend on $N$, is

$$
U(N) = \frac{\left(Ne-C_GV_G-C_SV\right)^2}{2C} .
$$

The energy needed to add the $N$-th electron is

$$
\mu(N) = U(N)-U(N-1) = \left(N-\tfrac12\right)\frac{e^2}C-\frac eC\left(C_GV_G+C_SV\right) .
$$

Successive values are separated by the **charging energy** $E_C = e^2/C$. (Many texts use this name for $e^2/2C$, the cost of the first electron on a neutral island.)

The blockade is visible under two conditions:

$$
k_\text{B}T\ll\frac{e^2}C,\qquad R_S,R_D\gg\frac h{e^2} = 25.8\unit{k\Omega} ,
$$

where $R_S$ and $R_D$ are the resistances of the two tunnel barriers.

## Derivation

**The energy.** Let $\varphi$ be the potential of the island. Its charge is the sum of the charges on the plates that face the electrodes:

$$
-Ne = C_S(\varphi-V)+C_D\,\varphi+C_G(\varphi-V_G)\quad\Rightarrow\quad\varphi = \frac{C_SV+C_GV_G-Ne}C .
$$

Bringing a small charge $\dd Q$ onto the island costs $\varphi\,\dd Q$. Treat the number of electrons as a continuous variable $N'$, with $\dd Q = -e\,\dd N'$, and integrate from $N-1$ to $N$:

$$
\mu(N) = -e\int_{N-1}^N\varphi\,\dd N' = \left(N-\tfrac12\right)\frac{e^2}C-\frac eC\left(C_SV+C_GV_G\right) .
$$

This is the difference $U(N)-U(N-1)$ of the energy stated above. We have assumed that the levels of the island are so dense that the electron needs no additional kinetic energy.

**Peaks.** At $V\approx0$ the electrons in both contacts have energy $0$ in this convention. Current needs $\mu(N) = 0$ for some $N$, that is

$$
V_G = \left(N-\tfrac12\right)\frac e{C_G} .
$$

The peaks are equally spaced by $e/C_G$. The period depends only on the gate capacitance, and each period adds one electron.

**Diamonds.** With a bias, the electrons at the Fermi level of the source have energy $-eV$. Current flows if some $\mu(N)$ lies between $-eV$ and $0$. The borders of the blocked regions are therefore straight lines. $\mu(N) = 0$ gives a line of slope $\dd V/\dd V_G = -C_G/C_S$. $\mu(N) = -eV$ gives $C_GV_G-(N-\frac12)e = (C-C_S)V$, a line of slope $C_G/(C_G+C_D)$. The region with $N$ electrons is bounded above by the line $\mu(N) = -eV$ and by the line $\mu(N+1) = 0$. Adding the two equations gives $CV = e$, so the diamond has its tip at

$$
V_\text{max} = \frac eC .
$$

One measurement of the diamonds thus provides all three capacitances.

**Why the barriers must be resistive.** A charge on the island leaks out in a time of order $R_TC$, where $R_T$ is the resistance of a barrier. By the uncertainty relation its energy is then uncertain by about $h/R_TC$. This must be smaller than $e^2/C$, so $R_T\gg h/e^2$. In the language of [Landauer transport](landauer-transport.md), $G = (2e^2/h)\sum_nT_n$ of each barrier must be small: the electron must belong clearly to the island or to the contact.

## Shape of the peaks

**One barrier.** Let the electron pay an energy $\Delta$ to cross. If occupied states on one side face empty states on the other, the rate is proportional to $\int f(E)\,[1-f(E-\Delta)]\,\dd E$, with $f$ the Fermi function. The integral equals $\Delta/(e^{\Delta/k_\text{B}T}-1)$. The constant is fixed by the resistance: for $k_\text{B}T\to0$ and $\Delta = -eV$ the current must be $V/R_T$. Hence

$$
\Gamma(\Delta) = \frac1{e^2R_T}\,\frac\Delta{e^{\Delta/k_\text{B}T}-1} .
$$

**Two barriers.** Near a peak only two charge states matter. Let $\delta$ be the energy $\mu(N)$ measured from the Fermi level of the contacts. In equilibrium the state with $N-1$ electrons has the probability $P = 1/(1+e^{-\delta/k_\text{B}T})$. In each barrier the electrons cross $P\,\Gamma(\delta)$ times per second in each direction. A small voltage $\Delta V$ across it favours one direction by the relative amount $e\Delta V/k_\text{B}T$, so the barrier acts as a conductance $(e^2/k_\text{B}T)\,P\,\Gamma(\delta)$. The two are in series, which gives

$$
G = \frac1{R_S+R_D}\,\frac{x}{2\sinh x},\qquad x = \frac\delta{k_\text{B}T} .
$$

At the peak, $x\to0$, the conductance is half of what the two barriers would have in series without charging. This height does not depend on temperature. The width at half height is $4.35\,k_\text{B}T$ in $\delta$. Away from the peak $G$ falls exponentially.

## Worked example

Take $C_S = 40\unit{aF}$, $C_D = 50\unit{aF}$ and $C_G = 10\unit{aF}$ ($1\unit{aF} = 10^{-18}\unit F$), so $C = 100\unit{aF}$.

- **Charging energy:** $e^2/C = 1.60\unit{meV}$, which corresponds to $18.6\unit K$.
- **Peaks:** the period is $e/C_G = 16.0\unit{mV}$.
- **Diamonds:** they extend to $e/C = 1.60\unit{mV}$, with slopes $-1/4$ and $+1/6$.
- **Temperature:** the rate equation gives, midway between two peaks, a conductance of $0.3\%$ of the peak at $1\unit K$, and of $82\%$ at $4.2\unit K$. At $4.2\unit K$ the oscillation is only a ripple.

A junction of $100\times100\unit{nm^2}$ with an oxide $1\unit{nm}$ thick, of relative permittivity $10$, has $0.9\unit{fF}$. Its $e^2/C$ corresponds to about $2\unit K$, and it must be cooled well below $1\unit K$. Working at room temperature with $e^2/C = 10\,k_\text{B}T$ requires $C = 0.62\unit{aF}$. An isolated sphere in vacuum has $C = 4\pi\varepsilon_0R$, so its radius would be $5.6\unit{nm}$.

## Checks

**Dimensions.** $e^2/C$ has units $\mathrm{C^2/F} = \mathrm{C\,V} = \mathrm J$.

**Large island.** For $C\to\infty$ the charging energy vanishes, the condition on temperature fails, and the device behaves as two resistors in series. In the rate equation $G(R_S+R_D)$ then tends to $1$.

**Energy balance.** At a peak $C_GV_G/e = N-\frac12$, and $U(N) = U(N-1) = e^2/8C$: the two states cost the same.

## Common mistakes and limits

- **Attributing the blockade to quantized levels.** The spacing $e^2/C$ is classical electrostatics with an indivisible charge. A metallic island with practically continuous levels shows it. Quantum mechanics is needed for the tunnelling.
- **Expecting an electron to repel only the next one.** The energy depends on the whole charge of the island and of the gate.
- **Trusting the zeros.** At low temperature a small current remains in the valleys. An electron can leave to one side while another enters from the other, in a single quantum process that needs no energy to charge the island. This *cotunnelling* is suppressed, relative to the peaks, at least by a factor of order $h/e^2R_T$.
- **Predicting the position of the peaks.** Charges trapped nearby act as an unknown gate. The period is reliable. The offset is not, and it can jump.
- **Taking the capacitances as constant.** This holds for a metal. In semiconductor islands they change slowly with the gate voltage.

Dmitri Averin and Konstantin Likharev developed the theory of these single-electron effects in 1986. Theodore Fulton and Gerald Dolan observed them in small metallic junctions in 1987.

## Connections

The blockade is the opposite limit of [Landauer transport](landauer-transport.md): weak contacts and strong interactions, where the formula for independent electrons fails. If the island is so small that its own levels are farther apart than $k_\text{B}T$, the spacing of the peaks also shows the quantum levels, and the island is one of the *quantum dots*. When the island holds an unpaired spin and is coupled more strongly to the contacts, the valley can fill again at low temperature through the *Kondo effect*.
