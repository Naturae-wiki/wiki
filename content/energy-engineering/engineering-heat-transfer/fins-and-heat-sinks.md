---
id: energy-engineering/engineering-heat-transfer/fins-and-heat-sinks
title: "Fins and heat sinks"
summary: "Extended surfaces that add area: temperature along a fin, fin efficiency, and cooling an electronic chip."
prerequisites: [energy-engineering/engineering-heat-transfer/thermal-resistance-networks, differential-equations/ordinary-differential-equations/second-order-linear-odes]
tags: [heat-transfer, fins, heat-sink, electronics-cooling]
aliases: [alette di raffreddamento, superfici alettate, dissipatore di calore]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Fin (extended surface)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fin_(extended_surface)"
    license: CC-BY-SA-4.0
    note: "Checked in the text: possible tip conditions, fin efficiency below one, overall efficiency for an array. The equations were not visible and are derived on this page."
---

Air is poor at taking heat from a surface. If the flow cannot be made faster, the remaining choice is to offer it more surface. A **fin** is a thin piece of metal that sticks out of a hot body into the fluid. Heat runs along the metal and leaks out through its sides. There is a catch: heat needs a temperature drop to travel along the fin, so the far end is cooler than the base and works less well. Designing a fin means balancing the area gained against the temperature lost along the way.

In the language of [thermal resistance networks](thermal-resistance-networks.md), a film has resistance $1/(hA)$, and fins lower it by raising $A$. They pay off where this film is the largest resistance in the chain, which is typical of gases.

## The fin equation

Take a straight fin of length $L$, constant cross-section $A_c$ (in $\mathrm{m^2}$) and perimeter $p$ (in $\mathrm{m}$), made of a metal of conductivity $k$ in $\mathrm{W/(m\,K)}$. Its base, at $x = 0$, is held at $T_b$. The fluid is at $T_\infty$ and the heat transfer coefficient is $h$, in $\mathrm{W/(m^2\,K)}$. We assume a steady state, constant $k$ and $h$, and a temperature that depends on $x$ alone.

The heat flowing along the fin at $x$ is $P(x) = -kA_c\,\dd T/\dd x$. Between $x$ and $x + \dd x$ the side surface is $p\,\dd x$, and it loses $hp\,(T - T_\infty)\,\dd x$ to the fluid. Energy conservation says that what enters the slice either leaves at the other end or through the sides:

$$
P(x) = P(x + \dd x) + hp\,(T - T_\infty)\,\dd x
\quad\Longrightarrow\quad
\frac{\dd P}{\dd x} = -hp\,(T - T_\infty) .
$$

Insert $P(x)$ and write the excess temperature as $\theta = T - T_\infty$:

$$
\frac{\dd^2\theta}{\dd x^2} = m^2\theta, \qquad m = \sqrt{\frac{hp}{kA_c}} .
$$

This is a [second-order linear equation](../../differential-equations/ordinary-differential-equations/second-order-linear-odes.md) with solutions $e^{mx}$ and $e^{-mx}$. The length $1/m$ is the natural scale of the problem: how far heat travels along the metal before much of it has leaked away. For a flat fin of thickness $t$ much smaller than its width $w$, $p \approx 2w$ and $A_c = wt$, so $m = \sqrt{2h/(kt)}$.

## Temperature and heat flow

Two boundary conditions fix the solution. At the base $\theta(0) = \theta_b = T_b - T_\infty$. At the tip the simplest assumption is that no heat leaves, so $\dd\theta/\dd x = 0$ at $x = L$. A combination that satisfies the tip condition automatically is $\theta = C\cosh m(L - x)$, because its slope is $-Cm\sinh m(L - x)$, which vanishes at $x = L$. The base condition gives $C = \theta_b/\cosh mL$, so

$$
\frac{\theta(x)}{\theta_b} = \frac{\cosh m(L - x)}{\cosh mL} .
$$

All the heat shed by the fin enters through its base:

$$
P_f = -kA_c\left.\frac{\dd\theta}{\dd x}\right|_{x=0} = kA_c\,m\,\theta_b\tanh mL = \sqrt{hpkA_c}\;\theta_b\tanh mL .
$$

A real tip does lose some heat. For a thin flat fin this is well approximated by keeping the formula and replacing $L$ by the **corrected length** $L_c = L + t/2$, which adds to the sides an area $2w\cdot t/2 = wt$, equal to that of the tip.

![Left: excess temperature along a fin with an insulated tip, for three values of mL. A short fin stays almost as hot as its base, a long one is nearly at the fluid temperature at its end. Right: fin efficiency (solid) and heat flow as a fraction of that of an infinitely long fin (dashed). The dot marks the fin of the worked example.](../../../figures/energy-engineering/engineering-heat-transfer/fin-temperature-and-efficiency.svg)

## Fin efficiency and arrays

The best conceivable fin would be at $T_b$ everywhere and would shed $hA_f\theta_b$, where $A_f = pL_c$ is its surface. The **fin efficiency** compares the real heat flow with this ideal one:

$$
\eta_f = \frac{P_f}{hA_f\theta_b} = \frac{\sqrt{hpkA_c}\,\tanh mL_c}{hpL_c} = \frac{\tanh mL_c}{mL_c} ,
$$

because $\sqrt{hpkA_c}/(hp) = \sqrt{kA_c/(hp)} = 1/m$. It is $0.92$ at $mL_c = 0.5$, $0.76$ at $1$ and $0.48$ at $2$.

A high efficiency is not the goal in itself: a fin of zero length has $\eta_f = 1$ and is useless. The heat flow grows as $\tanh mL_c$, which reaches $96\%$ of its limit at $mL_c = 2$. Beyond that, extra length adds weight and cost and almost no cooling.

A heat sink has $N$ fins on a base. Let $A_b$ be the base area left bare between them and $A_t = NA_f + A_b$ the total. The bare part works at full temperature, so $P = h\,(N\eta_fA_f + A_b)\,\theta_b$. With the **overall surface efficiency** $\eta_o$ this becomes a single resistance:

$$
R_\text{sink} = \frac{\theta_b}{P} = \frac{1}{\eta_ohA_t}, \qquad \eta_o = 1 - \frac{NA_f}{A_t}\,(1 - \eta_f) .
$$

## Worked example: cooling a chip

A chip dissipates $60\unit{W}$ into air at $35^\circ\mathrm{C}$. Its aluminium heat sink, with $k = 200\unit{W/(m\,K)}$, has a base $60\unit{mm}\times60\unit{mm}$ and $5\unit{mm}$ thick, with $N = 12$ flat fins of $t = 1.5\unit{mm}$, $L = 30\unit{mm}$ and $w = 60\unit{mm}$. A fan gives $h = 40\unit{W/(m^2\,K)}$.

**One fin.** $m = \sqrt{2\cdot40/(200\cdot0.0015)} = 16.3\unit{m^{-1}}$, so $1/m = 61\unit{mm}$, about twice the fin length. With $L_c = 30.75\unit{mm}$, $mL_c = 0.502$ and $\eta_f = \tanh(0.502)/0.502 = 0.924$.

**The array.** $A_f = 2\cdot0.060\cdot0.03075 = 3.69\times10^{-3}\unit{m^2}$. The bare base is $A_b = 0.060^2 - 12\cdot0.060\cdot0.0015 = 2.52\times10^{-3}\unit{m^2}$, and $A_t = 0.0468\unit{m^2}$, which is $13$ times the footprint. Then $\eta_o = 0.928$ and

$$
R_\text{sink} = \frac{1}{0.928\cdot40\cdot0.0468} = 0.576\unit{K/W} .
$$

The same base without fins would have $1/(40\cdot0.0036) = 6.94\unit{K/W}$.

**The chain.** From the silicon to the air the resistances are in series. Suppose $0.30\unit{K/W}$ from junction to case (a data-sheet value) and $0.10\unit{K/W}$ for the thermal paste. The base adds $0.005/(200\cdot0.0036) = 0.007\unit{K/W}$ if heat enters it uniformly. The total is $0.983\unit{K/W}$, so the junction sits $60\cdot0.983 = 59\unit{K}$ above the air, at $94^\circ\mathrm{C}$. Whether this is acceptable depends on the limit in the data sheet.

Where should an engineer act next? Replacing aluminium with copper, $k = 400\unit{W/(m\,K)}$, raises $\eta_f$ to $0.960$ and lowers $R_\text{sink}$ only to $0.555\unit{K/W}$, a gain of about $1\unit{K}$. The fins were already efficient, so the air film is the bottleneck. Doubling the fin length to $60\unit{mm}$ lowers $\eta_f$ to $0.764$ but $R_\text{sink}$ to $0.360\unit{K/W}$, a gain of $13\unit{K}$, provided the fan keeps $h$ the same.

## Checks, limits and common mistakes

**Dimensions.** $hp/(kA_c)$ has units $\mathrm{[W/(m^2\,K)]\,m/([W/(m\,K)]\,m^2) = m^{-2}}$, so $mL$ is a pure number. **Short fin.** For $mL \ll 1$, $\tanh mL \approx mL$ and $P_f \approx hpL\,\theta_b$: the whole side area works at the base temperature. **Long fin.** For $mL \gg 1$, $P_f \to \sqrt{hpkA_c}\,\theta_b$, independent of length.

- **Is one dimension enough?** The temperature across the thickness is uniform if $ht/(2k) \ll 1$. Here it is $1.5\times10^{-4}$, so the assumption is excellent.
- **Fins where the film is not the bottleneck.** On the liquid side of a radiator $h$ is already large, and fins gain little there. This is why fins go on the air side.
- **Packing fins too close.** The formula suggests that more fins are always better, but $h$ is not independent of the gap. In narrow channels the air slows and warms up, and the cooling can get worse.
- **Judging a heat sink by $\eta_f$ alone.** What matters is $\eta_ohA_t$, as the longer fins above show.
- **Ignoring the joint.** Paste, contact and spreading of heat from a small chip into a wide base add resistances that no fin removes. Spreading was neglected above, so the real chip would run hotter.

The value of $h$ comes from [forced convection correlations](forced-convection-correlations.md). Finned surfaces return in [heat exchangers](heat-exchangers.md), where $\eta_o$ multiplies the area on the gas side.
