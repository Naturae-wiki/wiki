---
id: quantum-field-theory/non-perturbative-solutions/instantons
title: Instantons
summary: Solutions of the Euclidean field equations that describe tunneling between vacua.
prerequisites: [quantum-field-theory/non-perturbative-solutions/solitons, quantum-field-theory/functional-integral/generating-functional]
tags: [quantum-field-theory, non-perturbative, instantons, tunnelling, double-well, topological-charge]
aliases: [istantoni, istantone, pseudoparticelle]
references:
  - title: The Double Well Done Doubly-Well
    author: Aurélien Dersy, Matthew D. Schwartz
    url: https://arxiv.org/abs/2606.05282
    license: CC-BY-4.0
    note: "Level splitting of the double well with its first correction 71/72 divided by the action, the determinant ratio 12, and the dilute-gas sum."
  - title: Instanton
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Instanton
    license: CC-BY-SA-4.0
    note: "Self-dual Yang-Mills solutions, integer instanton number, the names behind the BPST instanton, the vacuum labelled by the angle theta."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A classical particle at the bottom of one valley stays there. A quantum particle can tunnel to the next valley, although no classical motion with the available energy goes through the hill between them. The surprising fact behind this page is that there is a classical motion after all, if time is made imaginary. In imaginary time the potential is turned upside down, valleys become hills, and the particle can roll from one to the other. This motion is an **instanton**. It takes place around one instant of imaginary time, hence the name. Its action $S$ fixes the size of the tunnelling effect, which is proportional to $e^{-S}$.

The same mathematics has already appeared: the instanton of a particle in a double well is the kink of the page on [solitons](solitons.md), with the space coordinate read as imaginary time. The page works out this case completely and then describes instantons in gauge theories. Units $\hbar = c = 1$ are used.

## Imaginary time

Set $t = -i\tau$. For a particle of unit mass and position $q$ in a potential $V$, the weight $e^{iS}$ of the path integral of the page on the [generating functional](../functional-integral/generating-functional.md) becomes $e^{-S_\text{E}}$ with the **Euclidean action**

$$
S_\text{E}[q] = \int\dd\tau\left[\tfrac12\Big(\frac{\dd q}{\dd\tau}\Big)^2 + V(q)\right].
$$

The amplitude $\langle q_\text f|e^{-H\mathcal T}|q_\text i\rangle$ is the sum over paths that go from $q_\text i$ to $q_\text f$ in the imaginary time $\mathcal T$. Its use is that it reveals the lowest energies: inserting the energy eigenstates gives $\sum_ne^{-E_n\mathcal T}\langle q_\text f|n\rangle\langle n|q_\text i\rangle$, and for large $\mathcal T$ the lowest levels dominate.

If the action is large, the integral is dominated by paths near a minimum of $S_\text{E}$. These satisfy $\dd^2q/\dd\tau^2 = +V'(q)$, which is Newton's law in the potential $-V$. An **instanton** is a solution of finite action that begins in one minimum of $V$ and ends in another.

## The double well

Take $V(q) = \frac\lambda4(q^2 - v^2)^2$, with minima at $\pm v$. Small oscillations in each valley have frequency $\omega$, with $\omega^2 = 2\lambda v^2$. The action $S_\text{E}$ has exactly the form of the static energy of the kink, with $\phi \to q$, $x \to \tau$ and $m \to \omega$. The results of that page therefore apply:

$$
q_\text I(\tau) = v\tanh\frac{\omega(\tau - \tau_0)}{2}, \qquad S = \int_{-v}^{v}\sqrt{2V(q)}\,\dd q = \frac{\omega^3}{3\lambda} .
$$

The solution spends almost all the time in the two valleys and crosses during an interval of about $1/\omega$ around $\tau_0$, which is arbitrary. The solution $-q_\text I$ goes back and is called an anti-instanton. With $\hbar$ restored the weight is $e^{-S/\hbar}$, and $S$ is the integral of $\sqrt{2V}$ under the barrier, the exponent known from the [WKB approximation](../../analysis/variational-and-asymptotic-methods/wkb-approximation.md).

**Statement.** Without tunnelling the two lowest states would both have energy $\frac12\omega$, one for each valley. Instantons split them. For $S \gg 1$,

$$
E_{0,1} = \frac\omega2 \mp Ke^{-S}, \qquad \Delta E = E_1 - E_0 = 2\omega\sqrt{\frac{6S}{\pi}}\;e^{-S} .
$$

## Derivation

**One instanton.** Paths near $q_\text I$ contribute $e^{-S}$ times a Gaussian integral over small deviations. One deviation costs no action: a shift of $\tau_0$. It must be integrated exactly, and it gives a factor $\mathcal T$. Changing variable from the deviation to $\tau_0$ brings a factor $\sqrt{S/2\pi}$, because the norm of $\dd q_\text I/\dd\tau$ squared is $\int(\dd q_\text I/\dd\tau)^2\dd\tau = S$. The remaining deviations, compared with those around a constant path, give a ratio of determinants known from the exactly solvable operator $-\partial_\tau^2 + \omega^2 - \frac32\omega^2\operatorname{sech}^2(\omega\tau/2)$. We quote its value, a factor $\sqrt{12}\,\omega$. Relative to the paths that stay in one valley, one instanton therefore contributes $K\mathcal Te^{-S}$, with

$$
K = \sqrt{\frac{S}{2\pi}}\,\sqrt{12}\,\omega = \omega\sqrt{\frac{6S}{\pi}} .
$$

**Many instantons.** In a long time the particle can cross many times, as in the left panel of the figure. Crossings that are far apart contribute independent factors. Their times are ordered, so $n$ of them give $(K\mathcal Te^{-S})^n/n!$. An even number returns to the starting valley, and an odd number ends in the other:

$$
\langle{+v}|e^{-H\mathcal T}|{+v}\rangle \propto e^{-\omega\mathcal T/2}\cosh\left(K\mathcal Te^{-S}\right), \qquad \langle{-v}|e^{-H\mathcal T}|{+v}\rangle \propto e^{-\omega\mathcal T/2}\sinh\left(K\mathcal Te^{-S}\right) .
$$

Written with exponentials, these contain exactly two energies, $\frac12\omega \mp Ke^{-S}$. The lower one has the same sign in both amplitudes, so its state is even in $q$; the upper one is odd. This sum is called the **dilute instanton gas**. It is consistent because the mean distance between crossings, $e^S/K$, is much longer than their duration $1/\omega$ when $S$ is large.

![Left: a history in imaginary time with four crossings between the two minima, labelled I for instantons and A for anti-instantons; each lasts a few units of 1/omega. Right: splitting of the two lowest levels on a logarithmic scale against the action of one instanton; the instanton formula, a line, approaches the values from numerical diagonalization, circles, as the action grows](../../../figures/quantum-field-theory/non-perturbative-solutions/instanton-tunnelling.svg)

## Worked example with numbers

Take $\lambda = \omega^3/30$, so $S = 10$. The barrier height is $\lambda v^4/4 = \omega^4/16\lambda = 1.875\,\omega$, well above the level $\frac12\omega$.

- **Formula.** $K = \omega\sqrt{60/\pi} = 4.37\,\omega$ and $e^{-10} = 4.54\times10^{-5}$, so $\Delta E = 3.97\times10^{-4}\,\omega$.
- **Exact.** Numerical diagonalization of the Hamiltonian gives $E_0 = 0.48163\,\omega$, $E_1 = 0.48198\,\omega$ and $\Delta E = 3.55\times10^{-4}\,\omega$.

The ratio is $0.894$. The next term of the expansion is known, and multiplies the formula by $1 - 71/(72S) = 0.901$. For $S = 5$ the ratio falls to $0.757$, and for $S = 15$ it rises to $0.931$. A particle prepared in one valley oscillates to the other and back with period $2\pi/\Delta E = 1.77\times10^4/\omega$, about 2800 periods of the small oscillations.

The mean of the two levels also differs from $\frac12\omega$, by $-0.018\,\omega$. This shift is much larger than the splitting, but it is an ordinary effect of perturbation theory in $\lambda$. The splitting is not: $e^{-\omega^3/3\lambda}$ and all its derivatives vanish as $\lambda \to 0^+$, so its power series in $\lambda$ is zero at every order.

## Instantons in gauge theories

In field theory an instanton is localized in all four Euclidean coordinates. A field of one space dimension with the double-well potential does *not* have such tunnelling between its two vacua. The whole line would have to cross at once, with an action proportional to its length. For infinite length the amplitude is zero, the two vacua remain separate, and the symmetry is broken.

Gauge theories with a non-commuting group, such as SU(2), do have instantons. The potentials $A^a_\mu$, with $a = 1, 2, 3$, have a field strength $F^a_{\mu\nu}$ and a coupling $g$, defined on the page on *Yang–Mills theory*. Finite action requires $F = 0$ far away. There $A$ need not vanish, but it must be a gauge transformation of zero. This assigns an element of SU(2) to each direction in four dimensions, that is a map from a sphere $S^3$ to SU(2), which is itself a sphere $S^3$. Such maps are classified by an integer $\nu$, the number of times the first sphere covers the second, as explained in [topology for physicists](../../geometry/differential-geometry/topology-for-physicists.md). It can be written as an integral of the field:

$$
\nu = \frac{g^2}{32\pi^2}\int\dd^4x\,F^a_{\mu\nu}\tilde F^a_{\mu\nu}, \qquad \tilde F^a_{\mu\nu} = \tfrac12\epsilon_{\mu\nu\rho\sigma}F^a_{\rho\sigma} .
$$

Repeated indices are summed. The lowest action follows by completing the square, as for the kink. Since $\tilde F^a_{\mu\nu}\tilde F^a_{\mu\nu} = F^a_{\mu\nu}F^a_{\mu\nu}$,

$$
S_\text{E} = \frac14\int\dd^4x\,F^a_{\mu\nu}F^a_{\mu\nu} = \frac18\int\dd^4x\left(F^a_{\mu\nu} \mp \tilde F^a_{\mu\nu}\right)^2 \pm \frac{8\pi^2}{g^2}\,\nu \;\ge\; \frac{8\pi^2}{g^2}\,|\nu| .
$$

The bound is reached by **self-dual** fields, $F = \pm\tilde F$. The solution with $\nu = 1$ was found by Belavin, Polyakov, Schwarz and Tyupkin in 1975. Its action density is a smooth lump of arbitrary size $\rho$,

$$
\frac14F^a_{\mu\nu}F^a_{\mu\nu} = \frac{48\,\rho^4}{g^2\,(x^2 + \rho^2)^4}, \qquad \int\dd^4x\,\frac{48\,\rho^4}{g^2(x^2 + \rho^2)^4} = \frac{48}{g^2}\cdot\frac{\pi^2}{6} = \frac{8\pi^2}{g^2} .
$$

The integers $\nu$ connect a whole row of classical vacua, as if the double well were replaced by a periodic potential. The true vacua are superpositions labelled by an angle $\theta$, and different $\theta$ describe different theories.

**Size of the effect.** With $\alpha = g^2/4\pi$ the weight is $e^{-2\pi/\alpha}$. For the weak interaction $\alpha \approx 0.0338$ at the mass of the $Z$ boson, and the factor is $e^{-186} \approx 10^{-81}$. For the strong interaction with $\alpha_s = 0.3$ it is $e^{-20.9} \approx 8\times10^{-10}$. The coupling grows with the size $\rho$, so large instantons are far less suppressed, and there the dilute-gas approximation is no longer reliable.

## Checks

- **Dimensions.** With unit mass and $\hbar = 1$, $q$ has dimension $[E]^{-1/2}$ and $\lambda$ has $[E]^3$. So $S = \omega^3/3\lambda$ is a number, as an exponent must be.
- **High barrier.** For $\lambda \to 0$ at fixed $\omega$ the wells move apart, $S \to \infty$ and $\Delta E \to 0$.
- **Zero energy.** In the inverted potential the motion starts at rest on a hilltop, so $\frac12(\dd q/\dd\tau)^2 = V$. The two terms of $S_\text{E}$ are then equal, as they are for the kink.

## Common mistakes

- **Taking the instanton for a motion in real time.** It is a dominant path of an integral in imaginary time. Nothing in the laboratory follows it.
- **Confusing instantons with solitons.** A soliton is localized in space and persists in time. An instanton is localized in imaginary time as well, and it describes a transition, not a particle.
- **Squaring at the wrong place.** The level splitting is an amplitude and contains $e^{-S}$. The probability of passing once through a barrier contains $e^{-2S}$, with $S$ the integral across it.
- **Keeping one instanton.** For $\mathcal T \gg e^S/K$ the term with one crossing exceeds the term with none. The sum over all numbers is needed to obtain an energy.

## Connections

The page joins the kink of the page on [solitons](solitons.md) with the [generating functional](../functional-integral/generating-functional.md) in imaginary time. The periodic version of the same integral is the *Matsubara formalism*. Instantons contribute to processes that violate conservation laws broken by *chiral anomalies*, and they are studied numerically in *lattice QCD*.
