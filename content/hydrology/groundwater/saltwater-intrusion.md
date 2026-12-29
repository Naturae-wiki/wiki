---
id: hydrology/groundwater/saltwater-intrusion
title: "Saltwater intrusion in coastal aquifers"
summary: "The freshwater-saltwater interface, the Ghyben-Herzberg relation, and intrusion caused by over-pumping."
prerequisites: [hydrology/groundwater/regional-groundwater-flow, hydrology/groundwater/well-hydraulics]
tags: [groundwater, coastal-aquifers, salinity]
aliases: [Intrusione salina, Cuneo salino, Relazione di Ghyben-Herzberg]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Saltwater intrusion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Saltwater_intrusion"
    license: "CC-BY-SA-4.0"
    note: "Ghyben-Herzberg relation, its authors and densities; pumping, canals and upconing; Cape May decline of up to 30 m and over 120 closed wells; Everglades drainage."
  - title: "Ground Water in Freshwater-Saltwater Environments of the Atlantic Coast (Circular 1262)"
    author: "U.S. Geological Survey"
    url: "https://pubs.usgs.gov/circ/2003/circ1262/"
    license: "public-domain"
    note: "Densities, limits of the relation near the shore, thickness of the transition zone, chloride of fresh groundwater and seawater, 250 mg/L standard."
  - title: "Saltwater Intrusion"
    author: "U.S. Geological Survey"
    url: "https://www.usgs.gov/mission-areas/water-resources/science/saltwater-intrusion"
    license: "public-domain"
    note: "Mechanism: reduced seaward flow, lateral and vertical movement; zone of dispersion; electromagnetic induction logging."
---

Under a coast, two kinds of groundwater meet. Rain that has soaked into the land flows towards the sea, and seawater fills the rock below the sea floor. Seawater is slightly denser, so it pushes in under the fresh water as a wedge, while the fresh water rides on top and drains out near the shore. The wedge stops where the weight of the fresh water, whose surface stands a little above sea level, balances the heavier salt water. Because the difference in density is small, a small height of fresh water above the sea holds back a great depth of salt water below it. The same leverage works in reverse: lowering the water table by a little lets the salt water rise by a lot. This is the reason why coastal wells are easy to spoil.

## The Ghyben-Herzberg relation

Let $h$ be the height of the water table above mean sea level and $z$ the depth of the interface below sea level, both in metres. The densities are $\rho_f\approx1000\ \mathrm{kg/m^3}$ for fresh water and $\rho_s\approx1025\ \mathrm{kg/m^3}$ for seawater. We assume that:

- the two waters do not mix, so that they meet at a sharp surface;
- the salt water is at rest and connected to the sea;
- pressure in the fresh water is hydrostatic along each vertical, that is, the fresh water flows almost horizontally;
- the aquifer is unconfined.

At a point of the interface the pressure must be the same on both sides. From the sea side, a column of salt water of height $z$ gives $\rho_s g z$. From the land side, a column of fresh water of height $h+z$ gives $\rho_f g(h+z)$. Equating them,

$$
\rho_s g z=\rho_f g(h+z)\quad\Longrightarrow\quad z=\frac{\rho_f}{\rho_s-\rho_f}\,h=\alpha h,\qquad \alpha=\frac{1000}{25}=40 .
$$

This is the **Ghyben-Herzberg relation**, named after Willem Badon-Ghijben (1888-1889) and Alexander Herzberg (1901). One metre of fresh water above sea level goes with about forty metres below it, and the whole fresh column has thickness $(1+\alpha)h=41h$.

The relation is a balance of pressures and does not say how large $h$ is. That depends on how much fresh water flows to the sea.

## How far inland the wedge reaches

Consider a straight coast and let $x$ be the distance inland. A fresh discharge $q'$ (in $\mathrm{m^2/d}$, volume per day per metre of coast) flows towards the sea through an aquifer of hydraulic conductivity $K$. The flow is steady, there is no recharge within the strip considered, and the head is uniform along each vertical (the *Dupuit approximation*). Darcy's law across the fresh thickness gives

$$
q'=K\,(1+\alpha)\,h\,\frac{\dd h}{\dd x}.
$$

We take $h=0$ at the shore $x=0$ and integrate:

$$
h^2=\frac{2q'x}{K(1+\alpha)} .
$$

The water table and the interface are both parabolas. Suppose now that the aquifer rests on an impermeable base at depth $B$ below sea level. The wedge ends, at its **toe**, where the interface touches this base: $z=B$, or $h=B/\alpha$. Inserting this,

$$
x_\text{toe}=\frac{K(1+\alpha)B^2}{2\alpha^2 q'} .
$$

The length of the wedge is inversely proportional to the fresh water that escapes to the sea. This gives the central lesson of the subject: the "lost" discharge at the coast is what keeps the salt water out.

**Worked example.** Take a sand with $K=20\ \mathrm{m/d}$, $B=40\ \mathrm{m}$ and $q'=1.0\ \mathrm{m^2/d}$. The water table above the toe stands at $h=40/40=1.0\ \mathrm{m}$, and

$$
x_\text{toe}=\frac{20\times41\times40^2}{2\times40^2\times1.0}=410\ \mathrm{m}.
$$

If wells further inland capture half of the discharge, $q'=0.5\ \mathrm{m^2/d}$ and the toe moves, in the new steady state, to $820\ \mathrm{m}$. A supply well $600\ \mathrm{m}$ from the shore that reaches the base was in fresh water and is now in the wedge.

*Check.* The units are $(\mathrm{m/d})\,\mathrm{m^2}/(\mathrm{m^2/d})=\mathrm{m}$. For $q'\to0$ the wedge extends without limit, as it should when nothing opposes the denser water.

![Steady interface computed for the worked example. Halving the seaward discharge doubles the distance of the toe from the shore. The vertical scale is exaggerated.](../../../figures/hydrology/groundwater/saltwater-wedge.svg)

## Islands and freshwater lenses

On a small permeable island the salt water can extend underneath the whole land, and the fresh water floats as a **lens** fed by recharge. For a circular island of radius $R$ with uniform recharge $w$, the flow through a cylinder of radius $r$ is the recharge inside it:

$$
\pi r^2 w=-2\pi r\,K(1+\alpha)h\frac{\dd h}{\dd r}
\quad\Longrightarrow\quad
h^2=\frac{w\,(R^2-r^2)}{2K(1+\alpha)} .
$$

With $R=1000\ \mathrm{m}$, $w=0.4\ \mathrm{m/yr}=1.1\times10^{-3}\ \mathrm{m/d}$ and $K=20\ \mathrm{m/d}$, the water table at the centre is only $0.82\ \mathrm{m}$ above the sea, and the lens is $33\ \mathrm{m}$ deep below it. A more permeable island has a thinner lens, since the rain escapes more easily.

## What pumping does

Pumping acts in two ways.

- **Lateral intrusion.** Wells intercept part of the seaward flow, $q'$ falls and the wedge advances. If the cone of depression brings heads below sea level, the gradient can reverse and seawater flows inland. At Cape May, New Jersey, withdrawals lowered groundwater levels by up to $30\ \mathrm{m}$, and more than 120 supply wells have been closed since the 1940s.
- **Upconing.** Below a well that stands above salt water, the [drawdown](well-hydraulics.md) lowers the fresh head and the interface rises as a cone. In static balance a drawdown of $0.5\ \mathrm{m}$ at the interface would correspond to a rise of $40\times0.5=20\ \mathrm{m}$. This limits the rate of pumping long before the aquifer is empty. Several shallow wells with small discharges disturb the interface less than one deep strong well.

Pumping is not the only cause. Drainage canals lowered the water table in southeast Florida and carried seawater inland as well. Rising sea level and storm surges also contribute. With $q'$ fixed, a rise of $1\ \mathrm{m}$ in our example makes $B=41\ \mathrm{m}$ and moves the toe by about $5\%$, or $21\ \mathrm{m}$. If the inland head is held fixed instead, for instance by drains, the seaward gradient decreases and the effect can be much larger.

## The real boundary and how it is observed

The sharp interface is a model. In the ground the two waters mix by dispersion and diffusion, and the boundary is a **transition zone**. It is about 6 to $24\ \mathrm{m}$ thick on Cape Cod, but in the northern Atlantic coastal plain of the United States it is hundreds of metres thick and up to about $60\ \mathrm{km}$ wide.

Chloride is the usual tracer. Fresh groundwater along the US Atlantic coast typically has less than about $20\ \mathrm{mg/L}$, seawater about $19\,000\ \mathrm{mg/L}$; the US secondary standard for drinking water is $250\ \mathrm{mg/L}$. The fraction $f$ of seawater that brings a clean groundwater to the standard is

$$
f=\frac{250-20}{19\,000-20}=0.012 .
$$

A little more than one per cent of seawater is enough to spoil a supply. Monitoring therefore aims at the first signs: samples from wells at several depths, and electromagnetic induction logs, which detect the higher [conductivity](../water-quality/water-quality-parameters.md) of salty water around a borehole.

## Limits and common mistakes

- **Using the relation at the shoreline.** It gives zero fresh thickness there, whereas the outflowing water needs a finite opening. The true interface meets the sea floor offshore and lies deeper than calculated near the coast.
- **Measuring $h$ in the wrong place.** The relation uses the head in the fresh water and sea level as the datum. A well open in the salt water shows a different level.
- **Expecting an instant response.** The formulas describe steady states. Large volumes of water must move before the wedge reaches its new position, so today's salinity may not yet reflect today's pumping. Recovery can be slow for the same reason.
- **Forgetting the geology.** Layers, fractures and buried channels guide the salt water. Numerical models that solve flow and [solute transport](contaminant-transport-in-groundwater.md) together replace the simple formulas when these matter.

The seaward discharge $q'$ comes from [regional groundwater flow](regional-groundwater-flow.md) and ultimately from [recharge](groundwater-recharge.md), and it is there that the balance of a coastal aquifer is decided.
