---
id: atomic-molecular-optical-physics/one-electron-atoms/lamb-shift
title: "Lamb shift"
summary: "Small splitting between levels that Dirac theory predicts degenerate, caused by vacuum fluctuations of the field."
prerequisites: [atomic-molecular-optical-physics/one-electron-atoms/fine-structure]
tags: [hydrogen-atom, lamb-shift, quantum-electrodynamics, vacuum-fluctuations, self-energy, radiative-corrections]
references:
  - title: "Lamb shift"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lamb_shift"
    license: "CC-BY-SA-4.0"
    note: "History (Lamb and Retherford 1947, Bethe 1947), Welton's heuristic derivation and the measured 2s-2p interval."
aliases: [spostamento di Lamb]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In the Dirac theory of hydrogen, described on the [fine structure](fine-structure.md) page, the energy of a level depends only on $n$ and $j$. So $2s_{1/2}$ and $2p_{1/2}$ should have exactly the same energy, and this holds to all orders in $\alpha$, not just to the order of the perturbative formula. In 1947 Willis Lamb and Robert Retherford tested it with microwaves and found that it is wrong: $2s_{1/2}$ lies about $1\unit{GHz}$ above $2p_{1/2}$. That small gap, now called the **Lamb shift**, was the first clear evidence that the electromagnetic field itself has to be treated as a quantum system, even in an atom with no photons around.

The picture to keep in mind is a jittering electron. A quantized field is never completely still. Even in its ground state, the vacuum, every mode keeps a zero-point energy $\hbar\omega/2$ and a fluctuating electric field with zero mean and non-zero mean square. These fluctuations shake the electron, so it does not sit at a point but blurs over a tiny region, of order $10^{-13}\unit{m}$. An electron blurred like this feels the Coulomb potential averaged over that region. Away from the nucleus the average makes no difference, but near $r=0$, where $-1/r$ plunges, averaging makes the potential much less deep. Only $s$ states have a probability density at the nucleus, so they are the ones that lose binding energy and move up.

## Statement

To leading order, the radiative shift of a hydrogen $s$ level with principal quantum number $n$ is

$$
\Delta E_{n s} \approx \frac{4\alpha^5 mc^2}{3\pi n^3}\,\ln\frac{mc^2}{\bar E_n},
$$

and the shift of states with $\ell>0$ is much smaller. Here $m$ is the electron mass, $mc^2 = 511.0\unit{keV}$, and $\alpha\approx 1/137.036$ is the fine-structure constant. The logarithm's argument is a ratio of two energies, the electron rest energy and an average atomic excitation energy $\bar E_n$ known as the **Bethe energy**. For $2s$ it is $\bar E_2 = 226\unit{eV}$, and for $1s$ it is $\bar E_1 = 269\unit{eV}$. This is the formula Hans Bethe obtained in 1947, a few weeks after the measurement. Compared with the fine structure, which goes as $\alpha^4 mc^2$, the Lamb shift has one more power of $\alpha$, the cost of emitting and reabsorbing one virtual photon, multiplied by a large logarithm.

For a hydrogen-like ion of charge $Ze$, $\alpha^5$ becomes $\alpha(Z\alpha)^4$. The single $\alpha$ comes from the electron's coupling to the radiation field. The other four powers come from the nuclear Coulomb field, three through $|\psi(0)|^2$ and one through $\nabla^2V$, and therefore follow $Z$.

## Derivation: Welton's jittering electron

Theodore Welton's 1948 argument gives Bethe's formula in a few physical steps. Write $\vec r$ for the electron position that the atom alone would give, and $\delta\vec r$ for the extra displacement caused by the vacuum field. The potential energy actually felt is $V(\vec r + \delta\vec r)$. Expand it to second order:

$$
V(\vec r+\delta\vec r) = V(\vec r) + \delta\vec r\cdot\nabla V + \tfrac12\sum_{i,k}\delta r_i\,\delta r_k\,\partial_i\partial_k V + \dots
$$

The fluctuations have zero mean and point in every direction with equal probability, so $\langle\delta\vec r\rangle = 0$ and $\langle\delta r_i\delta r_k\rangle = \tfrac13\langle(\delta r)^2\rangle\,\delta_{ik}$. The average change in energy is therefore

$$
\langle\Delta V\rangle = \frac16\langle(\delta r)^2\rangle\,\nabla^2 V .
$$

For the Coulomb potential energy $V = -e^2/(4\pi\varepsilon_0 r)$, the identity $\nabla^2(1/r) = -4\pi\,\delta^3(\vec r)$ (see the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md)) gives $\nabla^2 V = (e^2/\varepsilon_0)\,\delta^3(\vec r)$. This is the same Laplacian that appears in the Darwin term. Taking the expectation value in the atomic state,

$$
\Delta E = \frac16\langle(\delta r)^2\rangle\,\frac{e^2}{\varepsilon_0}\,|\psi(0)|^2 .
$$

For $\ell>0$, $\psi(0) = 0$ and the shift vanishes at this order. For $ns$ states, $|\psi(0)|^2 = 1/(\pi n^3 a_0^3)$, where $a_0 = \hbar/(mc\alpha)$ is the Bohr radius.

**The size of the jitter.** Take a single field mode of angular frequency $\omega$ that is much faster than the orbital motion. The electron then responds like a free particle: $m\,\delta\ddot{\vec r} = -e\vec E_\omega$, so $\delta\vec r_\omega = e\vec E_\omega/(m\omega^2)$. The vacuum gives each mode an energy $\hbar\omega/2$. Counting both polarizations, the number of modes per unit volume in $\dd\omega$ is $\omega^2\,\dd\omega/(\pi^2c^3)$, so the zero-point energy density is $u(\omega)\,\dd\omega = \hbar\omega^3\,\dd\omega/(2\pi^2c^3)$. Half of it is electric, $\tfrac12\varepsilon_0\langle E^2\rangle_\omega = \tfrac12 u(\omega)$, which gives $\langle E^2\rangle_\omega\,\dd\omega = \hbar\omega^3\,\dd\omega/(2\pi^2\varepsilon_0c^3)$. Different modes are uncorrelated, so their contributions to the mean square add:

$$
\langle(\delta r)^2\rangle = \int \frac{e^2}{m^2\omega^4}\,\frac{\hbar\omega^3}{2\pi^2\varepsilon_0c^3}\,\dd\omega
= \frac{2\alpha}{\pi}\left(\frac{\hbar}{mc}\right)^2\int_{\omega_\text{min}}^{\omega_\text{max}}\frac{\dd\omega}{\omega},
$$

where $e^2/\varepsilon_0 = 4\pi\alpha\hbar c$ was used. The integral diverges logarithmically at both ends, so physical cutoffs are needed. Above $\omega_\text{max}\approx mc^2/\hbar$ the non-relativistic response fails, because the electron's reduced Compton wavelength $\hbar/mc$ sets the smallest scale it can be localized to. Below a frequency of order $\bar E_n/\hbar$ the electron is no longer free: it is bound, and the binding limits its response to slow fields, so the free-particle displacement, which grows as $1/\omega^2$, no longer applies. The integral is therefore $\ln(mc^2/\bar E_n)$. Substituting $\langle(\delta r)^2\rangle$ and $|\psi(0)|^2$,

$$
\Delta E_{ns} = \frac16\cdot\frac{2\alpha}{\pi}\frac{\hbar^2}{m^2c^2}\cdot 4\pi\alpha\hbar c\cdot\frac{m^3c^3\alpha^3}{\pi n^3\hbar^3}\,\ln\frac{mc^2}{\bar E_n}
= \frac{4\alpha^5mc^2}{3\pi n^3}\ln\frac{mc^2}{\bar E_n},
$$

which is the statement. The shift is positive because $\nabla^2V>0$ at the nucleus: a smeared electron samples the potential's bottomless well less effectively.

The heuristic cannot give the value of $\bar E_n$. Bethe obtained it from second-order perturbation theory in the coupling to the quantized field, the same calculation done properly. He made one decisive move: the self-energy of a *free* electron, which is infinite, was already included in its observed mass. He subtracted it, and what remained was finite apart from a logarithm. It was the first working example of **renormalization**. The field modes involved are those of the quantized electromagnetic field, treated as independent oscillators in the same way as the [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md).

![Left: the n = 2 levels of hydrogen. In Dirac theory 2s₁/₂ and 2p₁/₂ coincide; in reality 2s₁/₂ lies 1.06 GHz higher, about a tenth of the 10.97 GHz fine-structure interval. Right: the Coulomb potential energy of a point electron (solid) and the same potential averaged over a sphere of radius b (dashed), with b greatly exaggerated (b = 0.3 a₀ instead of about 0.0014 a₀). The average stays finite at the origin, so s states, which have probability density there, are bound less strongly.](../../../figures/atomic-molecular-optical-physics/one-electron-atoms/lamb-shift.svg)

## Worked example: the $2s$ level of hydrogen

The energy scale is $\alpha^5mc^2 = (7.2974\times10^{-3})^5\times 5.1100\times10^{5}\unit{eV} = 1.0574\times10^{-5}\unit{eV}$. For $n=2$ the prefactor is

$$
\frac{4}{3\pi\cdot 8}\times1.0574\times10^{-5}\unit{eV} = 5.610\times10^{-7}\unit{eV}.
$$

With $\bar E_2 = 226.4\unit{eV}$, the logarithm is $\ln(511\,000/226.4) = \ln 2257 = 7.722$. The shift is

$$
\Delta E_{2s} = 5.610\times10^{-7}\times 7.722\unit{eV} = 4.33\times10^{-6}\unit{eV}.
$$

Dividing by $h = 4.1357\times10^{-15}\unit{eV\,s}$ gives $1047\unit{MHz}$. The measured $2s_{1/2}$–$2p_{1/2}$ interval is $1057.8\unit{MHz}$, so this one-line estimate is within one per cent. The remaining difference comes from effects the estimate leaves out. The $2p_{1/2}$ level is also shifted, downwards, by about one per cent of the $s$ shift. The high-frequency modes need a relativistic treatment, which also brings in the electron's anomalous magnetic moment. Vacuum polarization, the creation of short-lived electron–positron pairs that screen the proton's charge, lowers $2s$ by about $27\unit{MHz}$. Finally, there are higher powers of $\alpha$.

The size of the jitter is also worth working out: $\langle(\delta r)^2\rangle^{1/2} = (2\alpha\times7.722/\pi)^{1/2}\times 3.862\times10^{-13}\unit{m} = 7.3\times10^{-14}\unit{m}$. That is about $1/700$ of the Bohr radius, but roughly ninety times the proton's radius.

## Checks

- **Dimensions.** $\alpha$ and the logarithm are pure numbers, so $\alpha^5mc^2$ is an energy. In the intermediate form, $\langle(\delta r)^2\rangle$ is $[L]^2$, $e^2/\varepsilon_0$ is an energy times a length, $[M][L]^3[T]^{-2}$, and $|\psi(0)|^2$ is $[L]^{-3}$. Their product is $[M][L]^2[T]^{-2}$, an energy.
- **Scaling with $n$.** The $1/n^3$ comes from $|\psi(0)|^2$. For $1s$, with $\bar E_1 = 269\unit{eV}$, the formula gives $8.19\unit{GHz}$, compared with a measured ground-state Lamb shift of about $8.17\unit{GHz}$. The ground state is shifted eight times more than $2s$, but it has no partner to split from, so its shift shows up only in precise comparisons of transition frequencies.
- **Classical limit.** With $\hbar\to0$ the zero-point energy and $\langle(\delta r)^2\rangle$ vanish, and so does the shift. The effect is purely quantum.
- **Size relative to fine structure.** Dividing the two scales gives $(4/3\pi)\,\alpha\ln(mc^2/\bar E_n)\approx0.02$, times numbers of order one that depend on the level. For the $n=2$ intervals the ratio is $1.058/10.97\approx0.1$, larger because the fine-structure interval is a difference between two shifts of the same order.

## Common mistakes and limits

- **Calling it part of fine structure.** Fine structure is the Dirac equation in an external field. The Lamb shift appears only when the field is quantized, and it is one order higher in $\alpha$.
- **Saying $p$ states are not shifted at all.** They vanish only in Welton's leading term. The full calculation moves them by a small amount, and both the measured interval and its theory include that.
- **Reading the jitter picture literally.** The cutoffs are inserted by hand, and the electron does not have a classical trajectory being kicked around. The picture gets the sign, the $\alpha^5$ and the logarithm right, but the constant under the logarithm needs Bethe's calculation or full quantum electrodynamics.
- **Confusing it with vacuum polarization.** That is a separate, smaller and opposite-sign contribution. In hydrogen most of the shift comes from the electron's self-energy, its interaction with its own radiation field.
- **Confusing it with hyperfine structure**, which comes from the proton's magnetic moment. The [reduced mass](../../mechanics/gravitation-and-central-forces/reduced-mass.md) and the finite size of the proton also move the levels slightly. All of these must be subtracted before measured hydrogen frequencies can test quantum electrodynamics.

## Where it leads

The page builds on [fine structure](fine-structure.md), whose $n\ell_j$ levels it splits, and on the idea that a quantized field has zero-point fluctuations. The same vacuum fluctuations produce the Casimir force between neutral plates and the Casimir–Polder force between an atom and a wall. Bethe's subtraction of the free-electron self-energy grew into the renormalized quantum electrodynamics of Tomonaga, Schwinger, Feynman and Dyson, in which the Lamb shift is a standard calculation. Today precision hydrogen spectroscopy compares measured transition frequencies, which include the Lamb shift, with that theory, and uses the comparison to determine the Rydberg constant and the proton's charge radius. In the **Stark effect** for $n=2$, the Lamb shift is the small gap that an applied electric field must overcome to mix $2s_{1/2}$ with $2p_{1/2}$. The long life of $2s$ is also what made the measurement possible. Lamb and Retherford sent a beam of metastable $2s$ atoms through a microwave field. At the resonant frequency the field drove them to $2p$, which decays in about $1.6\unit{ns}$, and the beam of metastable atoms weakened.
