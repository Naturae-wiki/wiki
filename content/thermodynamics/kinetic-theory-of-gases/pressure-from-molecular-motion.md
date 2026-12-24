---
id: thermodynamics/kinetic-theory-of-gases/pressure-from-molecular-motion
title: "Pressure from molecular motion"
summary: "Derivation of p = (1/3) n m <v^2> from momentum transfer to the walls."
prerequisites: [thermodynamics/kinetic-theory-of-gases/molecular-model-of-an-ideal-gas, mechanics/newtonian-dynamics/impulse]
tags: [kinetic-theory, pressure, ideal-gas]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Pressure, volume, and temperature\": derivation of pressure from collisions with the walls."
aliases: [pressione e moto molecolare, interpretazione cinetica della pressione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A gas pushes steadily on its container, yet nothing in it stands still and nothing leans on the wall. What we call pressure is a hail of molecular impacts, each tiny and brief, arriving so often that they blur into a constant force. Heavy rain on a roof gives the right picture: single drops tap, but a downpour presses. This page turns the picture into a formula. It takes the [molecular model of an ideal gas](molecular-model-of-an-ideal-gas.md), finds the momentum delivered by one molecule, and adds up over all of them.

## The result

For a gas of $N$ molecules of mass $m$ in a volume $V$, with number density $n = N/V$,

$$
p = \frac13\,n\,m\,\langle v^2\rangle ,
$$

where $p$ is the pressure in pascals, $v$ is the speed of a molecule and $\langle v^2\rangle$ is the average of the *square* of the speed over all molecules, in $\mathrm{m^2/s^2}$. Since the mean translational kinetic energy of a molecule is $\langle\frac12mv^2\rangle$, the same statement reads

$$
p = \frac23\,n\left\langle\tfrac12mv^2\right\rangle ,
$$

so **the pressure is two thirds of the translational kinetic energy per unit volume**. Three things are averaged or counted here: how many molecules there are, how hard each one hits, and how often. The speed enters twice, once in the strength of a blow and once in the rate of blows, which is why it appears squared.

## Derivation: one molecule in a box

Take a cubic box of side $L$ and one molecule with velocity components $v_x$, $v_y$, $v_z$. Consider the right-hand wall, perpendicular to $x$.

**One impact.** In an elastic collision with a smooth, heavy wall the component $v_x$ changes sign and the others are unchanged. The momentum of the molecule along $x$ goes from $mv_x$ to $-mv_x$, a change of $-2mv_x$. By conservation of momentum the wall receives $+2mv_x$. This is the [impulse](../../mechanics/newtonian-dynamics/impulse.md) of the blow.

**Time between impacts.** To hit the same wall again the molecule must cross the box and come back, a distance $2L$ along $x$, at constant speed $|v_x|$. Bounces on the other four walls do not alter $v_x$. The interval is therefore $2L/|v_x|$.

**Average force.** Momentum delivered per unit time is force, so

$$
\bar F = \frac{2m|v_x|}{2L/|v_x|} = \frac{mv_x^2}{L} .
$$

![Left: a molecule in a box of width L is reflected by the right-hand wall; only the x component of its velocity changes sign, so the wall receives momentum 2mv_x. Right: the force on that wall is a series of brief pulses, one every 2L/v_x, each of area 2mv_x. The dashed line is the average force mv_x²/L, which has the same area underneath.](../../../figures/thermodynamics/kinetic-theory-of-gases/wall-impacts.svg)

The figure shows what the average means: the real force is zero most of the time and large during each blow, and $\bar F$ is the constant force with the same total impulse.

**All the molecules.** Add the forces of $N$ molecules and divide by the area $L^2$ of the wall. With $V = L^3$,

$$
p = \frac{1}{L^2}\sum_{i=1}^{N}\frac{mv_{x,i}^2}{L} = \frac{m}{V}\sum_{i=1}^{N}v_{x,i}^2 = \frac NV\,m\langle v_x^2\rangle .
$$

**All directions.** For each molecule $v^2 = v_x^2 + v_y^2 + v_z^2$, so $\langle v^2\rangle = \langle v_x^2\rangle + \langle v_y^2\rangle + \langle v_z^2\rangle$. In equilibrium no direction is special, the three averages are equal, and $\langle v_x^2\rangle = \frac13\langle v^2\rangle$. This gives the result above. The factor $\frac13$ is simply one over the number of dimensions.

## Any container, any collisions

The box argument follows each molecule across the whole container, as if molecules never met. A local version removes that restriction. Look at a small area $A$ of any wall, with the $x$ axis pointing into it. Of the molecules whose velocity component towards the wall is $v_x > 0$, with number density $n(v_x)$, those that strike $A$ during a short time $\Delta t$ are the ones in a slanted cylinder of volume $Av_x\Delta t$. Each delivers $2mv_x$, so

$$
p = \frac{1}{A\,\Delta t}\sum_{v_x>0} n(v_x)\,Av_x\Delta t\;2mv_x = 2m\sum_{v_x>0}n(v_x)\,v_x^2 .
$$

As many molecules move away from the wall as towards it, with the same speeds, so the sum over $v_x > 0$ is half the sum over all molecules, $\frac12n\langle v_x^2\rangle$. The result is $p = nm\langle v_x^2\rangle$ again, with no reference to the size or shape of the vessel. We may choose $\Delta t$ much shorter than the time between collisions, so collisions among the molecules do not matter either.

The same counting without the factor $2mv_x$ gives the number of impacts per unit area and time, $\frac12n\langle|v_x|\rangle$. Averaged over all directions $\langle|v_x|\rangle = \frac12\bar v$, where $\bar v$ is the mean speed, so the rate is $\frac14n\bar v$.

## Worked example: air in a ten-centimetre box

Take $L = 0.100\unit{m}$ and air at $p = 1.013\times10^5\unit{Pa}$ and $293\unit{K}$: $n = 2.50\times10^{25}\unit{m^{-3}}$, average molecular mass $m = 4.81\times10^{-26}\unit{kg}$, density $\rho = nm = 1.20\unit{kg/m^3}$.

**Speed.** Since $p = \frac13\rho\langle v^2\rangle$, the root-mean-square speed follows from two quantities that can be measured with a barometer and a balance:

$$
v_\text{rms} = \sqrt{\langle v^2\rangle} = \sqrt{\frac{3p}{\rho}} = \sqrt{\frac{3\times1.013\times10^5}{1.204}} \approx 502\unit{m/s} .
$$

**One molecule.** A typical component is $v_\text{rms}/\sqrt3 = 290\unit{m/s}$. Such a molecule, if undisturbed, hits a given wall $v_x/2L = 1450$ times per second, delivering $2mv_x = 2.8\times10^{-23}\unit{kg\,m/s}$ each time. Its average force is $4.05\times10^{-20}\unit{N}$.

**All of them.** The box holds $nL^3 = 2.50\times10^{22}$ molecules. Together they push with $2.50\times10^{22}\times4.05\times10^{-20} = 1.01\times10^3\unit{N}$, about the weight of a $100\unit{kg}$ mass, on each $0.0100\unit{m^2}$ wall. Dividing gives back $1.01\times10^5\unit{Pa}$.

**Why it feels steady.** With $\bar v = 463\unit{m/s}$ the impact rate is $\frac14n\bar v = 2.9\times10^{27}$ per square metre per second. Even in a microsecond this wall receives about $3\times10^{19}$ blows, so relative fluctuations are of order $10^{-10}$.

## Checks

- **Dimensions.** $nm\langle v^2\rangle$ has dimensions $[L^{-3}][M][L^2T^{-2}] = [ML^{-1}T^{-2}]$, those of pressure, and equally of energy per volume.
- **Boyle's law.** If compression at constant temperature leaves $\langle v^2\rangle$ unchanged, $p \propto 1/V$. Halving the volume doubles the density and with it the rate of impacts.
- **Sound.** Air transmits sound at $343\unit{m/s}$, somewhat below $v_\text{rms}$. The two should be comparable, because a pressure disturbance is passed on by the moving molecules.
- **Mixtures.** In an ideal mixture every species strikes the wall independently, so the contributions add: *Dalton's law* of partial pressures.

## Common mistakes and limits

- **Using the average velocity.** $\langle\vec v\rangle = 0$ for a gas at rest. Pressure involves $\langle v^2\rangle$, which is also larger than the square of the mean speed.
- **Forgetting the factor 2.** The molecule bounces back; it does not stop. A wall that absorbed every molecule would receive only half the momentum.
- **"Pressure needs collisions between molecules."** It does not. They keep the gas in equilibrium, but cancel out of the momentum balance.
- **"The wall must be smooth."** A rough wall may throw a given molecule in any direction. In equilibrium, however, molecules leave with the same distribution as they arrive, so the average transfer is unchanged.

The formula assumes that molecules do not attract each other; in a [real gas](../thermodynamic-phase-transitions/real-gases.md) attraction and molecular size both change the pressure. It also uses momentum $mv$, which holds only for speeds far below that of light. For a gas of photons the same counting gives one third, not two thirds, of the energy density.

## Connections

The formula contains no temperature. Comparing it with the [ideal gas law](../temperature-and-heat/ideal-gas-law.md), $pV = Nk_\text{B}T$, supplies one: that is the subject of [temperature and molecular kinetic energy](temperature-and-molecular-kinetic-energy.md). How the individual speeds are spread around $v_\text{rms}$ is described by the [distribution of molecular speeds](distribution-of-molecular-speeds.md).
