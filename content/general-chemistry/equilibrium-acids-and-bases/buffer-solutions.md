---
id: general-chemistry/equilibrium-acids-and-bases/buffer-solutions
title: "Buffer solutions"
summary: "Mixtures of a weak acid and its conjugate base that resist changes of pH, the Henderson-Hasselbalch equation and buffer capacity."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/weak-acids-and-bases]
tags: [acids-and-bases, buffers, henderson-hasselbalch, buffer-capacity, ph]
aliases: ["Soluzioni tampone", "Equazione di Henderson-Hasselbalch", "Potere tampone"]
references:
  - title: "Chemistry 2e, Buffers"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68808/index.cnxml"
    license: "CC-BY-4.0"
    note: "How a buffer works, Henderson-Hasselbalch equation and its history, 10% rule, carbonate pair in blood and its regulation by breathing."
  - title: "Chemistry 2e, Ionization Constants of Weak Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68866/index.cnxml"
    license: "CC-BY-4.0"
    note: "Ka at 25 °C of ethanoic acid and of the hydrogensulfate ion."
  - title: "Chemistry 2e, Ionization Constants of Weak Bases"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68867/index.cnxml"
    license: "CC-BY-4.0"
    note: "Kb of ammonia at 25 °C."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Add a hundredth of a mole of hydrochloric acid to a litre of pure water and the pH drops from 7 to 2. Add the same amount to a litre of a suitable mixture of ethanoic acid (acetic acid) and sodium ethanoate and the pH moves by about 0.06. The mixture is a **buffer solution**: one that contains, in comparable amounts, a weak acid and its conjugate base.

Think of the pair as two reserves. The weak acid $\mathrm{HA}$ is a reserve of protons, ready to neutralise added base. Its conjugate base $\mathrm{A^-}$ is a reserve of proton acceptors, ready to take up added acid. As long as both reserves are large compared with what is added, their *ratio* hardly changes, and it is the ratio that sets the pH.

## What happens when acid or base is added

A strong acid delivers $\mathrm{H_3O^+}$, a strong base $\mathrm{OH^-}$. Each reacts almost completely with one member of the pair:

$$
\begin{aligned}
\mathrm{H_3O^+ + A^-} &\rightarrow \mathrm{HA + H_2O}\\
\mathrm{OH^- + HA} &\rightarrow \mathrm{A^- + H_2O}
\end{aligned}
$$

The first is the dissociation of the acid run backwards, with constant $1/K_\text{a}$. For ethanoic acid ($K_\text{a} = 1.8\times10^{-5}$ at $25\unit{^\circ C}$) that is $5.6\times10^{4}$. The second has constant $K_\text{a}/K_\text{w} = 1.8\times10^{9}$. Both are large, so the added strong acid or base is converted into its weak counterpart, and only a trace remains as free $\mathrm{H_3O^+}$ or $\mathrm{OH^-}$.

Both members are needed. A solution of ethanoic acid alone has plenty of protons to give, but few ethanoate ions, so it resists added acid badly.

## The Henderson-Hasselbalch equation

Start from the [acid dissociation constant](weak-acids-and-bases.md), with concentrations divided by $1\unit{mol/L}$ so that every quantity is a pure number:

$$
K_\text{a} = \frac{[\mathrm{H_3O^+}][\mathrm{A^-}]}{[\mathrm{HA}]}
\quad\Rightarrow\quad
[\mathrm{H_3O^+}] = K_\text{a}\,\frac{[\mathrm{HA}]}{[\mathrm{A^-}]}
$$

Take $-\log_{10}$ of both sides and turn the fraction over, which changes the sign of its logarithm:

$$
\mathrm{pH} = \mathrm{p}K_\text{a} + \log_{10}\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}
$$

This is the **Henderson-Hasselbalch equation**, after Lawrence Henderson, who wrote the relation in 1908, and Karl Hasselbalch, who put it in logarithmic form in 1916. With *equilibrium* concentrations it is only the definition of $K_\text{a}$ in another form.

It becomes a practical tool through an approximation. Suppose the solution was made with concentrations $c_\text{a}$ of acid and $c_\text{b}$ of conjugate base. Charge balance, with the spectator cation (such as $\mathrm{Na^+}$) at concentration $c_\text{b}$, reads $[\mathrm{H_3O^+}] + c_\text{b} = [\mathrm{A^-}] + [\mathrm{OH^-}]$, so

$$
[\mathrm{A^-}] = c_\text{b} + [\mathrm{H_3O^+}] - [\mathrm{OH^-}], \qquad
[\mathrm{HA}] = c_\text{a} - [\mathrm{H_3O^+}] + [\mathrm{OH^-}]
$$

The second follows because the total $c_\text{a}+c_\text{b}$ is fixed. If $c_\text{a}$ and $c_\text{b}$ are both much larger than $[\mathrm{H_3O^+}]$ and $[\mathrm{OH^-}]$, then $[\mathrm{A^-}]\approx c_\text{b}$ and $[\mathrm{HA}]\approx c_\text{a}$, and the amounts put in can be used directly. Each member suppresses the reaction of the other with water, an example of *Le Chatelier's principle* known as the common-ion effect.

Three consequences are worth remembering:

- With equal amounts, $\mathrm{pH} = \mathrm{p}K_\text{a}$.
- A tenfold change of the ratio shifts the pH by one unit. The useful range of a buffer is therefore about $\mathrm{p}K_\text{a}\pm1$: beyond it, one reserve is less than a tenth of the other.
- Both species share the same volume, so the ratio of concentrations equals the ratio of amounts in moles. To a first approximation, diluting a buffer leaves its pH unchanged.

## Worked example: adding strong acid

One litre of solution contains $0.120\unit{mol}$ of ethanoic acid and $0.200\unit{mol}$ of sodium ethanoate. With $\mathrm{p}K_\text{a} = 4.745$,

$$
\mathrm{pH} = 4.745 + \log_{10}\frac{0.200}{0.120} = 4.745 + 0.222 = 4.97
$$

Now $0.010\unit{mol}$ of hydrochloric acid is added, with negligible change of volume. First the reaction, in moles: ethanoate falls to $0.190$, ethanoic acid rises to $0.130$. Then the equilibrium:

$$
\mathrm{pH} = 4.745 + \log_{10}\frac{0.190}{0.130} = 4.91
$$

The pH has fallen by 0.06. If $0.010\unit{mol}$ of sodium hydroxide is added instead, the amounts become $0.210$ and $0.110$ and the pH is 5.03. A numerical solution of the full charge balance gives the same values to within 0.0001, so the approximation is excellent here.

The protection has an end. After $0.15\unit{mol}$ of acid the pH is 4.01. After $0.20\unit{mol}$ all the ethanoate has been used, and the pH, now that of $0.32\unit{mol/L}$ ethanoic acid, is 2.62. Another $0.02\unit{mol}$ takes it to 1.69.

**Choosing a ratio.** For a buffer of pH 9.00, the pair $\mathrm{NH_4^+}/\mathrm{NH_3}$ is suitable: $K_\text{a} = K_\text{w}/K_\text{b} = 1.0\times10^{-14}/1.8\times10^{-5}$ gives $\mathrm{p}K_\text{a} = 9.255$. The equation then requires $[\mathrm{NH_3}]/[\mathrm{NH_4^+}] = 10^{9.000-9.255} = 0.56$, so 36% of the total must be ammonia.

## Buffer capacity

The ratio fixes the pH; the total quantity fixes how much acid or base can be absorbed. To measure this, let $b$ be the concentration of strong base added. The **buffer capacity** is

$$
\beta = \frac{\dd b}{\dd(\mathrm{pH})}
$$

in $\mathrm{mol/L}$ per unit of pH. Some textbooks instead define the capacity as the amount that changes the pH by one whole unit. Added strong acid counts as negative $b$.

For a weak acid of total concentration $c = c_\text{a}+c_\text{b}$ write $h=[\mathrm{H_3O^+}]$. Starting from the pure acid plus an amount $b$ of base, the charge balance is $h + b = K_\text{w}/h + cK_\text{a}/(K_\text{a}+h)$, or

$$
b = \frac{K_\text{w}}{h} - h + \frac{cK_\text{a}}{K_\text{a}+h}
$$

Since $h = 10^{-\mathrm{pH}}$, we have $\dd h/\dd(\mathrm{pH}) = -h\ln10$, and the chain rule $\beta = -h\ln 10\,(\dd b/\dd h)$ gives

$$
\beta = \ln10\left[\frac{K_\text{w}}{h} + h + \frac{cK_\text{a}h}{(K_\text{a}+h)^2}\right]
$$

The first two terms belong to water and matter only at high or low pH. The third belongs to the buffer. In terms of the two members it equals $\ln10\,[\mathrm{HA}][\mathrm{A^-}]/c$, which shows at once that both must be present. For a given $c$ it is largest when $h=K_\text{a}$, at $\mathrm{pH}=\mathrm{p}K_\text{a}$, where

$$
\beta_\text{max} \approx \frac{\ln 10}{4}\,c = 0.576\,c
$$

One pH unit away from $\mathrm{p}K_\text{a}$ the buffer term is down to 33% of its maximum, two units away to 4%.

![Buffer capacity against pH at 25 °C for ethanoic acid and ethanoate at total concentrations of 0.20 and 0.10 mol/L. Each curve peaks at the pKa, 4.74, inside the shaded useful range, and doubling the concentration doubles the peak. The dotted curve, for strong acid or base alone, is negligible in the middle and rises at both ends of the scale.](../../../figures/general-chemistry/equilibrium-acids-and-bases/buffer-capacity-against-ph.svg)

**Check against the example.** For the solution above, $\beta \approx 2.303\times0.120\times0.200/0.320 = 0.173$. Adding $0.010\unit{mol/L}$ of acid should then change the pH by about $-0.010/0.173 = -0.058$, in agreement with the drop from 4.97 to 4.91. Pure water at pH 7 has $\beta = 4.6\times10^{-7}$, which is why its pH is so easily upset.

## Limits and common mistakes

- **Using the equation outside its range.** For equal concentrations of $0.010\unit{mol/L}$ of $\mathrm{HSO_4^-}$ and $\mathrm{SO_4^{2-}}$ ($K_\text{a} = 1.2\times10^{-2}$) it predicts pH 1.92. That would mean $0.012\unit{mol/L}$ of $\mathrm{H_3O^+}$, more than the acid present. Solving the charge balance gives pH 2.34.
- **Skipping the stoichiometry.** Let the strong acid or base react completely first, and only then use the ratio.
- **Inverting the ratio.** The base goes on top: more $\mathrm{A^-}$ means a higher pH.
- **Expecting a constant pH.** A buffer reduces changes; it does not prevent them.
- **Thinking dilution is harmless.** The pH stays nearly the same, but the capacity falls in proportion to the concentration. In the example, a thousandfold dilution moves the pH only from 4.97 to 5.02 while $\beta$ drops by a factor of nearly a thousand.
- **Ignoring temperature and ions.** $K_\text{a}$ depends on temperature, and in solutions with many ions the activities differ from concentrations, so a measured pH can differ from the calculated one by a tenth of a unit or more.

One important buffer seems to break the rules. In blood, hydrogencarbonate outnumbers dissolved carbon dioxide and carbonic acid by about 20 to 1, far from the ideal ratio of 1. The system works because it is open: breathing removes the carbon dioxide formed when acid is added, so its concentration does not build up as it would in a closed flask.

## Connections

A buffer is a [weak acid equilibrium](weak-acids-and-bases.md) with both partners supplied from outside. In *acid-base titrations* the flat part of the curve of a weak acid is its buffer region, with the point of smallest slope near $\mathrm{pH}=\mathrm{p}K_\text{a}$. *Polyprotic acids* offer one buffer region per well-separated step; phosphate is a common choice near pH 7. In biochemistry, buffers keep enzymes and proteins in the range of pH where they work.
