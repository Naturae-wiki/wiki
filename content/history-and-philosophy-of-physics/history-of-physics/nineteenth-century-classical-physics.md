---
id: history-and-philosophy-of-physics/history-of-physics/nineteenth-century-classical-physics
title: "Nineteenth-century classical physics"
summary: "The consolidation of thermodynamics, electromagnetism and optics, and the cracks that preceded modern physics."
prerequisites: [history-and-philosophy-of-physics/history-of-physics/scientific-revolution]
tags: [history-of-physics, thermodynamics, electromagnetism, maxwell, ether]
aliases: [fisica classica dell'Ottocento, storia della fisica classica]
references:
  - title: "A Review on the Properties and Nature of Light"
    author: "Prachurjo Dutta Roy"
    url: "https://arxiv.org/abs/2610.13932"
    license: "CC-BY-SA-4.0"
    note: "Checked the Weber and Kohlrausch, Fizeau and Foucault values, Maxwell's use of them, Young, Poisson's spot, and the predicted ether shift of 0.4 fringe."
  - title: "Lord Kelvin's Second Cloud"
    author: "Gilles Montambaux"
    url: "https://arxiv.org/abs/2603.16902"
    license: "CC0-1.0"
    note: "Checked the date and content of Kelvin's 1900 lecture, the misattributed quotation, and the heat capacities of solids and diatomic gases."
  - title: "Michelson–Morley experiment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Michelson%E2%80%93Morley_experiment"
    license: "CC-BY-SA-4.0"
    note: "Checked the year, the 11 m path, the light sources, the expected shift, the limits reported on the displacement and on the speed, and the contraction hypothesis."
  - title: "History of electromagnetic theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/History_of_electromagnetic_theory"
    license: "CC-BY-SA-4.0"
    note: "Checked the dates of Volta's pile, Oersted's and Faraday's discoveries, Maxwell's papers of the 1860s and Hertz's waves."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At the start of the nineteenth century, heat, electricity, magnetism and light were separate subjects, each usually explained by its own invisible fluid, particles or medium. By its end they had been gathered into two great structures: thermodynamics, with a statistical theory of molecules beneath it, and the electromagnetic theory of light. Together with Newton's mechanics these form what we now call *classical physics*. The picture to keep in mind is of rivers joining. The most striking junction came from a laboratory measurement of electric charge that produced, unexpectedly, the speed of light. We can redo that argument here, and then look at the two places where the new structure refused to fit.

## The idea in words

The [scientific revolution](scientific-revolution.md) had shown how to treat motion and gravitation with mathematical laws. The nineteenth century extended the programme in three ways.

- **Conversion.** Heat, work, electric current and chemical change were found to turn into one another at fixed rates. Energy became the common currency.
- **Fields.** Electric and magnetic actions came to be described by quantities filling the space between bodies, not only by forces between distant bodies.
- **Statistics.** The behaviour of a gas was derived from averages over enormous numbers of molecules that nobody could follow one by one.

## The main steps

**Heat.** In 1824 Sadi Carnot argued that no engine working between two given temperatures can beat a [reversible one](../../thermodynamics/second-law/carnot-theorem.md), although he still thought of heat as a conserved fluid. In 1848 William Thomson, later Lord Kelvin, built an [absolute temperature scale](../../thermodynamics/second-law/thermodynamic-temperature-scale.md) on Carnot's reasoning. The experiments of James Joule convinced him that heat and work are convertible, and he revised the scale in 1851. Rudolf Clausius developed the second law over the following decade and in 1865 gave [entropy](../../thermodynamics/second-law/entropy.md) its name. In 1877 Ludwig Boltzmann connected entropy with the number of microscopic arrangements compatible with what we observe.

**Electricity and magnetism.** Alessandro Volta announced the electric pile in a letter of March 1800, which made steady currents available. In 1820 Hans Christian Oersted reported that a current deflects a compass needle. In 1831 Michael Faraday showed the converse, that a changing magnetic environment drives a current. James Clerk Maxwell put these results into a single field theory in papers of the 1860s and later in his *Treatise*.

**Light.** Thomas Young explained interference by waves in the first years of the century. Augustin-Jean Fresnel then gave a quantitative wave theory of diffraction. Siméon Denis Poisson pointed out that it implied a bright spot at the centre of the shadow of a disc, which seemed absurd, and François Arago looked and found the spot. The modern form of the theory is on the page on the [Huygens-Fresnel principle](../../optics/wave-optics/huygens-fresnel-principle.md). A wave seemed to need a medium, and the medium was called the *ether*.

![Top: timeline from 1800 to 1900 in three lanes, heat, electricity and light, and the two clouds. Bottom: on one axis of speed, Weber and Kohlrausch's electrical value of 1856, 310.74 thousand km/s, lies between the optical values of Foucault, 298, and Fizeau, 315; the modern value 299.79 is dashed](../../../figures/history-and-philosophy-of-physics/history-of-physics/nineteenth-century-timeline.svg)

## The argument: a speed hidden in electricity

Electric charge can be measured in two ways.

**First way: by electric force.** Two charges $q_1$ and $q_2$ (in $\mathrm{C}$) at distance $r$ repel with force $F = k_\text{e}\,q_1q_2/r^2$, where $k_\text{e}$ is a constant in $\mathrm{N\,m^2/C^2}$. It follows, by adding up the contributions along a long straight line carrying charge $\lambda$ per unit length, that two parallel lines a distance $d$ apart repel with force per unit length

$$
f_\text{e} = \frac{2k_\text{e}\lambda^2}{d}
$$

**Second way: by magnetic force.** Two long parallel wires carrying currents $i$ (in $\mathrm{A}$) in the same direction attract with force per unit length

$$
f_\text{m} = \frac{2k_\text{m}i^2}{d}
$$

where $k_\text{m}$ is a second constant, in $\mathrm{N/A^2}$.

**Compare the two.** Let the charged lines slide along themselves with speed $u$. Each then carries a current $i = \lambda u$, since a length $u\,\Delta t$ passes any point in a time $\Delta t$. The ratio of magnetic attraction to electric repulsion is

$$
\frac{f_\text{m}}{f_\text{e}} = \frac{k_\text{m}\lambda^2u^2}{k_\text{e}\lambda^2} = \frac{u^2}{k_\text{e}/k_\text{m}}
$$

The charge and the distance cancel. The two forces would balance at one particular speed,

$$
v_0 = \sqrt{\frac{k_\text{e}}{k_\text{m}}}
$$

So the ratio of the two units of charge contains a speed, fixed by nature and measurable with a charged jar and a galvanometer. In 1856 Wilhelm Weber and Rudolf Kohlrausch measured it, by finding the electrostatic charge of a jar and then discharging it through a magnetic instrument.

Maxwell's step was to interpret the speed. In his theory a changing electric field produces a magnetic one and the reverse, so a disturbance can travel through empty space, and its speed is exactly $v_0$. In today's notation $k_\text{e} = 1/(4\pi\varepsilon_0)$ and $k_\text{m} = \mu_0/(4\pi)$, where $\varepsilon_0$ and $\mu_0$ are the electric and magnetic constants, so that $v_0 = 1/\sqrt{\varepsilon_0\mu_0}$.

## Worked example 1: Maxwell's comparison

The value that Maxwell took from Weber and Kohlrausch was $v_0 = 310\,740\unit{km/s}$. Hippolyte Fizeau's measurement of the speed of light in 1849 had given about $315\,000\unit{km/s}$. The relative difference is

$$
\frac{310\,740 - 315\,000}{315\,000} = -0.0135
$$

An experiment without any light in it had reproduced Fizeau's speed of light to 1.4%. Maxwell concluded that light consists of waves in the same medium that causes electric and magnetic effects.

Léon Foucault obtained $298\,000\unit{km/s}$ in 1862, and the comparison then gives $+4.3\%$. The modern values settle the matter: $k_\text{e} = 8.988\times10^9\unit{N\,m^2/C^2}$ and $k_\text{m} = 1.000\times10^{-7}\unit{N/A^2}$ give

$$
v_0 = \sqrt{8.988\times10^{16}\unit{m^2/s^2}} = 2.998\times10^8\unit{m/s}
$$

which is the speed of light $c$. Weber and Kohlrausch were 3.7% too high and Fizeau 5.1% too high, so the closeness of the first comparison was partly luck. The conclusion was right all the same. In 1887 Heinrich Hertz produced electromagnetic waves in the laboratory, and found that they behave like light.

## Worked example 2: the first cloud

If light is a wave in an ether at rest and the Earth moves through it at speed $v$, a light beam should take different times along and across the motion. For an arm of length $L$, out and back along the motion,

$$
t_\parallel = \frac{L}{c-v}+\frac{L}{c+v} = \frac{2L}{c}\,\frac{1}{1-v^2/c^2}
$$

Across the motion the light has to travel obliquely in the ether, so its speed component along the arm is $\sqrt{c^2-v^2}$ and

$$
t_\perp = \frac{2L}{c}\,\frac{1}{\sqrt{1-v^2/c^2}}
$$

For small $v/c$ we use $1/(1-x)\approx1+x$ and $1/\sqrt{1-x}\approx1+x/2$, which give $t_\parallel-t_\perp\approx Lv^2/c^3$. Turning the apparatus by a right angle exchanges the arms and reverses the difference, so the change is twice this. Dividing by the period of the light, $\lambda_0/c$, where $\lambda_0$ is the wavelength, gives the expected shift in fringes:

$$
\Delta n = \frac{2L}{\lambda_0}\,\frac{v^2}{c^2}
$$

In 1887 Albert Michelson and Edward Morley folded the path to $L\approx11\unit{m}$. With the Earth's orbital speed $v = 30\unit{km/s}$ and the wavelength of yellow light, $\lambda_0 = 589\unit{nm}$,

$$
\Delta n = \frac{22}{5.89\times10^{-7}}\times(1.0\times10^{-4})^2 \approx 0.37
$$

They reported that any displacement was certainly less than a twentieth of the expected one, and probably less than a fortieth. Since $\Delta n\propto v^2$, a fortieth means an ether wind of $30/\sqrt{40} = 4.7\unit{km/s}$, about a sixth of the Earth's orbital speed. Their own conclusion was a wind probably below one sixth of that speed and certainly below one fourth.

## The second cloud, and what Kelvin really said

On 27 April 1900 Kelvin gave a lecture on two "clouds" over the theory of heat and light. The first was the motion of the Earth through the ether. The second was the [equipartition of energy](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md), the rule that each quadratic term in the energy of a molecule holds on average $\tfrac12RT$ per mole, with $R = 8.314\unit{J/(mol\,K)}$ and $T$ the absolute temperature. The rule explained the law of Dulong and Petit (1819), that solids have a molar heat capacity near $3R$. It failed for diatomic gases. Three translations, two rotations and two vibrational terms should give $\tfrac72R = 29.1\unit{J/(mol\,K)}$ at constant volume, while measurements gave about $\tfrac52R = 20.8\unit{J/(mol\,K)}$, as if the vibration did not exist.

## Checks and limits

**Dimensions.** The unit of $k_\text{e}/k_\text{m}$ is $(\mathrm{N\,m^2/C^2})/(\mathrm{N/A^2}) = \mathrm{m^2A^2/C^2} = \mathrm{m^2/s^2}$, because $1\unit{C} = 1\unit{A\,s}$. Its square root is a speed.

**Limiting case.** For $v\to0$ the ether shift vanishes, as it must. At everyday speeds $u\ll v_0$ the magnetic force between moving charges is a tiny fraction $u^2/v_0^2$ of the electric one. We notice magnetism in wires only because the positive charges cancel the electric force.

**Limits of the account.** The three lanes of the figure leave out most of the century: energy conservation has several independent authors, and industry, telegraphy and chemistry shaped the questions. The balance of forces is a classical argument in one frame, not a derivation of waves, which needs Maxwell's equations.

## Common mistakes

- **"Maxwell measured the speed of light."** He compared an electrical measurement by others with optical measurements by others.
- **"Kelvin said that physics was finished."** The often quoted sentence about only decimal places remaining is misattributed. His lecture pointed at two serious failures.
- **"Kelvin's second cloud was black-body radiation."** The lecture concerned the heat capacities of gases. Radiation joined the story later.
- **"Carnot's theorem fell with the caloric fluid."** The result survived, and Thomson and Clausius rebuilt its proof on the second law.
- **"Michelson and Morley disproved the ether."** They found no wind. Lorentz and FitzGerald could still save the ether by supposing that moving bodies contract.

## Connections

The page builds on the [scientific revolution](scientific-revolution.md), whose mechanics the century took as its foundation. Heat is developed from the [first law](../../thermodynamics/first-law/first-law-of-thermodynamics.md) onward. The first cloud led to the [postulates of special relativity](../../relativity/special-relativity/postulates-of-special-relativity.md), the second to quantum theory. Both stories continue in *Birth of modern physics*, and *Kuhn and scientific revolutions* asks what kind of change this was.
