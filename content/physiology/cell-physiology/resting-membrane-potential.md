---
id: physiology/cell-physiology/resting-membrane-potential
title: "Resting membrane potential"
summary: "The steady voltage across the membrane of a resting cell, set by ion gradients, selective permeability and the sodium–potassium pump."
prerequisites: [physiology/cell-physiology/membrane-transport]
tags: [physiology, membrane-potential, potassium, sodium-potassium-pump, goldman-equation, nernst-potential]
aliases: [potenziale di membrana a riposo, potenziale di riposo, equazione di Goldman-Hodgkin-Katz]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Resting potential"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Resting_potential"
    license: "CC-BY-SA-4.0"
    note: "Values for different cell types, sodium permeability about 5 % of that for potassium or less, electrogenic pump, Bernstein 1902, effect of raised blood potassium on the heart."
  - title: "Negative Influence by the Force: Mechanically Induced Hyperpolarization via K2P Background Potassium Channels"
    author: "M. Lengyel, P. Enyedi, G. Czirják"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8396510/"
    license: "CC-BY-4.0"
    note: "K2P channels as the molecular basis of background (leak) potassium currents and their part in setting the membrane potential."
  - title: "Action potential"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Action_potential"
    license: "CC-BY-SA-4.0"
    note: "Goldman 1943 and Hodgkin and Katz 1949 as the origin of the equation; resting value near -70 mV in neurons."
---
Put a fine electrode into a living cell and it reads a voltage: the inside is negative with respect to the outside, by about $70\unit{mV}$ in a typical neuron. Nothing has to happen for this to be so. The voltage is there while the cell is at rest, which is why it is called the **resting membrane potential**. It is the loaded spring behind the nerve impulse, the heartbeat and much of the traffic across the membrane.

The idea in one sentence: the cell keeps potassium concentrated inside, its resting membrane lets potassium out more easily than anything else, and the positive charge that leaks out leaves the inside negative. The picture to keep in mind is a tug of war. Every ion pulls the voltage towards the value at which it would itself be in balance, and pulls harder the more easily it can cross. At rest potassium wins, but not completely.

## One permeable ion: a balance

Suppose that the membrane lets only potassium through, with $140\unit{mmol/L}$ inside and $4$ outside. Potassium starts to diffuse out. Each ion carries a positive charge across, so the inside becomes negative and begins to pull potassium back. The flow stops when the electrical pull equals the push of the concentration difference. That voltage is the **equilibrium potential** (Nernst potential) of potassium:

$$
E_\text{K} = \frac{RT}{F}\ln\frac{[\text{K}]_\text{out}}{[\text{K}]_\text{in}} = (26.7\unit{mV})\ln\frac{4}{140} = -95\unit{mV}.
$$

Here $V$ always means inside minus outside, and the temperature is $37\unit{^\circ C}$. For sodium, with $145\unit{mmol/L}$ outside and $12$ inside, the same formula gives $E_\text{Na} = +67\unit{mV}$. These round concentrations are typical of mammalian cells; real ones vary.

**How much potassium must leave?** Very little. The membrane stores charge like a capacitor of about $0.01\unit{F/m^2}$. A spherical cell of radius $10\unit{\mu m}$ has an area of $1.26\times10^{-9}\unit{m^2}$, hence a capacitance of $12.6\unit{pF}$. At $70\unit{mV}$ it holds $0.88\unit{pC}$, or $5.5\times10^{6}$ elementary charges. The cell contains $3.5\times10^{11}$ potassium ions, so the voltage is made by moving about one in $64\,000$. The concentrations stay practically unchanged, and both solutions remain electrically neutral except in a thin layer at the membrane.

## Several permeable ions: the Goldman equation

A real membrane also leaks some sodium, so the resting voltage lies between $E_\text{K}$ and $E_\text{Na}$. To find where, we need the flux of an ion driven by *both* diffusion and voltage.

**Step 1, the flux.** Let $x$ run through a membrane of thickness $d$, from inside ($0$) to outside ($d$), and assume that the potential falls in a straight line (the **constant-field** assumption). For an ion of charge $+1$ with diffusion coefficient $D$, write $u = FV/RT$. The inward flux is the sum of diffusion and electrical drift:

$$
J = D\left(\frac{\dd c}{\dd x} - \frac{u}{d}\,c\right).
$$

The signs can be checked: a concentration rising towards the outside drives ions in, and a positive inside ($u>0$) drives cations out.

**Step 2, integrate.** In the steady state $J$ is the same at every depth. Multiply by $e^{-ux/d}$; the bracket becomes an exact derivative:

$$
J\,e^{-ux/d} = D\,\frac{\dd}{\dd x}\!\left(c\,e^{-ux/d}\right).
$$

Integrating from $0$ to $d$, and taking the concentration just inside the membrane as a fixed fraction $\beta$ of that in the neighbouring solution,

$$
J\,\frac{d}{u}\left(1 - e^{-u}\right) = D\beta\left(c_\text{out}\,e^{-u} - c_\text{in}\right).
$$

**Step 3, rearrange.** With the permeability $P = D\beta/d$, and multiplying above and below by $e^{u}$,

$$
J = P\,u\,\frac{c_\text{out} - c_\text{in}\,e^{u}}{e^{u} - 1}.
$$

*Checks.* As $u \to 0$, $u/(e^u-1) \to 1$ and $J = P(c_\text{out} - c_\text{in})$, the law of simple diffusion on [Membrane transport](membrane-transport.md). And $J = 0$ when $e^u = c_\text{out}/c_\text{in}$, the Nernst potential.

**Step 4, no net current.** A steady voltage requires that no net charge crosses. If potassium and sodium are the only ions carrying current, $J_\text{K} + J_\text{Na} = 0$. The common factor $u/(e^u-1)$ cancels:

$$
P_\text{K}\left([\text{K}]_\text{out} - [\text{K}]_\text{in}e^u\right) + P_\text{Na}\left([\text{Na}]_\text{out} - [\text{Na}]_\text{in}e^u\right) = 0 .
$$

Solving for $u$, and writing $\alpha = P_\text{Na}/P_\text{K}$,

$$
V = \frac{RT}{F}\ln\frac{[\text{K}]_\text{out} + \alpha[\text{Na}]_\text{out}}{[\text{K}]_\text{in} + \alpha[\text{Na}]_\text{in}} .
$$

This is the **Goldman–Hodgkin–Katz voltage equation**, after papers of 1943 and 1949. *Limits:* $\alpha = 0$ gives $E_\text{K}$, and $\alpha \to \infty$ gives $E_\text{Na}$. Only the *ratio* of permeabilities matters.

### Worked example

In a resting neuron sodium permeability is of the order of $5\,\%$ of that for potassium, or less. With $\alpha = 0.05$,

$$
V = (26.7\unit{mV})\ln\frac{4 + 0.05\times145}{140 + 0.05\times12} = (26.7\unit{mV})\ln\frac{11.25}{140.6} = -67\unit{mV}.
$$

A sodium permeability twenty times smaller than that for potassium shifts the voltage by $28\unit{mV}$, because sodium is both abundant outside and very far from its balance. With $\alpha = 0.01$ the result is $-87\unit{mV}$; with $\alpha = 1$ it is about zero.

![Left, a voltage ladder: the resting potential of minus 67 millivolts lies between the sodium equilibrium at plus 67 and the potassium equilibrium at minus 95, much nearer to potassium, because a short thick arrow for many open potassium channels pulls it down and a long thin dashed arrow for few open sodium channels pulls it up. Right, computed resting potential against outside potassium on a logarithmic scale for sodium to potassium permeability ratios 0, 0.01 and 0.05: the ratio 0 gives a straight line, the others flatten at low potassium, and all three rise together at high potassium](../../../figures/physiology/cell-physiology/resting-potential.svg)

## What the pump does

At $-67\unit{mV}$ neither ion is in balance. Potassium keeps leaking out and sodium keeps leaking in, so the state is **steady but not an equilibrium**. Without repair the gradients would run down. The sodium–potassium pump returns three sodium ions out for every two potassium ions in, at the cost of ATP. This is its main, indirect contribution: it maintains the concentrations in the equation.

It also has a small direct effect, since each cycle removes one positive charge. In a true steady state the sodium leak must match the pump's sodium, and the potassium leak its potassium. The leaks are therefore in the ratio $3:2$, with opposite signs: $J_\text{Na} = -rJ_\text{K}$ with $r = 3/2$. Repeating step 4 with this condition multiplies the potassium terms by $r$:

$$
V = \frac{RT}{F}\ln\frac{r[\text{K}]_\text{out} + \alpha[\text{Na}]_\text{out}}{r[\text{K}]_\text{in} + \alpha[\text{Na}]_\text{in}} .
$$

For $\alpha = 0.05$ this gives $-74\unit{mV}$ instead of $-67$. The direct contribution is $6\unit{mV}$, under a tenth of the whole. *Check:* an electrically neutral pump, $r=1$, returns the previous equation.

## Chloride and the channels behind the leak

If chloride is not pumped, it has no say in the final voltage. It simply redistributes until its own Nernst potential equals $V$, and then carries no current. Many cells do move chloride actively, and there it must be added to the equation, with inside and outside exchanged because of its negative charge.

Much of the potassium leak passes through **two-pore-domain (K2P) channels**, a family of which many members are open at rest. Other potassium channels contribute, in proportions that depend on the cell. This explains why cells differ. Usual textbook values are about $-95\unit{mV}$ in skeletal muscle fibres, $-80$ to $-90$ in astrocytes, $-60$ to $-70$ in many neurons, near $-60$ in smooth muscle and only about $-8$ in red blood cells. All vary with conditions and method.

## Why blood potassium matters

Outside potassium is small, so small absolute changes are large relative ones. Doubling it from $4$ to $8\unit{mmol/L}$ moves $E_\text{K}$ from $-95$ to $-76\unit{mV}$, and the resting potential with $\alpha = 0.05$ from $-67$ to $-59\unit{mV}$. A marked rise of blood potassium (**hyperkalaemia**) therefore depolarises excitable cells, and can cause dangerous disturbances of the heart rhythm.

The right-hand graph shows the other direction too. At low outside potassium the curves for a leaky membrane flatten: the sodium term dominates the numerator, and the voltage follows $E_\text{K}$ less and less.

## Common mistakes and limits

- **"The pump creates the voltage directly."** Stop it, and the voltage changes by only a few millivolts at once. The large loss comes later, as the gradients fade.
- **"The inside is negative because it contains more negative ions."** The excess is real but tiny, one part in tens of thousands, and it is the *result* of selective leakage.
- **"At rest nothing flows."** Ions cross all the time; only the net charge is zero.
- **"More negative means smaller."** A change from $-70$ to $-90\unit{mV}$ is a **hyperpolarisation**, a larger voltage. **Depolarisation** brings it towards zero.
- **The field inside a channel is not constant.** The Goldman equation treats the membrane as a uniform slab and ions as independent. It fits data well, but its permeabilities are best read as fitted parameters.
- **The direct pump formula holds only in the steady state.** After a burst of activity the pump runs faster than the leak, and its effect can be larger for a time.

## Place in the wiki

The gradients come from [Membrane transport](membrane-transport.md). *Ion channels* explains how one pore passes ions and selects them. *Action potential* starts from this voltage and asks what happens when sodium channels suddenly open, so that $\alpha$ rises far above one. *Osmosis and cell volume* shows a second reason why the pump cannot stop. *Cardiac pacemaking and conduction* meets cells that have no stable resting potential at all.
