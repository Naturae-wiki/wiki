---
id: atomic-molecular-optical-physics/one-electron-atoms/hyperfine-structure
title: "Hyperfine structure"
summary: "Tiny level splitting from the interaction of electron and nuclear magnetic moments, including the 21 cm line."
prerequisites: [atomic-molecular-optical-physics/one-electron-atoms/fine-structure]
tags: [hydrogen-atom, hyperfine-structure, nuclear-spin, magnetic-dipole, 21-cm-line, fermi-contact-interaction]
references:
  - title: "Hyperfine structure"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hyperfine_structure"
    license: "CC-BY-SA-4.0"
    note: "Magnetic dipole term proportional to I·J, Landé interval rule, Fermi contact term, Fermi 1930, quadrupole moment (Schüler and Schmidt 1935)."
  - title: "Hydrogen line"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hydrogen_line"
    license: "CC-BY-SA-4.0"
    note: "Frequency 1420.405751768 MHz, wavelength 21.106 cm, rate 2.9e-15 /s, van de Hulst 1944, Ewen and Purcell 1951, why parallel spins lie higher."
  - title: "Caesium standard"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Caesium_standard"
    license: "CC-BY-SA-4.0"
    note: "Cs-133 nuclear spin 7/2, ground-state levels F = 3 and F = 4, frequency 9 192 631 770 Hz fixing the second since 1967."
aliases: [struttura iperfine, struttura iperfina]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The [fine structure](fine-structure.md) page treats the proton as a point charge and nothing more. But the proton, like most nuclei, also has a spin and a magnetic moment, and the electron feels the magnetic field of that moment. The interaction is weak, because a nuclear magnetic moment is hundreds of times smaller than the electron's: magnetic moments scale as charge over mass, and the proton is 1836 times heavier. So every fine-structure level $n\ell_j$ splits once more, in hydrogen by an amount a few tens of times smaller than the fine-structure shifts. This is **hyperfine structure**. The picture to keep in mind is two small bar magnets, the electron's and the nucleus's, whose energy depends on how they are oriented relative to each other; quantum mechanics allows only a few orientations, labelled by the total angular momentum $F$ of the atom.

Small as it is, this splitting matters a great deal. In hydrogen's ground state it produces the 21 cm radio line by which astronomers map neutral hydrogen across the Galaxy, and in caesium it defines the second.

## Statement

Let $\vec I$ be the nuclear spin, with quantum number $I$, and $\vec J$ the electron's total angular momentum from the fine-structure page, with quantum number $j$ (written $J$ for an atom as a whole). The nuclear magnetic moment is $\vec\mu_I = g_I\,\mu_N\,\vec I/\hbar$, where $\mu_N = e\hbar/2m_p = 5.051\times10^{-27}\unit{J/T}$ is the nuclear magneton, $m_p$ the proton mass, and $g_I$ a dimensionless nuclear $g$-factor; for the proton $g_p = 5.586$. When the hyperfine interaction is much smaller than the fine-structure intervals, its leading part, the magnetic dipole term, acts within one level $n\ell_j$ as

$$
H_\text{hf} = \frac{A}{\hbar^2}\,\vec I\cdot\vec J ,
$$

where the **hyperfine constant** $A$ is an energy that depends on the level. The total angular momentum is $\vec F = \vec I + \vec J$, with $F = |J-I|,\dots,J+I$, and since $2\vec I\cdot\vec J = \vec F^{\,2} - \vec I^{\,2} - \vec J^{\,2}$, the level with quantum number $F$ is shifted by

$$
E_F = \frac{A}{2}\left[F(F+1) - I(I+1) - J(J+1)\right].
$$

Each $F$ level holds $2F+1$ states, labelled by $m_F$. Two consequences follow at once. Adjacent levels are separated by $E_F - E_{F-1} = A\,F$, the **Landé interval rule**. And the mean of the $E_F$, each weighted by $2F+1$, is zero: the splitting does not move the centre of gravity of the level.

For an $s$ state of hydrogen ($\ell = 0$, $J = I = \tfrac12$), $F$ is 1 or 0, and

$$
A_{ns} = \frac{4}{3}\,g_p\,\frac{m_e}{m_p}\,\frac{\alpha^4 m_e c^2}{n^3},
$$

with $m_e$ the electron mass, $\alpha \approx 1/137.036$ the fine-structure constant, and the electron's $g$-factor taken as 2.

## Derivation for $s$ states

A point magnetic dipole $\vec\mu$ produces, besides the familiar dipole field falling as $1/r^3$, a term concentrated at its own position. This is needed so that the field averaged over a small sphere around the dipole comes out right: inside a uniformly magnetized sphere the field is $\tfrac23\mu_0\vec M$, and shrinking the sphere to a point gives

$$
\vec B(\vec r) = \frac{\mu_0}{4\pi}\,\frac{3(\vec\mu\cdot\hat r)\hat r - \vec\mu}{r^3} + \frac{2\mu_0}{3}\,\vec\mu\,\delta^3(\vec r).
$$

An $s$ wavefunction is spherically symmetric. Averaged over directions, $\hat r_i\hat r_k$ becomes $\delta_{ik}/3$, so the first term averages to zero and only the delta term survives. The energy of the electron's moment $\vec\mu_e = -g_e\mu_B\vec S/\hbar$ in the nucleus's field, with $\mu_B = e\hbar/2m_e$, is $-\vec\mu_e\cdot\vec B$:

$$
H_\text{hf} = \frac{2\mu_0}{3}\,g_e\mu_B\,g_p\mu_N\,\frac{\vec S\cdot\vec I}{\hbar^2}\,\delta^3(\vec r).
$$

This is the **Fermi contact interaction**, introduced by Enrico Fermi in 1930. Its average in the state $ns$ replaces $\delta^3(\vec r)$ by the density at the nucleus, $|\psi_{ns}(0)|^2 = 1/(\pi n^3a_0^3)$, with Bohr radius $a_0$. For $\ell = 0$ the electron's $\vec J$ is just $\vec S$, so the result has the form $A\,\vec I\cdot\vec J/\hbar^2$ with

$$
A_{ns} = \frac{2\mu_0}{3}\,\frac{g_e\,g_p\,\mu_B\,\mu_N}{\pi n^3 a_0^3}.
$$

To reach the form in the statement, set $g_e = 2$ and insert $\mu_B\mu_N = e^2\hbar^2/(4m_em_p)$, $\mu_0 = 1/(\varepsilon_0c^2)$, $a_0 = \hbar/(m_e c\alpha)$ and $e^2 = 4\pi\varepsilon_0\hbar c\,\alpha$. The constants combine to $\tfrac43 g_p(m_e/m_p)\alpha^4 m_ec^2/n^3$.

The sign is worth following. Because the electron's charge is negative, its moment points opposite to its spin, and $H_\text{hf}$ is proportional to $+\vec S\cdot\vec I$. The state with parallel spins, $F = 1$, lies higher: at $+A/4$, while $F = 0$ lies at $-3A/4$. For $\ell > 0$ the electron has no density at the nucleus; instead its orbital current and the dipole part of the field act, and they again give an energy proportional to $\vec I\cdot\vec J$, with a smaller $A$.

![Hyperfine splitting of two ground states with one s electron. Left: hydrogen 1s, nuclear spin 1/2, splits into F = 1 (three states, dots) and F = 0 (one state, square). Right: caesium-133 6s, nuclear spin 7/2, splits into F = 4 (nine states) and F = 3 (seven states). Each column has its own vertical scale. The dashed line is the unsplit energy, which is also the mean of the levels weighted by their numbers of states.](../../../figures/atomic-molecular-optical-physics/one-electron-atoms/hyperfine-levels.svg)

The figure shows the pattern of the formula $E_F$ for two atoms with $J = \tfrac12$: the upper level always has more states, so it moves less, and the weighted mean stays where the unsplit level was.

## Worked example: the 21 cm line

For $n = 1$, with $g_p = 5.5857$ and $m_e/m_p = 5.4462\times10^{-4}$, the dimensionless prefactor is $\tfrac43 g_p\,m_e/m_p = 4.056\times10^{-3}$. The energy scale $\alpha^4m_ec^2 = 1.4490\times10^{-3}\unit{eV}$ is the same as on the fine-structure page, so

$$
A_{1s} = 4.056\times10^{-3}\times1.4490\times10^{-3}\unit{eV} = 5.877\times10^{-6}\unit{eV}.
$$

Dividing by Planck's constant, $4.1357\times10^{-15}\unit{eV\,s}$, gives a frequency of $1421.2\unit{MHz}$ and a wavelength $c/\nu = 21.09\unit{cm}$. The measured line is at $1420.405751768\unit{MHz}$, or $21.106\unit{cm}$. Two corrections close most of the $0.05\,\%$ gap. The [reduced mass](../../mechanics/gravitation-and-central-forces/reduced-mass.md) $\mu = m_em_p/(m_e+m_p)$ replaces $m_e$ in $a_0$, multiplying $A$ by $(\mu/m_e)^3 = 0.99837$, and the electron's measured $g_e = 2.00232$ multiplies it by $1.00116$. Together they give $1420.49\unit{MHz}$, $6$ parts in $10^5$ above the measurement; smaller relativistic, recoil and proton-structure effects account for the rest.

The photon energy, $5.87\times10^{-6}\unit{eV}$, corresponds to a temperature $h\nu/k_B = 0.068\unit{K}$. Interstellar gas is far warmer, so collisions keep the upper and lower levels populated in the ratio of their numbers of states, $3 : 1$. The transition is a magnetic dipole spin flip, forbidden as an electric dipole transition, and its spontaneous rate is only $2.9\times10^{-15}\unit{s^{-1}}$: an isolated atom waits on average about 11 million years. The line is seen anyway because a line of sight through the Galaxy contains an enormous number of atoms. Hendrik van de Hulst predicted it in 1944, and Harold Ewen and Edward Purcell detected it in 1951.

**Caesium.** The ground state of caesium-133 is $6s_{1/2}$ with nuclear spin $I = \tfrac72$, so $F$ is 4 or 3. The interval rule gives $E_4 - E_3 = 4A$. Since 1967 the second has been defined by fixing this frequency at exactly $9\,192\,631\,770\unit{Hz}$, so $A = 2298.16\unit{MHz}$ and the levels sit at $+\tfrac74A$ and $-\tfrac94A$. As a check, $9\times\tfrac74 - 7\times\tfrac94 = 0$.

## Checks

- **Dimensions.** In $A_{ns}$, $\mu_0$ is in $\mathrm{T\,m/A}$, each magneton in $\mathrm{J/T} = \mathrm{A\,m^2}$, and $a_0^3$ in $\mathrm{m^3}$; the product is $\mathrm{T\,m\cdot A\,m^2\cdot J/(A\,T\,m^3)} = \mathrm{J}$.
- **Heavy-nucleus limit.** As $m_p\to\infty$ at fixed $g_p$, $\mu_N\to0$ and the splitting vanishes, as it should for a nucleus without a magnetic moment.
- **Size relative to fine structure.** The $1s$ fine-structure shift is $\alpha^4m_ec^2/8 = 1.81\times10^{-4}\unit{eV}$, about 31 times $A_{1s}$. The ratio $A_{1s}/(\alpha^4m_ec^2/8) = \tfrac{32}{3}g_p m_e/m_p = 0.032$ is small because $m_e/m_p$ is; the factors $\tfrac{32}{3}$ and $g_p$ make it much less small than $1/1836$.
- **Scaling with $n$.** $A_{ns}\propto n^{-3}$ follows the density at the nucleus, so the $2s$ splitting should be close to $1420.4/8 = 177.6\unit{MHz}$.
- **Centre of gravity.** For hydrogen, $3\times\tfrac14 - 1\times\tfrac34 = 0$.

## Common mistakes and limits

- **Getting the order of the levels wrong.** Two bar magnets side by side prefer to be antiparallel, which suggests that parallel moments lie lower. Inside the nucleus, where the contact term acts, the field of a dipole points along it, so parallel moments lie lower there. But the electron's moment is antiparallel to its spin, so the state of parallel *spins*, $F = 1$, is the upper one.
- **Treating $g_p$ as 2.** The proton is a composite particle and its $g$-factor, 5.586, has to be measured.
- **Applying the contact formula to $\ell > 0$ states.** Their density at the nucleus vanishes; their hyperfine constant comes from the orbital and dipolar fields.
- **Using the interval rule everywhere.** It holds for the magnetic dipole term alone. Nuclei with $I\ge1$ can have an electric quadrupole moment, proposed by Hubert Schüler and Theodor Schmidt in 1935, which adds a term that breaks the rule in levels with $J\ge1$. The rule also fails when the hyperfine interaction mixes different $J$ levels.
- **Calling the 21 cm line an electric dipole transition.** It connects two states of the same orbital, $1s$, and is a magnetic dipole transition, hence its extreme slowness.

## Where it leads

Hyperfine structure is the last layer in the hierarchy of hydrogen levels: Bohr levels, fine structure of order $\alpha^2$ relative to them, the *Lamb shift* of order $\alpha^3$ (see the [Lamb shift](lamb-shift.md) page), and hyperfine structure, of order $\alpha^2\,m_e/m_p$ relative to the Bohr energies. It depends on the nucleus, through its spin and moment, and is affected by the proton's finite [size](../../nuclear-physics/nuclear-properties/nuclear-size.md), which makes precise hyperfine measurements a probe of nuclear structure. In a magnetic field each $F$ level splits into its $2F+1$ states $m_F$, the hyperfine version of the *Zeeman effect*; in strong fields $\vec I$ and $\vec J$ decouple. The page on **atomic clocks** builds on the caesium ground-state transition: the two $F$ levels are long-lived, they are separated by a microwave frequency that can be counted electronically, and the transition between their $m_F = 0$ states shifts only weakly in a magnetic field.
