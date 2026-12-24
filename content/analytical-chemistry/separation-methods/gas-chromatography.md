---
id: analytical-chemistry/separation-methods/gas-chromatography
title: "Gas chromatography"
summary: "Separation of volatile compounds in a carrier gas, stationary phases, temperature programmes, detectors and retention indices."
prerequisites: [analytical-chemistry/separation-methods/van-deemter-equation]
tags: [analytical-chemistry, separation-methods, gas-chromatography, retention-index, detectors]
aliases: [gascromatografia, cromatografia in fase gassosa, indice di Kováts]
references:
  - title: "AIRI: Predicting Retention Indices and their Uncertainties using Artificial Intelligence"
    author: "Lewis Y. Geer, Stephen E. Stein, William Gary Mallard, Douglas J. Slotta"
    url: "https://arxiv.org/abs/2401.01506"
    license: "CC0-1.0"
    note: "Kováts retention index as a quantity measured by gas chromatography, used with libraries of electron-ionisation mass spectra to identify compounds; polar and nonpolar columns."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In gas chromatography a mixture is carried through a long, narrow tube by a stream of gas. The inside of the tube is lined with a thin film of a substance that does not evaporate, the stationary phase. A molecule in the gas moves along with it; a molecule dissolved in the film stands still. Each molecule passes from one to the other many thousands of times on its way, and what decides its arrival time is the fraction of time spent in the gas.

The gas is mostly a vehicle. At the pressures in use it hardly interacts with the sample, so, unlike in liquid chromatography, changing it does little to the order of the peaks. The two real controls are the chemistry of the film and the temperature.

## Retention in a gas stream

Let $c_s$ and $c_m$ be the equilibrium concentrations of a compound in the stationary phase and in the gas, and $V_s$ and $V_m$ the volumes of the two phases. The distribution constant is $K = c_s/c_m$, and the retention factor $k$, the ratio of the amounts, is

$$
k = \frac{c_sV_s}{c_mV_m} = \frac{K}{\beta},\qquad \beta = \frac{V_m}{V_s}
$$

where $\beta$ is the **phase ratio**. A molecule spends the fraction $1/(1+k)$ of its time in the gas, so it moves at that fraction of the gas speed. If the gas crosses the column in the hold-up time $t_0$, the compound appears at

$$
t_R = t_0(1+k),\qquad t_R' = t_R - t_0 = t_0k
$$

and $t_R'$ is the **adjusted retention time**. For a tube of inner diameter $d_c$ with a film of thickness $d_f \ll d_c$, the gas fills $\pi d_c^2L/4$ and the film about $\pi d_cd_fL$, so that $\beta = d_c/(4d_f)$. A tube of $0.25\unit{mm}$ with a film of $0.25\unit{\mu m}$ has $\beta = 250$. Compounds are therefore usefully retained only if they are hundreds of times more concentrated in the film than in the gas. A thicker film lowers $\beta$ and holds back very volatile compounds.

## The column and the gas

Most analytical columns today are open capillaries of fused silica, tens of metres long and a few tenths of a millimetre wide. An empty tube has no packing, so the path-difference term of the [van Deemter equation](van-deemter-equation.md) vanishes. What remains is diffusion along the tube, which is important because diffusion in gases is fast, and the time needed to cross the tube and the film.

The usual carrier gases are helium, hydrogen and nitrogen. The choice acts mostly on speed. Solutes diffuse faster in the light gases, helium and hydrogen, so exchange with the film keeps up with a higher flow and the analysis takes less time. In nitrogen the lowest plate height can be slightly better, but it is reached at a slow flow and is lost quickly when the flow is raised.

The film is generally a polymer bonded to the wall. Its choice follows the rule that like dissolves like:

- on **nonpolar** films, such as polydimethylsiloxane, only weak dispersion forces act, and compounds emerge roughly in the order of their boiling points;
- on **polar** films, such as polyethylene glycol, dipoles and hydrogen bonds matter as well. Alcohols are held much longer than hydrocarbons of similar boiling point;
- on **chiral** films, which contain a single enantiomer of a chiral selector, mirror-image molecules can be separated.

## Temperature and programmes

Passing from gas to film releases heat, much as condensation does. Let $\Delta H$ be the molar enthalpy of this transfer, a negative quantity. The van 't Hoff relation, with a small correction from the expansion of the gas neglected, gives

$$
\ln k = -\frac{\Delta H}{RT} + C
$$

where $R = 8.314\unit{J\,mol^{-1}\,K^{-1}}$, $T$ is the absolute temperature, and $C$ contains the entropy of transfer and the phase ratio. Differentiating,

$$
\frac{\dd\ln k}{\dd T} = \frac{\Delta H}{RT^2} < 0
$$

Warming always lowers $k$ when $\Delta H$ is negative. The increase $\delta T$ that halves $k$ is about $RT^2\ln2/|\Delta H|$. For $\Delta H = -53\unit{kJ/mol}$ near $120\,^\circ\mathrm{C}$ ($393\unit{K}$) this is $17\unit{K}$. The retention factor is thus very sensitive, and the oven must be held steady to a small fraction of a degree if times are to be reproducible.

It also explains the central difficulty of the method. In a series such as the linear alkanes, each added $\mathrm{CH_2}$ group makes $\Delta H$ more negative by a similar amount, and $k$ is multiplied by a nearly constant factor. At a fixed temperature arrival times grow geometrically: the first peaks crowd together while the last are late, broad and low.

The remedy is a **temperature programme**. The oven starts cool, so that light compounds separate, and is then warmed steadily. A heavy compound at first hardly moves; when the oven reaches a suitable temperature, its $k$ falls and it travels to the end. In a changing temperature the fraction of the column crossed in a time $\dd t$ is $\dd t/[t_0(1+k)]$, and the compound leaves when the fractions add up to one:

$$
\int_0^{t_R}\frac{\dd t}{t_0\,[1+k(T(t))]} = 1
$$

For constant $k$ this returns $t_R = t_0(1+k)$, as it should.

![Two computed chromatograms of the linear alkanes with 8 to 13 carbon atoms. Top, at a constant 120 °C: the first peaks are close together, and the spacing roughly doubles from one peak to the next, up to 24.6 minutes for the last, broad peak. Bottom, with a ramp of 10 K per minute from 60 °C: the peaks are almost evenly spaced, equally sharp, and all emerge within 12 minutes.](../../../figures/analytical-chemistry/separation-methods/isothermal-and-programmed-chromatograms.svg)

The figure solves this equation for a model series with $\Delta H = -(9+4n)\unit{kJ/mol}$, where $n$ is the number of carbon atoms, $C = -(9+n/2)$ and $t_0 = 1\unit{min}$, taken as constant. These are plausible model values, not measured data. With the ramp each compound leaves with nearly the same $k$, between 1.4 and 2.0, and this is why the peaks have similar widths.

## Injectors and detectors

The sample must enter as a short plug of vapour. It is usually evaporated in a heated chamber. A capillary film can hold very little, so in **split** injection only a small, fixed fraction enters the column and the rest is vented. For traces, **splitless** injection sends nearly all of the vapour in, and a cool column at the start gathers it into a narrow band.

At the outlet a detector turns the emerging compound into a signal:

- **Flame ionisation:** a hydrogen flame burns the compound, and carbon atoms bound to hydrogen give a few ions, collected as a current. The response is roughly proportional to the mass of such carbon. Water, nitrogen and carbon dioxide give almost none.
- **Thermal conductivity:** a heated wire loses less heat when a compound dilutes helium or hydrogen, which conduct heat very well. It is universal, leaves the sample intact, and is less sensitive.
- **Electron capture:** molecules that bind electrons, such as those with several halogen atoms, reduce a steady current. It is extremely sensitive to them and nearly blind to hydrocarbons.
- **Mass spectrometry:** each peak is broken into ions, whose pattern helps to identify it.

Since responses differ between compounds, peak areas are not proportions until each one has been calibrated.

## Retention indices

A retention time belongs to one column on one day. A scale that travels better uses the linear alkanes as milestones. Because $\ln t_R'$ at constant temperature grows almost linearly with $n$, one defines the **Kováts index** of a compound $x$ that emerges between the alkanes with $n$ and $n+1$ carbon atoms:

$$
I = 100\left[n + \frac{\ln t_{R,x}'-\ln t_{R,n}'}{\ln t_{R,n+1}'-\ln t_{R,n}'}\right]
$$

By definition octane has $I=800$ and nonane $I = 900$, on any column and at any temperature.

**Worked example.** At constant temperature, with $t_0 = 60.0\unit{s}$, nonane appears at $138.3\unit{s}$, an unknown at $195.0\unit{s}$ and decane at $221.5\unit{s}$. The adjusted times are $78.3$, $135.0$ and $161.5\unit{s}$. Then

$$
I = 100\left[9+\frac{\ln(135.0/78.3)}{\ln(161.5/78.3)}\right] = 100\left[9+\frac{0.545}{0.724}\right] = 975
$$

**Check.** Only ratios of adjusted times appear, and $t_R' = t_0K/\beta$. A longer column, a faster flow or a thicker film multiplies all three times by one factor, which cancels. The index still depends on the kind of film, and slightly on temperature. In a linear ramp retention times themselves are nearly evenly spaced, and a similar index uses times instead of logarithms.

## Common mistakes and limits

- **Forgetting to subtract $t_0$.** The logarithms are linear for adjusted times only.
- **Injecting what cannot evaporate.** The compound must have some vapour pressure and survive heating, typically below about $350\,^\circ\mathrm{C}$. Salts, sugars and proteins do not pass as they are; some molecules can first be converted into more volatile derivatives.
- **Taking equal times as proof of identity.** Different compounds can share an index. Agreement on two different films, or together with a mass spectrum, is much stronger evidence.
- **Saying that a compound must boil to pass.** It needs only a sufficient vapour pressure: many leave the column well below their boiling points.
- **Overloading.** With too much sample the film is no longer dilute, peaks become asymmetric and their times shift.

## Connections

The page applies the theory of band broadening to a mobile phase that diffuses quickly and barely interacts. In *liquid chromatography* the mobile phase takes part in the chemistry, and a gradient of composition plays the role of the temperature programme. Peak areas become amounts through *calibration and standards*, most often with an internal standard, and the coupling with *mass spectrometry* is one of the most used tools for identifying volatile substances.
