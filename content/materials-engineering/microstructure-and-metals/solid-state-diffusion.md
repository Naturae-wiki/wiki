---
id: materials-engineering/microstructure-and-metals/solid-state-diffusion
title: "Diffusion in solids"
summary: "Fick's laws, vacancy and interstitial diffusion, the Arrhenius coefficient, and the depth of a carburised layer."
prerequisites: [condensed-matter-physics/crystal-structure/crystal-defects, differential-equations/partial-differential-equations/heat-equation]
tags: [diffusion, fick-laws, arrhenius, carburising, steel]
aliases: [diffusione allo stato solido, leggi di Fick, cementazione carburante]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Fick's laws of diffusion"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fick%27s_laws_of_diffusion
    license: CC-BY-SA-4.0
    note: "Checked: flux proportional to the concentration gradient, same form as the heat equation, erfc solution at constant surface concentration. Not a source for the values in iron."
---

A gear needs a hard surface that resists wear and a tough core that does not crack. One way to get both is to heat a low-carbon steel gear for some hours in a gas that supplies carbon. The steel stays solid, yet carbon enters it and moves inwards. This is **solid-state diffusion**: atoms in a crystal vibrate about their sites and now and then jump to a neighbouring one. Each jump is random. There is a net flow simply because more atoms start from the side where there are more of them. Raising the temperature makes jumps far more frequent, so heat is the control knob for most processes that change the structure of a solid metal.

## How atoms move through a crystal

An atom can jump only if it has somewhere to go, and there are two common ways.

- **Interstitial diffusion.** Small atoms such as carbon, nitrogen and hydrogen sit in the gaps between the iron atoms. Most neighbouring gaps are empty, so the atom needs only enough energy to squeeze through.
- **Vacancy diffusion.** An atom on a normal lattice site, such as iron itself or nickel dissolved in iron, usually moves by jumping into a neighbouring vacancy, one of the [crystal defects](../../condensed-matter-physics/crystal-structure/crystal-defects.md) present in thermal equilibrium. It needs a vacancy next to it and also the energy to jump. Both requirements are rare, which is why this route is much slower.

## Fick's laws

Let $c(x,t)$ be the concentration of the diffusing species, in $\mathrm{kg/m^3}$ (or atoms per cubic metre), and $J$ the **flux**, the amount crossing unit area per unit time, in $\mathrm{kg/(m^2\,s)}$. To relate them, count jumps between two neighbouring atomic planes a distance $a$ apart. Take a simple cubic arrangement of sites, in which an atom makes $\Gamma$ jumps per second, equally likely in all six directions. A plane at $x$ holds $a\,c(x)$ per unit area, and one sixth of its jumps go forwards. The plane at $x + a$ sends one sixth of its jumps back. The net flux is

$$
J = \frac{\Gamma}{6}\,a\,\bigl[c(x) - c(x+a)\bigr] \approx -\frac{\Gamma a^2}{6}\,\frac{\partial c}{\partial x} ,
$$

when $c$ changes little over one spacing. This is **Fick's first law**:

$$
J = -D\,\frac{\partial c}{\partial x}, \qquad D = \frac{\Gamma a^2}{6} .
$$

The **diffusion coefficient** $D$ is in $\mathrm{m^2/s}$. The minus sign says that the flow goes down the gradient.

Now consider a slab between $x$ and $x + \dd x$. Matter is conserved, so what accumulates is what enters minus what leaves: $\dfrac{\partial c}{\partial t}\,\dd x = J(x) - J(x + \dd x) = -\dfrac{\partial J}{\partial x}\,\dd x$. Insert the first law and take $D$ constant to obtain **Fick's second law**,

$$
\frac{\partial c}{\partial t} = D\,\frac{\partial^2 c}{\partial x^2} ,
$$

which is the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) with $D$ in place of the thermal diffusivity.

## Temperature: the Arrhenius coefficient

An interstitial atom attempts a jump at each vibration, and the fraction of attempts with enough energy to pass the barrier follows a Boltzmann factor. The coefficient therefore has the form of the [Arrhenius equation](../../physical-chemistry/chemical-kinetics/arrhenius-equation.md):

$$
D = D_0\,e^{-Q/(RT)} ,
$$

with $D_0$ in $\mathrm{m^2/s}$, activation energy $Q$ in $\mathrm{J/mol}$, $R = 8.314\unit{J/(mol\,K)}$ and $T$ in kelvin. For interstitials $Q$ is the energy of the jump. For vacancy diffusion $\Gamma$ also contains the fraction of neighbouring sites that are vacant, itself a Boltzmann factor. The two exponentials multiply, so the energies add: $Q$ is the energy to form a vacancy plus the energy to move the atom.

Typical textbook values for iron are below. Published values differ somewhat from one source to another.

| Diffusing species | $D_0$ ($\mathrm{m^2/s}$) | $Q$ ($\mathrm{kJ/mol}$) | $D$ at $912^\circ\mathrm{C}$ ($\mathrm{m^2/s}$) |
|---|---|---|---|
| C in ferrite (bcc) | $6.2\times10^{-7}$ | $80$ | $1.8\times10^{-10}$ |
| C in austenite (fcc) | $2.3\times10^{-5}$ | $148$ | $6.9\times10^{-12}$ |
| Fe in austenite (fcc) | $5.0\times10^{-5}$ | $284$ | $1.5\times10^{-17}$ |

At $912^\circ\mathrm{C}$, where pure iron changes structure, carbon moves about $27$ times faster in the more open bcc lattice than in the close-packed fcc one. In a plot of $\log D$ against $1/T$ each row is a straight line whose slope is proportional to $-Q$.

![Left: carbon content against depth in a 0.20 % carbon steel held at 950 °C with its surface at 1.0 %, after 2, 9.6 and 38 hours. The dots show where the content is 0.40 %: four times the time gives twice the depth. Right: diffusion coefficients in iron on a logarithmic scale against 1000/T. The steeper the line, the larger the activation energy.](../../../figures/materials-engineering/microstructure-and-metals/carburising-profile-and-arrhenius.svg)

## The depth of a carburised layer

**Carburising** holds the surface of a steel part at a fixed carbon concentration $c_s$ while the interior starts at $c_0$. If the part is thick compared with the layer, treat it as filling $x > 0$. The problem contains no length of its own, and the only length that can be built from $D$ and $t$ is $\sqrt{Dt}$. So try a solution that depends on the single variable $\eta = x/(2\sqrt{Dt})$, writing $c = f(\eta)$. Then

$$
\frac{\partial c}{\partial t} = -\frac{\eta}{2t}\,f'(\eta), \qquad
\frac{\partial^2 c}{\partial x^2} = \frac{1}{4Dt}\,f''(\eta) ,
$$

and Fick's second law reduces to $f'' = -2\eta f'$. Integrating once gives $f' = A\,e^{-\eta^2}$. Integrating again from the surface, where $f(0) = c_s$, gives $f = c_s + A\int_0^\eta e^{-u^2}\,\dd u$. Far inside $f \to c_0$, and the integral tends to $\sqrt\pi/2$, so $A = -2(c_s - c_0)/\sqrt\pi$. With the error function $\mathrm{erf}(\eta) = \frac{2}{\sqrt\pi}\int_0^\eta e^{-u^2}\,\dd u$, the result is

$$
\frac{c(x,t) - c_0}{c_s - c_0} = 1 - \mathrm{erf}\!\left(\frac{x}{2\sqrt{Dt}}\right) .
$$

A given concentration always sits at the same $\eta$, so its depth grows as $\sqrt{Dt}$. Since the left side is a ratio, weight percent can be used in place of $\mathrm{kg/m^3}$ when the carbon content is small.

**Worked example.** A steel with $0.20\%$ carbon by mass is carburised at $950^\circ\mathrm{C}$ with the surface held at $1.0\%$. How long until the content is $0.40\%$ at a depth of $1.0\unit{mm}$? At this temperature both compositions are austenite. With $T = 1223\unit{K}$,

$$
D = 2.3\times10^{-5}\,\exp\!\left(-\frac{148\,000}{8.314\cdot1223}\right) = 1.10\times10^{-11}\unit{m^2/s} .
$$

The left side of the solution is $(0.40 - 0.20)/(1.0 - 0.20) = 0.25$, so $\mathrm{erf}(\eta) = 0.75$ and $\eta = 0.813$. Then $\sqrt{Dt} = x/(2\eta) = 0.615\unit{mm}$ and

$$
t = \frac{(6.15\times10^{-4})^2}{1.10\times10^{-11}} = 3.44\times10^4\unit{s} \approx 9.6\unit{h} .
$$

A depth of $2.0\unit{mm}$ would take four times as long, $38\unit{h}$. At $1000^\circ\mathrm{C}$ the coefficient is $1.8$ times larger and the $1.0\unit{mm}$ layer takes $5.4\unit{h}$, but hotter austenite also grows coarser grains, which can harm toughness. During the $9.6\unit{h}$ at $950^\circ\mathrm{C}$ the iron atoms themselves have $\sqrt{Dt} \approx 1.1\unit{\mu m}$: carbon moves through a lattice that is almost still in comparison.

## Checks, mistakes and limits

- **Dimensions.** $Dt$ has dimension $[L]^2$, so $\eta$ is a pure number, as the argument of a function must be.
- **Limits.** At $x = 0$ the solution gives $c_s$; for $t \to 0$ at any $x > 0$, $\eta \to \infty$ and $c \to c_0$, the initial state.
- **Celsius in the exponential.** $T$ must be in kelvin. The result is sensitive: near $950^\circ\mathrm{C}$ an error of $10\unit{K}$ changes $D$ by about $12\%$.
- **"Twice the time, twice the depth."** The depth grows by $\sqrt2 \approx 1.4$.
- **Extrapolating $D$ across a phase change.** The rows for ferrite and austenite are different materials. The austenite coefficient does not apply below the temperatures at which austenite exists.
- **A constant $D$.** In austenite $D$ rises with carbon content, so the error-function profile is an approximation. The surface also needs time to reach $c_s$, and a thin part or a sharp corner is not a half-space.
- **Shortcuts.** Grain boundaries and dislocations are looser than the perfect lattice and carry atoms faster. They can dominate at low temperature, especially in fine-grained metals.

Fick's first law with the concentration gradient is itself a simplification: the true driving force is the gradient of chemical potential, and in some alloys atoms diffuse towards the richer region. For a single dilute species in one phase the two descriptions agree.

Random jumps are treated in general under [Brownian motion](../../statistical-mechanics/stochastic-and-nonequilibrium-processes/brownian-motion.md). Diffusion sets the pace of many [phase transformations](phase-transformation-kinetics.md), including those used in the [heat treatment of steel](heat-treatment-of-steel.md), and vacancy motion drives much of the [creep](../mechanical-behaviour/creep-of-materials.md) of hot metals under load. Which phase of iron is present at a given temperature and carbon content is read from the [iron-carbon phase diagram](iron-carbon-phase-diagram.md).
