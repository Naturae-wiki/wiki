---
id: quantum-mechanics/quantum-information-and-computation/quantum-computing-platforms
title: Quantum computing platforms
summary: Physical implementations of qubits such as superconducting circuits, trapped ions, photons and neutral atoms.
prerequisites:
  - quantum-mechanics/quantum-information-and-computation/quantum-circuits
tags: [quantum-mechanics, quantum-computing, superconducting-qubits, trapped-ions, neutral-atoms, photonic-qubits]
aliases: [piattaforme per il calcolo quantistico, realizzazioni fisiche dei qubit]
references:
  - title: Quantum error correction below the surface code threshold
    author: Google Quantum AI and Collaborators
    url: https://arxiv.org/abs/2408.13687
    license: CC-BY-4.0
    note: Checked the coherence times, the 42 ns gate, the 1.1 microsecond cycle and the number of qubits of a superconducting processor of 2024.
  - title: "Helios: A 98-qubit trapped-ion quantum computer"
    author: Anthony Ransford et al.
    url: https://arxiv.org/abs/2511.05465
    license: CC-BY-4.0
    note: Checked the barium levels, the 8.04 GHz splitting, the gate mechanism, the gate errors, the 70 microsecond gate and the 55 ms layer time.
  - title: Quantum computing with neutral atoms
    author: Loïc Henriet et al.
    url: https://arxiv.org/abs/2006.12326
    license: CC-BY-4.0
    note: Checked the trapping of single atoms in tweezers, the rubidium qubit levels, the Rydberg blockade and the inverse sixth power law.
  - title: High-Precision Calibration Workflow Achieves Above 99.9% CZ Gate Fidelity on a Scalable Superconducting Processor
    author: Huili Zhang et al.
    url: https://arxiv.org/abs/2607.01422
    license: CC-BY-4.0
    note: Checked the best and the median fidelity of the two-qubit gates on an 84-qubit superconducting processor in July 2026.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The circuit model says what a quantum computer must do, not what it is made of. Any system with two usable states could serve as a [qubit](qubit.md), but few can be prepared, controlled, coupled and measured millions of times with small errors. This page explains the physics behind the four platforms used most: superconducting circuits, trapped ions, neutral atoms and photons. Performance figures go out of date quickly, so each one below carries the date of the work that reported it.

## The idea in words

A good qubit must satisfy two demands that pull in opposite directions. It must be isolated from its surroundings, so that its phase survives. It must also interact strongly with other qubits and with the control signals, so that gates are fast. Every platform is a different compromise.

An atom in vacuum is almost perfectly isolated, and all atoms of one isotope are identical. The difficulty is to make two of them interact on demand. An electrical circuit is the opposite: it is as large as a fraction of a millimetre and couples strongly to anything, so gates are fast, but noise enters easily and no two circuits are quite the same. A photon hardly interacts with anything, so it keeps its state well, and a gate between two photons is the hard part.

For each platform we therefore ask three questions. What are the two states? What makes two qubits interact? What limits the errors?

## Common requirements

The **coherence time** $T_2$ is the time for which a superposition keeps its phase, and $T_1$ is the lifetime of the excited state. With a gate of duration $t_g$, the error due to decoherence is of order $t_g/T_2$ for each qubit. The ratio $T_2/t_g$ matters, not either time alone.

The qubit must also start in a known state. In thermal equilibrium at temperature $T$, two levels separated by the frequency $f$ have populations in the ratio $e^{-hf/k_\text{B}T}$, where $h$ is the Planck constant and $k_\text{B}$ the Boltzmann constant. If this ratio is not small, some other method of preparation is needed.

## Superconducting circuits

**The states.** In a superconductor the electrons move as pairs, without resistance, and a circuit as a whole behaves as one quantum system. A coil and a capacitor form a harmonic oscillator, whose levels are equally spaced. That is useless as a qubit: a microwave pulse tuned to $|0\rangle\to|1\rangle$ also drives $|1\rangle\to|2\rangle$, and so on. The solution is to replace the coil by a **Josephson junction**, two superconductors separated by a thin insulator. Its energy is $-E_J\cos\varphi$, where $\varphi$ is the phase difference between the two sides. The **transmon** has the Hamiltonian

$$
H = 4E_C\hat n^2-E_J\cos\hat\varphi
$$

Here $\hat n$ counts the pairs that have crossed the junction, $E_J$ is the Josephson energy, and $E_C = e^2/2C$ is the charging energy of the capacitance $C$, with $e$ the elementary charge.

**The spacing.** For $E_J\gg E_C$ the phase stays near zero, and $-E_J\cos\varphi\approx-E_J+\tfrac12E_J\varphi^2-\tfrac1{24}E_J\varphi^4$. The first two terms in $n$ and $\varphi$ give an oscillator of energy $\sqrt{8E_JE_C}$, with $\hat\varphi = (2E_C/E_J)^{1/4}(\hat a+\hat a^\dagger)$, where $\hat a$ and $\hat a^\dagger$ lower and raise the level by one. In level $k$ the average of $(\hat a+\hat a^\dagger)^4$ is $6k^2+6k+3$, so to first order the quartic term shifts the level by $-\tfrac{E_C}{12}(6k^2+6k+3)$. The differences between successive levels are then

$$
E_1-E_0\approx\sqrt{8E_JE_C}-E_C,\qquad E_2-E_1\approx\sqrt{8E_JE_C}-2E_C
$$

The second transition lies lower by about $E_C$. For $E_C/h = 200\unit{MHz}$, which means $C = 97\unit{fF}$, and $E_J/h = 12\unit{GHz}$, the formula gives $4.18\unit{GHz}$ for the first transition. Exact diagonalization gives $4.17$ and $3.94\unit{GHz}$, as in the figure.

**The consequences.** A pulse must be longer than about $h/E_C = 5\unit{ns}$, or its spectrum reaches the second transition. The states are cooled to about $20\unit{mK}$, where $e^{-hf/k_\text{B}T} = 4\times10^{-5}$ for $4.2\unit{GHz}$; in liquid helium at $4.2\unit K$ it would be $0.95$. Neighbours are coupled by capacitors, so the connections are fixed on the chip. Energy is lost to defects in the materials.

A 105-qubit processor described in August 2024 had a mean $T_1 = 68\unit{\mu s}$, $T_2 = 89\unit{\mu s}$ (measured with refocusing pulses) and two-qubit gates of $42\unit{ns}$. A preprint of July 2026 reports a best two-qubit fidelity above $99.9\%$ on an 84-qubit chip, with a median of $99.25\%$ over 72 gates. The gap between best and median is typical of fabricated devices.

## Trapped ions

**The states.** Oscillating electric fields hold charged atoms in vacuum, and lasers cool them. The qubit is usually a pair of hyperfine levels of the ground state, which differ in the relative orientation of the nuclear and electronic spins. In $^{137}\mathrm{Ba}^+$ they are $8.04\unit{GHz}$ apart. This is a microwave frequency close to that of a transmon, and yet the walls can be at room temperature. The reason is that such a transition couples extremely weakly to thermal radiation, and lasers prepare the state directly.

**The interaction.** Ions repel each other. Two ions of mass $m$ in a trap of angular frequency $\omega$ settle at a distance $r$ where the trap force $m\omega^2r/2$ balances $e^2/(4\pi\varepsilon_0r^2)$, with $\varepsilon_0$ the electric constant:

$$
r = \Big(\frac{e^2}{2\pi\varepsilon_0m\omega^2}\Big)^{1/3}
$$

For barium at $\omega/2\pi = 1\unit{MHz}$ this is $3.7\unit{\mu m}$, far too much for the internal states to feel each other. The ions do share their motion. Laser beams push each ion with a force that depends on its qubit state; the pair moves around a loop in position and momentum and returns to rest, with a phase that depends on *both* qubits. This is a controlled-phase gate in a different form. It takes many periods of the motion, hence microseconds rather than nanoseconds.

**The consequences.** Isolation is superb: a single $^{171}\mathrm{Yb}^+$ ion kept its phase for more than 10 minutes in an experiment of January 2017, with the help of refocusing pulses. Long chains have crowded modes of motion, so some large machines keep small groups and carry ions between zones. Any pair can then be brought together. A 98-qubit machine reported in November 2025 had an average two-qubit error of $7.9\times10^{-4}$. Its gate took about $70\unit{\mu s}$, but a complete layer of gates between random pairs took $55\unit{ms}$, mostly for transport and cooling.

## Neutral atoms

**The states.** Focused laser beams, called optical tweezers, each hold one atom, often rubidium, with the qubit usually again in hyperfine levels. Neutral atoms do not repel, so thousands fit in one vacuum chamber. In March 2024 an array held 6100 caesium atoms, with a coherence time of $12.6\unit s$ under refocusing pulses and $14\unit{ms}$ without them.

**The interaction.** In the ground state two atoms a few micrometres apart ignore each other. A laser can excite them to a **Rydberg state**, in which one electron is very far from the nucleus and is easily displaced by the field of the other atom. The energy of two such atoms at distance $R$ is shifted by $V = C_6/R^6$, where the constant $C_6$ grows roughly as the eleventh power of the principal quantum number. If $V$ is much larger than $\hbar\Omega$, with $\Omega$ the rate at which the laser drives the atom and $\hbar = h/2\pi$, only one of the two can be excited. This is the **Rydberg blockade**. It gives the pair a phase that depends on both states.

In an experiment of April 2023, $V/h\approx450\unit{MHz}$ at $R = 2\unit{\mu m}$ and $\Omega/2\pi = 4.6\unit{MHz}$. The two energies are equal at the blockade radius

$$
R_b = 2\unit{\mu m}\times\Big(\frac{450}{4.6}\Big)^{1/6} = 4.3\unit{\mu m}
$$

Because of the sixth root, the radius hardly depends on the laser.

**The consequences.** The time scale of a gate is $2\pi/\Omega\approx0.2\unit{\mu s}$. Errors come from the short life of the Rydberg state and from scattered laser light. The 2023 experiment reached a two-qubit fidelity of $99.5\%$ on rubidium. One of March 2026, on strontium, quotes $99.86\%$, but only after discarding the runs in which a check found an atom outside the two qubit states; without this selection it is $98.74\%$. Atoms can be moved during a computation, which gives flexible connections but costs time. Atoms are also lost and must be replaced.

![Left: the first levels of a transmon with a Josephson energy of 12 GHz and a charging energy of 0.2 GHz, in its cosine well; the spacing falls from 4.17 to 3.94 and 3.69 GHz, unlike the equal spacing of an LC circuit, shown dashed. Right: two-qubit gate time, dot, and coherence time with refocusing pulses, square, of three platforms on a logarithmic scale, with the years of the measurements](../../../figures/quantum-mechanics/quantum-information-and-computation/platforms-levels-and-times.svg)

## Photons

**The states.** The qubit is the path or the polarization of one photon. Thermal noise is negligible at optical frequencies, and rotations are made with beam splitters and phase shifters.

**The interaction.** There is almost none. A beam splitter sends each photon into a superposition of paths, whatever the others do. What it offers is *interference of identical photons*. Let two of them enter a balanced beam splitter from opposite sides. The amplitude for a transmission is $1/\sqrt2$ and for a reflection $\mathrm i/\sqrt2$. One photon leaves on each side if both are transmitted or both reflected, and the total amplitude is $\tfrac12+\mathrm i^2\tfrac12 = 0$. They always leave together. Knill, Laflamme and Milburn showed in 2000 that this effect, with detectors and corrections that depend on their results, is enough for quantum computing.

**The consequences.** The operations succeed only sometimes. The basic joint measurement of two photons, called *fusion*, works with probability at most one half unless extra photons are added. The other enemy is loss. If a photon crosses ten components, each with a loss of $0.1\unit{dB}$, it survives with probability $10^{-0.1} = 0.79$. A chip-based system of April 2024 reached a fusion fidelity of $99.22\%$, *not accounting for loss*. That condition is essential when the number is compared with others.

## Comparing the numbers

For the devices above, $T_2/t_g$ is about $89/0.042 = 2100$ for the superconducting chip and of order $600/(70\times10^{-6})\approx10^7$ for ions. One must not conclude that ions are thousands of times better. Their gate errors come mainly from the lasers and the motion, not from $T_2$; and per second the circuit performs far more operations. One layer with transport takes $55\unit{ms}$, during which the 2024 chip completes about $50\,000$ cycles of error correction of $1.1\unit{\mu s}$.

**Check of the transmon formula.** If $E_C\to0$, the anharmonicity vanishes and the plain oscillator returns. If $E_C$ is comparable with $E_J$, the approximation fails: for $E_J = E_C$ and no offset charge, exact diagonalization gives a first transition of $4.10E_C$, not $1.83E_C$.

## Common mistakes

- **Ranking machines by the number of qubits.** A thousand qubits with 1% errors cannot run a deep circuit.
- **Comparing a best value with an average.** Ask which gates were measured, and whether all ran at the same time.
- **Thinking that all qubits need millikelvin temperatures.** Only qubits that exchange energy easily with their surroundings do.
- **Ignoring connections.** Two distant qubits on a fixed grid need extra gates to meet.

## Limits and connections

The list is not complete: electron spins in silicon, defects in diamond and other circuits are also studied. No platform has won, and all need *quantum error correction* for long computations.

This page gives a physical content to the wires and gates of [quantum circuits](quantum-circuits.md). The loss of phase is treated in *decoherence*, noise models in *quantum channels*, and the junction in the *Josephson effect*.
