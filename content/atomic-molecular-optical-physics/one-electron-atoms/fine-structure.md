---
id: atomic-molecular-optical-physics/one-electron-atoms/fine-structure
title: "Fine structure"
summary: "Splitting of hydrogen levels from relativistic kinetic energy, spin-orbit coupling and the Darwin term."
prerequisites: []
tags: [hydrogen-atom, fine-structure, spin-orbit-coupling, perturbation-theory, relativistic-corrections]
references:
  - title: "Fine structure"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fine_structure"
    license: "CC-BY-SA-4.0"
    note: "Section \"Hydrogen atom\": the three first-order shifts and the Dirac formula."
aliases: [struttura fine]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The Schrödinger model of hydrogen gives levels that depend only on the principal quantum number $n$: the $2s$ and the three $2p$ states, with both spin orientations, all share one energy. Real hydrogen does not quite agree. Looked at with a good spectrometer, each Balmer line turns out to be a close group of lines. This **fine structure** comes from effects the Schrödinger equation leaves out: the electron moves fast enough that relativity matters a little, it carries a spin with a magnetic moment, and as a Dirac particle it cannot be pinned to a single point. The picture to keep in mind is the ladder of Bohr levels in which every rung above the first splits into a few closely spaced sub-rungs, labelled by the electron's total angular momentum $j$, and all of them move down by a fraction of order $\alpha^2 \approx 5\times10^{-5}$ of the binding energy.

## Statement

Take the hydrogen Hamiltonian $H_0 = p^2/2m + V(r)$, with $V(r) = -e^2/(4\pi\varepsilon_0 r)$, electron mass $m$, and levels

$$
E_n = -\frac{m c^2\alpha^2}{2n^2} = -\frac{13.6\unit{eV}}{n^2},
\qquad \alpha = \frac{e^2}{4\pi\varepsilon_0\hbar c}\approx\frac{1}{137.036}.
$$

The fine-structure constant $\alpha$ is dimensionless, and $mc^2 = 511.0\unit{keV}$. To order $\alpha^4 mc^2$, three corrections are added:

$$
H_\text{fs} = \underbrace{-\frac{p^4}{8m^3c^2}}_{H_\text{rel}}
+ \underbrace{\frac{1}{2m^2c^2}\frac{1}{r}\frac{\dd V}{\dd r}\,\vec L\cdot\vec S}_{H_\text{SO}}
+ \underbrace{\frac{\hbar^2}{8m^2c^2}\nabla^2 V}_{H_\text{D}} .
$$

Here $\vec L$ is the orbital and $\vec S$ the spin angular momentum of the electron, both in $\mathrm{J\,s}$. Each term is an energy. To first order in perturbation theory their sum shifts the level with quantum numbers $n$ and $j$ by

$$
E_\text{fs}(n,j) = \frac{E_n\,\alpha^2}{n^2}\left(\frac{n}{j+\tfrac12}-\frac34\right)
= -\frac{mc^2\alpha^4}{2n^3}\left(\frac{1}{j+\tfrac12}-\frac{3}{4n}\right),
$$

where $j = \ell\pm\tfrac12$ (only $j=\tfrac12$ for $\ell = 0$). The striking feature is that the orbital quantum number $\ell$ has dropped out: the shift depends on $n$ and $j$ alone. A state is written $n\ell_j$, for example $2p_{3/2}$.

## Derivation, term by term

The three pieces are each a first-order correction $\langle H'\rangle$ taken in the unperturbed states. The level $E_n$ is degenerate, so the states must be chosen in which $H'$ is diagonal. All three terms commute with $\vec L^{\,2}$, $\vec S^{\,2}$, $\vec J^{\,2}$ and $J_z$, where $\vec J = \vec L+\vec S$, so the coupled states $|n\,\ell\,j\,m_j\rangle$, built with [Clebsch–Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md), do the job. The radial averages needed come from the [Laguerre](../../differential-equations/special-functions/laguerre-polynomials.md) radial functions, with Bohr radius $a_0 = 4\pi\varepsilon_0\hbar^2/(me^2)$:

$$
\left\langle \frac1r\right\rangle = \frac{1}{n^2a_0},\quad
\left\langle \frac1{r^2}\right\rangle = \frac{1}{n^3(\ell+\frac12)a_0^2},\quad
\left\langle \frac1{r^3}\right\rangle = \frac{1}{n^3\,\ell(\ell+\frac12)(\ell+1)a_0^3}\ (\ell>0).
$$

**Relativistic kinetic energy.** The kinetic energy is $\sqrt{p^2c^2+m^2c^4}-mc^2$. Expanding the root in powers of $p^2/m^2c^2$ gives $p^2/2m - p^4/8m^3c^2 + \dots$, and the second term is $H_\text{rel}$. To evaluate it, write $p^2 = 2m(H_0 - V)$, so $p^4/(4m^2) = (H_0-V)^2$ and, in an eigenstate of $H_0$,

$$
\langle H_\text{rel}\rangle = -\frac{1}{2mc^2}\left(E_n^2 - 2E_n\langle V\rangle + \langle V^2\rangle\right).
$$

From the averages above, $\langle V\rangle = 2E_n$ (the virial theorem) and $\langle V^2\rangle = 4nE_n^2/(\ell+\frac12)$. Substituting,

$$
E_\text{rel} = -\frac{E_n^2}{2mc^2}\left(\frac{4n}{\ell+\frac12}-3\right).
$$

Low $\ell$ orbits come closer to the nucleus, where the electron is fastest, so they are pushed down most.

**Spin–orbit coupling.** In the electron's rest frame the proton circles it, and a moving charge makes a magnetic field. For an electron of velocity $\vec v$ in the proton's field $\vec E = (1/e r)(\dd V/\dd r)\,\vec r$, the field in its frame is, to first order in $v/c$, $\vec B' = -\vec v\times\vec E/c^2 = (1/emc^2r)(\dd V/\dd r)\,\vec L$. The spin magnetic moment is $\vec\mu = -(e/m)\vec S$ (gyromagnetic factor 2), so the energy $-\vec\mu\cdot\vec B'$ is $(1/m^2c^2r)(\dd V/\dd r)\,\vec L\cdot\vec S$. The electron's rest frame is accelerating, and the resulting Thomas precession halves this, giving $H_\text{SO}$. Since $\vec J^{\,2} = \vec L^{\,2} + \vec S^{\,2} + 2\vec L\cdot\vec S$,

$$
\langle\vec L\cdot\vec S\rangle = \frac{\hbar^2}{2}\left[j(j+1)-\ell(\ell+1)-\tfrac34\right],
$$

and with $\dd V/\dd r = e^2/(4\pi\varepsilon_0 r^2)$ and the $\langle 1/r^3\rangle$ above,

$$
E_\text{SO} = \frac{E_n^2}{mc^2}\,\frac{n\left[j(j+1)-\ell(\ell+1)-\frac34\right]}{\ell(\ell+\frac12)(\ell+1)}\qquad(\ell>0).
$$

**Darwin term.** The Dirac equation, which describes the electron relativistically, shows that its position effectively jitters over a distance of order the reduced Compton wavelength $\hbar/mc\approx 3.9\times10^{-13}\unit{m}$, so the electron feels the potential averaged over a small blob. Averaging a smooth function over a small sphere adds a term proportional to its Laplacian; the Dirac equation fixes the coefficient as in $H_\text{D}$. For the Coulomb potential $\nabla^2 V = (e^2/\varepsilon_0)\,\delta^3(\vec r)$, so only states with density at the origin feel it. Those are the $s$ states, with $|\psi(0)|^2 = 1/(\pi n^3a_0^3)$, which gives

$$
E_\text{D} = \frac{2n\,E_n^2}{mc^2}\qquad(\ell=0),\qquad E_\text{D}=0\ (\ell>0).
$$

## The total and why $\ell$ drops out

For $\ell>0$ and $j = \ell+\frac12$ the bracket in $E_\text{SO}$ equals $\ell$, so $E_\text{SO} = (E_n^2/mc^2)\,n/[(\ell+\frac12)(\ell+1)]$. Adding $E_\text{rel}$ and putting both over the common denominator,

$$
E_\text{rel}+E_\text{SO} = \frac{E_n^2}{mc^2}\left[\frac32 - \frac{n(2\ell+1)}{(\ell+\frac12)(\ell+1)}\right]
= \frac{E_n^2}{2mc^2}\left(3 - \frac{4n}{\ell+1}\right),
$$

and $\ell+1 = j+\frac12$. For $j = \ell-\frac12$ the bracket is $-(\ell+1)$, and the same steps give $(E_n^2/2mc^2)(3 - 4n/\ell)$ with $\ell = j+\frac12$. For $\ell=0$ there is no spin–orbit term; $E_\text{rel} + E_\text{D} = (E_n^2/2mc^2)(-8n+3+4n) = (E_n^2/2mc^2)(3-4n)$, again the formula with $j+\frac12=1$. Using $E_n^2/mc^2 = mc^2\alpha^4/4n^4$ gives the statement. The Darwin term thus does for $s$ states exactly what spin–orbit coupling does for the others. The cancellation of $\ell$ is not luck: the Dirac equation for a Coulomb field has an exact solution whose levels depend only on $n$ and $j$, and the formula above is its expansion to order $\alpha^4$.

![Fine structure of the hydrogen levels n = 2 and n = 3. Left column: the Bohr level. Middle: after the relativistic kinetic-energy correction, which depends on the orbital letter. Right: after spin–orbit coupling (p, d) or the Darwin term (s). Levels with equal j end at the same energy.](../../../figures/atomic-molecular-optical-physics/one-electron-atoms/fine-structure-levels.svg)

## Worked example: the $n=2$ level

The energy scale is $mc^2\alpha^4 = 511\,000\unit{eV}\times(1/137.036)^4 = 1.449\times10^{-3}\unit{eV}$. For $n=2$ the prefactor $mc^2\alpha^4/2n^3$ is $1.449\times10^{-3}/16 = 9.06\times10^{-5}\unit{eV}$, and $3/4n = 3/8$.

- $2s_{1/2}$ and $2p_{1/2}$ ($j=\frac12$): $E_\text{fs} = -9.06\times10^{-5}\times(1-\frac38) = -5.66\times10^{-5}\unit{eV}$.
- $2p_{3/2}$ ($j=\frac32$): $E_\text{fs} = -9.06\times10^{-5}\times(\frac12-\frac38) = -1.13\times10^{-5}\unit{eV}$.

The splitting is $4.53\times10^{-5}\unit{eV}$. Dividing by Planck's constant $h = 4.136\times10^{-15}\unit{eV\,s}$ gives $10.95\unit{GHz}$, a wavelength of $2.74\unit{cm}$ in the microwave band. Checking piece by piece: for $2s$, $E_\text{rel} = -\frac{13}{128}mc^2\alpha^4$ and $E_\text{D} = +\frac{8}{128}mc^2\alpha^4$, total $-\frac{5}{128}mc^2\alpha^4 = -5.66\times10^{-5}\unit{eV}$, the same as from the closed formula. The measured $2p_{3/2}$–$2p_{1/2}$ interval is about $10.97\unit{GHz}$; replacing $m$ by the [reduced mass](../../mechanics/gravitation-and-central-forces/reduced-mass.md) lowers our value by $0.05\,\%$, and most of the remaining $0.2\,\%$ comes from the electron's magnetic moment being slightly larger than the value with factor 2, a quantum-electrodynamic effect.

For the ground state, $E_\text{fs}(1s_{1/2}) = -mc^2\alpha^4/8 = -1.81\times10^{-4}\unit{eV}$, which is $\alpha^2/4 = 1.3\times10^{-5}$ of the $13.6\unit{eV}$ binding energy: a shift, but no splitting, since $n=1$ has only $j=\frac12$.

## Checks

- **Dimensions.** $mc^2$ is an energy and $\alpha$ is a pure number, so $mc^2\alpha^4/n^3$ is an energy. In $H_\text{SO}$, $(1/r)(\dd V/\dd r)$ has units $\mathrm{J/m^2}$, $\vec L\cdot\vec S$ has $\mathrm{J^2s^2}$, and $m^2c^2$ has $\mathrm{kg^2m^2/s^2}$; the product is $\mathrm{J^3 s^4/(kg^2 m^4)} = \mathrm{J}$, since $\mathrm{J = kg\,m^2/s^2}$.
- **Non-relativistic limit.** As $c\to\infty$ at fixed charge, $\alpha\to0$ and every correction vanishes, leaving the Bohr levels.
- **Size.** The ratio $E_\text{fs}/E_n$ is of order $\alpha^2$, the square of the electron's typical speed $v/c\approx\alpha$ in the ground state, as expected for a first relativistic correction.
- **Sign.** The bracket $1/(j+\frac12) - 3/4n$ is positive because $j+\frac12\le n$, so every level moves down, and the lowest $j$ moves most.
- **Exact result.** Expanding the Dirac energy $mc^2\{[1+\alpha^2/(n-j-\frac12+\sqrt{(j+\frac12)^2-\alpha^2})^2]^{-1/2}-1\}$ in $\alpha$ reproduces $E_n + E_\text{fs}$; numerically the two agree on the $n=2$ splitting to better than one part in $10^4$.
- **Charge $Z$.** For a hydrogen-like ion every $\alpha$ in the shift becomes $Z\alpha$, so fine structure grows as $Z^4$ while the gross levels grow as $Z^2$.

## Common mistakes and limits

- **Using the uncoupled basis.** In the states $|\ell\,m_\ell\rangle|m_s\rangle$, $\vec L\cdot\vec S$ is not diagonal; first-order perturbation theory there gives wrong answers. Use states of definite $j$.
- **Forgetting the Thomas factor.** The rest-frame argument alone gives twice the true spin–orbit energy.
- **Applying the spin–orbit formula to $s$ states.** For $\ell=0$ it reads $0/0$: $\vec L\cdot\vec S$ vanishes while $\langle1/r^3\rangle$ diverges. The Darwin term, not a limit of the spin–orbit formula, supplies the $s$-state correction.
- **Dropping one term as small.** All three are of the same order, $\alpha^4mc^2$; keeping only spin–orbit gives the wrong pattern, with $2s$ and $2p_{1/2}$ apart.
- **Taking the $2s_{1/2}$–$2p_{1/2}$ degeneracy as exact.** It holds to all orders of the Dirac equation, but quantum electrodynamics splits it by about $1\unit{GHz}$: the Lamb shift.
- **Confusing it with hyperfine structure**, which comes from the proton's magnetic moment and is smaller still.

The model treats the proton as a fixed point charge and the electron as a Dirac particle in an external field. Nuclear recoil, nuclear size and radiative effects all enter beyond this order.

## Where it leads

The page builds on the Schrödinger hydrogen atom, whose $\ell$ degeneracy reflects the [Runge–Lenz](../../mechanics/gravitation-and-central-forces/runge-lenz-vector.md) symmetry of the $1/r$ potential, and on angular momentum coupling, with $\vec L^{\,2}$ eigenvalues given by the [Casimir operator](../../algebra/lie-groups-and-lie-algebras/casimir-operators.md). The fine-structure levels $n\ell_j$ are the starting point for several later pages. The **Lamb shift** splits $2s_{1/2}$ from $2p_{1/2}$. **Hyperfine structure** couples $\vec J$ to the nuclear spin. In the **Zeeman effect**, weak fields split each $j$ level according to a Landé factor that assumes $j$ is a good quantum number, and strong fields break the coupling. The **Stark effect** in hydrogen depends on the near-degeneracy of $2s_{1/2}$ and $2p_{1/2}$. For the **helium atom**, spin–orbit coupling between several electrons produces multiplets. **Electric dipole transitions** obey $\Delta\ell=\pm1$ and $\Delta j = 0,\pm1$, which decides how many components each fine-structure line has.
