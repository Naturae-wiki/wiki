---
id: plasma-physics/basic-concepts/debye-length
title: "Debye length"
summary: "The distance over which a plasma screens an electric charge, setting the scale of quasi-neutrality."
prerequisites: [plasma-physics/basic-concepts/plasma-state]
tags: [plasma-physics, plasma, debye-length, screening, quasi-neutrality]
aliases: [lunghezza di Debye, raggio di Debye, schermatura di Debye]
references:
  - title: "Debye length"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Debye_length"
    license: "CC-BY-SA-4.0"
    note: "Linearized Poisson-Boltzmann route, exponential screening of a point charge, contributions of electrons and ions, when the ion term may be dropped, orders of magnitude for typical plasmas."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Put a small positive charge into a plasma. Electrons drift towards it, ions drift away, and a thin cloud with a slight excess of negative charge gathers around it. Seen from far away, the cloud cancels the charge that attracted it, and the rest of the plasma hardly knows that the charge is there. The cloud cannot collapse onto the charge, because the particles in it are hot and keep flying past. Its size is a compromise between electric attraction, which pulls the cloud in, and thermal motion, which spreads it out. That size is the **Debye length**. It tells how far an electric field can reach into a plasma, and therefore on what scale a plasma may fail to be neutral.

## Definition

For a plasma whose ions can be treated as a fixed background, the (electron) Debye length is

$$
\lambda_D = \sqrt{\frac{\varepsilon_0 k_B T_e}{n_0 e^2}},
$$

where $\varepsilon_0$ is the vacuum permittivity, $k_B$ Boltzmann's constant, $T_e$ the electron temperature in kelvin, $n_0$ the electron density far from any disturbance in $\mathrm{m^{-3}}$, and $e$ the elementary charge. A point charge $q$ at rest in the plasma then produces the **screened potential**

$$
\phi(r) = \frac{q}{4\pi\varepsilon_0 r}\,e^{-r/\lambda_D}
$$

at distance $r$, instead of the bare Coulomb potential $q/(4\pi\varepsilon_0 r)$. The page on [the plasma state](plasma-state.md) reached the same length from an energy estimate; the derivation below shows that it is the decay length of an actual solution.

## Derivation of the screened potential

**Step 1: how the electrons respond.** Let $\phi(r)$ be the potential around the charge, with $\phi\to0$ far away. An electron there has potential energy $-e\phi$. In thermal equilibrium at temperature $T_e$ the density of particles with potential energy $U$ is proportional to the Boltzmann factor $e^{-U/k_BT_e}$, so

$$
n_e(r) = n_0\,e^{e\phi(r)/k_BT_e}.
$$

Electrons are denser where $\phi>0$. Take ions of charge number $Z$, too heavy to move in the time considered; they keep the uniform density $n_0/Z$, which balances the electrons far away.

**Step 2: the field equation.** Away from the point $r=0$, the net charge density is $\rho = e n_0 - e n_e$. The [Poisson equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md) $\nabla^2\phi=-\rho/\varepsilon_0$ becomes

$$
\nabla^2\phi = \frac{e n_0}{\varepsilon_0}\left(e^{e\phi/k_BT_e}-1\right).
$$

**Step 3: weak potential.** Where $|e\phi|\ll k_BT_e$, expand $e^{u}\approx 1+u$ with $u=e\phi/k_BT_e$. The constant terms cancel because the undisturbed plasma is neutral, and

$$
\nabla^2\phi = \frac{n_0e^2}{\varepsilon_0k_BT_e}\,\phi = \frac{\phi}{\lambda_D^2}.
$$

The Debye length appears as the only length in the equation.

**Step 4: solve it.** For a potential that depends only on $r$, $\nabla^2\phi=\frac{1}{r}\frac{\dd^2(r\phi)}{\dd r^2}$. Setting $w=r\phi$ gives

$$
\frac{\dd^2 w}{\dd r^2}=\frac{w}{\lambda_D^2}
\quad\Rightarrow\quad
w = A\,e^{-r/\lambda_D}+B\,e^{+r/\lambda_D}.
$$

The potential must vanish at infinity, so $B=0$. Very close to the charge there is almost no cloud inside the sphere of radius $r$, and the potential must approach the bare one, so $A=q/(4\pi\varepsilon_0)$. This is the screened potential stated above.

![Left: potential of a point charge against distance in Debye lengths. The screened potential follows the bare Coulomb curve close to the charge and falls far below it beyond one Debye length. Right: total charge inside a sphere of radius $r$, equal to the full charge $q$ at the centre, 74% of it at one Debye length and less than 2% beyond six.](../../../figures/plasma-physics/basic-concepts/debye-screened-potential.svg)

## The screening cloud

How much charge is left when the cloud is included? The field is

$$
E(r) = -\frac{\dd\phi}{\dd r} = \frac{q}{4\pi\varepsilon_0r^2}\left(1+\frac{r}{\lambda_D}\right)e^{-r/\lambda_D}.
$$

By Gauss's law the charge inside radius $r$ is $Q(r)=4\pi\varepsilon_0r^2E(r)$, so

$$
\frac{Q(r)}{q}=\left(1+\frac{r}{\lambda_D}\right)e^{-r/\lambda_D}.
$$

At $r=\lambda_D$ this is $2/\mathrm{e}\approx0.74$: only about a quarter of the charge has been cancelled. At $5\lambda_D$ it is $0.040$, and at $10\lambda_D$ it is $5\times10^{-4}$. As $r\to\infty$ it goes to zero, so the cloud carries exactly the charge $-q$. Screening is therefore gradual, and "a few Debye lengths" is the honest way to describe where it is complete.

This is what makes $\lambda_D$ the scale of quasi-neutrality. A plasma of size $L\gg\lambda_D$ is neutral in its bulk, and appreciable charge imbalance survives only in layers a few $\lambda_D$ thick around charges, probes and walls.

## When the ions move too

If the ions have had time to reach equilibrium at their own temperature $T_i$, their density is $n_i=(n_0/Z)\,e^{-Ze\phi/k_BT_i}$. Expanding as in step 3 adds a second term to the right-hand side:

$$
\frac{1}{\lambda^2}=\frac{n_0e^2}{\varepsilon_0k_B}\left(\frac{1}{T_e}+\frac{Z}{T_i}\right).
$$

Both species help, whatever the sign of their charge, because electrons gather while ions retreat. For $T_i=T_e$ and $Z=1$ the length is shorter than the electron value by $\sqrt2$. The electron formula remains the right one for processes too fast for ions to follow, such as electron oscillations.

## Worked example: a charged grain in a glow discharge

A plasma has $n_0=1.0\times10^{16}\unit{m^{-3}}$ and $T_e=3.0\times10^4\unit{K}$. A small grain in it carries $q=1000\,e=1.6\times10^{-16}\unit{C}$. The ions are treated as fixed.

- **Debye length.** The numerator is $8.85\times10^{-12}\times1.38\times10^{-23}\times3.0\times10^4=3.67\times10^{-30}$ and the denominator is $10^{16}\times(1.60\times10^{-19})^2=2.57\times10^{-22}$, both in SI units. The ratio is $1.43\times10^{-8}\unit{m^2}$, so $\lambda_D=1.2\times10^{-4}\unit{m}=0.12\unit{mm}$.
- **Potential at one Debye length.** The bare value is $1.44\times10^{-6}\unit{V\,m}/(1.2\times10^{-4}\unit{m})=0.012\unit{V}$. Screening multiplies it by $e^{-1}=0.37$, leaving $4.4\times10^{-3}\unit{V}$.
- **Potential at $1\unit{mm}$.** Here $r/\lambda_D=8.4$. The bare value would be $1.4\times10^{-3}\unit{V}$; the screened one is smaller by $e^{-8.4}\approx2.3\times10^{-4}$, about $3\times10^{-7}\unit{V}$.
- **Is the expansion valid?** The thermal energy corresponds to $k_BT_e/e=2.6\unit{V}$. At one Debye length $e\phi/k_BT_e\approx0.002$, so step 3 is safe there. It fails only within about $6\times10^{-7}\unit{m}$ of the grain, where the bare potential reaches $2.6\unit{V}$.

## Checks

- **Dimensions.** $\varepsilon_0$ is in $\mathrm{C^2\,J^{-1}\,m^{-1}}$, $k_BT_e$ in $\mathrm{J}$ and $n_0e^2$ in $\mathrm{C^2\,m^{-3}}$. The ratio $\varepsilon_0k_BT_e/(n_0e^2)$ is in $\mathrm{m^2}$, and its root is a length.
- **No plasma.** As $n_0\to0$, $\lambda_D\to\infty$, the exponential tends to $1$, and the Coulomb potential returns.
- **Cold plasma.** As $T_e\to0$, $\lambda_D\to0$: nothing opposes the attraction, and the charge is hidden at once.
- **Enough particles.** For a test charge $q=e$, the linear step needs $e\phi\ll k_BT_e$ at typical distances. At $r=\lambda_D$ the bare potential gives $\frac{e\phi}{k_BT_e}=\frac{e^2}{4\pi\varepsilon_0\lambda_Dk_BT_e}=\frac{1}{4\pi n_0\lambda_D^3}=\frac{1}{3N_D}$, where $N_D=\frac{4\pi}{3}n_0\lambda_D^3$ is the number of electrons in a Debye sphere. So the theory holds when $N_D\gg1$, which is also what allows a smooth density to describe the cloud.

## Common mistakes

- **"The potential is zero beyond $\lambda_D$."** At one Debye length the potential is still $37\,\%$ of the bare value. The Debye length is a decay length, not an edge.
- **"The cloud is made of captured electrons."** The electrons are free and only pass by. The cloud is a small average excess in a stream of moving particles.
- **"A denser plasma has a larger Debye sphere population."** At fixed temperature $N_D\propto n_0\lambda_D^3\propto n_0^{-1/2}$, so it falls as density grows.
- **Applying the static result to fast charges.** The derivation assumes a charge at rest and particles in equilibrium. A charge moving faster than the electrons' thermal speed outruns its cloud.
- **Expecting it to stop every field.** The result concerns static fields. Waves of high enough frequency cross a plasma, because electrons cannot rearrange fast enough.

## Connections

The page builds on [the plasma state](plasma-state.md), where the Debye length enters the conditions that define a plasma, and on the [Laplacian](../../geometry/vector-and-tensor-calculus/laplacian.md) in spherical symmetry. The next page, on the *plasma frequency*, asks how quickly the electrons can rearrange: a thermal electron, with speed about $\sqrt{k_BT_e/m_e}$ (where $m_e$ is its mass), crosses one Debye length in a time of order $\sqrt{\varepsilon_0m_e/(n_0e^2)}$, which is the inverse of that frequency. The same mathematics describes ions around a charged surface in salt water, with the permittivity of water in place of $\varepsilon_0$.
