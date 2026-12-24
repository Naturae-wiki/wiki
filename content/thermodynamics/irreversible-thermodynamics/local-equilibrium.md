---
id: thermodynamics/irreversible-thermodynamics/local-equilibrium
title: "Local equilibrium"
summary: "The assumption that thermodynamic variables are defined locally in a system out of equilibrium."
prerequisites: [thermodynamics/second-law/entropy]
tags: [thermodynamics, non-equilibrium, continuum]
aliases: [equilibrio locale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Hold one end of a metal rod in a flame and the other in ice water. What is the temperature of the rod? The rod as a whole has none: it is not in equilibrium, and temperature is a property of equilibrium states. Yet a small thermometer placed anywhere along it gives a perfectly sensible reading. The way out of the puzzle is **local equilibrium**: the rod is far from uniform, but each small piece of it is, to an excellent approximation, in equilibrium with itself. Picture a photograph made of pixels. Each pixel has one definite colour, though the picture has many. This assumption is what allows thermodynamics, a theory of states at rest, to describe heat and matter on the move.

## The hypothesis

Divide the system in thought into small **cells**. Local equilibrium means that each cell has its own temperature $T$ (in $\mathrm{K}$), pressure $p$ (in $\mathrm{Pa}$) and composition, and that these are related to its energy and entropy *by the same equations as in a uniform body at equilibrium*. In particular the [fundamental thermodynamic relation](../thermodynamic-potentials/fundamental-thermodynamic-relation.md) holds in each cell. Per unit mass,

$$
T\,\dd s = \dd u + p\,\dd v - \sum_i\mu_i\,\dd c_i ,
$$

where $s$ is the entropy in $\mathrm{J/(kg\,K)}$, $u$ the internal energy in $\mathrm{J/kg}$, $v$ the volume in $\mathrm{m^3/kg}$, $c_i$ the mass fraction of species $i$ and $\mu_i$ its [chemical potential](../open-and-chemical-systems/chemical-potential.md), here in $\mathrm{J/kg}$. The motion of the cell as a whole is not counted: $u$ is the energy seen by an observer moving with it.

The variables then become **fields**, $T(\vec r, t)$, $p(\vec r, t)$, $\mu_i(\vec r, t)$, functions of position and time. The total entropy is the sum over the cells, an integral over the volume. Notice what is *not* assumed: neighbouring cells need not be in equilibrium with each other. Their temperatures differ, and heat flows between them.

## How big is a cell?

A cell must satisfy two demands that pull in opposite directions.

**It must hold many molecules.** Thermodynamic quantities fluctuate, and in a cell with $N$ molecules the relative size of the fluctuations is about $1/\sqrt N$. In a gas with $n$ molecules per cubic metre, a cube of side $a$ has $N = na^3$.

**It must be nearly uniform.** Across the cell the temperature changes by about $a\,|\nabla T|$. This must be small compared with $T$.

The first error falls as $a^{-3/2}$, the second grows as $a$. Local equilibrium is a useful idea if there is a comfortable window between them.

![Errors made by treating a cell of side a as a uniform body in equilibrium, for air at 300 K and 1 atm with a gradient of 1000 K/m. Fluctuations (solid) fall as the cell grows, the change of temperature across it (dashed) rises. In the shaded window, from about 0.3 µm to 0.3 mm, both are below one part in a thousand. The dotted vertical line marks the mean free path.](../../../figures/thermodynamics/irreversible-thermodynamics/local-equilibrium-window.svg)

**Worked example.** Take air at $300\unit{K}$ and $1.013\times10^5\unit{Pa}$, with a gradient of $1000\unit{K/m}$, or $10\unit{K}$ per centimetre. The [ideal gas law](../temperature-and-heat/ideal-gas-law.md) gives $n = p/(k_\text{B}T) = 2.45\times10^{25}\unit{m^{-3}}$.

- A cell of side $1\unit{\mu m}$ holds $2.4\times10^7$ molecules. Fluctuations are about $2\times10^{-4}$, and $T$ varies across the cell by $10^{-3}\unit{K}$, a fraction $3\times10^{-6}$.
- Fluctuations stay below $10^{-3}$ if $N > 10^6$, that is $a > 0.34\unit{\mu m}$.
- The spread of $T$ stays below $10^{-3}$ if $a < 10^{-3}\times300/1000 = 0.3\unit{mm}$.

The window, shaded in the figure, spans almost three powers of ten. Any cell inside it will do, and results do not depend on the choice.

## What keeps a cell in equilibrium

Being small is not enough. Something must actively *restore* equilibrium inside the cell while the flow of heat disturbs it. In a gas that is the work of collisions. They act over the [mean free path](../kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md) $\lambda$, about $68\unit{nm}$ in this air, and over the time between collisions, $\tau = \lambda/\bar v = 68\times10^{-9}/468 = 0.15\unit{ns}$, with $\bar v$ the mean speed. So two more conditions are needed:

$$
\frac{\lambda\,|\nabla T|}{T} \ll 1, \qquad \tau \ll t_\text{macro} ,
$$

where $t_\text{macro}$ is the time over which the fields change. In the example the first ratio is $2\times10^{-7}$. Even with a ferocious gradient of $1000\unit{K}$ per *millimetre* the temperature changes by only $0.07\unit{K}$ over a mean free path, and the ratio is $2\times10^{-4}$.

## How small is the error?

A simple model shows it. Let $f$ be the number of molecules per unit volume and velocity, and $f_0$ the Maxwell distribution with the local $T$ and $n$. Suppose that collisions pull $f$ towards $f_0$ in a time $\tau$. In a steady state with $T$ varying along $x$, the drift of molecules, moving at $v_x$, balances collisions:

$$
v_x\frac{\partial f}{\partial x} = -\frac{f - f_0}{\tau} \quad\Rightarrow\quad f \approx f_0 - \tau v_x\frac{\partial f_0}{\partial x} .
$$

At uniform pressure $n \propto 1/T$, so $f_0 \propto T^{-5/2}e^{-mv^2/(2k_\text{B}T)}$, with $m$ the molecular mass. Differentiating the logarithm of $f_0$,

$$
\frac{f - f_0}{f_0} = -\tau v_x\left(\frac{mv^2}{2k_\text{B}T} - \frac52\right)\frac1T\frac{\dd T}{\dd x} .
$$

Since $\tau v_x$ is of the order of $\lambda$, the relative correction is of the order of $\lambda|\nabla T|/T$, the ratio found above. Two lessons follow.

1. The correction is odd in $v_x$: more energy is carried one way than the other. This tiny lopsidedness *is* the heat flux. Local equilibrium does not mean that nothing flows.
2. Being odd, it does not change the density or the energy. And since $f_0$ has the *greatest* entropy for given density and energy, a first-order change of $f$ lowers the entropy only at second order. In this model the deficit per molecule is about $3\times10^{-14}k_\text{B}$ for $1000\unit{K/m}$. Using the equilibrium formula for $s$ is far more accurate than one might fear.

## Where it fails

- **Shock waves.** A strong shock is only a few mean free paths thick, so the first condition fails inside it. It holds again on both sides.
- **Rarefied gases.** At an altitude of $100\unit{km}$ the mean free path is about $14\unit{cm}$, some two million times its value at the ground. For a body of that size the air is no longer a continuous fluid.
- **Very small devices.** In an electrically insulating crystal heat is carried by lattice vibrations that can travel $100\unit{nm}$ or more without scattering. In a thinner layer they cross *ballistically*, and a local temperature loses its meaning.
- **Very fast events.** Just after an ultrashort laser pulse the electrons of a metal are much hotter than its lattice. Each group may be described by its own temperature, but one $T$ is not enough.

**Limiting case.** If $\nabla T \to 0$ the correction vanishes, all cells agree, and ordinary equilibrium thermodynamics returns.

## Common mistakes

- **Confusing local equilibrium with a steady state.** In a steady state the fields do not change in time. Local equilibrium is about the relation between $u$, $s$ and $T$ inside a cell. Either can hold without the other.
- **Thinking of the cells as real boxes.** They have no walls, and energy and matter pass through freely.
- **Asking for small temperature differences.** The ends of the rod may differ by hundreds of kelvins. What must be small is the change over a mean free path.
- **Assuming that a cell can be as small as we like.** Below some size it holds too few molecules to have a temperature worth the name.

## Connections

The page builds on [entropy](../second-law/entropy.md). Its first use is the local balance of entropy, which separates what flows in from what is created on the spot: [entropy production](entropy-production.md). From there come the linear laws of transport in [fluxes and forces](fluxes-and-forces.md). Whenever the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) is written for a field $T(\vec r, t)$, local equilibrium has been assumed without saying so.
