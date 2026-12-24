---
id: quantum-mechanics/quantum-information-and-computation/quantum-cryptography-bb84
title: Quantum cryptography and BB84
summary: Key distribution protocol whose security rests on the disturbance caused by measuring quantum states.
prerequisites:
  - quantum-mechanics/quantum-information-and-computation/qubit
  - quantum-mechanics/postulates-and-formalism/quantum-measurement
tags: [quantum-mechanics, quantum-information, quantum-cryptography, bb84, key-distribution]
aliases: [crittografia quantistica, distribuzione quantistica di chiavi, protocollo BB84]
references:
  - title: "Quantum Bit Error Rate Analysis in BB84 Quantum Key Distribution: Measurement, Statistical Estimation, and Eavesdropping Detection"
    author: Jaydeep Rath, Prajwal Panth, P. S. N. Bhaskar
    url: https://arxiv.org/abs/2603.27278
    license: CC-BY-4.0
    note: Checked the steps of the protocol, the 25 % error under full intercept-resend and its linear dependence on the intercepted fraction, the threshold near 11 % and the practical attacks.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two people who share a secret string of random bits, a **key**, can exchange messages that nobody else can read. The hard part is to share the key in the first place. If it travels through an ordinary channel, an eavesdropper can copy it and leave no trace. Quantum key distribution sends the key in quantum states, which cannot be read without the risk of changing them. A spy may still listen, but the users can tell how much was heard, and discard the key before using it. BB84, proposed by Charles Bennett and Gilles Brassard in 1984, is the first protocol of this kind and still the best known.

## The idea in words

By tradition the sender is Alice, the receiver Bob and the eavesdropper Eve. Alice writes each bit on a single photon in one of two "alphabets", chosen at random. Reading with the right alphabet gives the bit. Reading with the wrong one gives a random answer and erases the original.

Eve does not know which alphabet was used. If she guesses wrong, she spoils the photon and cannot restore it. Later Alice and Bob compare a few bits. Too many differences mean that someone has been reading.

The key carries no message. It is only random numbers, so nothing is lost if it must be thrown away.

## Why a key is enough

Let the message be a string of bits $m$ and the key a random string $k$ of the same length, used once. Alice sends $c = m\oplus k$, where $\oplus$ is addition modulo 2, bit by bit. Bob computes $c\oplus k = m$. For someone without $k$, every message of that length is equally compatible with $c$. This scheme is the **one-time pad**. It turns the problem of secrecy into the problem of distributing keys.

## The protocol

The two alphabets are two bases of a [qubit](qubit.md):

- the $Z$ basis, with $|0\rangle$ for bit 0 and $|1\rangle$ for bit 1;
- the $X$ basis, with $|+\rangle = (|0\rangle+|1\rangle)/\sqrt2$ for bit 0 and $|-\rangle = (|0\rangle-|1\rangle)/\sqrt2$ for bit 1.

With photons these can be horizontal and vertical polarization, and the two diagonal ones. Every state of one basis has overlap $|\langle0|\pm\rangle|^2 = |\langle1|\pm\rangle|^2 = \frac12$ with every state of the other.

1. **Send.** For each round Alice draws a random bit and a random basis, and sends the corresponding state.
2. **Measure.** Bob draws a random basis and measures in it.
3. **Sift.** Over a public channel they announce the bases, but not the bits. They keep the rounds with equal bases, about half.
4. **Estimate errors.** They reveal a random sample of the kept bits. The fraction that disagrees estimates the **quantum bit error rate** $Q$. The sample is then discarded.
5. **Stop or continue.** If $Q$ is too high they abort. Otherwise they correct the remaining errors by exchanging further information in public.
6. **Privacy amplification.** They compress the corrected string with a public, randomly chosen function into a shorter one, about which Eve knows practically nothing.

The public channel may be overheard but must be **authenticated**: Alice and Bob need to be sure they are talking to each other. This requires a short secret shared in advance, so the protocol is best described as *growing* a key.

![Left: eight rounds without an eavesdropper, with Alice's bits, bases and states and Bob's bases and results; the boxed columns, where the bases agree, give the sifted key 01001. Right: ideal number of secret bits per sifted bit against the error rate; the solid curve falls to zero at 11.0 percent, and a dashed line marks the 25 percent produced by intercepting every photon](../../../figures/quantum-mechanics/quantum-information-and-computation/bb84-rounds-and-key-rate.svg)

## Why Eve cannot copy first

Eve would like to keep a copy of each photon and measure it after the bases are announced. Suppose a unitary $U$ could copy both states of the pair $|0\rangle,|+\rangle$ onto a blank system $|b\rangle$: $U|0\rangle|b\rangle = |0\rangle|0\rangle$ and $U|+\rangle|b\rangle = |+\rangle|+\rangle$. A unitary preserves inner products. Before the copy the inner product is $\langle0|+\rangle\langle b|b\rangle = 1/\sqrt2$. Afterwards it is $\langle0|+\rangle^2 = \frac12$. These are different, so no such $U$ exists. This is a case of the **no-cloning theorem**. It extends to devices with extra auxiliary systems, whose inner products can only make the second number smaller in modulus.

The same argument shows that information costs disturbance. Suppose a probe leaves both states intact, $U|0\rangle|b\rangle = |0\rangle|e_0\rangle$ and $U|+\rangle|b\rangle = |+\rangle|e_+\rangle$. Then $\langle0|+\rangle = \langle0|+\rangle\langle e_0|e_+\rangle$, hence $\langle e_0|e_+\rangle = 1$. The two final probe states are identical, and Eve has learned nothing.

## The error rate of intercept and resend

The simplest attack is to measure each photon and send Bob a new one in the state found. Consider the rounds that Alice and Bob keep.

- With probability $\frac12$ Eve uses Alice's basis. She learns the bit and the photon she sends is correct. No error.
- With probability $\frac12$ she uses the other basis. She sends a state of the wrong basis, and Bob's result is random. It is wrong with probability $\frac12$.

So $Q = \frac12\cdot\frac12 = \frac14$. If she attacks only a fraction $f$ of the photons, $Q = f/4$.

Can a cleverer axis help? Let Eve measure along an axis of the Bloch sphere in the plane of $z$ and $x$, at angle $\theta$ from $z$. A $Z$ state is found "along" with probability $\cos^2\frac\theta2$, and the state resent has the same probability of giving Alice's bit. The bit survives with probability $\cos^4\frac\theta2+\sin^4\frac\theta2 = 1-\frac12\sin^2\theta$. For an $X$ state the angle is $90^\circ-\theta$, and the error is $\frac12\cos^2\theta$. The average, $\frac12\big(\frac12\sin^2\theta+\frac12\cos^2\theta\big) = \frac14$, does not depend on the axis. What changes is what Eve learns before the bases are announced: at $\theta = 45^\circ$ she guesses each bit correctly with probability $\cos^2(22.5^\circ) = 0.854$, against $0.75$ for measurements in $Z$ or $X$.

## Worked example

Alice sends $20\,000$ photons and none is lost. After sifting about $10\,000$ bits remain. They reveal $5000$ and keep $5000$.

**Full attack.** Each revealed bit agrees with probability $\frac34$. The chance that $n$ bits show no error is $(3/4)^n$: $0.056$ for $n = 10$, $5.7\times10^{-7}$ for $n = 50$. With $5000$ bits Eve is caught with certainty for all practical purposes.

**A quiet line.** Suppose instead that $2.0\%$ of the revealed bits are wrong. The statistical uncertainty is $\sqrt{0.02\cdot0.98/5000} = 0.2\%$. The errors may come from imperfect optics, but the users attribute all of them to Eve. Security proofs give, for long keys, a number of secret bits per sifted bit of
$$
R = 1-2h(Q),\qquad h(Q) = -Q\log_2Q-(1-Q)\log_2(1-Q)
$$
where $h$ is the binary entropy, in bits. One $h(Q)$ is the price of error correction. The other bounds what Eve can know, as inferred from the errors in the complementary basis. Here $h(0.02) = 0.141$ and $R = 0.717$, so the $5000$ bits yield about $3600$ secret ones, before a further reduction for the finite size of the sample.

## Checks

**Limits.** For $Q = 0$, $h = 0$ and every bit is secret. The rate vanishes when $h(Q) = \frac12$, at $Q = 11.0\%$. Above this value the standard procedure with one-way public messages fails. Full interception, with $25\%$, lies well above it.

**One basis only.** If Alice and Bob always used $Z$, Eve could measure in $Z$, resend and cause no error. The protocol would then be classical. Two incompatible bases are essential.

**Simulation.** A computer run of $400\,000$ rounds kept $50.0\%$ of them, with an error rate of $25.0\%$ under full attack and zero without it.

## From the ideal to real devices

The security proof concerns states and devices that behave as described. Practice adds difficulties.

- **More than one photon.** Attenuated laser pulses contain a random number of photons. With a mean of $0.1$ per pulse, $4.9\%$ of the non-empty pulses contain two or more. Eve can keep one and pass the rest on, learning the bit without error. The remedy is to vary the intensity at random with *decoy states*, which reveal such an attack through the photon losses.
- **Loss.** An optical fibre that loses $0.2\unit{dB/km}$ transmits $1\%$ of the photons over $100\unit{km}$ and $10^{-10}$ over $500\unit{km}$. Lost photons are not a security risk by themselves but reduce the rate. Unknown qubits cannot be amplified, by the no-cloning theorem. A satellite link reported in 2017 reached $1200\unit{km}$.
- **Imperfect detectors.** Bright light can take control of some detectors. Such attacks exploit the apparatus and not quantum mechanics, and they have been demonstrated.

## Common mistakes

- **"The message is sent in quantum states."** Only random key bits are. The encrypted message travels on an ordinary channel.
- **"Eavesdropping is impossible."** It is possible but detectable. Eve can also block the line, and no protocol prevents that.
- **"Any error means a spy."** Real lines always have errors. What matters is whether $Q$ is below the threshold.
- **"BB84 uses entanglement."** Alice sends single, unentangled qubits. Entanglement appears in other protocols and as a tool in some proofs.
- **"It replaces all cryptography."** It distributes keys. Authentication, signatures and storage need other methods.

## Connections

BB84 is an application of the rules of [quantum measurement](../postulates-and-formalism/quantum-measurement.md): the second example on that page, a $Z$ state spoiled by an $X$ measurement, is Eve's problem. The entropy $h(Q)$ is that of a qubit with eigenvalues $Q$ and $1-Q$, a case of the *von Neumann entropy*. Interest in the subject grew because *Shor's algorithm* would break widely used public-key systems, whose security rests on the difficulty of a calculation. The security of BB84 rests on physical laws and on trust in the devices.
