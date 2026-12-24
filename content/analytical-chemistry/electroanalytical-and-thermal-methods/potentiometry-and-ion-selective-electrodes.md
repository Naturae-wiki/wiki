---
id: analytical-chemistry/electroanalytical-and-thermal-methods/potentiometry-and-ion-selective-electrodes
title: "Potentiometry and ion-selective electrodes"
summary: "Measuring activities from a voltage at zero current, reference electrodes, the glass pH electrode and its errors."
prerequisites: [physical-chemistry/electrochemistry/nernst-equation, physical-chemistry/electrochemistry/activity-and-ionic-strength]
tags: [analytical-chemistry, electrochemistry, potentiometry, ion-selective-electrode, ph-measurement]
aliases: [potenziometria, elettrodo a vetro, elettrodi ionoselettivi]
references:
  - title: "Solid-Contact Ion-Selective Electrodes: Response Mechanisms, Transducer Materials and Wearable Sensors"
    author: "Yan Lyu, Shiyu Gan, Yu Bao, Lijie Zhong, Jianan Xu, Wei Wang, Zhenbang Liu, Yingming Ma, Guifu Yang, Li Niu"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC7345918/"
    license: "CC-BY-4.0"
    note: "Cell voltage as the sum of phase boundary potentials, and the resulting Nernstian response to the ion in solution."
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "Standard potential of the silver chloride electrode used for the reference electrode."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A voltmeter can tell how much of an ion is dissolved in a sample without consuming it. Two electrodes dip into the solution. One keeps a constant potential; the other has a potential that depends on the ion of interest. The difference between them, read while practically no current flows, gives the activity of the ion through a logarithm. This is **potentiometry**, and the pH meter is its most familiar instrument.

The logarithm explains both the strength and the weakness of the method. One calibration can cover many powers of ten in concentration, but a small error in the voltage becomes a constant *relative* error in the result.

## A cell read at zero current

The measured voltage is

$$
E_\text{cell} = E_\text{ind} - E_\text{ref} + E_j
$$

where $E_\text{ind}$ is the potential of the **indicator electrode**, $E_\text{ref}$ that of the **reference electrode**, and $E_j$ the *liquid junction potential*. The last arises where two different solutions meet, because their ions diffuse at different speeds. All are in volts.

The current must be negligible for two reasons. The [Nernst equation](../../physical-chemistry/electrochemistry/nernst-equation.md) holds at equilibrium, and a current $I$ through a cell of internal resistance $R_s$ loses the voltage $IR_s$. A voltmeter with input resistance $R_m$ reads the fraction $R_m/(R_m+R_s)$ of the true value. Suppose that $R_s = 10^8\unit{\Omega}$, a plausible size for a glass membrane, and that the true voltage is $0.400\unit{V}$. A meter with $R_m=10^{12}\unit{\Omega}$ is wrong by $0.04\unit{mV}$. One with $R_m = 10^7\unit{\Omega}$ would show only $0.036\unit{V}$.

## The reference electrode

A good reference has a potential set by species whose activities do not change. In the silver chloride electrode a silver wire coated with $\mathrm{AgCl}$ dips into a chloride solution:

$$
\mathrm{AgCl(s) + e^- \rightleftharpoons Ag(s) + Cl^-(aq)}, \qquad E = E^\circ - \frac{RT}{F}\ln a_{\mathrm{Cl^-}}
$$

with $E^\circ = 0.2223\unit{V}$ at $25\unit{°C}$. The two solids have activity 1, so a fixed chloride activity fixes the potential. For $a_{\mathrm{Cl^-}} = 0.10$ it is $0.2223+0.0592 = 0.2815\unit{V}$. The *calomel electrode* uses mercury and $\mathrm{Hg_2Cl_2}$ in the same way.

The inner chloride solution touches the sample through a porous plug or a salt bridge. Concentrated potassium chloride is the usual filling, since $\mathrm{K^+}$ and $\mathrm{Cl^-}$ have nearly equal mobilities. This keeps $E_j$ small, typically a few millivolts, though not zero and not exactly constant from one sample to the next.

## How a membrane responds to an ion

A metal can indicate its own ions, as silver does for $\mathrm{Ag^+}$. An **ion-selective electrode** works differently: no electron transfer with the sample is needed. A membrane separates the sample from an inner solution of fixed composition, and one ion can enter its surface.

Let the ion have charge number $z$ and activity $a$ in the sample. A few ions cross the boundary until the electrical force stops further transfer. At equilibrium the electrochemical potential of the ion is the same on both sides:

$$
\mu^\circ_s + RT\ln a + zF\phi_s = \mu^\circ_m + RT\ln a_m + zF\phi_m
$$

Here $s$ is the solution, $m$ the membrane surface, $\phi$ the electric potential and $a_m$ the activity of the ion in the membrane. Solving for the step at the boundary,

$$
\phi_m-\phi_s = \text{const} + \frac{RT}{zF}\ln\frac{a}{a_m}
$$

If $a_m$ is fixed by the composition of the membrane, it joins the constant. The other boundary, facing the inner solution, is constant too. Adding all the steps,

$$
E_\text{cell} = E_0 + \frac{RT}{zF}\ln a
$$

At $25\unit{°C}$ the slope is $59.16/z$ millivolts per tenfold change of activity: positive for cations, negative for anions, and half as large for ions with two charges. $E_0$ gathers the reference, the inner boundary and the junction. It is found by calibration, not calculated.

## The glass electrode

The pH electrode has a thin bulb of a special silicate glass. In water its surfaces hydrate, and the negative sites of the silicate network, $\mathrm{SiO^-}$, bind hydrogen ions far more strongly than other cations. The number of sites is fixed, so the condition of constant $a_m$ is met. With $\mathrm{pH} = -\log_{10}a_{\mathrm{H^+}}$,

$$
E_\text{cell} = E_0 - \frac{2.303RT}{F}\,\mathrm{pH}
$$

Hydrogen ions need not travel through the glass. Each surface settles its own equilibrium, and the small current needed by the meter is carried inside mostly by the alkali ions of the glass.

![Left: scheme of a pH measurement. A glass electrode, with a silver chloride wire in an inner solution, and a reference electrode with a porous plug dip into the same sample and are joined by a voltmeter of high resistance. Right: calculated response relative to pH 8 at 25 °C for a selectivity coefficient of 10 to the power minus 12. The ideal line falls by 59.16 mV per pH unit; with sodium activity 0.1 and 1 the curves bend away and flatten in strongly basic solution.](../../../figures/analytical-chemistry/electroanalytical-and-thermal-methods/glass-electrode-response.svg)

## Selectivity and the alkaline error

No membrane admits one ion alone. In a basic solution hydrogen ions are rare, and sodium ions take some of the sites:

$$
\mathrm{H^+(glass)+Na^+(aq)\rightleftharpoons Na^+(glass)+H^+(aq)}, \qquad K = \frac{x_\mathrm{Na}\,a_\mathrm{H}}{x_\mathrm{H}\,a_\mathrm{Na}}
$$

where $x_\mathrm{H}$ and $x_\mathrm{Na}$ are the fractions of sites occupied, with $x_\mathrm{H}+x_\mathrm{Na}=1$. Substituting $x_\mathrm{Na}$ gives $x_\mathrm{H} = a_\mathrm{H}/(a_\mathrm{H}+Ka_\mathrm{Na})$. The boundary potential depends on $a_\mathrm{H}/x_\mathrm{H}$, hence

$$
E_\text{cell} = E_0 + \frac{RT}{F}\ln\left(a_\mathrm{H}+K\,a_\mathrm{Na}\right)
$$

This is the simplest form of the **Nikolsky-Eisenman equation**, and $K$ is here the *selectivity coefficient*. In practice $K$ also contains the mobilities of the ions in the membrane and is measured.

Take $K = 10^{-12}$ and $a_\mathrm{Na}=0.10$. At pH 7 the additional term $10^{-13}$ is invisible next to $10^{-7}$. At pH 12 the electrode sees $1.1\times10^{-12}$ and reports pH $11.96$; at pH 13 it sees $2\times10^{-13}$ and reports $12.70$. The reading is too low: this is the **alkaline** or **sodium error**. Glasses in which lithium replaces sodium reduce it. In very acidic solutions there is a deviation of the opposite sign, the *acid error*, which this equation does not describe.

## Worked example: calibrating a pH meter

At $25\unit{°C}$ an electrode gives $+165.0\unit{mV}$ in a buffer of pH $4.00$ and $-9.0\unit{mV}$ in one of pH $7.00$. An unknown gives $-60.5\unit{mV}$.

1. Slope: $(165.0+9.0)/3.00 = 58.0\unit{mV}$ per pH unit, $98\%$ of the theoretical value. The electrode is in good condition.
2. Unknown: $\mathrm{pH} = 7.00 + (60.5-9.0)/58.0 = 7.89$.
3. Check: a more negative voltage must mean a more basic solution, as found. The result lies outside the two buffers, so a third buffer near pH 9 or 10 would be a sensible addition.

## Worked example: fluoride

A crystal of lanthanum fluoride conducts fluoride ions and serves as a membrane for them. Two standards, $1.0\times10^{-3}$ and $1.0\times10^{-5}\unit{mol/L}$, give $52.5$ and $170.0\unit{mV}$. The slope is $-58.75\unit{mV}$ per decade, negative as expected for an anion. A sample giving $131.0\unit{mV}$ has

$$
-\log_{10}\frac{c}{c^\circ} = 3 + \frac{131.0-52.5}{58.75} = 4.34, \qquad c = 4.6\times10^{-5}\unit{mol/L}
$$

Why may we write a concentration when the electrode responds to activity? Because the same excess of an inert salt is added to standards and sample. The [ionic strength](../../physical-chemistry/electrochemistry/activity-and-ionic-strength.md), and with it the activity coefficient $\gamma$, is then the same in all of them, and $\log\gamma$ disappears into $E_0$. A buffer in the same mixture keeps the solution from being so acidic that fluoride becomes $\mathrm{HF}$, which the membrane does not see.

## What a millivolt is worth

Differentiating the response gives

$$
\frac{\Delta a}{a} = \frac{zF}{RT}\,\Delta E
$$

One millivolt at $25\unit{°C}$ corresponds to about $3.9\%$ for an ion with one charge and $7.8\%$ for one with two. The error is the same percentage at every concentration. Direct potentiometry is thus excellent for wide ranges and modest in precision. When precision matters, the electrode is used to find the end point of a titration, where only a sudden *change* of voltage counts.

## Common mistakes and limits

- **Reading a concentration directly.** The electrode responds to the activity of the *free* ion. Metal ions bound in complexes are not counted.
- **Forgetting temperature.** The slope is $56.2\unit{mV}$ at $10\unit{°C}$ and $61.5\unit{mV}$ at $37\unit{°C}$. The meter can correct the slope, not the real change of the pH of the sample.
- **Letting the bulb dry.** Without its hydrated layer the glass responds slowly and drifts.
- **Trusting very dilute solutions.** Below a detection limit, set by interfering ions and by ions released from the membrane, the voltage no longer changes.
- **Quoting pH to three decimals.** An uncertainty of $1\unit{mV}$ in the junction potential is already $0.017$ pH units.

## Connections

The page applies the [Nernst equation](../../physical-chemistry/electrochemistry/nernst-equation.md) to a boundary crossed by ions instead of electrons. The same logarithm of an activity ratio appears in the potential across a cell membrane. Potentiometric detection of end points serves *acid-base titrations* and *redox titrations*. *Voltammetry* takes the opposite approach: it imposes the potential and measures the current.
