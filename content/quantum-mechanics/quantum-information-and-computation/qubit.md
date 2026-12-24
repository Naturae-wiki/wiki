---
id: quantum-mechanics/quantum-information-and-computation/qubit
title: Qubit
summary: A two-level quantum system, the basic unit of quantum information, represented on the Bloch sphere.
prerequisites:
  - quantum-mechanics/angular-momentum/pauli-matrices
  - quantum-mechanics/open-systems/density-matrix
tags: [quantum-mechanics, qubit, bloch-sphere, quantum-information, two-state-systems]
aliases: [qubit, bit quantistico, sfera di Bloch]
references:
  - title: Qubit
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Qubit
    license: CC-BY-SA-4.0
    note: Checked the 1995 origin of the word, the count of real parameters, the Bloch sphere and ball, gates as unitary operations and the list of physical realizations.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A classical bit is a physical system with two distinguishable states, such as a voltage that is low or high. A **qubit** is the quantum version: a system with two distinguishable states that can also be in any superposition of them. The spin of an electron, the polarization of a photon and two chosen energy levels of an atom are all described by the same mathematics. The word qubit stands for this common description, just as "bit" does not say what the memory is made of.

## The idea in words

The states of a qubit can be pictured as the points of a sphere. The north pole is $|0\rangle$ and the south pole is $|1\rangle$. These are the only two points that a classical bit could use. Every other point of the surface is a superposition. The height above the equator tells how likely the results 0 and 1 are, and the longitude is the relative phase between the two components. The phase does not affect the probabilities of 0 and 1, but it does affect every measurement along another axis.

Two actions are possible. A **gate** rotates the whole sphere and can be undone. A **measurement** asks which of two opposite points the state is at, returns one bit, and moves the state to the point it reports. So a qubit has a continuum of states, but each look at it gives a single yes or no.

## Precise statement

The state space of a qubit is two-dimensional, with an orthonormal **computational basis** $|0\rangle,|1\rangle$. A pure state is

$$
|\psi\rangle = \alpha|0\rangle+\beta|1\rangle,\qquad |\alpha|^2+|\beta|^2 = 1
$$

with complex amplitudes $\alpha$ and $\beta$, which are dimensionless. A measurement in the computational basis gives 0 with probability $|\alpha|^2$ and 1 with probability $|\beta|^2$. Up to an overall phase, every pure state can be written with two angles,

$$
|\psi\rangle = \cos\frac\theta2\,|0\rangle+e^{\mathrm i\varphi}\sin\frac\theta2\,|1\rangle,\qquad 0\le\theta\le\pi,\quad 0\le\varphi<2\pi
$$

These are the polar angle $\theta$ and the azimuth $\varphi$ of a point on the **Bloch sphere**, a sphere of radius one. A general state, pure or mixed, is a [density matrix](../open-systems/density-matrix.md)

$$
\rho = \tfrac12\big(\mathbb 1+r_xX+r_yY+r_zZ\big),\qquad |\vec r|\le1
$$

where $X, Y, Z$ are the [Pauli matrices](../angular-momentum/pauli-matrices.md) $\sigma_x,\sigma_y,\sigma_z$, as they are called in quantum information. The **Bloch vector** $\vec r$ has components $r_x = \mathrm{tr}(\rho X)$ and so on. Pure states have $|\vec r| = 1$, and mixed states lie inside the sphere.

## Where the sphere comes from

**Counting parameters.** Two complex numbers contain four real ones. Normalization removes one. An overall phase $e^{\mathrm i\delta}$ removes another, because it cancels in $|\psi\rangle\langle\psi|$ and so in every probability. Two real parameters remain, as many as on the surface of a sphere.

**The angles.** Write $\alpha = |\alpha|e^{\mathrm ia}$ and $\beta = |\beta|e^{\mathrm ib}$, and take out the phase $e^{\mathrm ia}$. The state becomes $|\alpha||0\rangle+e^{\mathrm i(b-a)}|\beta||1\rangle$. Since $|\alpha|^2+|\beta|^2 = 1$ and both moduli are non-negative, there is one angle $\theta/2$ between $0$ and $\pi/2$ with $|\alpha| = \cos(\theta/2)$ and $|\beta| = \sin(\theta/2)$. Put $\varphi = b-a$.

**The Bloch vector.** The averages of the Pauli matrices are $r_x+\mathrm ir_y = 2\alpha^*\beta = 2\cos\frac\theta2\sin\frac\theta2\,e^{\mathrm i\varphi}$ and $r_z = \cos^2\frac\theta2-\sin^2\frac\theta2$. The double-angle formulas give

$$
\vec r = (\sin\theta\cos\varphi,\ \sin\theta\sin\varphi,\ \cos\theta)
$$

which is the unit vector with polar angle $\theta$ and azimuth $\varphi$. The half angles in the state are what make the angles on the sphere come out whole.

**Measurement along any axis.** A measurement along a unit vector $\vers n$ has the results $\pm1$, with projectors $\tfrac12(\mathbb 1\pm\vers n\cdot\vec\sigma)$. Since the trace of a product of two different Pauli matrices is $0$ and $\mathrm{tr}\,\sigma_i^2 = 2$,

$$
p(\pm1) = \tfrac12\,(1\pm\vec r\cdot\vers n)
$$

For $\vers n = \uK$ the result $+1$ is the bit value 0, and $p = \tfrac12(1+\cos\theta) = \cos^2(\theta/2)$, as before.

**Gates are rotations.** An evolution without losses is unitary. Every unitary $2\times2$ matrix is a phase times $e^{-\mathrm i\phi\,\vers n\cdot\vec\sigma/2}$, which rotates the Bloch vector by the angle $\phi$ about $\vers n$. Three common gates are $X$, a half turn about the $x$ axis that exchanges $|0\rangle$ and $|1\rangle$; $Z$, a half turn about $z$ that changes the sign of $|1\rangle$; and the **Hadamard** gate

$$
\mathsf H = \frac{X+Z}{\sqrt2} = \frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}
$$

which is a half turn about the axis halfway between $x$ and $z$. It exchanges the $x$ and $z$ components of $\vec r$ and reverses $r_y$. In particular it sends $|0\rangle$ to $|+\rangle = (|0\rangle+|1\rangle)/\sqrt2$.

## Worked example: one state, one gate

Take $\theta = 60^\circ$ and $\varphi = 90^\circ$. The amplitudes are $\alpha = \cos30^\circ = 0.866$ and $\beta = \mathrm i\sin30^\circ = 0.5\,\mathrm i$, and the Bloch vector is $\vec r = (0,\,0.866,\,0.5)$. The probabilities of $+1$ are

- along $z$: $\tfrac12(1+0.5) = 0.75$, which equals $|\alpha|^2$;
- along $x$: $\tfrac12(1+0) = 0.5$;
- along $y$: $\tfrac12(1+0.866) = 0.933$.

Now apply the Hadamard gate. The new amplitudes are $(\alpha\pm\beta)/\sqrt2 = 0.612\pm0.354\,\mathrm i$, each of squared modulus $0.5$. The rule for the Bloch vector gives $\vec r\,' = (0.5,\,-0.866,\,0)$, and a measurement along $z$ is now completely random, in agreement. The information about the original $z$ component has moved to the $x$ axis, where the probability of $+1$ is now $0.75$.

![Left: Bloch sphere with the state of the worked example at θ = 60° and φ = 90°, on the y-z meridian; the poles are the two classical bit values. Right: probability of the result +1 along each axis before the Hadamard gate, plain bars, and after it, hatched bars; the gate exchanges the x and z values and reflects the y value about one half](../../../figures/quantum-mechanics/quantum-information-and-computation/qubit-bloch-sphere.svg)

**How to find an unknown state.** One measurement gives one bit and changes the state, so many identical copies are needed. With $10\,000$ copies measured along $z$, the average of the $\pm1$ results estimates $r_z$ with standard error $\sqrt{(1-r_z^2)/10\,000}$, here $0.0087$. Repeating the procedure along $x$ and $y$ gives the whole vector $\vec r$. This is called *state tomography*.

## How much information fits in a qubit

Two angles could encode an unlimited number of digits, but they cannot be read back. Suppose one of $N$ equally likely messages is encoded in a state $\rho_m$ of a single qubit, and the receiver measures it. There are two results, and the receiver assigns a guess to each: message $m_1$ to the first and $m_2$ to the second. The probability of guessing correctly is

$$
\frac1N\big[p(1\,|\,m_1)+p(2\,|\,m_2)\big]\le\frac2N
$$

where $p(j|m)$ is the probability of the result $j$ in the state $\rho_m$. Generalized measurements, which can have more than two results, do not raise this bound, and it is the same for a classical bit. The advantage of qubits must come from elsewhere: from interference between amplitudes, and from the fact that a register of $n$ qubits needs $2^n$ amplitudes to describe its state. For $n = 50$ at 16 bytes each, that is $1.8\times10^{16}$ bytes.

## Checks

**Opposite points are orthogonal.** The point opposite to $(\theta,\varphi)$ is $(\pi-\theta,\varphi+\pi)$, with state $\sin\frac\theta2|0\rangle-e^{\mathrm i\varphi}\cos\frac\theta2|1\rangle$. Its inner product with the original state is $\sin\frac\theta2\cos\frac\theta2-\cos\frac\theta2\sin\frac\theta2 = 0$.

**Classical limit.** If the phase is completely lost, $r_x = r_y = 0$ and $\rho$ is diagonal. The state is then a point on the vertical axis of the ball, and $\tfrac12(1+r_z)$ is the ordinary probability that a random bit is 0.

**A physical scale.** If the surroundings can excite the transition, its energy must be well above the thermal energy. For a superconducting circuit with a transition at $5.0\unit{GHz}$ the energy is $2.1\times10^{-5}\unit{eV}$, which corresponds to a temperature $hf/k_\text{B} = 0.24\unit K$. Such a device must work well below this value; at $300\unit K$ the two levels would be almost equally populated. Trapped ions can work at room temperature with transitions of similar frequency, because they are almost isolated from their surroundings and are prepared with laser light.

## Common mistakes

- **"A qubit is 0 and 1 at the same time."** The state $|+\rangle$ gives $+1$ with certainty along $x$. It is a definite state, different from a bit whose value is unknown, which corresponds to the centre of the ball.
- **Using the angle on the sphere in the amplitudes.** The states $|0\rangle$ and $|1\rangle$ are orthogonal, but on the sphere they are $180^\circ$ apart. Angles in the state space are half of those on the sphere.
- **Taking the axes as directions in space.** They are so only for a spin one-half. For a photon or a circuit the sphere is abstract.
- **Assuming that every two-level system is a good qubit.** It must also be possible to prepare, control, measure and isolate it, and real systems have further levels that must not be excited.

## Limits and connections

The picture of the sphere holds for one qubit. Two qubits need more than two arrows, because their joint state can have *entanglement*, and for a larger register there is no similarly simple picture.

Benjamin Schumacher introduced the word qubit in a paper of 1995, crediting a conversation with William Wootters. The mathematics is that of the spin one-half. Qubits are realized with trapped ions, neutral atoms, photons, electron and nuclear spins and superconducting circuits, the subject of *quantum computing platforms*. Sequences of gates form *quantum circuits*. The disturbance caused by measurement protects the key in *quantum cryptography*, and interaction with the surroundings changes the length of the Bloch vector and usually shrinks it, as described by *decoherence* and the *Lindblad equation*.
