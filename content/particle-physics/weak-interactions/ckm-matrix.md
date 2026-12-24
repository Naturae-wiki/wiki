---
id: particle-physics/weak-interactions/ckm-matrix
title: CKM matrix
summary: Unitary matrix describing weak mixing of quark flavors, with three angles and one phase.
prerequisites: [particle-physics/weak-interactions/w-and-z-bosons, particle-physics/symmetries/flavor-su3]
tags: [particle-physics, weak-interaction, quark-mixing, flavor-physics, unitarity]
aliases: [matrice CKM, matrice di Cabibbo-Kobayashi-Maskawa, matrice di mescolamento dei quark]
references:
  - title: "The Curious Early History of CKM Matrix -- miracles happen!"
    author: Stephen Lars Olsen
    url: https://arxiv.org/abs/2309.06042
    license: CC-BY-4.0
    note: Checked the history from Cabibbo to Kobayashi and Maskawa, the standard and Wolfenstein parametrizations and the 2008 Nobel Prize.
  - title: Hierarchy of CKM matrix elements and implications of unitarity
    author: Gurjit Kaur, Gulsheen Ahuja, Dheeraj Shukla, Manmohan Gupta
    url: https://arxiv.org/abs/2408.00394
    license: CC-BY-4.0
    note: Source of the fitted magnitudes of the nine elements and of the Jarlskog invariant, quoted there from the Particle Data Group 2024.
  - title: f_K/f_pi in iso-symmetric QCD and the CKM matrix unitarity
    author: Alessandro Conigli, Julien Frison, Alejandro Sáez
    url: https://arxiv.org/abs/2512.19294
    license: CC-BY-4.0
    note: Source of the measured kaon-to-pion ratio 1.3367, the decay constant ratio, the electromagnetic correction and V_ud from nuclear beta decay.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The strong interaction never changes one kind of quark into another. The weak interaction does: by emitting a $W$, a down quark becomes an up quark, and a strange quark can become an up quark too, though with a smaller amplitude. The nine amplitudes that connect the three quarks of charge $+\frac23$ to the three of charge $-\frac13$ form a table, the **CKM matrix**, named after Nicola Cabibbo, Makoto Kobayashi and Toshihide Maskawa. Its entries are not predicted by the Standard Model and must be measured, but they are not independent: the matrix is unitary. That single property leaves four free numbers, and one of them distinguishes matter from antimatter.

## The idea in words

"Down quark" and "strange quark" are names for states of definite mass. The $W$ does not care about mass. When it acts on an up quark, it produces one particular quantum superposition of $d$, $s$ and $b$, called $d'$. The $c$ and the $t$ have their own superpositions, $s'$ and $b'$. The two sets, $(d,s,b)$ and $(d',s',b')$, are two orthonormal bases of the same three-dimensional space. The CKM matrix is the change of basis between them.

If only two generations of quarks existed, the change of basis would be a rotation in a plane by one angle. Cabibbo introduced this angle in 1963, before quarks were proposed, to explain why decays that change strangeness are slower than similar decays that do not. Its value is about $13°$, and $\tan^2 13°\approx0.053$.

## Precise statement

Let $u_i=(u,c,t)$ and $d_j=(d,s,b)$ be the quark fields of definite mass. In the notation of [W and Z bosons](w-and-z-bosons.md), a $W$ couples to the pair $u_i$, $d_j$ with

$$
\frac{g}{\sqrt2}\,V_{ij}\;\bar u_i\,\gamma^\mu P_L\,d_j,\qquad
V=\begin{pmatrix}V_{ud}&V_{us}&V_{ub}\\V_{cd}&V_{cs}&V_{cb}\\V_{td}&V_{ts}&V_{tb}\end{pmatrix},\qquad V^\dagger V=1 .
$$

$V_{ij}$ is a dimensionless complex number. The amplitude for $d_j\to u_iW^-$ contains $V_{ij}$, and the one for $u_i\to d_jW^+$ contains $V_{ij}^*$. Rates are proportional to $|V_{ij}|^2$. The fitted magnitudes, with unitarity imposed, are

$$
|V|=\begin{pmatrix}0.97435&0.22501&0.00373\\0.22487&0.97349&0.04183\\0.00858&0.04111&0.99912\end{pmatrix}.
$$

![Left: the nine magnitudes of the CKM matrix as squares of proportional area, large on the diagonal and tiny in the corners. Right: the same transitions as lines between quarks of charge +2/3 and −1/3, thick within a generation, then thin, dashed and dotted for the first, second and third power of 0.225](../../../figures/particle-physics/weak-interactions/ckm-matrix-sizes.svg)

## Where the matrix comes from

**Two bases.** In the Standard Model the mass terms of the quarks are matrices in generation space, one for each charge. Nothing requires them to be diagonal in the basis where the $W$ connects each up-type quark to a single partner. To find particles of definite mass, one rotates the left-chiral fields with unitary matrices, $u_L\to U_uu_L$ and $d_L\to U_dd_L$. The charged current $\bar u_L\gamma^\mu d_L$ then becomes $\bar u_L\gamma^\mu U_u^\dagger U_d\,d_L$, and

$$
V=U_u^\dagger U_d .
$$

A product of unitary matrices is unitary. Mixing appears because up-type and down-type quarks need different rotations.

**Neutral currents stay diagonal.** The $Z$ connects $d_L$ with itself. There the rotation gives $U_d^\dagger U_d=1$, and it cancels. At lowest order the $Z$ therefore never turns an $s$ into a $d$. Sheldon Glashow, John Iliopoulos and Luciano Maiani used this argument in 1970 to propose a fourth quark, charm, since with only $u$, $d$ and $s$ the cancellation fails.

**Counting parameters.** A complex $n\times n$ matrix has $2n^2$ real numbers, and unitarity imposes $n^2$ conditions, which leaves $n^2$. Not all are observable. The phase of each quark field is arbitrary, and changing the phases of the $2n$ fields multiplies rows and columns of $V$ by phase factors. A common change of all fields does nothing to $V$, so $2n-1$ phases can be removed:

$$
n^2-(2n-1)=(n-1)^2 .
$$

A real unitary matrix is a rotation, with $n(n-1)/2$ angles. The rest are phases:

$$
(n-1)^2-\frac{n(n-1)}2=\frac{(n-1)(n-2)}2 .
$$

For $n=2$ there is one angle and no phase. For $n=3$ there are three angles and **one phase**. Kobayashi and Maskawa saw in 1973 that this phase could explain *CP violation*, and that it needs at least three generations; at that time only three quarks were widely accepted. They shared half of the 2008 Nobel Prize in Physics.

## The usual parametrization

Write $s_{12}=\sin\theta_{12}$, $c_{12}=\cos\theta_{12}$ and so on. The matrix is the product of three rotations, in the 2–3, 1–3 and 1–2 planes, with the phase $\delta$ in the middle one:

$$
V=\begin{pmatrix}
c_{12}c_{13}&s_{12}c_{13}&s_{13}e^{-\mathrm i\delta}\\
-s_{12}c_{23}-c_{12}s_{23}s_{13}e^{\mathrm i\delta}&c_{12}c_{23}-s_{12}s_{23}s_{13}e^{\mathrm i\delta}&s_{23}c_{13}\\
s_{12}s_{23}-c_{12}c_{23}s_{13}e^{\mathrm i\delta}&-c_{12}s_{23}-s_{12}c_{23}s_{13}e^{\mathrm i\delta}&c_{23}c_{13}
\end{pmatrix}.
$$

From the magnitudes above, $\theta_{12}=13.0°$, $\theta_{23}=2.40°$, $\theta_{13}=0.214°$, and $|V_{td}|$ requires $\delta\approx66°$. The angles are small, the phase is not.

Lincoln Wolfenstein proposed a form that displays the hierarchy. With $\lambda=s_{12}=0.225$, $A=s_{23}/\lambda^2=0.826$ and two numbers $\rho,\eta$ smaller than one,

$$
V\approx\begin{pmatrix}1-\lambda^2/2&\lambda&A\lambda^3(\rho-\mathrm i\eta)\\-\lambda&1-\lambda^2/2&A\lambda^2\\A\lambda^3(1-\rho-\mathrm i\eta)&-A\lambda^2&1\end{pmatrix}+O(\lambda^4).
$$

One step between neighbouring generations costs $\lambda$ from the first to the second and $\lambda^2$ from the second to the third. A step from the first to the third costs $\lambda^3$.

## Worked example 1: the Cabibbo angle from two decays

Compare $K^+\to\mu^+\nu$ with $\pi^+\to\mu^+\nu$. In both, a quark and an antiquark annihilate into a $W$: $u\bar s$ with amplitude $V_{us}$, $u\bar d$ with $V_{ud}$. From the rate $\Gamma\propto m_\mu^2p^2$ found for the pion in [V-A structure](v-minus-a-structure.md), with $p=(m_P^2-m_\mu^2)/2m_P$ for a meson of mass $m_P$. The factor $f_P^2/m_P$, constant for a given meson and omitted there, must be restored; the **decay constant** $f_P$ measures the amplitude for the quark and the antiquark to meet at a point. Then

$$
\frac{\Gamma(K\to\mu\nu)}{\Gamma(\pi\to\mu\nu)}=\frac{|V_{us}|^2}{|V_{ud}|^2}\,\frac{f_K^2}{f_\pi^2}\,\frac{m_K(1-m_\mu^2/m_K^2)^2}{m_\pi(1-m_\mu^2/m_\pi^2)^2} .
$$

The measured ratio is $1.3367$. With $m_K=493.68$, $m_\pi=139.57$ and $m_\mu=105.66\unit{MeV}$ the mass factor is $17.67$. Hence $|V_{us}|f_K/|V_{ud}|f_\pi=\sqrt{1.3367/17.67}=0.2750$. The ratio of decay constants, $1.185\pm0.010$, comes from numerical calculations of the strong interaction. The result is $|V_{us}/V_{ud}|=0.232$, or $0.233$ after a small electromagnetic correction. If two generations were enough, this would be $\tan\theta_C$, with $\theta_C=13.1°$.

## Worked example 2: is the first row complete?

Unitarity demands $|V_{ud}|^2+|V_{us}|^2+|V_{ub}|^2=1$. Nuclear beta decay gives $|V_{ud}|=0.97367\pm0.00032$ without using this condition. With the ratio $0.233$ we get $|V_{us}|=0.2269$ and

$$
0.94803+0.05147+0.00001=0.9995 ,
$$

with an uncertainty of about $0.001$: the row is complete within the errors. Another determination, from $K\to\pi\ell\nu$, gives a smaller value, $|V_{us}|=0.2233\pm0.0006$, and a sum of $0.9979\pm0.0007$. This tension of about three standard deviations is under study. The matrix of fitted values printed above cannot be used for such a test, because its rows add to 1 by construction.

## Checks

- **No mixing.** For all angles zero, $V=1$ and each generation is closed. The lightest strange and bottom hadrons would then be stable against decay through the $W$.
- **Equal masses.** If two quarks of the same charge had equal masses, any mixture of them would have definite mass. One angle and the phase could then be removed.
- **Two generations.** For $\theta_{13}=\theta_{23}=0$ the matrix reduces to a rotation by $\theta_{12}$.

## Common mistakes

- **"Mixing means that quarks oscillate into each other in flight."** $V$ gives amplitudes for emitting or absorbing a $W$. Oscillations are a further effect, seen in neutral mesons.
- **Attaching a phase to one element.** Only combinations that do not change under rephasing are physical, such as $|V_{ij}|$. The place of $\delta$ in the matrix is a convention.
- **Treating the down-type quarks as special.** Writing $d'$, $s'$, $b'$ is a choice. The mixing could equally be assigned to $u,c,t$.
- **Confusing $V$ with flavor SU(3).** The transformations of [flavor SU(3)](../symmetries/flavor-su3.md) are an approximate symmetry of the strong interaction. $V$ is a fixed matrix that describes how the weak interaction breaks flavor.
- **Forgetting phase space.** $|V_{tb}|\approx1$ does not help a $b$ quark to decay, because the top is heavier. The $b$ must use $V_{cb}$ or $V_{ub}$, and this makes hadrons with a $b$ live long.

## Connections

The factor $V_{ud}$ in the neutron lifetime of [Fermi theory](fermi-theory.md) is the first entry of this matrix. The page *CP violation* studies the phase, and *K and B mesons* the systems in which it is measured. *Fermion masses* derives the mass matrices from the Higgs field. The *PMNS matrix* plays the same part for leptons, with much larger angles.
