---
id: electromagnetism/electrostatics-in-vacuum/electrostatic-energy
title: Electrostatic energy
summary: The work needed to assemble a charge distribution, and its representation as an energy density in the field.
prerequisites: [electromagnetism/electrostatics-in-vacuum/capacitance]
tags: [electromagnetism, electrostatics, energy, energy-density, capacitors]
aliases: [energia elettrostatica, energia del campo elettrostatico, densità di energia elettrostatica]
references:
  - title: Electrostatics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Electrostatics
    license: CC-BY-SA-4.0
    note: Checked that the charge-potential and field forms agree only over all space, the exclusion of the infinite self-energy of point charges, and the electrostatic pressure on a conductor.
  - title: Electric potential energy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Electric_potential_energy
    license: CC-BY-SA-4.0
    note: Checked the factor 1/2 for a system of point charges, the sum over pairs for three charges and the capacitor energy.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two positive charges repel, so bringing them together takes work. The work is not lost: let the charges go and they fly apart, giving it back as motion. A set of charges held in place is like a compressed spring, and the electrostatic energy is the amount of work stored in it.

Where is the energy kept? One answer looks at the charges and says that each pair of them holds a share. Another looks at the space around them and says that energy is spread wherever there is an electric field, so much per cubic metre. For charges at rest both answers give the same total. This page derives the first, turns it into the second, and shows what each is good for.

## Assembling point charges

Start with all the charges infinitely far apart and at rest, and bring them in one at a time, slowly, so that the external agent only balances the electric force and no kinetic energy appears.

The first charge $q_1$ costs nothing: there is no field yet. The second is brought to a distance $r_{12}$ from the first, where the [potential](electric-potential.md) is $q_1/(4\pi\varepsilon_0r_{12})$, so it costs $q_1q_2/(4\pi\varepsilon_0r_{12})$. The third moves in the potential of the first two and costs $q_3$ times the sum of their potentials. Going on in this way, every pair is counted exactly once:

$$
U = \frac{1}{4\pi\varepsilon_0}\sum_{i<j}\frac{q_iq_j}{r_{ij}}
$$

Here $U$ is in joules, the charges are in coulombs, the distances in metres and $\varepsilon_0 = 8.854\times10^{-12}\unit{C^2/(N\,m^2)}$. The result is the same in whatever order the charges arrive. It is positive if repulsion dominates and negative if attraction does. A negative $U$ means that work must be done to pull the system apart.

Now sum over all ordered pairs instead. Each pair appears twice, as $ij$ and as $ji$, so we divide by two:

$$
U = \frac12\sum_iq_i\sum_{j\ne i}\frac{q_j}{4\pi\varepsilon_0r_{ij}} = \frac12\sum_iq_i\phi_i
$$

where $\phi_i$ is the potential at the place of $q_i$ due to all the *other* charges. The factor $\tfrac12$ is there because the potential was built up along with the charges. For a single charge $q$ in a field that is already there, and is made by sources we do not move, the energy is $q\phi$ without it.

For a charge density $\rho$, in $\mathrm{C/m^3}$, the sum becomes an integral over the charged region:

$$
U = \frac12\int\rho\,\phi\,\dd V
$$

## Charged conductors and capacitors

On a conductor $\phi$ is constant, so it comes out of the integral. For several conductors with charges $Q_i$ and potentials $\phi_i$, $U = \tfrac12\sum_iQ_i\phi_i$. For a [capacitor](capacitance.md) with charges $\pm Q$ this is $\tfrac12Q\phi_+ - \tfrac12Q\phi_- = \tfrac12Q\,\Delta\phi$.

The same result follows by charging it step by step. When the charge moved so far is $q$, the potential difference is $q/C$, and moving a further $\dd q$ costs $(q/C)\,\dd q$. Adding up,

$$
U = \int_0^Q\frac qC\,\dd q = \frac{Q^2}{2C} = \frac12Q\,\Delta\phi = \frac12C\,(\Delta\phi)^2
$$

The three forms are equal because $Q = C\,\Delta\phi$. The left panel of the figure shows the work as the area of a triangle, half of the rectangle $Q\,\Delta\phi$.

![Left: work needed to charge a capacitor. Each step dq costs the current potential difference times dq (narrow strip), and the total is the shaded triangle. Right: fraction of the field energy of a charged sphere found within a distance r of its centre, for charge on the surface (dashed) and spread through the volume (solid). Only a sixth of the energy of the second lies inside the sphere](../../../figures/electromagnetism/electrostatics-in-vacuum/electrostatic-energy-area-and-share.svg)

## From charges to the field

We now remove the charges from $U = \tfrac12\int\rho\phi\,\dd V$ in favour of the field.

**Step 1.** [Gauss's law](gauss-law.md) in differential form gives $\rho = \varepsilon_0\nabla\cdot\vec E$, so

$$
U = \frac{\varepsilon_0}{2}\int\phi\,\nabla\cdot\vec E\,\dd V
$$

The integral may be extended to a large ball of radius $r$ around all the charges, since $\rho = 0$ adds nothing.

**Step 2.** The product rule for the [divergence](../../geometry/vector-and-tensor-calculus/divergence.md) is $\nabla\cdot(\phi\vec E) = \nabla\phi\cdot\vec E + \phi\,\nabla\cdot\vec E$. With $\nabla\phi = -\vec E$,

$$
\phi\,\nabla\cdot\vec E = \nabla\cdot(\phi\vec E) + E^2
$$

**Step 3.** By the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) the first term becomes a flux through the surface of the ball:

$$
U = \frac{\varepsilon_0}{2}\oint\phi\,\vec E\cdot\vers n\,\dd A + \frac{\varepsilon_0}{2}\int E^2\,\dd V
$$

**Step 4.** Let $r$ grow. For charges in a finite region $\phi$ falls at least as fast as $1/r$ and $E$ as $1/r^2$, while the area grows as $r^2$. The surface term therefore goes to zero at least as fast as $1/r$, and

$$
U = \int u\,\dd V,\qquad u = \frac12\,\varepsilon_0E^2
$$

with the integral over **all space**. The quantity $u$, in $\mathrm{J/m^3}$, is the **energy density** of the electric field.

The two integrands are very different. One, $\tfrac12\rho\phi$, is zero wherever there is no charge. The other is spread over the whole field. Only the totals agree. In electrostatics no experiment decides between the two pictures, but when fields change in time, energy travels through empty space as light, and only the field picture survives.

## Worked examples

**Three charges.** Charges $+q$, $+q$ and $-q$ with $q = 1.0\unit{nC}$ sit at the corners of an equilateral triangle of side $3.0\unit{cm}$. One pair repels and two attract:

$$
U = \frac{q^2}{4\pi\varepsilon_0a}(1 - 1 - 1) = -\frac{(8.988\times10^9)(1.0\times10^{-9})^2}{0.030}\unit{J} = -3.0\times10^{-7}\unit{J}
$$

It takes $0.30\unit{\mu J}$ to separate them completely.

**A flash capacitor.** A $100\unit{\mu F}$ capacitor at $300\unit{V}$ holds $U = \tfrac12(1.0\times10^{-4})(300)^2\unit{J} = 4.5\unit{J}$. Released in a millisecond, that is $4.5\unit{kW}$.

**The field between two plates.** Plates of area $A = 100\unit{cm^2}$ at a distance $d = 1.0\unit{mm}$ have $C = 88.5\unit{pF}$. At $100\unit{V}$ the energy is $\tfrac12C(\Delta\phi)^2 = 4.43\times10^{-7}\unit{J}$. From the field, $E = 1.0\times10^5\unit{V/m}$ gives $u = 0.0443\unit{J/m^3}$, and multiplying by the volume $Ad = 1.0\times10^{-5}\unit{m^3}$ gives $4.43\times10^{-7}\unit{J}$ again.

**A charged sphere.** Let a sphere of radius $R$ carry $Q$ on its surface. Outside, $E = Q/(4\pi\varepsilon_0r^2)$; inside, $E = 0$. In shells of volume $4\pi r^2\,\dd r$,

$$
U = \frac{\varepsilon_0}{2}\int_R^\infty\left(\frac{Q}{4\pi\varepsilon_0r^2}\right)^24\pi r^2\,\dd r = \frac{Q^2}{8\pi\varepsilon_0}\int_R^\infty\frac{\dd r}{r^2} = \frac{Q^2}{8\pi\varepsilon_0R}
$$

This is $Q^2/2C$ with $C = 4\pi\varepsilon_0R$, as it must be. If the charge fills the volume uniformly, the field outside is the same and inside it is $Qr/(4\pi\varepsilon_0R^3)$, which adds

$$
\frac{\varepsilon_0}{2}\int_0^R\left(\frac{Qr}{4\pi\varepsilon_0R^3}\right)^24\pi r^2\,\dd r = \frac{Q^2}{8\pi\varepsilon_0R^6}\int_0^Rr^4\,\dd r = \frac{Q^2}{40\pi\varepsilon_0R}
$$

The sum is $U = \dfrac{3}{5}\,\dfrac{Q^2}{4\pi\varepsilon_0R}$. For $Q = 10\unit{nC}$ and $R = 10\unit{cm}$ the two cases give $4.49\unit{\mu J}$ and $5.39\unit{\mu J}$. Spreading the charge out over the surface lowers the energy, which is just what free charges in a metal do.

## Force from energy

The energy tells us the force as well. Hold the charges $\pm Q$ of a parallel-plate capacitor fixed and let the gap be $x$: $U = Q^2x/(2\varepsilon_0A)$. If the gap widens by $\dd x$, the agent pulling the plates apart does work $F\,\dd x = \dd U$, so the attraction between the plates is

$$
F = \frac{Q^2}{2\varepsilon_0A} = \frac12\,\varepsilon_0E^2A
$$

The force per unit area equals the energy density: it is the outward pressure found for [conductors](conductors-in-electrostatics.md). In the example above it is $4.4\times10^{-4}\unit{N}$.

Now double the gap. With the battery disconnected, $Q$ is fixed and $C$ halves, so the energy doubles to $8.85\times10^{-7}\unit{J}$: the agent supplied the difference. With the battery connected, $\Delta\phi$ is fixed and the energy *halves*, to $2.21\times10^{-7}\unit{J}$. The plates still attract and the agent still does positive work, but a charge of $4.43\unit{nC}$ is pushed back through the battery, which absorbs $4.43\times10^{-7}\unit{J}$.

## Checks

- **Dimensions.** $\varepsilon_0E^2$ has units $\mathrm{C^2/(N\,m^2)}\cdot\mathrm{(N/C)^2} = \mathrm{N/m^2} = \mathrm{J/m^3}$: a pressure and an energy density are the same kind of quantity.
- **Large sphere.** As $R \to \infty$ the energy of a sphere of fixed charge tends to zero: the charge is dispersed again.
- **Two distant spheres.** The square of the total field is $E_1^2 + E_2^2 + 2\vec E_1\cdot\vec E_2$. The first two terms are the energies of the separate spheres, and the last integrates to $q_1q_2/(4\pi\varepsilon_0r_{12})$, the pair energy.

## Common mistakes and limits

- **Dropping the $\tfrac12$, or adding one too many.** $\tfrac12\sum q_i\phi_i$ is for the whole system, $q\phi$ for one charge in a given external field.
- **Adding energies as if they were fields.** Energy is quadratic in the field. Doubling every charge multiplies $U$ by four, and the energy of two systems together includes the cross term.
- **Expecting $\int\tfrac12\varepsilon_0E^2\,\dd V$ to give the negative energy of an attracting pair.** The integral is never negative, because it includes the work of making each charge itself, the **self-energy**. The sum over pairs leaves this out.
- **Using the field integral for point charges.** As $R \to 0$ the energy $Q^2/(8\pi\varepsilon_0R)$ grows without limit. The self-energy of a true point charge is infinite, a real difficulty of the classical theory. Differences of energy at fixed charges remain finite and meaningful.
- **Integrating only between the charges.** The surface term vanishes only for all space.
- **Applying the vacuum formula in matter.** In an insulator work also goes into polarizing the molecules, and the expression for $u$ changes.

## Connections

The page builds on [capacitance](capacitance.md) and on the [electric potential](electric-potential.md). The *magnetic energy* of currents has the same structure, with a density proportional to $B^2$. The two densities together enter *Poynting's theorem*, which follows the energy as it flows from place to place. The capacitor formula returns in *RC and RL circuits* and *RLC circuits*, where the stored energy is dissipated or exchanged with a coil.
