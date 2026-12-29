---
id: environmental-chemistry/water-and-carbon/carbonate-system-and-ocean-acidification
title: Carbonate system and ocean acidification
summary: Dissolved carbon dioxide, bicarbonate and carbonate in natural waters, alkalinity as the quantity that fixes their balance, and why rising carbon dioxide in air lowers the pH of the sea and the carbonate available to shells.
prerequisites: [general-chemistry/equilibrium-acids-and-bases/polyprotic-acids, general-chemistry/equilibrium-acids-and-bases/solubility-equilibria, thermodynamics/open-and-chemical-systems/solutions]
tags: [environmental-chemistry, carbonate-system, alkalinity, ocean-acidification, carbon-dioxide]
aliases: [sistema dei carbonati, acidificazione degli oceani, alcalinità]
references:
  - title: "Chemistry 2e, Polyprotic Acids"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68807/index.cnxml
    license: CC-BY-4.0
    note: Checked the two ionization constants of carbonic acid, 4.3e-7 and 4.7e-11, and the treatment of dissolved carbon dioxide as carbonic acid.
  - title: "Chemistry 2e, Coupled Equilibria"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68814/index.cnxml
    license: CC-BY-4.0
    note: Checked the Ksp of calcium carbonate, 8.7e-9, and the coupled reaction of calcite with hydronium ion, K = Ksp/Ka2, as used for coral reefs.
  - title: "Chemistry 2e, Solubility"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68782/index.cnxml
    license: CC-BY-4.0
    note: Checked the Henry's law constant of carbon dioxide in water, 3.4e-2 mol/L per atm at 25 C.
  - title: "Biology 2e, Biogeochemical Cycles"
    author: OpenStax
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66705/index.cnxml
    license: CC-BY-4.0
    note: Checked that more than 90 percent of the carbon in the ocean is bicarbonate and that shells of calcium carbonate settle to form limestone.
  - title: "Atmosphere of Earth"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Atmosphere_of_Earth
    license: CC-BY-SA-4.0
    note: Checked the present carbon dioxide content of dry air, about 0.04 percent or 400 ppm.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Carbon dioxide does not simply dissolve in water and stay there as a gas. Part of it reacts to give carbonic acid, which gives up one proton to become bicarbonate and a second to become carbonate. These three forms, together with the hydronium ion, make up the **carbonate system**, the chemistry that sets the pH of rivers, lakes and the sea and decides whether calcium carbonate shells grow or dissolve. The picture to keep in mind is a three-way balance whose position is pushed one way by the carbon dioxide in the air above and the other way by the dissolved bases that weathering of rocks has delivered. When the air gains carbon dioxide, the balance shifts towards the acid side: the pH falls and carbonate ions become scarcer. That shift, happening in the surface ocean, is called **ocean acidification**.

## The species and their equilibria

Three equilibria connect the gas to the ions. Carbon dioxide dissolves according to Henry's law, with a concentration proportional to its partial pressure $p$:

$$
[\mathrm{CO_2(aq)}] = K_\text{H}\,p, \qquad K_\text{H} = 3.4\times10^{-2}\unit{mol\,L^{-1}\,atm^{-1}}\ \text{at } 25\,^\circ\mathrm{C}.
$$

Only a small part of the dissolved gas is hydrated to $\mathrm{H_2CO_3}$, so it is conventional to lump the two together and treat their sum as "carbonic acid". With that convention the two acid steps are

$$
\mathrm{H_2CO_3 + H_2O \rightleftharpoons H_3O^+ + HCO_3^-}, \qquad K_{a1} = 4.3\times10^{-7},
$$

$$
\mathrm{HCO_3^- + H_2O \rightleftharpoons H_3O^+ + CO_3^{2-}}, \qquad K_{a2} = 4.7\times10^{-11},
$$

values for dilute fresh water at $25\,^\circ\mathrm{C}$. As for any [polyprotic acid](../../general-chemistry/equilibrium-acids-and-bases/polyprotic-acids.md), the fraction present as each species depends only on the pH. Bicarbonate dominates between $\mathrm{p}K_{a1} = 6.37$ and $\mathrm{p}K_{a2} = 10.33$, carbonic acid below, carbonate above. A fourth equilibrium links the system to solids:

$$
\mathrm{CaCO_3(s) \rightleftharpoons Ca^{2+} + CO_3^{2-}}, \qquad K_\text{sp} = 8.7\times10^{-9}.
$$

In seawater the high ionic strength lowers the activity coefficients of the ions, so the constants that apply to concentrations are noticeably different from the freshwater ones. The structure of the argument below is unchanged, but numbers for the real ocean must use constants measured in seawater, which also depend on temperature and salinity.

## Alkalinity: the quantity that fixes the pH

Two numbers fix the state of the system at a given temperature. One is the total dissolved inorganic carbon, $C_\text{T} = [\mathrm{H_2CO_3}] + [\mathrm{HCO_3^-}] + [\mathrm{CO_3^{2-}}]$. The other is the **alkalinity**, the amount of strong acid a litre of water can absorb before its carbonate and hydroxide are all converted to carbonic acid. For a solution containing only the carbonate system it is

$$
A = [\mathrm{HCO_3^-}] + 2[\mathrm{CO_3^{2-}}] + [\mathrm{OH^-}] - [\mathrm{H_3O^+}].
$$

The origin of this expression is the charge balance. Natural water carries cations such as $\mathrm{Ca^{2+}}$, $\mathrm{Mg^{2+}}$, $\mathrm{Na^+}$ and $\mathrm{K^+}$, delivered by weathering, and anions of strong acids such as $\mathrm{Cl^-}$ and $\mathrm{SO_4^{2-}}$. Electrical neutrality requires the total positive and negative charge to be equal. Moving every ion that does not take part in acid-base reactions to one side gives

$$
\sum(\text{charge of conservative cations}) - \sum(\text{charge of conservative anions}) = [\mathrm{HCO_3^-}] + 2[\mathrm{CO_3^{2-}}] + [\mathrm{OH^-}] - [\mathrm{H_3O^+}].
$$

The left side is the excess of base cations, set by the history of the water, and it does not change when carbon dioxide enters or leaves, because adding $\mathrm{CO_2}$ adds no charge. So alkalinity is conserved during gas exchange, while $C_\text{T}$ is not. This is the key to acidification: carbon dioxide raises $C_\text{T}$ at fixed $A$, and the pH must fall to keep the right side equal to the unchanged left side.

## Two waters, one change in the air

Compare pure water with a water of fixed alkalinity, both in equilibrium with air at $25\,^\circ\mathrm{C}$. Dry air now holds about $0.04$ percent carbon dioxide, or 400 ppm, so $p = 4.0\times10^{-4}\unit{atm}$ and

$$
[\mathrm{H_2CO_3}] = 3.4\times10^{-2}\times4.0\times10^{-4} = 1.36\times10^{-5}\unit{mol/L}.
$$

In pure water the only source of bicarbonate is the acid itself, so $[\mathrm{H_3O^+}] \approx [\mathrm{HCO_3^-}] = \sqrt{K_{a1}[\mathrm{H_2CO_3}]} = 2.42\times10^{-6}\unit{mol/L}$, pH 5.62. This is the familiar value for unpolluted rain treated on the [acid rain](../atmosphere-and-climate/acid-rain.md) page. Doubling the carbon dioxide doubles the acid, and the square root makes the pH fall by $\tfrac12\log_{10}2 = 0.15$.

Now take a water with $A = 1.0\times10^{-3}\unit{mol/L}$, an illustrative value typical of a moderately hard lake, chosen here for round numbers. At a pH near 8 the hydronium, hydroxide and carbonate terms are small beside bicarbonate, so $[\mathrm{HCO_3^-}] \approx A$ and the first equilibrium gives

$$
\mathrm{pH} = \mathrm{p}K_{a1} + \log_{10}\frac{[\mathrm{HCO_3^-}]}{[\mathrm{H_2CO_3}]} = 6.367 + \log_{10}\frac{1.0\times10^{-3}}{1.36\times10^{-5}} = 6.367 + 1.866 = 8.23.
$$

With bicarbonate pinned by the alkalinity, doubling the carbon dioxide doubles the denominator and lowers the pH by the full $\log_{10}2 = 0.30$, twice the drop in pure water. The carbonate ion follows from the second equilibrium, $[\mathrm{CO_3^{2-}}] = K_{a2}[\mathrm{HCO_3^-}]/[\mathrm{H_3O^+}]$. Since bicarbonate stays fixed and hydronium doubles, carbonate halves. The short program below solves the full charge balance without the approximations.

```python
from scipy.optimize import brentq
KH, K1, K2, Kw = 3.4e-2, 4.3e-7, 4.7e-11, 1.0e-14
def state(ppm, A):
    c = KH * ppm * 1e-6
    bal = lambda pH: (lambda h: c*K1/h + 2*c*K1*K2/h**2 + Kw/h - h - A)(10**-pH)
    pH = brentq(bal, 2, 12)
    return pH, c * K1 * K2 / 10**(-2 * pH)
for ppm in (400, 800):
    pH, co3 = state(ppm, 1e-3)
    print(f"{ppm} ppm: pH {pH:.2f}, carbonate {co3:.2e} mol/L, Omega {1e-3 * co3 / 8.7e-9:.2f}")
```

```output
400 ppm: pH 8.23, carbonate 7.76e-06 mol/L, Omega 0.89
800 ppm: pH 7.93, carbonate 3.95e-06 mol/L, Omega 0.45
```

The last column is the **saturation state** $\Omega = [\mathrm{Ca^{2+}}][\mathrm{CO_3^{2-}}]/K_\text{sp}$, computed for an illustrative calcium concentration of $1.0\times10^{-3}\unit{mol/L}$. Calcite tends to precipitate where $\Omega > 1$ and to dissolve where $\Omega < 1$. In this example water the doubling takes $\Omega$ from just below one to below one half.

![Computed pH at 25 °C of water in equilibrium with air, against the carbon dioxide content of the air on a logarithmic scale. The solid line is pure water, whose pH falls by 0.15 per doubling; the dashed line is water with an alkalinity of 1 mmol/L, whose pH is higher and falls by 0.30 per doubling. Dotted verticals mark 400 and 800 ppm.](../../../figures/environmental-chemistry/water-and-carbon/ph-against-carbon-dioxide.svg)

## Checks and limiting cases

The buffered result passes a dimensional check, since the logarithm contains a ratio of two concentrations. Two limits bracket it. With $A = 0$ the formula breaks down, because bicarbonate is no longer fixed, and the program returns the pure-water value 5.62, as it should. At very large alkalinity the pH rises towards $\mathrm{p}K_{a2}$, carbonate becomes a significant share of the carbon, and the simple relation $[\mathrm{HCO_3^-}] \approx A$ fails; the full charge balance handles that region. A last consistency check: at pH 8.23 the ratio $[\mathrm{CO_3^{2-}}]/[\mathrm{HCO_3^-}] = K_{a2}/[\mathrm{H_3O^+}] = 0.008$ and $[\mathrm{H_2CO_3}]/[\mathrm{HCO_3^-}] = 0.014$, so bicarbonate holds about 98 percent of the dissolved carbon. That agrees with the observation that more than 90 percent of the carbon in the ocean is bicarbonate.

## What acidification does to shells

The coupled equilibrium behind shell dissolution is obtained by adding the solubility reaction to the reverse of the second acid step:

$$
\mathrm{CaCO_3(s) + H_3O^+ \rightleftharpoons Ca^{2+} + HCO_3^- + H_2O}, \qquad K = \frac{K_\text{sp}}{K_{a2}} = \frac{8.7\times10^{-9}}{4.7\times10^{-11}} = 185.
$$

A constant much larger than $K_\text{sp}$ means that hydronium pulls carbonate out of the solid. Organisms that build calcite or aragonite skeletons, such as corals, many molluscs and some plankton, must work harder to calcify when $\Omega$ drops, and exposed carbonate can dissolve once it falls below one. The numbers for the real surface ocean differ because of its own constants and composition, but the direction of change is the one computed above: added carbon dioxide lowers carbonate at nearly constant alkalinity.

## Common misconceptions

"Acidification means the sea is becoming acidic." The surface ocean remains basic; the word describes the direction of change of pH, not a crossing of pH 7. "Carbonic acid is strong enough to dissolve shells by itself." Its first constant is small; what matters is the fall in carbonate ion and in $\Omega$, which at fixed alkalinity is inversely proportional to the carbon dioxide in the air. "Buffering means the pH cannot change." A buffer resists added strong acid, but carbon dioxide does not change alkalinity, so in a bicarbonate buffer each doubling of the gas costs a full 0.30 of pH, more than in unbuffered water. "Dissolved carbon dioxide and bicarbonate are the same thing." They respond oppositely to the pH, and confusing them hides the shift of carbon from carbonate to bicarbonate that drives the saturation state down.

## Connections

The page uses the stepwise constants of [polyprotic acids](../../general-chemistry/equilibrium-acids-and-bases/polyprotic-acids.md), the precipitation criterion of [solubility equilibria](../../general-chemistry/equilibrium-acids-and-bases/solubility-equilibria.md) and Henry's law from the treatment of [solutions](../../thermodynamics/open-and-chemical-systems/solutions.md). The same equilibria explain the scale left by hard water, treated in [water hardness and treatment](water-hardness-and-treatment.md). The planned page on the *global carbon cycle* uses the ocean's carbonate system as one of the largest reservoirs of carbon and asks how fast the sea can take up the carbon dioxide emitted by people.
