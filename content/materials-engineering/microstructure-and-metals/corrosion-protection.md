---
id: materials-engineering/microstructure-and-metals/corrosion-protection
title: "Corrosion protection"
summary: "Coatings, sacrificial anodes, impressed current, inhibitors and design against galvanic, pitting and stress corrosion."
prerequisites: [physical-chemistry/electrochemistry/corrosion]
tags: [corrosion, cathodic-protection, coatings, sacrificial-anodes, stress-corrosion]
aliases: ["protezione dalla corrosione", "protezione catodica a corrente impressa", "anodi sacrificali"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Cathodic protection"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cathodic_protection
    license: CC-BY-SA-4.0
    note: "Checked: making the metal the cathode, zinc, magnesium and aluminium anodes and their potentials, rectifier for impressed current, use with coatings, hydrogen embrittlement, disbonding."
---

A steel pipe buried in wet soil is a battery that nobody asked for. Some spots of its surface are anodes, where iron dissolves, and others are cathodes, where oxygen takes up the electrons. The page on [corrosion](../../physical-chemistry/electrochemistry/corrosion.md) explains this cell. Protection means breaking it. The cell needs four things: an anode, a cathode, a metal path for electrons and a wet path for ions. A coating removes the wet path. An insulating joint cuts the metal path between two different metals. An inhibitor slows one of the reactions. **Cathodic protection** does something bolder: it feeds the metal with electrons from outside, so that the whole surface becomes a cathode.

## Why a small shift of potential is enough

Let $E$ be the potential of the steel (in $\mathrm{V}$) against a reference electrode placed in the soil or water. Here all values refer to the copper-copper sulfate electrode, common in soil. The rate at which iron dissolves, as a current density $j_a$ in $\mathrm{A/m^2}$, grows exponentially with $E$:

$$
j_a = j_\text{corr}\,10^{(E - E_\text{corr})/\beta_a} .
$$

$E_\text{corr}$ is the potential of the unprotected metal and $j_\text{corr}$ its corrosion current density. The slope $\beta_a$ is the potential change that multiplies the rate by ten. A plausible value for iron is $\beta_a = 0.060\unit{V}$. If oxygen arrives slowly, by diffusion, the cathodic current density $j_c$ is instead almost independent of $E$. At $E_\text{corr}$ the two are equal, $j_a = j_c = j_\text{corr}$.

Now supply an external current density $j_\text{ext}$ of electrons. Charge cannot pile up in the metal, so the oxygen reaction must consume the electrons from the iron and those from outside:

$$
j_c = j_a + j_\text{ext} .
$$

Lower the potential by $0.10\unit{V}$ and $j_a$ falls to $10^{-0.10/0.060} = 0.022$ of its value, about $46$ times less. The current needed is $j_\text{ext} = j_c - j_a = 0.978\,j_\text{corr}$. So the protecting current is about as large as the corrosion current it replaces. With $j_\text{corr} = 0.10\unit{A/m^2}$, which removes $0.12\unit{mm}$ of steel per year, the loss drops to $0.0025\unit{mm}$ per year.

![Left: iron dissolution (rising line) and oxygen reduction at its diffusion limit (dashed vertical line), with potentials against a copper-copper sulfate electrode. Lowering the potential by 0.10 V cuts the dissolution 46 times; the horizontal gap is the applied current. Right: cathodic shift along a buried pipe fed at one end, for coatings with resistances of 10 000 and 100 ohm square metres. A shift of 0.30 V is reached up to 13.9 and 1.4 km.](../../../figures/materials-engineering/microstructure-and-metals/cathodic-protection-shift-and-attenuation.svg)

In practice a fixed target is used. For steel in soil or water with air it is commonly $-0.85\unit{V}$ against copper-copper sulfate. Steel in soil often sits near $-0.55\unit{V}$ when unprotected, so the shift needed there is $0.30\unit{V}$.

## Two sources of electrons

**Sacrificial anodes** are blocks of a metal with a lower potential, joined to the structure by a wire. Typical values against copper-copper sulfate are $-1.1\unit{V}$ for zinc and $-1.6\unit{V}$ for a magnesium alloy. The current follows from Ohm's law, $I = \Delta E/R$, where $\Delta E$ is the difference between anode and protected steel and $R$ is mainly the resistance of the soil or water around the anode. The method needs no power supply. But $\Delta E$ is less than $1\unit{V}$, so in dry soil with a large $R$ the current may be too small.

**Impressed current** uses a rectifier. Its negative terminal is connected to the structure and its positive terminal to an anode that dissolves slowly, such as graphite or titanium coated with metal oxides. The voltage can be set as needed, so one station can protect kilometres of pipe. It needs maintenance, and a connection made with the wrong sign makes the structure the anode and destroys it.

**Mass of a sacrificial anode.** By Faraday's law, a current $I$ flowing for a time $t$ consumes a mass

$$
m = \frac{ItM}{nF} ,
$$

with $M$ the molar mass, $n$ the number of electrons per atom and $F = 96485\unit{C/mol}$. Consider a coated steel tank with $500\unit{m^2}$ of surface, of which $2\%$ is bare because of damage. At $0.10\unit{A/m^2}$ the bare $10\unit{m^2}$ need $1.0\unit{A}$. For ten years ($3.156\times10^8\unit{s}$) with zinc,

$$
m = \frac{1.0\cdot3.156\times10^8\cdot0.06538}{2\cdot96485} = 107\unit{kg} .
$$

Part of the zinc corrodes by itself, and an anode must be replaced before it falls apart. With an efficiency of $0.95$ and a usable fraction of $0.80$ the mass becomes $107/(0.95\cdot0.80) = 141\unit{kg}$. Without the coating the same tank would need fifty times more. This is why coatings and cathodic protection are used **together**: the coating covers most of the area, and the current protects the defects.

## How far does protection reach?

The current returns to the rectifier through the pipe wall, which has some resistance, so the protection weakens with distance. Let $\phi(x)$ be the cathodic shift at distance $x$ from the connection (the *drain point*) and $I(x)$ the current in the wall. Let $R'$ be the resistance of the wall per unit length, in $\Omega/\mathrm{m}$, and $g$ the conductance through the coating per unit length, in $\mathrm{S/m}$. In a length $\dd x$:

$$
\frac{\dd\phi}{\dd x} = -R'I, \qquad \frac{\dd I}{\dd x} = -g\phi .
$$

The first is Ohm's law along the wall. The second says that the current in the wall is the sum of what has entered through the coating further away. Differentiate the first and insert the second:

$$
\frac{\dd^2\phi}{\dd x^2} = R'g\,\phi \quad\Rightarrow\quad \phi = \phi_0\,e^{-x/\ell}, \qquad \ell = \frac{1}{\sqrt{R'g}} ,
$$

for a long pipe on which $\phi$ must not grow without limit.

**Numbers.** A pipe has diameter $D = 0.30\unit{m}$, wall thickness $s = 8.0\unit{mm}$ and steel resistivity $2.0\times10^{-7}\unit{\Omega\,m}$. Then $R' = 2.0\times10^{-7}/(\pi\cdot0.30\cdot0.0080) = 2.65\times10^{-5}\unit{\Omega/m}$. A good coating with a resistance of $10^4\unit{\Omega\,m^2}$ gives $g = \pi\cdot0.30/10^4 = 9.42\times10^{-5}\unit{S/m}$, and $\ell = 20\unit{km}$. With a shift of $0.60\unit{V}$ at the drain point, the needed $0.30\unit{V}$ is reached up to $x = \ell\ln2 = 13.9\unit{km}$ on each side.

If the coating is a hundred times worse, $\ell$ falls only ten times, because of the square root, to $2.0\unit{km}$. The reach becomes $1.39\unit{km}$, and the current supplied to each side, $\phi_0/(R'\ell)$, rises from $1.1$ to $11\unit{A}$.

*Checks.* $R'g$ has units $\mathrm{(\Omega/m)(S/m) = m^{-2}}$, so $\ell$ is a length. For a perfect coating $g \to 0$ and $\ell \to \infty$: no current is needed and the shift is uniform.

## Design against local attack

Uniform thinning can be measured and allowed for. Local attack is more dangerous, because it can pierce or crack a part that has lost almost no mass.

- **Galvanic corrosion.** When a metal is joined to a nobler one, it supplies the electrons for both. If the oxygen current density is the same everywhere, the average on the anode is multiplied by $1 + A_c/A_a$, where $A_c$ and $A_a$ are the cathode and anode areas. A cathode $100$ times larger gives a factor of $101$. Choose metals with similar potentials, insulate them from each other, and never paint *only* the anode: a scratch then becomes a tiny anode.
- **Pitting and crevice corrosion.** Chlorides break the passive film of [stainless steels](stainless-steels.md) and aluminium. Inside a pit or a narrow gap the liquid turns acidic and keeps the attack going. Avoid gaps and stagnant water, provide drainage, and choose grades with more chromium and molybdenum.
- **Stress corrosion cracking.** It needs three things at once: a susceptible alloy, a specific environment (such as warm chlorides for some stainless steels) and a tensile stress. Cracks can then grow at a [stress intensity](../../continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md) far below the fracture toughness. Remove any one of the three. Residual stresses from welding count, so stress relief helps.
- **Inhibitors** are substances added in small amounts to a closed circuit, such as a cooling system. Some help a passive film to form on the anodes, others slow the cathodic reaction or cover the whole surface. An inhibitor that acts on the anodes can be harmful if there is too little of it: a few small anodes stay active, fed by a large cathode.

## Common mistakes and limits

- **"More current is safer."** Too negative a potential produces hydrogen. It can enter and embrittle high-strength steels, and the alkali formed at the surface can detach the coating.
- **Expecting protection in air.** The current needs a continuous wet path. Anodes on a hull do nothing for the parts above the water.
- **Expecting protection under a loose coating.** An insulating film that has come off but still covers the metal can shield it from the current.
- **Trusting the simple model everywhere.** Near bare areas the relation between $\phi$ and current is not linear, and soil resistance varies. Real systems are checked by measuring potentials.

The cathodic reaction and the voltages come from the [Nernst equation](../../physical-chemistry/electrochemistry/nernst-equation.md), and a protected structure is an [electrolytic cell](../../physical-chemistry/electrochemistry/electrolysis.md) when the current is impressed.
