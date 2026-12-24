---
id: analytical-chemistry/electroanalytical-and-thermal-methods/voltammetry
title: "Voltammetry"
summary: "Current as a function of applied potential, diffusion-limited currents, and what the shape of a cyclic voltammogram reveals."
prerequisites: [physical-chemistry/electrochemistry/electrode-kinetics]
tags: [analytical-chemistry, electrochemistry, voltammetry, diffusion, cyclic-voltammetry]
aliases: [voltammetria, voltammetria ciclica, equazione di Randles-Sevcik]
references:
  - title: "Reversible Cyclic Voltammetry and Non-Unity Stoichiometry: The Ag/AgBr/Br– Redox Couple"
    author: "Haotian Chen, Yuqi Chen, Richard G. Compton"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC9850347/"
    license: "CC-BY-4.0"
    note: "Three-electrode cell, supporting electrolyte, triangular sweep, diffusion model, peak current growing with the square root of scan rate. Formulas not readable, computed here."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Change the potential of an electrode steadily and record the current. When the potential reaches the region where a dissolved substance can be oxidised or reduced, the current rises. Where it rises tells *what* may be reacting; how high it goes tells *how much* there is. **Voltammetry** is the family of methods based on such current-potential curves.

Surprisingly, the current does not keep rising. In a still solution it passes through a peak and falls, although the driving force goes on increasing. The electrode has used up the substance near its surface, and must wait for more to arrive by diffusion. The shape of a voltammogram is a competition between the potential, which speeds up the reaction, and diffusion, which feeds it.

## Three electrodes and an inert salt

The reaction of interest takes place at the **working electrode**, a small disc of platinum, gold or carbon. Its potential $E$ is measured against a **reference electrode** through which practically no current flows. The current passes instead between the working electrode and a third one, the **counter electrode**. An instrument called a *potentiostat* adjusts the voltage on the counter electrode so that $E$ follows the programme we choose. With two electrodes only, the current would pass through the reference and disturb it.

An excess of an inert salt, the **supporting electrolyte**, is added. It lowers the resistance of the solution, and it carries nearly all the current in the bulk. The substance under study then moves almost entirely by diffusion rather than by migration in the electric field. The solution is not stirred.

## The current when diffusion is the limit

Consider the oxidation $\mathrm{R\rightarrow O+e^-}$ of a dissolved substance R at concentration $c$, in $\mathrm{mol/m^3}$. As in [electrode kinetics](../../physical-chemistry/electrochemistry/electrode-kinetics.md), an oxidation current is positive. If $x$ is the distance from a flat electrode of area $A$, the current is the flux at the surface times the charge:

$$
I = FAD\left(\frac{\partial c_\mathrm R}{\partial x}\right)_{x=0}, \qquad \frac{\partial c_\mathrm R}{\partial t} = D\,\frac{\partial^2c_\mathrm R}{\partial x^2}
$$

where $D$ is the diffusion coefficient in $\mathrm{m^2/s}$. Suppose that at $t=0$ the potential jumps to a value so positive that R is consumed as soon as it arrives. Then $c_\mathrm R=0$ at $x=0$, $c_\mathrm R=c$ far away, and the solution is

$$
c_\mathrm R(x,t) = c\,\operatorname{erf}\!\left(\frac{x}{2\sqrt{Dt}}\right)
$$

with $\operatorname{erf}$ the error function. Its slope at the origin is $2/\sqrt\pi$, so the gradient at the surface is $c/\sqrt{\pi Dt}$ and

$$
I = FAc\,\sqrt{\frac{D}{\pi t}}
$$

This is the **Cottrell equation**. It has the form of the steady limiting current $FADc/\delta$ with a layer of thickness $\delta=\sqrt{\pi Dt}$ that keeps growing. For $D = 1.0\times10^{-9}\unit{m^2/s}$ the layer is $18\unit{\mu m}$ thick after $0.1\unit{s}$ and $56\unit{\mu m}$ after $1\unit{s}$. The current fades because the reactant comes from farther and farther away.

## Sweeping the potential

In **cyclic voltammetry** the potential moves at a constant *scan rate* $v$, in $\mathrm{V/s}$, up to a turning value and back:

$$
E = E_\text{start}+vt \quad\text{then}\quad E = E_\text{turn}-v(t-t_\text{turn})
$$

Suppose that electron transfer is so fast that the surface concentrations obey the Nernst equation at every moment. The process is then called **reversible**:

$$
\frac{c_\mathrm O(0,t)}{c_\mathrm R(0,t)} = e^{F(E-E^{\circ\prime})/RT}
$$

$E^{\circ\prime}$ is the *formal potential*, the standard potential corrected for the activity coefficients in the medium used. The curve can be read as a story.

1. Far below $E^{\circ\prime}$ hardly any R is oxidised, and only a small charging current flows.
2. Near $E^{\circ\prime}$ the Nernst equation demands less and less R at the surface. The gradient steepens and the current rises.
3. When R at the surface is almost exhausted, the gradient can no longer steepen at that end. Meanwhile the depleted layer thickens. The current passes a maximum, the **anodic peak**, and decays.
4. After the turn the O that accumulated near the electrode is still there. When the potential comes back near $E^{\circ\prime}$ it is reduced to R, which gives the **cathodic peak** of opposite sign.

![Left: calculated cyclic voltammogram of a reversible one-electron couple at 25 °C, current divided by the forward peak current against potential minus formal potential. The forward and return peaks lie about 29 mV above and below the formal potential. Arrows show the direction of the sweep. Right: forward peak current against the square root of the scan rate for a disc 3 mm wide: straight lines through the origin, twice as steep at 2 mmol/L as at 1 mmol/L.](../../../figures/analytical-chemistry/electroanalytical-and-thermal-methods/cyclic-voltammogram.svg)

## The peak current

The dependence on scan rate follows without solving the equations. The only time scale in the problem is the time taken to sweep one thermal voltage, $\tau = RT/(Fv)$. Put this into the Cottrell form and the peak current must be a pure number times $FAc\sqrt{D/\tau}$. The numerical solution gives the number $0.446$:

$$
I_p = 0.446\,FAc\,\sqrt{\frac{FvD}{RT}}
$$

This is the **Randles-Ševčík equation** for one electron. The peak is proportional to concentration, which makes it useful for analysis, and to $\sqrt v$. A faster sweep leaves less time for depletion, so the layer is thinner and the gradient steeper. A straight line of $I_p$ against $\sqrt v$ through the origin is the signature of a dissolved species controlled by diffusion. A species *attached* to the electrode gives a current proportional to $v$ itself, because a fixed charge is delivered in a time proportional to $1/v$.

**Worked example.** A disc of diameter $3.0\unit{mm}$ has $A=7.07\times10^{-6}\unit{m^2}$. With $c = 1.0\unit{mol/m^3}$ (that is $1.0\unit{mmol/L}$), $D=1.0\times10^{-9}\unit{m^2/s}$ and $v=0.10\unit{V/s}$:

- $\tau = 0.0257/0.10 = 0.257\unit{s}$, so $\sqrt{D/\tau} = 6.24\times10^{-5}\unit{m/s}$;
- $I_p = 0.446\times96485\times7.07\times10^{-6}\times1.0\times6.24\times10^{-5} = 1.9\times10^{-5}\unit{A} = 19\unit{\mu A}$.

Check: a steady layer of thickness $\delta = FADc/I_p = 36\unit{\mu m}$ would give the same current. This lies between the Cottrell thicknesses at $0.1$ and $1\unit{s}$, as it should. At $0.40\unit{V/s}$ the peak doubles to $38\unit{\mu A}$.

## Reading a cyclic voltammogram

For a reversible one-electron couple at $25\unit{°C}$, the calculated curve has three marks.

- **Position.** The forward peak lies about $28.5\unit{mV}$ beyond $E^{\circ\prime}$ and the return peak nearly as far on the other side. If O and R have similar diffusion coefficients, $E^{\circ\prime}$ is close to the mean of the two peak potentials.
- **Separation.** The distance between the peaks is $57$ to $59\unit{mV}$, slightly dependent on the turning potential and independent of $v$.
- **Heights.** The two peaks have equal heights, if the return peak is measured from the decaying continuation of the forward curve and not from the zero line.

Departures from this pattern carry information.

| Observation | Likely reading |
|---|---|
| Separation larger than $59\unit{mV}$ and growing with $v$ | Electron transfer is slow, or the solution resistance is not compensated |
| Return peak small or absent, but larger at high $v$ | The product reacts further; fast sweeps catch it before it does |
| Two pairs of peaks | Two successive electron transfers, or two substances |
| Symmetric peaks, height proportional to $v$, small separation | The active species is bound to the surface |

The second row shows how the method measures rates. If the return peak reappears when the sweep takes about $0.1\unit{s}$, the product lives for a time of that order.

"Reversible" here describes a rate relative to the scan. A couple can look reversible at $0.01\unit{V/s}$ and not at $100\unit{V/s}$.

## Other ways to reach low concentrations

Charging the double layer needs a current proportional to $v$, whereas the peak grows as $\sqrt v$. Faster sweeps therefore do not improve detection for ever. *Pulse* methods apply small steps and sample the current late, when the charging current has died away exponentially but the diffusion current, decaying only as $1/\sqrt t$, remains. In *stripping voltammetry* a metal is first collected on the electrode for minutes and then dissolved in a sweep of seconds.

A disc of a few micrometres behaves differently. Reactant converges on it from all sides, and the current becomes steady: $I = 4FDcr$ for a disc of radius $r$. With $r=5.0\unit{\mu m}$ and the values above it is $1.9\unit{nA}$. The slow sweep then gives an S-shaped wave with a plateau instead of a peak.

## Common mistakes and limits

- **Taking the peak potential as $E^{\circ\prime}$.** It lies beyond it even for a perfect couple.
- **Naming a substance from its potential alone.** Many substances react in the same region; the solvent, the electrolyte and the electrode also matter.
- **Omitting the reference.** A potential without the name of the reference electrode has no meaning.
- **Mixing units in the peak equation.** With metres, $c$ must be in $\mathrm{mol/m^3}$.
- **Leaving oxygen in the solution.** Dissolved $\mathrm{O_2}$ is reduced and adds its own current, so it is usually removed with an inert gas.
- **Sweeping too slowly.** After some tens of seconds natural convection stirs the liquid, and the diffusion model fails.

## Connections

The page adds diffusion to the interface described in [electrode kinetics](../../physical-chemistry/electrochemistry/electrode-kinetics.md): a slow couple follows the Butler-Volmer equation at the start of the wave and diffusion after it. *Potentiometry* measures a potential at zero current and is the complementary method. The same curves are used to study *batteries*, *corrosion* and the redox behaviour of coordination compounds.
