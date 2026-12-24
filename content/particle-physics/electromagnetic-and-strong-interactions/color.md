---
id: particle-physics/electromagnetic-and-strong-interactions/color
title: Color
summary: Quantum number of quarks and gluons that is the charge of the strong interaction, with SU(3) symmetry.
prerequisites: [particle-physics/symmetries/quark-model]
tags: [particle-physics, color, qcd, su3, gluons]
aliases: [carica di colore, colore]
references:
  - title: Color charge
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Color_charge
    license: CC-BY-SA-4.0
    note: Checked the 1964 and 1965 proposals of Greenberg and of Han and Nambu, the representations of quarks and gluons, and why there are eight gluons and not nine.
  - title: Quark model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quark_model
    license: CC-BY-SA-4.0
    note: Checked the argument for a hidden label from the Delta++ and the 1973 date of the modern concept of color as the charge of the strong force.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Electric charge comes in one kind, with two signs. The charge of the strong interaction comes in three kinds, called **red**, **green** and **blue**, each with its opposite. Every quark carries one of them, every antiquark an anticolor, and the gluons, which transmit the force, carry a color and an anticolor together. The names have nothing to do with the colors of light, but they recall one property: the three colors in equal parts make something neutral, as three colored lights make white. Only neutral, "white" combinations are observed as free particles.

Color was first introduced to save the [quark model](../symmetries/quark-model.md). In $\Delta^{++}$ three $u$ quarks appear to be in the same state, which fermions cannot be. In 1964 Oscar Greenberg proposed an extra hidden degree of freedom, and in 1965 Moo-Young Han and Yoichiro Nambu gave it an SU(3) symmetry. In quantum chromodynamics (QCD), developed in the early 1970s, color became the source of the strong force itself.

## Precise statement

For each flavor, a quark state is a vector with three complex components,

$$
q = \begin{pmatrix} q_r\\ q_g\\ q_b\end{pmatrix},\qquad q\to Uq,\quad U\in \mathrm{SU}(3)_\text{c}.
$$

Color symmetry states that rotating the three components by any [SU(3)](../../algebra/lie-groups-and-lie-algebras/su3-group.md) matrix $U$ leaves the laws of physics unchanged. Quarks belong to the triplet $\mathbf 3$, antiquarks to the conjugate $\bar{\mathbf 3}$, gluons to the octet $\mathbf 8$. Leptons, photons, and the $W$, $Z$ and Higgs bosons are singlets, $\mathbf 1$: they carry no color.

The generators are $T_a = \lambda_a/2$ with $a = 1,\dots,8$ and $\lambda_a$ the Gell-Mann matrices. They are dimensionless and play the role that the number $Q$ plays for electric charge; the strength of the force is set by a separate dimensionless coupling $\alpha_s$, the analog of $\alpha\approx1/137$ in electromagnetism.

Two properties separate color from [flavor SU(3)](../symmetries/flavor-su3.md):

- Color is **exact**. The three colors of a quark have the same mass and the same electric and weak charges.
- Color is a **local** (gauge) symmetry: $U$ may differ from point to point in space and time. This requires one gauge field for each generator, hence $3^2-1 = 8$ gluons.

## Which combinations are neutral

A state is color-neutral, a **color singlet**, if no transformation $U$ changes it. Below, $r$, $g$ and $b$ are quarks of definite color, and a bar marks the antiquark.

**Quark and antiquark.** The normalized singlet is

$$
\frac{1}{\sqrt3}\big(r\bar r + g\bar g + b\bar b\big),
$$

because $\sum_i q_i\bar q_i$ acquires the factor $U^\dagger U = 1$. A meson is not "red and antired" but an equal superposition of the three possibilities.

**Three quarks.** Let $\varepsilon_{ijk}$ be the totally antisymmetric symbol, with $\varepsilon_{rgb} = 1$. The combination

$$
\frac{1}{\sqrt6}\sum_{i,j,k}\varepsilon_{ijk}\,q_iq_jq_k = \frac{1}{\sqrt6}\big(rgb - rbg + gbr - grb + brg - bgr\big)
$$

is multiplied by $\det U = 1$, since $\sum_{ijk}\varepsilon_{ijk}U_{il}U_{jm}U_{kn} = \det U\,\varepsilon_{lmn}$. It is the only singlet of three quarks, and it is antisymmetric. That is precisely what the $\Delta^{++}$ needs: with color antisymmetric, flavor, spin and space can all be symmetric.

**What cannot be neutral.** Consider the matrix $U = e^{2\pi i/3}\,\mathbb 1$. It is unitary and has determinant $e^{2\pi i} = 1$, so it belongs to SU(3). Each quark contributes a factor $e^{2\pi i/3}$ and each antiquark $e^{-2\pi i/3}$, so a state of $n_q$ quarks and $n_{\bar q}$ antiquarks is multiplied by $e^{2\pi i(n_q-n_{\bar q})/3}$. A singlet must not change, therefore

$$
n_q - n_{\bar q} = 0, \pm3, \pm6, \dots
$$

No pair $qq$ and no single quark can be neutral. If only singlets are free particles, every free hadron has integer baryon number, and also integer electric charge, although quarks have thirds of a unit. The rule allows $q\bar q$ and $qqq$, and also $qq\bar q\bar q$ and $qqqq\bar q$.

**Why not nine gluons.** Color times anticolor gives $3\times3 = 9$ combinations, $\mathbf 3\otimes\bar{\mathbf 3} = \mathbf 8\oplus\mathbf 1$. The ninth is the singlet above, and it corresponds to no generator of SU(3), so it is absent from the theory. A massless gluon of that kind would not be confined and would produce a long-range force between ordinary baryons, which is not observed.

## Attraction and repulsion

At short distance the force between two colored particles is dominated by the exchange of one gluon. The potential energy then has the Coulomb form,

$$
V(r) = \frac{\alpha_s\hbar c}{r}\,\langle\vec T_1\cdot\vec T_2\rangle,\qquad \vec T_1\cdot\vec T_2 = \sum_{a=1}^8 T_a^{(1)}T_a^{(2)},
$$

where $r$ is now the distance, and the **color factor** $\langle\vec T_1\cdot\vec T_2\rangle$ replaces the product of two electric charges. The upper index says which particle a generator acts on; for an antiquark the generators are $-T_a^*$. To evaluate the factor, use the same trick as for adding two spins. With $\vec T = \vec T_1+\vec T_2$,

$$
\langle\vec T_1\cdot\vec T_2\rangle = \tfrac12\big[C(R) - C_1 - C_2\big],
$$

where $C$ is the value of $\vec T\cdot\vec T$, the [Casimir operator](../../algebra/lie-groups-and-lie-algebras/casimir-operators.md), in each multiplet, and $R$ is the multiplet of the pair. For a quark, $\sum_aT_aT_a = C_F\mathbb 1$; taking the trace with $\operatorname{tr}(T_aT_b) = \tfrac12\delta_{ab}$ gives $3C_F = 8\cdot\tfrac12$, so $C_F = \tfrac43$, the same for an antiquark. The other values needed are $0$ for the singlet, $3$ for the octet and $\tfrac{10}{3}$ for the sextet $\mathbf 6$, the symmetric states of two quarks.

| Pair | Multiplet | Color factor | Force |
|---|---|---|---|
| $q\bar q$ | $\mathbf 1$ | $-\tfrac43$ | attractive, strongest |
| $q\bar q$ | $\mathbf 8$ | $+\tfrac16$ | weakly repulsive |
| $qq$ | $\bar{\mathbf 3}$ | $-\tfrac23$ | attractive |
| $qq$ | $\mathbf 6$ | $+\tfrac13$ | repulsive |

In a baryon every pair is antisymmetric in color, hence in the $\bar{\mathbf 3}$, and all three pairs attract. As an example, for $\alpha_s = 0.3$ and $r = 0.1\unit{fm}$, with $\hbar c = 197.3\unit{MeV\,fm}$, a singlet $q\bar q$ pair has $V = -\tfrac43\times0.3\times197.3/0.1\unit{MeV} = -789\unit{MeV}$. At distances near $1\unit{fm}$ this formula no longer holds, and the potential energy of a heavy quark–antiquark pair rises with distance.

## Worked example: counting colors

Colors cannot be seen directly, but they can be counted. In a collision $e^+e^-\to\gamma^*\to f\bar f$ a virtual photon $\gamma^*$ creates a fermion pair at a rate proportional to the square of its charge. For muons the charge is one unit. For quarks one adds the rates of all flavors light enough to be produced and of all $N_c$ colors, since each color is a distinct final state. Every quark pair ends up as hadrons, so at lowest order, and well above the thresholds, the ratio of the [cross sections](../overview/cross-sections.md) is

$$
R = \frac{\sigma(e^+e^-\to\text{hadrons})}{\sigma(e^+e^-\to\mu^+\mu^-)} = N_c\sum_q Q_q^2 .
$$

Below the threshold for charm, $\sum_q Q_q^2 = \tfrac49+\tfrac19+\tfrac19 = \tfrac23$. Charm adds $\tfrac49$, bottom $\tfrac19$. With $N_c = 3$ this gives $R = 2$, $\tfrac{10}3$ and $\tfrac{11}3\approx3.67$; without color it would be three times smaller.

![Left: the color charges of quarks and antiquarks as arrows in the plane of the two diagonal generators; red, green and blue add up to zero, and so does each color with its anticolor. Right: lowest-order ratio R against energy, in steps 2, 10/3 and 11/3 for three colors and 2/3, 10/9 and 11/9 for one color](../../../figures/particle-physics/electromagnetic-and-strong-interactions/color-weights-and-r-ratio.svg)

Away from resonances, and at energies below those where the $Z$ boson contributes, measurements lie close to the three-color steps and exclude the one-color ones. They tend to sit somewhat above, as expected: radiation of gluons multiplies $R$ by about $1+\alpha_s/\pi$. With $\alpha_s\approx0.14$ at $34\unit{GeV}$ this turns $3.67$ into $3.83$.

## Checks

- **Color factors sum to zero.** Weighted by the size of each multiplet, $1\cdot(-\tfrac43)+8\cdot\tfrac16 = 0$ and $3\cdot(-\tfrac23)+6\cdot\tfrac13 = 0$. This must be so, because the trace of $\vec T_1\cdot\vec T_2$ is a sum of products of traces of the $T_a$, which vanish.
- **Dimensions.** $\hbar c/r$ is an energy; $\alpha_s$ and the color factor are pure numbers.
- **Tau decays.** The $\tau^-$ decays through a virtual $W^-$ into $\nu_\tau$ and either $e^-\bar\nu_e$, $\mu^-\bar\nu_\mu$, or a light quark pair counted $N_c$ times. With equal rates for each channel, the electron fraction is $1/(2+3) = 20\,\%$; the measured value is about $18\,\%$. One color would give $33\,\%$.

## Common mistakes

- **Picturing color as a fixed label.** Quarks in a hadron exchange color continually through gluons. "Red" also depends on the choice of basis; only the singlet nature of the whole is physical.
- **Thinking that $r\bar r$ is neutral.** It sits at the origin of the diagram, but it is a mixture of the singlet and of octet states. Zero values of $T_3$ and $T_8$ are necessary, not sufficient.
- **Treating gluons like photons.** Photons carry no electric charge. Gluons carry color and act on one another, which is why the strong force behaves so differently at long distance.
- **Deriving confinement from the symmetry.** SU(3) says which states are neutral. That only neutral states are free is an additional dynamical fact, well supported by experiment and by numerical calculations.

## Connections

Color completes the [quark model](../symmetries/quark-model.md) and uses the group theory of [SU(3)](../../algebra/lie-groups-and-lie-algebras/su3-group.md) and its Casimir operators. *Confinement* studies why colored particles are not isolated, and *jets* shows the traces that quarks and gluons leave in detectors. The color group reappears as one factor of the *Standard Model gauge group*, and the theory of the gluon field is the subject of *Yang-Mills theory* and *perturbative QCD*.
