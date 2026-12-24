---
id: cosmology/homogeneous-universe/friedmann-equations
title: Friedmann equations
summary: The equations from general relativity governing the expansion rate of the universe given its matter and energy content.
prerequisites: [cosmology/homogeneous-universe/flrw-metric]
tags: [cosmology, friedmann-equations, critical-density, equation-of-state, expansion-rate]
aliases: [equazioni di Friedmann, equazioni di Friedmann-Lemaître]
references:
  - title: Friedmann equations
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Friedmann_equations
    license: CC-BY-SA-4.0
    note: Checked the dates 1922 and 1924, the assumptions, w = 0, 1/3 and -1, the sign of the pressure of a cosmological constant, a critical density of about five atoms per cubic metre, McCrea and Milne 1934.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Throw a ball upwards and its later motion depends on one comparison: is its speed above or below the escape speed set by the Earth's mass? The expansion of the universe poses a similar question. Galaxies fly apart, and the gravity of everything between them acts on the expansion. The **Friedmann equations** are the exact form of this in general relativity. The first says how fast the universe expands, given its density and curvature. The second says whether the expansion slows down or speeds up. The [FLRW metric](flrw-metric.md) left one function undetermined, the scale factor $a(t)$, and these equations determine it.

The analogy with the ball has a limit. In general relativity pressure gravitates as well as mass, and a substance with strongly negative pressure pushes the expansion to go faster. Something of the kind appears to dominate the universe today.

## The two equations

Let $\rho(t)$ be the total mass density (energy density divided by $c^2$, in $\mathrm{kg/m^3}$), $p(t)$ the pressure in $\mathrm{Pa}$, $k$ the curvature constant in $\mathrm{m^{-2}}$ and $G$ the gravitational constant. With the scale factor dimensionless, $a = 1$ today, and $H = \dot a/a$ the Hubble parameter in $\mathrm{s^{-1}}$,

$$
H^2 = \left(\frac{\dot a}{a}\right)^2 = \frac{8\pi G}{3}\,\rho - \frac{kc^2}{a^2},
\qquad\qquad
\frac{\ddot a}{a} = -\frac{4\pi G}{3}\left(\rho + \frac{3p}{c^2}\right).
$$

The first is often called *the* Friedmann equation, the second the **acceleration equation**. They assume that general relativity holds and that the universe is exactly homogeneous and isotropic, filled with a fluid at rest in comoving coordinates.

A **cosmological constant** $\Lambda$ (in $\mathrm{m^{-2}}$) adds $\Lambda c^2/3$ to the right-hand side of both. It can be absorbed as a component with constant density and negative pressure,

$$
\rho_\Lambda = \frac{\Lambda c^2}{8\pi G},\qquad p_\Lambda = -\rho_\Lambda c^2,
$$

and this page counts it inside $\rho$ and $p$.

## Where they come from

**From general relativity.** Einstein's equations set a measure of spacetime curvature equal to $8\pi G/c^4$ times the energy and momentum content. For the FLRW metric the time-time component of that curvature is $3(\dot a^2 + kc^2)/a^2$, and it must equal $8\pi G\rho$. This is the first equation. The calculation needs the machinery of [curvature](../../geometry/differential-geometry/curvature.md). The following argument gives the same equation with Newtonian tools and shows what each term means.

**A Newtonian derivation.** This argument for pressureless matter goes back to McCrea and Milne (1934). Take a ball of comoving radius $\chi$ in a uniform medium, small enough for Newtonian gravity to apply, and ignore the uniform matter outside it (a step that only general relativity really justifies). Its radius is $r = a\chi$, and for matter without pressure its mass $M = \frac43\pi r^3\rho$ is constant. By the [shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md) a galaxy at the edge feels only this mass, so its energy per unit mass is conserved:

$$
\frac12\dot r^2 - \frac{GM}{r} = \varepsilon .
$$

Insert $\dot r = \dot a\chi$ and $M$:

$$
\frac12\dot a^2\chi^2 - \frac{4\pi G}{3}\,\rho\,a^2\chi^2 = \varepsilon .
$$

Dividing by $\frac12a^2\chi^2$ gives

$$
\left(\frac{\dot a}{a}\right)^2 = \frac{8\pi G}{3}\,\rho + \frac{2\varepsilon}{\chi^2a^2} .
$$

This is the first Friedmann equation with $2\varepsilon/\chi^2 = -kc^2$. A bound ball ($\varepsilon < 0$) corresponds to $k > 0$, and one with more than escape speed to $k < 0$. Newtonian theory cannot tell us two things, which only general relativity supplies: that this energy constant is the *curvature of space*, and that $\rho$ includes every form of energy, with pressure entering as below.

**Energy conservation.** In a homogeneous universe no heat flows from place to place. The [first law](../../thermodynamics/first-law/first-law-of-thermodynamics.md) for a comoving volume $V \propto a^3$ therefore reads $\dd(\rho c^2a^3) = -p\,\dd(a^3)$. Expanding, $\dot\rho c^2a^3 + 3\rho c^2a^2\dot a = -3pa^2\dot a$, or

$$
\dot\rho = -3H\left(\rho + \frac{p}{c^2}\right).
$$

**The acceleration equation.** Write the first equation as $\dot a^2 = \frac{8\pi G}{3}\rho a^2 - kc^2$ and differentiate:

$$
2\dot a\ddot a = \frac{8\pi G}{3}\left(\dot\rho a^2 + 2\rho a\dot a\right)
= \frac{8\pi G}{3}\,a\dot a\left[-3\left(\rho + \frac{p}{c^2}\right) + 2\rho\right].
$$

The bracket is $-(\rho + 3p/c^2)$. Dividing by $2a\dot a$, for $\dot a \ne 0$, gives the second equation. The three equations are thus not independent: any two of them, one being the first Friedmann equation, imply the third.

## Solutions for simple contents

Describe a component by its **equation of state** $p = w\rho c^2$ with constant $w$. Energy conservation, for a component that exchanges no energy with others, becomes $\dd\rho/\rho = -3(1 + w)\,\dd a/a$, so

$$
\rho \propto a^{-3(1 + w)} .
$$

- **Matter**, $w = 0$: $\rho \propto a^{-3}$. The same mass fills a larger volume.
- **Radiation**, $w = \frac13$: $\rho \propto a^{-4}$. The extra factor is the redshift of each photon's energy.
- **Vacuum energy** or $\Lambda$, $w = -1$: $\rho$ is constant.

With a single component and $k = 0$, the first equation reads $\dot a \propto a^{1 - 3(1+w)/2}$. Separating variables, $a^{3(1+w)/2 - 1}\,\dd a \propto \dd t$, and for $w > -1$ integration from $a = 0$ at $t = 0$ gives

$$
a \propto t^{\,2/[3(1 + w)]}, \qquad H = \frac{2}{3(1 + w)\,t} .
$$

So $a \propto t^{2/3}$ for matter and $a \propto t^{1/2}$ for radiation. For $w = -1$, $H$ is constant and $a \propto e^{Ht}$.

Since the densities fall at different rates, each component has its turn, as the left panel shows: radiation first, then matter, then the vacuum.

![(a) Density of radiation, matter and vacuum energy against the scale factor, on logarithmic scales. The dotted vertical lines mark where matter overtakes radiation, near a = 0.0003, and where vacuum energy overtakes matter, near a = 0.77. (b) Scale factor against time for three contents with the same expansion rate today (black dot). Matter alone decelerates and gives the youngest universe, an empty universe expands at constant rate, and matter with vacuum energy decelerates first and accelerates later.](../../../figures/cosmology/homogeneous-universe/densities-and-expansion-histories.svg)

## Critical density and density parameters

For a given $H$ there is one density for which space is flat. Setting $k = 0$,

$$
\rho_c = \frac{3H^2}{8\pi G} .
$$

Let $H_0$ and $\rho_{c0}$ be the values today, and define the **density parameters** $\Omega_i = \rho_{i0}/\rho_{c0}$ for matter ($m$), radiation ($r$) and vacuum ($\Lambda$), with $\Omega_K = -kc^2/H_0^2$. Scaling each density from its present value, the first equation becomes

$$
H^2 = H_0^2\left(\frac{\Omega_r}{a^4} + \frac{\Omega_m}{a^3} + \frac{\Omega_K}{a^2} + \Omega_\Lambda\right),
\qquad \Omega_r + \Omega_m + \Omega_K + \Omega_\Lambda = 1,
$$

where the sum rule is the same equation evaluated today. A density above critical means $k > 0$, a density below it $k < 0$.

The examples below use the rounded values $H_0 = 70\unit{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_m = 0.31$, $\Omega_r = 8.5\times10^{-5}$, $\Omega_K = 0$ and $\Omega_\Lambda = 0.69$, close to those measured. The radiation is the microwave background plus relic neutrinos, counted as massless. Its density is fixed by the temperature $2.7255\unit K$, so $\Omega_r$ depends on the assumed $H_0$ as $1/H_0^2$: for $H_0 = 67.7\unit{km\,s^{-1}\,Mpc^{-1}}$ it is $9.1\times10^{-5}$. How the parameters are measured, and how uncertain $H_0$ is, belongs to *cosmological parameters*.

## Worked examples

**The critical density.** $H_0 = 7\times10^4\unit{m/s}/3.086\times10^{22}\unit{m} = 2.27\times10^{-18}\unit{s^{-1}}$, so

$$
\rho_{c0} = \frac{3\times(2.27\times10^{-18})^2}{8\pi\times6.674\times10^{-11}} = 9.2\times10^{-27}\unit{kg/m^3},
$$

the mass of about $5.5$ protons per cubic metre. Matter of all kinds accounts for $2.9\times10^{-27}\unit{kg/m^3}$ of it.

**The changes of regime.** Matter and radiation were equal at $a = \Omega_r/\Omega_m = 2.7\times10^{-4}$, a redshift of about $3600$. With $H_0 = 67.7\unit{km\,s^{-1}\,Mpc^{-1}}$, and so $\Omega_r = 9.1\times10^{-5}$, it would be the often quoted $3400$. Vacuum and matter were equal at $a = (\Omega_m/\Omega_\Lambda)^{1/3} = 0.766$. The acceleration began earlier than that. With $p = -\rho_\Lambda c^2$, $\rho + 3p/c^2 = \rho_m - 2\rho_\Lambda$, which changes sign at $a = (\Omega_m/2\Omega_\Lambda)^{1/3} = 0.608$, a redshift of $0.645$, about $6$ billion years ago.

**The age of the universe.** Neglect radiation and set $y = a^{3/2}$. Then $\dot y = \frac32a^{1/2}\dot a = \frac32H_0\sqrt{\Omega_m + \Omega_\Lambda y^2}$, and integrating from $y = 0$ to $y = 1$,

$$
t_0 = \frac{2}{3H_0\sqrt{\Omega_\Lambda}}\,\operatorname{arsinh}\sqrt{\frac{\Omega_\Lambda}{\Omega_m}} .
$$

With $1/H_0 = 13.97$ billion years, $t_0 = 0.955/H_0 = 13.3$ billion years. The result scales as $1/H_0$, and $H_0 = 67.7\unit{km\,s^{-1}\,Mpc^{-1}}$ gives $13.8$. Matter alone would give $2/(3H_0) = 9.3$ billion years, less than the estimated ages of the oldest stars. This was one of the arguments for a vacuum component.

## Checks

- **Dimensions.** $G\rho$ is $\mathrm{(m^3\,kg^{-1}\,s^{-2})(kg\,m^{-3}) = s^{-2}}$, as are $H^2$ and $kc^2$. $p/c^2$ is a mass density.
- **Empty universe.** For $\rho = p = 0$, $\ddot a = 0$ and $a \propto t$ with $k < 0$: free expansion.
- **Limit of no matter.** As $\Omega_m \to 0$ in a flat universe the age grows without limit, as it must for $a \propto e^{Ht}$, which never reaches zero.
- **Newtonian limit.** For $p \ll \rho c^2$ the acceleration equation is $\ddot r = -GM/r^2$ for the ball above.

## Common mistakes

- **Expecting pressure to push the expansion.** A uniform pressure has no gradient and exerts no net force. Its only effect is gravitational, and positive pressure *slows* the expansion.
- **Thinking "closed" means "will recollapse".** That holds for matter alone. With vacuum energy a closed universe can expand for ever.
- **Taking $\ddot a > 0$ to mean that $H$ increases.** Today $\ddot a > 0$ while $H$ is still falling, towards $H_0\sqrt{\Omega_\Lambda} = 0.83\,H_0$.
- **Using a single power law across regimes.** $a \propto t^{2/3}$ is good only while matter dominates.
- **Applying the equations to a galaxy or a cluster.** They describe the average universe, not bound objects.

## Connections

The equations supply the dynamics of the [FLRW metric](flrw-metric.md). Alexander Friedmann found them in 1922, and the case of negative curvature in 1924. The function $H(a)$ is what *cosmological distances* integrates, and *cosmological parameters* discusses the $\Omega_i$. The radiation era sets the clock of [early universe thermodynamics](../thermal-history/early-universe-thermodynamics.md), and the instability of flatness, hidden in the $1/a^2$ term, is one of the [horizon and flatness problems](../inflation/horizon-and-flatness-problems.md). The condition $p < -\rho c^2/3$ for acceleration is the starting point of *inflationary expansion*.
