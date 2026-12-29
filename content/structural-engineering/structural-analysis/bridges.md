---
id: structural-engineering/structural-analysis/bridges
title: "Bridges"
summary: "Beam, arch, truss, cable-stayed and suspension bridges, how each carries load, and the span each suits."
prerequisites: [structural-engineering/structural-analysis/cables-and-arches, structural-engineering/structural-analysis/trusses, structural-engineering/strength-of-materials/stresses-in-beams]
tags: [bridges, structural-forms, span, self-weight]
aliases: [ponti, tipologie di ponti, ponte sospeso]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Bridge"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Bridge
    license: CC-BY-SA-4.0
    note: "Checked: how each type carries load; beams often used below about 50 m; suspension spans reach 2 km; cable-stayed bridges use less cable than suspension ones for a given span."
---

A load in the middle of a gap must get to the ground at the sides. A bridge is a route for it, and there are few basic routes. The load can be carried sideways by bending, pushed outwards and down by compression, or hung from something in tension. Every bridge type is one of these, or a mixture. In all of them the same moment has to be resisted, by a pushing force and a pulling force some distance apart. What changes is **which parts push, which pull, and how far apart they are**. The farther apart, the smaller the forces, and this one fact explains most of the choice of type.

## One moment, five structures

Consider a span $L$ (in $\mathrm{m}$) with a uniform load $w$ (in $\mathrm{N/m}$). The [bending moment](../strength-of-materials/shear-and-moment-diagrams.md) that a simple beam would have at midspan is

$$
M_0 = \frac{wL^2}{8} .
$$

If the structure resists it with two equal and opposite horizontal forces $H$ at a vertical distance $z$, then

$$
H = \frac{M_0}{z} = \frac{wL^2}{8z} .
$$

**Beam.** Compression in the upper part, tension in the lower part, both inside the depth of the girder. The arm $z$ is less than the depth $h$, and material near the neutral axis carries little [bending stress](../strength-of-materials/stresses-in-beams.md). The supports receive only vertical forces.

**Truss.** The two forces are gathered into two chords, and light diagonals and verticals replace the web. The arm $z$ is the full distance between the chords, so it can be large without much weight. The bars are found as in [trusses](trusses.md).

**Arch.** The curved rib carries compression. The matching horizontal force is not in the structure at all: the ground supplies it, at the abutments. The arm is the rise. Where the ground cannot resist the thrust, a tie joins the two ends of the arch, which is then called a tied arch.

**Suspension bridge.** This is an arch turned upside down. The main cable hangs between towers and pulls, and hangers pass the deck load to it. The arm is the sag $f$. The horizontal force passes over the towers to massive anchorages at the ends. The formula $H = wL^2/(8f)$ is that of the parabolic cable in [cables and arches](cables-and-arches.md).

**Cable-stayed bridge.** Straight cables run from the towers directly to the deck. Take a load $w\,\dd x$ at distance $x$ from a tower of height $h_t$ above the deck, held by a cable to the top of the tower. The vertical part of the pull is $w\,\dd x$, so the horizontal part is $w\,\dd x\cdot x/h_t$. The deck itself must resist it. Adding over the half-span served by one tower,

$$
N = \int_0^{L/2}\frac{w\,x}{h_t}\,\dd x = \frac{wL^2}{8h_t} .
$$

It is the same expression, with the arm equal to the height of the tower. This $N$ is a compression in the deck, greatest at the tower. The cables on the other side of the tower balance the horizontal pull, so no large end anchorages are needed.

![The five types, with members in compression drawn thick and members in tension dashed. Thin arrows show the inclined push of the ground on the arch. Thin hangers pull and thin columns push. In the suspension bridge the cable ends are held by anchor blocks. In the truss, load is applied along the lower chord.](../../../figures/structural-engineering/structural-analysis/bridge-types-tension-compression.svg)

## Worked example: 400 m in four ways

Let $L = 400\unit{m}$ and $w = 150\unit{kN/m}$, deck, traffic and structure included. Then $M_0 = 150\times400^2/8 = 3.0\times10^6\unit{kN\,m} = 3000\unit{MN\,m}$.

| Type | Arm | $H$ or $N$ | Who carries it |
|---|---|---|---|
| Truss | $40\unit{m}$ | $75\unit{MN}$ | both chords |
| Suspension | $40\unit{m}$ sag | $75\unit{MN}$ | cable and anchorages |
| Arch | $80\unit{m}$ rise | $37.5\unit{MN}$ | rib and abutments |
| Cable-stayed | $80\unit{m}$ tower | $37.5\unit{MN}$ | deck, near the towers |

At an illustrative $200\unit{MPa}$ for structural steel, each truss chord needs $75/200 = 0.375\unit{m^2}$ of steel at midspan. For the cable, the largest tension is at the towers, where its slope is $4f/L = 0.4$. There $T = H\sqrt{1 + 0.4^2} = 80.8\unit{MN}$. High-strength wire at $700\unit{MPa}$ needs $0.115\unit{m^2}$ in all. One tension member, made of a much stronger material and unable to buckle, does the work of two heavy chords. The price is paid elsewhere, in towers and anchorages.

## Why long spans hang

For large spans the main load is the structure itself. Ask how long a member of constant section can be if it carries nothing but its own weight. Let $\gamma$ be the unit weight of steel, $77\unit{kN/m^3}$, and $\sigma_a$ the allowable stress.

**Cable.** With section area $A$, $w = \gamma A$ (a slight underestimate, since the cable is a few percent longer than the span at this sag). The greatest tension divided by $A$ is

$$
\sigma = \frac{\gamma L^2}{8f}\sqrt{1 + 16\frac{f^2}{L^2}} .
$$

The area has cancelled: a thicker cable is no better at carrying itself. For a fixed ratio $f/L$ the stress is proportional to $L$. Setting $\sigma = \sigma_a = 700\unit{MPa}$ with $f/L = 1/10$ gives a limiting span $L_\text{max} = 6750\unit{m}$.

**Beam.** Write the section modulus as $S = \eta A h$. The number $\eta$ is $1/6$ for a rectangle and about $0.35$ for the I-section in [stresses in beams](../strength-of-materials/stresses-in-beams.md). Then

$$
\sigma = \frac{\gamma A L^2/8}{\eta A h} = \frac{\gamma L}{8\eta}\,\frac Lh .
$$

With $\eta = 0.35$, $L/h = 20$ and $\sigma_a = 200\unit{MPa}$, the limit is $L_\text{max} = 364\unit{m}$.

In both cases a member at span $L$ spends the fraction $L/L_\text{max}$ of its strength on itself. At $100\unit{m}$ the beam spends $27.5\%$ and the cable $1.5\%$. At $1000\unit{m}$ the beam is impossible and the cable spends $15\%$.

![Fraction of the allowable stress used up by own weight, for a steel I-beam and a hanging steel cable, with the proportions and stresses given in the text. The dots mark the limiting spans, 364 m and 6750 m.](../../../figures/structural-engineering/structural-analysis/bridge-own-weight-limit.svg)

If the cable must also carry a deck and traffic of weight $w_d$ per metre, $\sigma_aA$ must cover both loads, and

$$
A = \frac{w_d}{\gamma\,(L_\text{max}/L - 1)} .
$$

For $w_d = 150\unit{kN/m}$ this is $0.34\unit{m^2}$ at $1000\unit{m}$ and $0.82\unit{m^2}$ at $2000\unit{m}$: doubling the span takes $2.4$ times the area.

## The span each suits

The limits above are ceilings. Practical spans are far shorter, because of traffic, wind, stiffness, construction and cost. The ranges below are rough orders of magnitude for the main span, and they overlap widely.

| Type | Common main spans | What usually limits it |
|---|---|---|
| Simple beam | up to about $50\unit{m}$ | own weight, deflection |
| Continuous box girder | up to about $200\unit{m}$ | own weight |
| Truss | about $50$ to $400\unit{m}$ | weight, many joints to build and maintain |
| Arch | about $50$ to $500\unit{m}$ | ground thrust, buckling, erection |
| Cable-stayed | about $150$ to $1000\unit{m}$ | deck compression, tower height |
| Suspension | about $400\unit{m}$ to $2000\unit{m}$ | cable weight, wind, anchorages |

Shorter spans need more piers. Where piers are cheap, many short beams often win; in deep water or over a busy channel, a long span does.

## Checks, mistakes and limits

**Dimensions.** $wL^2/z$ is $\mathrm{(N/m)\,m^2/m = N}$, and $\gamma L$ is $\mathrm{N/m^2}$, a stress.

**Limiting case.** As $z \to 0$, $H \to \infty$: a flat cable or a flat arch cannot carry a transverse load with a finite force.

Mistakes to avoid:

- **Thinking that arch and cable need no bending stiffness.** Their shape fits one distribution of load. A lorry on one half of the span needs a different shape, and a stiff deck or rib supplies the difference by bending.
- **Forgetting the horizontal force.** A true arch pushes its supports apart, and a suspension cable pulls its anchorages inwards.
- **Confusing the two cable types.** In a suspension bridge the cable is curved and the deck hangs from it. In a cable-stayed bridge the straight cables also compress the deck.
- **Judging by strength alone.** Long, light decks respond to [wind](wind-effects-on-structures.md), and arches and compressed decks can [buckle](../strength-of-materials/column-buckling.md).

The uniform load used here is a first estimate. Moving loads, temperature and the sequence of construction can govern parts of a real bridge.
