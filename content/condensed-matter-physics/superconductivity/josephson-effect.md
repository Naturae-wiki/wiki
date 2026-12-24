---
id: condensed-matter-physics/superconductivity/josephson-effect
title: Josephson effect
summary: Supercurrent tunneling between two superconductors across a thin barrier, governed by their phase difference.
prerequisites:
  - condensed-matter-physics/superconductivity/bcs-theory
tags: [condensed-matter, superconductivity, josephson-junction, tunneling, squid]
aliases: [effetto Josephson, giunzione Josephson]
references:
  - title: Josephson effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Josephson_effect
    license: CC-BY-SA-4.0
    note: "Checked the 1962 prediction and Josephson's position at the time, the first observation reported in 1963, the sine relation, and the use in voltage standards and SQUIDs."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Separate two superconductors by an insulating layer about a nanometre thick. One would expect a small current of single electrons, driven by a voltage. In 1962 Brian Josephson, then a graduate student in Cambridge, predicted something else: a current of electron pairs that crosses the barrier with no voltage at all, and that oscillates at a very high frequency if a constant voltage is applied. Both effects were soon observed. They turn the phase of the superconducting state, which seems an abstract quantity, into something that can be read on an ammeter.

## The idea in words

In [BCS theory](bcs-theory.md) the electrons of a superconductor form pairs, and all the pairs share one quantum state. This state is described by a complex function whose phase is the same throughout a piece of superconductor that carries no current. The value of the phase in a single isolated piece has no physical meaning. When two pieces are weakly connected, however, pairs can tunnel from one to the other, and the *difference* of the two phases matters. It decides how much current flows, and in which direction.

A mechanical picture helps. The phase difference behaves like the angle of a [pendulum](../../mechanics/oscillations/large-amplitude-pendulum.md). A small steady torque holds the pendulum at a fixed angle: this corresponds to a steady current without voltage. A torque that is too large makes it go round and round: the phase then runs, and a voltage appears.

## Precise statement

Let the two superconductors 1 and 2 have order parameters with phases $\theta_1$ and $\theta_2$, and define the **phase difference** $\varphi=\theta_1-\theta_2$. Let $I$ be the supercurrent, in amperes, positive from 1 to 2, and $V=V_1-V_2$ the voltage. The **Josephson relations** are

$$
I=I_c\sin\varphi,\qquad\frac{\dd\varphi}{\dd t}=\frac{2eV}\hbar .
$$

The **critical current** $I_c$ is the largest supercurrent that the junction can carry. It depends on the materials, the temperature and the barrier. The second relation contains only constants of nature. Two consequences follow at once.

- **Direct-current effect.** At $V=0$ the phase difference is constant, and any current between $-I_c$ and $I_c$ can flow.
- **Alternating-current effect.** At constant $V\ne0$ the phase grows steadily, $\varphi=\varphi_0+2eVt/\hbar$, and the supercurrent oscillates with the frequency

$$
f=\frac{2e}hV=\frac V{\Phi_0},\qquad\frac{2e}h=483.6\unit{MHz/\mu V},
$$

where $\Phi_0=h/2e=2.07\times10^{-15}\unit{Wb}$ is the flux quantum.

## Derivation

This argument, due to Richard Feynman, treats each superconductor as a single quantum state. Let $\psi_1=\sqrt{n_1}\,e^{\mathrm i\theta_1}$ and $\psi_2=\sqrt{n_2}\,e^{\mathrm i\theta_2}$, where $n_1$ and $n_2$ are the numbers of pairs that take part. Let $U_1$ and $U_2$ be the energies of a pair on the two sides. The barrier allows a pair to pass from one side to the other with a small amplitude $-K$, with $K>0$ an energy:

$$
\mathrm i\hbar\dot\psi_1=U_1\psi_1-K\psi_2,\qquad\mathrm i\hbar\dot\psi_2=U_2\psi_2-K\psi_1 .
$$

**Current.** Since $n_1=|\psi_1|^2$, its rate of change is $2\,\mathrm{Re}(\psi_1^*\dot\psi_1)$. The term with $U_1$ is purely imaginary and drops out. The rest gives

$$
\dot n_1=2\,\mathrm{Re}\!\left(\frac{\mathrm iK}\hbar\psi_1^*\psi_2\right)=\frac{2K}\hbar\sqrt{n_1n_2}\,\sin(\theta_1-\theta_2).
$$

Pairs arrive in 1 at this rate. They carry charge $-2e$, so the electric current runs from 1 to 2 and equals $2e\,\dot n_1$. This is the first relation, with $I_c=4eK\sqrt{n_1n_2}/\hbar$. The external circuit replaces the pairs that leave, so $n_1$ and $n_2$ stay practically constant.

**Phase.** Insert $\psi_1=\sqrt{n_1}\,e^{\mathrm i\theta_1}$ in the first equation, divide by $\psi_1$ and take the real part: $-\hbar\dot\theta_1=U_1-K\sqrt{n_2/n_1}\cos\varphi$. The other side gives the same with the indices exchanged. For equal superconductors $n_1=n_2$, the cosine terms cancel in the difference, and $\hbar\dot\varphi=U_2-U_1$. A pair at potential $V_i$ has energy $U_i=-2eV_i$, so $U_2-U_1=2e(V_1-V_2)=2eV$. This is the second relation.

The model does not predict $I_c$. For a tunnel junction between two equal superconductors at zero temperature, BCS theory gives $I_cR_n=\pi\Delta/2e$. Here $\Delta$ is the energy gap and $R_n$ the resistance of the junction in the normal state.

**Energy.** The power supplied is $IV=I_c\sin\varphi\cdot\frac\hbar{2e}\dot\varphi$. It is the time derivative of the stored energy

$$
E(\varphi)=-E_J\cos\varphi,\qquad E_J=\frac{\hbar I_c}{2e}=\frac{\Phi_0I_c}{2\pi}.
$$

Equal phases have the lowest energy. For small changes of the phase the junction acts as an inductor: $\dot I=I_c\cos\varphi\,\dot\varphi$ gives $V=L\dot I$ with $L=\Phi_0/(2\pi I_c\cos\varphi)$. Its inductance depends on the current, which is what makes the junction useful in superconducting quantum bits.

## A junction in a circuit

A real junction also lets ordinary electrons through. Model them by a resistance $R$ in parallel and neglect the capacitance. The total current is then

$$
I=I_c\sin\varphi+\frac{\hbar}{2eR}\frac{\dd\varphi}{\dd t}.
$$

If $I<I_c$ there is a solution with constant $\varphi$ and no voltage. If $I>I_c$ the phase must run. The time for one turn is

$$
\frac\hbar{2eR}\int_0^{2\pi}\frac{\dd\varphi}{I-I_c\sin\varphi}=\frac\hbar{2eR}\,\frac{2\pi}{\sqrt{I^2-I_c^2}},
$$

so the mean voltage, $\frac\hbar{2e}$ times $2\pi$ over this time, is $\langle V\rangle=R\sqrt{I^2-I_c^2}$. This is the dashed curve in the figure. For large currents it approaches Ohm's law.

Now add a microwave current of frequency $f$. The rotation of the phase can lock to it, making exactly $n$ turns per period. The mean voltage then stays fixed at

$$
V_n=n\,\frac{hf}{2e}
$$

over a whole range of current. These intervals of constant voltage, vertical in the figure because current is plotted upwards, are the **Shapiro steps**, seen by Sidney Shapiro in 1963.

![Left: current against mean voltage for a junction with a resistance in parallel. Without microwaves, dashed, there is a supercurrent up to Ic and then a smooth curve; with microwaves, solid, the voltage locks to multiples of hf/2e. Right: largest supercurrent against magnetic flux, for one uniform junction, solid, and for two small junctions in a loop, dotted](../../../figures/condensed-matter-physics/superconductivity/josephson-junction-curves.svg)

## Interference in a magnetic field

Connect two equal junctions $a$ and $b$ in parallel, so that they form a loop enclosing the magnetic flux $\Phi$. Inside a thick superconductor, away from the surface, the phase follows the vector potential, $\hbar\nabla\theta=-2e\vec A$. Going once around the loop, the phase must return to its value up to a multiple of $2\pi$. The two phase differences therefore cannot be equal: they satisfy $\varphi_a-\varphi_b=2\pi\Phi/\Phi_0$, up to such a multiple. Here $\Phi$ is the total flux; if the loop is small, the flux made by its own current can be neglected. Adding the currents,

$$
I=I_c(\sin\varphi_a+\sin\varphi_b)=2I_c\cos\!\left(\frac{\pi\Phi}{\Phi_0}\right)\sin\frac{\varphi_a+\varphi_b}2,\qquad I_\text{max}=2I_c\left|\cos\frac{\pi\Phi}{\Phi_0}\right| .
$$

This device is a **SQUID**, a superconducting quantum interference device. The same reasoning applies inside one wide junction crossed by a flux $\Phi$. Its phase difference varies linearly along the width, and averaging the sine gives $I_\text{max}=I_c\,|\sin(\pi\Phi/\Phi_0)/(\pi\Phi/\Phi_0)|$. That is the pattern of light behind a single slit.

## Worked example

Take an aluminium junction, with $T_c=1.20\unit K$ and $R_n=1.0\unit{k\Omega}$, far below $T_c$.

- **Gap and critical current.** BCS theory gives $\Delta=1.764\,k_\text{B}T_c=0.18\unit{meV}$. Then $I_c=\pi\Delta/2eR_n=0.29\unit{\mu A}$.
- **Energy.** $E_J=\Phi_0I_c/2\pi=9.4\times10^{-23}\unit J$. This equals $k_\text{B}T$ at $6.8\unit K$, so at $20\unit{mK}$ thermal agitation hardly disturbs the phase. At $\varphi=0$, $L=1.1\unit{nH}$.
- **Frequency.** A voltage of $1.0\unit{\mu V}$ makes the current oscillate at $484\unit{MHz}$.
- **Voltage standard.** Microwaves at $70\unit{GHz}$ give steps $145\unit{\mu V}$ apart. To reach $10\unit V$ the step numbers must add up to about $6.9\times10^4$, so practical standards join many thousands of junctions in series. Since $h$ and $e$ have exact values in the SI, the voltage is known as well as the frequency.
- **Magnetometer.** In a SQUID with a loop of area $1\unit{mm^2}$, one full period corresponds to a change in field of $\Phi_0/10^{-6}\unit{m^2}=2.1\unit{nT}$, about twenty thousand times smaller than the field of the Earth.

## Checks

**Dimensions.** $eV/\hbar$ is in $\mathrm{J/(J\,s)=s^{-1}}$. $\Phi_0I_c$ is in $\mathrm{Wb\,A=J}$.

**Symmetry.** Exchanging the two superconductors changes the sign of $\varphi$, $I$ and $V$, and both relations keep their form. Adding $2\pi$ to $\varphi$ changes nothing, as it must.

**No coupling.** If $K\to0$ then $I_c\to0$ and the pieces are independent. The second relation survives, because it only compares the energies of a pair on the two sides.

## Common mistakes and limits

- **Putting the voltage in the first relation.** The supercurrent depends on $\varphi$, not on $V$. A steady current with $V=0$ dissipates nothing.
- **Using $e$ for $2e$.** The carriers are pairs. The measured ratio $f/V$ is direct evidence of this.
- **Expecting a direct current from a constant voltage.** The pair current then averages to zero. In a junction with $V$ kept constant, the mean current comes from single electrons.
- **Taking $\sin\varphi$ as universal.** It holds for weak coupling. When the barrier is very transparent the current is still periodic in $\varphi$, but no longer a pure sine.
- **Forgetting the capacitance.** With a large capacitance the pendulum has inertia. The voltage then jumps when the current reaches $I_c$, and the curve shows hysteresis.

## Connections

The effect rests on the pairs and the gap of [BCS theory](bcs-theory.md), and on the phase that already produced flux quantization in *Ginzburg-Landau theory*. Pairs cross the barrier by the same quantum tunnelling that single particles show. The loop argument is the one used for the flux of *vortices*. Junctions define the volt in practice, measure tiny magnetic fields, and form the nonlinear element of superconducting qubits.
