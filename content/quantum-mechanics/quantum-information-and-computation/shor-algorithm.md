---
id: quantum-mechanics/quantum-information-and-computation/shor-algorithm
title: Shor's algorithm
summary: Quantum algorithm for integer factoring in polynomial time, based on the quantum Fourier transform.
prerequisites:
  - quantum-mechanics/quantum-information-and-computation/quantum-circuits
tags: [quantum-mechanics, quantum-algorithms, shor, quantum-fourier-transform, factoring]
aliases: [algoritmo di Shor, algoritmo di fattorizzazione di Shor]
references:
  - title: Shor's algorithm
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Shor%27s_algorithm
    license: CC-BY-SA-4.0
    note: "Checked the 1994 origin, the reduction to order finding, the conditions on N, the continued-fraction step, and the experiments and their criticism."
  - title: How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits
    author: Craig Gidney, Martin Ekerå
    url: https://arxiv.org/abs/1905.09749
    license: CC-BY-4.0
    note: "Resource estimate for 2048 bits: 20 million noisy qubits and 8 hours."
  - title: How to factor 2048 bit RSA integers with less than a million noisy qubits
    author: Craig Gidney
    url: https://arxiv.org/abs/2505.15917
    license: CC-BY-4.0
    note: "Lower estimate of 2025: less than a million noisy qubits and less than a week, with the same hardware assumptions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Multiplying two large prime numbers is fast. Recovering them from the product is, as far as anyone knows, very slow on a classical computer, and the security of the RSA encryption system rests on this. In 1994 Peter Shor found a quantum algorithm that factors an integer with a number of steps growing only as a power of its number of digits. Its core is a circuit that finds the period of a function by interference.

## The idea in words

The algorithm does not search for the factors. It uses a fact of number theory: the factors of $N$ can be obtained from the *period* of the sequence of the powers of a number $a$, each reduced to its remainder on division by $N$. For $N = 21$ and $a = 2$ the remainders are $1, 2, 4, 8, 16, 11, 1, 2, \ldots$, with period 6. For an $N$ of hundreds of digits the period usually has hundreds of digits too, and listing the terms is hopeless.

A quantum register can hold all the terms in superposition. As in a diffraction grating, a regular spacing in one variable produces sharp peaks in the conjugate variable. The operation that passes from one to the other is the quantum Fourier transform. A measurement returns the position of one peak, and an ordinary calculation turns it into the period.

## Precise statement

Write $u\equiv v \pmod N$ if $u-v$ is a multiple of $N$, and $\gcd$ for the greatest common divisor. Let $N$ be odd, composite and not a power of a prime; the excluded cases are easy to handle classically. If $\gcd(a,N) = 1$, the **order** of $a$ modulo $N$ is the smallest integer $r>0$ with

$$
a^r\equiv1\pmod N
$$

It is the period of the function $x\mapsto a^x\bmod N$. The algorithm is:

1. Choose $a$ at random with $1<a<N$. If $\gcd(a,N)>1$, this is already a factor. Stop.
2. Find the order $r$ of $a$ with the quantum circuit below.
3. If $r$ is odd, or if $a^{r/2}\equiv-1\pmod N$, go back to step 1.
4. Otherwise $\gcd(a^{r/2}-1,N)$ and $\gcd(a^{r/2}+1,N)$ are factors of $N$ different from 1 and $N$.

Only step 2 is quantum. Greatest common divisors are computed quickly by Euclid's algorithm. All the quantities are integers, and the cost is a number of elementary gates.

**Why step 4 works.** Since $r$ is even, $N$ divides $a^r-1 = (a^{r/2}-1)(a^{r/2}+1)$. It does not divide the first factor, because then the order would be $r/2$ or less. It does not divide the second, because of step 3. So neither greatest common divisor is $N$. Neither can be 1, because then $N$ would divide the other factor. Both are therefore proper factors. A theorem of number theory, not proved here, says that for a random $a$ coprime to $N$ step 3 lets the algorithm go on with probability at least $\tfrac12$. For $N = 21$ it does so for 6 of the 12 numbers coprime to 21.

## The quantum Fourier transform

Take a register of $t$ qubits and let $Q = 2^t$. Its basis states are $|x\rangle$ with $x = 0, \ldots, Q-1$. The **quantum Fourier transform** (QFT) is the unitary operation

$$
\mathrm{QFT}\,|x\rangle = \frac1{\sqrt Q}\sum_{y=0}^{Q-1}e^{2\pi\mathrm ixy/Q}\,|y\rangle
$$

It applies the discrete Fourier transform to the $Q$ amplitudes. Its efficiency comes from a factorization. Write $y = \sum_{l=1}^t y_l2^{t-l}$ with binary digits $y_l$. Then $xy/Q = \sum_l y_lx/2^l$, the exponential becomes a product, and

$$
\mathrm{QFT}\,|x\rangle = \bigotimes_{l=1}^t\frac{|0\rangle+e^{2\pi\mathrm ix/2^l}|1\rangle}{\sqrt2}
$$

The phase of factor $l$ depends only on the last $l$ bits of $x$, because the higher ones change $x/2^l$ by an integer. So each factor is made with one Hadamard gate and $l-1$ controlled phase gates, and the total is $t(t+1)/2$ gates, plus some exchanges that reverse the order of the qubits. For $t = 9$ that is 45 gates acting on 512 amplitudes. The classical [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md) needs about $Q\log_2Q$ operations. The transformed amplitudes cannot be read, however. They only fix the probabilities of a measurement.

## Finding the order

The [circuit](quantum-circuits.md) uses a first register of $t$ qubits, with $N^2\le Q<2N^2$, and a second one of $n$ qubits, enough to hold a number smaller than $N$.

**Preparation.** Hadamard gates on the first register produce a uniform superposition. Then controlled multiplications compute the powers:

$$
\frac1{\sqrt Q}\sum_{x=0}^{Q-1}|x\rangle|1\rangle\ \longrightarrow\ \frac1{\sqrt Q}\sum_{x=0}^{Q-1}|x\rangle|a^x\bmod N\rangle
$$

Multiplication by $a$ modulo $N$ is reversible, because $\gcd(a,N) = 1$. The power is built from the binary digits of $x$: the qubit of weight $2^j$ controls a multiplication by $a^{2^j}\bmod N$, a constant computed beforehand by repeated squaring. So $t$ multiplications are enough.

**Interference.** The values $x$ with the same $a^x\bmod N$ are $x = x_0+jr$, with $0\le x_0<r$ and $j = 0, \ldots, m-1$. The number $m$ of terms is $Q/r$ rounded up or down. Terms with different $x_0$ have orthogonal states in the second register and do not interfere. After the QFT the amplitude of $y$ in the class $x_0$ is

$$
A_{x_0}(y) = \frac1Q\,e^{2\pi\mathrm ix_0y/Q}\sum_{j=0}^{m-1}e^{2\pi\mathrm ijry/Q},\qquad P(y) = \sum_{x_0=0}^{r-1}|A_{x_0}(y)|^2
$$

The sum is a geometric series, with modulus $|\sin(\pi m\delta)/\sin(\pi\delta)|$, where $\delta$ is the distance of $ry/Q$ from the nearest integer $k$. It is large only if $\delta$ is almost zero, that is if

$$
\frac yQ\approx\frac kr,\qquad k = 0, 1, \ldots, r-1
$$

**Probability of a peak.** Let $y$ be the integer closest to $kQ/r$. Then $\delta\le r/(2Q)$, so $m\delta\le\tfrac12$ up to corrections of order $r/Q$. For such values $\sin(\pi m\delta)\ge2m\delta$, while $\sin(\pi\delta)\le\pi\delta$. The modulus of the sum is at least $2m/\pi$, and with $m\approx Q/r$

$$
P(y)\ge r\,\frac{4m^2}{\pi^2Q^2}\approx\frac4{\pi^2r}
$$

There are $r$ peaks, so one of these integers is found with probability at least about $4/\pi^2 = 0.405$.

**From the peak to the order.** The measured $y$ satisfies $|y/Q-k/r|\le1/(2Q)\le1/(2N^2)$. Two different fractions with denominators below $N$ differ by more than $1/N^2$, so only one of them can be this close to $y/Q$. The expansion of $y/Q$ as a continued fraction finds it quickly. This is why $Q$ must be as large as $N^2$. If $k$ and $r$ have no common divisor, the denominator is $r$. The candidate is checked by computing $a^r\bmod N$. If the check fails, one tries small multiples or repeats the run.

## Worked example: factoring 21

Take $N = 21$ and $a = 2$. Since $N^2 = 441$, choose $t = 9$ and $Q = 512$. The second register needs 5 qubits. The order is $r = 6$, but the algorithm does not know it. The peaks lie near the multiples of $512/6 = 85.33$.

![Top: circuit for order finding, with a register of t qubits that controls multiplications modulo N and is then Fourier transformed. Bottom: exact probabilities of the result y for N = 21, a = 2 and 512 values; filled red circles mark the peaks whose fraction k/6 is in lowest terms and gives the order directly](../../../figures/quantum-mechanics/quantum-information-and-computation/shor-order-finding.svg)

The six peak values are $0, 85, 171, 256, 341, 427$. The results 0 and 256 have probability $0.167$ each and the other four $0.114$ each, in total $0.789$. This is well above the bound.

Suppose that the measurement gives $y = 85$. The continued fraction is

$$
\frac{85}{512} = \cfrac1{6+\cfrac1{42+\cfrac12}}
$$

Cutting it after each step gives the fractions $1/6$, $42/253$ and $85/512$. The last one with a denominator below 21 is $1/6$, so the candidate is $r = 6$. Indeed $2^6 = 64 = 3\times21+1$. The order is even and $2^3 = 8\not\equiv-1$. The factors are

$$
\gcd(8-1,21) = 7,\qquad \gcd(8+1,21) = 3
$$

If the result is $y = 171$, the fraction is $1/3$, because $k/r = 2/6$ has been reduced. The check fails, since $2^3 = 8$, and the multiple 6 works. The denominator 6 comes out directly with probability $0.32$ per run, summed over all $y$.

## Checks: size and cost

**Exact division.** If $r$ divides $Q$, then $\delta = 0$ at every peak, $m = Q/r$ exactly, and $P(y) = r(m/Q)^2 = 1/r$. The $r$ peaks take all the probability. This happens for $N = 15$, where every order is a power of 2, and so 15 is an unusually easy case.

**Cost.** For a number of $n$ bits there are about $2n$ multiplications, each costing about $n^2$ gates with the school method. The total grows as $n^3$, and the QFT adds only about $2n^2$. For $n = 2048$, $2n^3 = 1.7\times10^{10}$, up to a constant factor. The best known classical method, the number field sieve, needs about $\exp\big[(64/9)^{1/3}(\ln N)^{1/3}(\ln\ln N)^{2/3}\big]$ steps. This rough formula gives $10^{35}$ for the same size.

## Common mistakes

- **"It tries all the divisors at once."** It finds a period, and the factors follow by classical arithmetic.
- **"The QFT gives the spectrum."** One run gives one value of $y$, chosen at random among the peaks.
- **"One run always succeeds."** $y = 0$ gives no information, and the choice of $a$ can fail. A few repetitions are normally enough.
- **"It breaks all cryptography."** It solves factoring and *discrete logarithms*, on which RSA and Diffie-Hellman key exchange are based. For symmetric ciphers only the weaker gain of *Grover's algorithm* is known.
- **"Factoring is proved to be hard classically."** No such proof exists.

## Limits and connections

The derivation assumes perfect gates. Demonstrations began in 2001 with seven nuclear spins, followed by photons, solid-state qubits and trapped ions. They treated only very small numbers, and many used circuits simplified with knowledge of the answer. Attacking a key of practical size requires *quantum error correction*. For a number of 2048 bits, an estimate published in 2021 by Gidney and Ekerå was 20 million noisy qubits working for 8 hours. In 2025 Gidney lowered it, with the same assumptions about the hardware, to less than a million qubits working for less than a week. Preprints of 2026 (for example arXiv:2602.11457 and arXiv:2603.28627) go below 100 000 qubits, with other error-correcting codes and more demanding assumptions, such as connections between qubits that are not neighbors or qubits almost free of one type of error. Their running times go from days to many years. These numbers are calculations for machines that do not exist yet, and they depend strongly on the assumptions.

The page builds on [quantum circuits](quantum-circuits.md): the order-finding circuit extends the phase readout described there from one control qubit to $t$. The *Deutsch-Jozsa algorithm* has the same structure with Hadamard gates in place of the QFT. The relation between a period and sharp peaks is that of the [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md).
