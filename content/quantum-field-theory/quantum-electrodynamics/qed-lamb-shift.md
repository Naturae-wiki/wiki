---
id: quantum-field-theory/quantum-electrodynamics/qed-lamb-shift
title: Lamb shift in QED
summary: Derivation of the hydrogen level shift from the electron self-energy and vacuum polarization.
prerequisites: [quantum-field-theory/quantum-electrodynamics/one-loop-qed-corrections]
tags: [quantum-field-theory, quantum-electrodynamics, lamb-shift, self-energy, vacuum-polarization, bethe-logarithm]
aliases: [spostamento di Lamb in elettrodinamica quantistica, effetto Lamb]
references:
  - title: Lamb shift
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lamb_shift
    license: CC-BY-SA-4.0
    note: "Lamb and Retherford's 1947 microwave measurement, Bethe's 1947 calculation, observed shift of 1057 MHz."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Dirac equation gives the levels $2s_{1/2}$ and $2p_{1/2}$ of hydrogen exactly the same energy. In 1947 Willis Lamb and Robert Retherford found with microwaves that $2s_{1/2}$ lies about $1000\unit{MHz}$ higher. The page on the [Lamb shift](../../atomic-molecular-optical-physics/one-electron-atoms/lamb-shift.md) explains the effect with an electron shaken by vacuum fluctuations, a picture that gives the right size but needs cutoffs put in by hand. Here the shift is derived from the [one-loop corrections](one-loop-qed-corrections.md) of quantum electrodynamics, without adjustable parameters.

The idea is to divide the work according to the energy $k$ of the virtual photon. A photon with $k$ much larger than atomic energies is emitted and reabsorbed so quickly that the electron does not notice being bound: its effect is that of a free electron with a slightly spread charge and an extra magnetic moment. A photon with $k$ much smaller than the electron mass $m$ sees a slow, non-relativistic electron, but one that is bound. Each regime has its own simple calculation. They overlap, because atomic energies are of order $\alpha^2m$, far below $m$, and the boundary $K$ between them must drop out of the sum.

Natural units $\hbar = c = 1$ are used, with $\alpha = e^2/4\pi \approx 1/137.036$. The nucleus is a fixed point charge $+e$, so the potential energy is $V = -\alpha/r$.

## Result

Let $n$, $\ell$, $j$ be the quantum numbers of the level. To order $\alpha^5m$,

$$
\Delta E_{n\ell j} = \frac{4\alpha^5m}{3\pi n^3}\,C_{n\ell j}, \qquad
C_{ns} = \ln\frac{1}{\alpha^2} - \ln k_0(n, 0) + \frac{19}{30} ,
$$

and for $\ell > 0$

$$
C_{n\ell j} = -\ln k_0(n, \ell) + \frac38\,\frac{c_{\ell j}}{2\ell + 1}, \qquad c_{\ell j} = \frac{1}{\ell + 1}\ \text{for}\ j = \ell + \tfrac12, \quad -\frac1\ell\ \text{for}\ j = \ell - \tfrac12 .
$$

The pure numbers $\ln k_0(n, \ell)$, called **Bethe logarithms**, are defined below. In SI units, $m$ is replaced by $mc^2$.

## Low-energy photons: Bethe's calculation

Let $|n\rangle$ be the atomic state and $E_n$ its non-relativistic energy. The coupling of a slow electron to the photon field is $\frac em\vec A\cdot\vec p$. In second-order perturbation theory the atom passes to a state $|r\rangle$ while a photon is present. For the photons in question the wavelength is much larger than the atom, so $e^{i\vec k\cdot\vec x} \approx 1$. With the sum over the two polarizations, whose average over directions gives $\frac23|\vec p_{rn}|^2$,

$$
\delta E = -\frac{e^2}{m^2}\int_{k<K}\frac{\dd^3k}{(2\pi)^3\,2k}\;\frac23\sum_r\frac{|\vec p_{rn}|^2}{E_r - E_n + k} = -\frac{2\alpha}{3\pi m^2}\int_0^K k\,\dd k\sum_r\frac{|\vec p_{rn}|^2}{E_r - E_n + k} ,
$$

where $\vec p_{rn} = \langle r|\vec p|n\rangle$. A free electron would have the same expression without $E_r - E_n$. That part is proportional to $\langle\vec p^{\,2}\rangle$ and represents the electromagnetic part of the mass, which is already contained in the measured $m$. Subtract it, using $\frac{k}{E_r - E_n + k} - 1 = -\frac{E_r - E_n}{E_r - E_n + k}$, and integrate for $K \gg |E_r - E_n|$:

$$
\Delta E_\text{low} = \frac{2\alpha}{3\pi m^2}\sum_r|\vec p_{rn}|^2(E_r - E_n)\ln\frac{K}{|E_r - E_n|} .
$$

**A sum rule.** Without the logarithm, the sum is a double commutator:

$$
\sum_r|\vec p_{rn}|^2(E_r - E_n) = \tfrac12\langle n|[p_i, [H, p_i]]|n\rangle = \tfrac12\langle\nabla^2V\rangle = 2\pi\alpha\,|\psi_n(0)|^2 = \frac{2\alpha^4m^3}{n^3}\,\delta_{\ell0} ,
$$

since $\nabla^2(-\alpha/r) = 4\pi\alpha\,\delta^3(\vec r)$ and $|\psi_{ns}(0)|^2 = \alpha^3m^3/(\pi n^3)$. Measure the energies in units of the Rydberg energy $\alpha^2m/2 = 13.606\unit{eV}$ and define

$$
\ln k_0(n, \ell) = \frac{n^3}{2\alpha^4m^3}\sum_r|\vec p_{rn}|^2(E_r - E_n)\ln\frac{|E_r - E_n|}{\alpha^2m/2} .
$$

These sums are computed numerically once and for all: $\ln k_0(2, 0) = 2.8118$ and $\ln k_0(2, 1) = -0.0300$. Then

$$
\Delta E_\text{low} = \frac{4\alpha^5m}{3\pi n^3}\left[\delta_{\ell0}\ln\frac{2K}{\alpha^2m} - \ln k_0(n, \ell)\right].
$$

Hans Bethe did this calculation in 1947. He cut the integral off at $K = m$, which already gives about $1000\unit{MHz}$.

## High-energy photons: form factors

For $k > K$ the electron scatters from the nuclear field as if free, and the loops change its vertex. For small momentum transfer, $F_1(q^2) \approx 1 + F_1'(0)\,q^2$ and $q^2 = -|\vec q|^2$. The Fourier transform of $V$ is $-4\pi\alpha/|\vec q|^2$, so each correction proportional to $|\vec q|^2$ becomes a constant, which in position space is a contact term $\propto\delta^3(\vec r)$.

**Slope of $F_1$.** The parameter integral of the vertex diagram, regulated by a small photon mass $\mu$ and subtracted so that $F_1(0) = 1$, gives after integration over two of the three Feynman parameters

$$
F_1'(0) = \frac{\alpha}{2\pi m^2}\int_0^1\dd w\left[\frac w2 - \frac23 + \frac{2}{3w}\right]_\mu = \frac{\alpha}{3\pi m^2}\left[\ln\frac m\mu - \frac38\right].
$$

Here $w$ is one minus the parameter of the photon line. The first two terms give $\frac14 - \frac23$. The last diverges at $w = 0$, where the photon is soft; with the mass $\mu$ kept in the denominators it gives $\frac23\ln\frac m\mu + \frac16$.

**From photon mass to $K$.** This slope includes soft photons, which were already counted for the bound electron. Their share follows from the emission of soft quanta by an electron that changes velocity by $\vec q/m$. A quantum of mass $\mu$ and energy $\omega = \sqrt{k^2 + \mu^2}$ has three polarizations, and the sum over them, averaged over directions, gives the factor $1 - k^2/3\omega^2$ in place of $\frac23$. The part of the bracket that comes from $k < K$ is

$$
\frac32\int_0^K\frac{k^2\,\dd k}{\omega^3}\left(1 - \frac{k^2}{3\omega^2}\right) = \frac32\left[\Big(\ln\frac{2K}{\mu} - 1\Big) - \frac13\Big(\ln\frac{2K}{\mu} - \frac43\Big)\right] = \ln\frac{2K}{\mu} - \frac56 .
$$

Subtracting it, $\mu$ disappears and the bracket for $k > K$ is $\ln\frac{m}{2K} + \frac56 - \frac38$. The energy shift is $-4\pi\alpha\cdot(-F_1')\,|\psi(0)|^2$, that is

$$
\Delta E_{F_1} = \frac{4\alpha^2}{3m^2}\,|\psi(0)|^2\left[\ln\frac{m}{2K} + \frac56 - \frac38\right] = \frac{4\alpha^5m}{3\pi n^3}\,\delta_{\ell0}\left[\ln\frac{m}{2K} + \frac56 - \frac38\right].
$$

**Magnetic moment.** The [vertex correction](one-loop-qed-corrections.md) also gives $F_2(0) = \alpha/2\pi$, an anomalous moment. An electron moving in the electric field of the nucleus feels a magnetic field, and the extra moment adds

$$
\Delta E_{F_2} = \frac{\alpha}{2\pi}\left\langle\frac{\nabla^2V}{4m^2} + \frac{\alpha}{m^2r^3}\,\vec L\cdot\vec S\right\rangle .
$$

These are the extra Darwin and spin–orbit energies. For $s$ states the first term is $\frac{\alpha^2}{2m^2}|\psi(0)|^2$, a contribution of $+\frac38$ to $C$. For $\ell > 0$ the second gives the term with $c_{\ell j}$, by $\langle r^{-3}\rangle = 2(\alpha m)^3/[n^3\ell(\ell+1)(2\ell+1)]$.

**Vacuum polarization.** For small $|\vec q|$ the charge is stronger by $\hat\Pi = \alpha|\vec q|^2/(15\pi m^2)$. The potential changes by $-\frac{4\pi\alpha}{|\vec q|^2}\hat\Pi = -\frac{4\alpha^2}{15m^2}$, a contribution of $-\frac15$ to $C$. The electron at the nucleus is inside part of the screening cloud and is attracted more strongly.

**Sum.** For $s$ states,

$$
\ln\frac{2K}{\alpha^2m} - \ln k_0 + \ln\frac{m}{2K} + \frac56 - \frac38 + \frac38 - \frac15 = \ln\frac{1}{\alpha^2} - \ln k_0 + \frac{19}{30} .
$$

The arbitrary energy $K$ has cancelled, which confirms that the two regimes fit together.

![Left: energy scale of the virtual photon, divided at the arbitrary energy K into the region of the bound electron, dashed, and that of the free electron, solid. Right: contributions to the 2s minus 2p interval in MHz: electron radius +1015.6, magnetic moment +50.9, vacuum polarization −27.1, and from the 2p level −4.1 and +17.0, with the sum 1052.2; negative terms are dashed](../../../figures/quantum-field-theory/quantum-electrodynamics/lamb-shift-contributions.svg)

## Worked example: the interval in hydrogen

The scale is $\alpha^5mc^2 = 1.0574\times10^{-5}\unit{eV}$. For $n = 2$, $\frac{4}{3\pi\cdot8}\alpha^5mc^2 = 5.610\times10^{-7}\unit{eV}$, which divided by $h$ is $135.64\unit{MHz}$. With $\ln(1/\alpha^2) = 9.8405$:

- **$2s_{1/2}$:** $C = 9.8405 - 2.8118 + 0.6333 = 7.6621$, a shift of $+1039.3\unit{MHz}$. Vacuum polarization alone is $-\frac15\times135.64 = -27.1\unit{MHz}$.
- **$2p_{1/2}$:** $c = -1$, so $C = 0.0300 - \frac38\cdot\frac13 = -0.0950$, a shift of $-12.9\unit{MHz}$.

The interval is $1052.2\unit{MHz}$. The finite mass of the proton multiplies the shifts by about $(m_\text{r}/m)^3$, with $m_\text{r}$ the reduced mass, and lowers the interval to $1050.5\unit{MHz}$, or to $1050.56\unit{MHz}$ when the reduced mass is also followed inside the logarithm and in the magnetic term. The next order, $\alpha^6m$, comes from binding effects on the high-energy photons and adds $7.13\unit{MHz}$. The total, $1057.7\unit{MHz}$, compares with measured values near $1057.84\unit{MHz}$. The remaining tenths come from two-loop diagrams, recoil, still higher orders and the size of the proton.

## Checks

- **Dimensions.** $|\psi(0)|^2$ is a mass cubed and $\alpha^2/m^2$ an inverse mass squared, so each contact term is an energy.
- **Mean excitation energy.** $k_0(2, 0) = e^{2.8118} = 16.64$ Rydbergs, or $226\unit{eV}$, well above the binding energy of $3.4\unit{eV}$. High continuum states dominate the sum. It is still far below $m = 511\unit{keV}$, so a boundary $K$ between them exists.
- **Scaling.** The shift of $s$ levels falls as $1/n^3$ apart from the slow change of $\ln k_0$. For $1s$, with $\ln k_0 = 2.9841$, the formula gives $8.13\unit{GHz}$.

## Common mistakes and limits

- **Attributing the shift to vacuum polarization.** In hydrogen it has the opposite sign and about $3\%$ of the size. In muonic hydrogen, whose Bohr radius of $285\unit{fm}$ is comparable to the electron's reduced Compton wavelength of $386\unit{fm}$, it dominates and puts $2s$ below $2p$. The contact approximation is not enough there.
- **Setting the cutoff equal to $m$ and stopping.** The logarithm is then right but the constant $\frac{19}{30}$ is missing.
- **Matching with $K$ in place of a photon mass.** A mass $\mu$ and a cutoff $K$ are different regulators. Exchanging one for the other without the $\ln2 - \frac56$ changes the answer. For $2s$, $\frac56$ corresponds to $113\unit{MHz}$.
- **Using the formula for heavy ions.** For nuclear charge $Z$ the expansion parameter is $Z\alpha$, which is $0.67$ for uranium. The binding must then be treated exactly.

## Connections

The page combines the electron vertex and vacuum polarization of [one-loop QED](one-loop-qed-corrections.md) with the bound states of the hydrogen atom, whose [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md) is of order $\alpha^4m$. The value of $F_2(0)$ is derived in *Anomalous magnetic moment*. Separating a problem at an intermediate scale and matching the two halves is the basic method of *effective field theories*, and the subtraction of the free-electron mass is the simplest case of *renormalization*.
