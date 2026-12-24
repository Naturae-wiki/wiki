---
id: inorganic-chemistry/main-group-elements/boron-group
title: "Boron group"
summary: "Electron-deficient boron compounds and three-centre bonds, the amphoteric chemistry of aluminium, and the inert-pair effect down group 13."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases, general-chemistry/atoms-and-amounts/periodic-trends]
tags: [main-group-elements, boron-group, electron-deficient-bonding, amphoterism, inert-pair-effect]
aliases: [gruppo del boro, elementi del gruppo 13, legame a tre centri e due elettroni]
references:
  - title: "Diborane"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Diborane"
    license: "CC-BY-SA-4.0"
    note: "Bond lengths 133 pm (bridge) and 119 pm (terminal), three-centre two-electron bonds, stretching wavenumbers, history of the bridged structure."
  - title: "Inert-pair effect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Inert-pair_effect"
    license: "CC-BY-SA-4.0"
    note: "Ionisation energies of group 13, Sidgwick's term (1927), bond-energy and relativistic explanations, order of stability of the +1 state."
  - title: "Chemistry 2e, Coupled Equilibria"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68814/index.cnxml"
    license: "CC-BY-4.0"
    note: "Formation constant 1.1e33 of the aluminate ion and K = 22 for dissolving aluminium hydroxide in hydroxide ions."
  - title: "Chemistry 2e, Structure and General Properties of the Metalloids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68831/index.cnxml"
    license: "CC-BY-4.0"
    note: "Icosahedra in elemental boron, boron halides and their hydrolysis, boric acid, borates and borosilicate glass."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Four places in the valence shell, three electrons to put in them: this mismatch governs group 13. Atoms of boron, aluminium, gallium, indium and thallium have the outer configuration $ns^2np^1$. If each electron forms one ordinary bond, the atom ends with six electrons around it instead of eight, and one orbital stays empty.

The group shows three different answers to the shortage. Boron, small and strongly holding its electrons, shares them over more than two atoms. Aluminium gives them up, or takes electron pairs from bases, water and hydroxide included. Thallium, at the bottom, often uses only one electron and keeps the other two. The three answers have names: the three-centre bond, amphoterism and the inert-pair effect.

## Boron: a nonmetal short of electrons

Removing three electrons from a boron atom costs $6887\unit{kJ/mol}$, against $5139$ for aluminium, and the free ion $\mathrm{B^{3+}}$ does not occur in ordinary compounds. Boron forms [covalent bonds](../../general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures.md) instead. It can deal with the missing pair in several ways.

- **Accept a pair from a base.** Boron trihalides are typical [Lewis acids](../../general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases.md), and boric acid, $\mathrm{B(OH)_3}$, is an acid in water because boron takes up an $\mathrm{OH^-}$ ion.
- **Borrow a pair from its neighbours.** In flat molecules such as $\mathrm{BF_3}$ the lone pairs of the halogen overlap in part with the empty $p$ orbital. The overlap is best for fluorine, and accepting an outside pair destroys it. This is the usual explanation of a surprising fact: towards bases such as amines $\mathrm{BF_3}$ is a *weaker* acid than $\mathrm{BCl_3}$, although fluorine is more electronegative.
- **Build with B–N pairs.** Boron and nitrogen together have as many valence electrons as two carbon atoms. Boron nitride, $\mathrm{BN}$, has one form with layers like graphite and another like diamond, and is almost as hard.
- **Share one pair among three atoms.** This happens when no lone pairs are available, as in the boron hydrides and in the element itself, a hard solid of linked $\mathrm{B_{12}}$ icosahedra.

In nature boron is found with oxygen, in borates such as borax. Its oxide goes into the borosilicate glass of ovenware, which expands little on heating.

## Diborane and the three-centre bond

The simplest boron hydride that can be isolated as a pure substance is not $\mathrm{BH_3}$ but **diborane**, $\mathrm{B_2H_6}$. Its formula resembles ethane, $\mathrm{C_2H_6}$, whose seven bonds use $14$ electrons. Diborane has only $2\times3 + 6\times1 = 12$. The ethane structure would leave it one pair short, and it is not the real one.

![Left: diborane. Each boron atom has two terminal hydrogens, 119 pm away, one towards the reader (wedge) and one behind (dashes); two more hydrogens, 133 pm from both borons, bridge above and below, with an angle of 97 degrees at boron. Right: calculated solubility of aluminium hydroxide against pH on a logarithmic scale. It falls steeply in acid as aluminium ions disappear, reaches a minimum near pH 5.9 and rises again as aluminate forms.](../../../figures/inorganic-chemistry/main-group-elements/diborane-and-aluminium-hydroxide.svg)

In the true structure two hydrogen atoms sit *between* the borons. The four terminal B–H bonds are normal and take $8$ electrons. The remaining $4$ hold two B–H–B bridges, two electrons in each. Every bridge is a **three-centre two-electron bond**: one pair, three nuclei.

**Why one pair can hold three atoms.** Take one orbital on each atom, $\phi_1$ on the first boron, $\phi_2$ on hydrogen, $\phi_3$ on the second boron. In the simplest model all three have energy $\alpha$, neighbours interact with an energy $\beta < 0$, and the two borons do not interact with each other. For a combination $c_1\phi_1 + c_2\phi_2 + c_3\phi_3$ of energy $E$ the equations are

$$
(\alpha - E)c_1 + \beta c_2 = 0, \qquad \beta c_1 + (\alpha - E)c_2 + \beta c_3 = 0, \qquad \beta c_2 + (\alpha - E)c_3 = 0
$$

Set $x = (\alpha - E)/\beta$. A solution other than zero exists if the determinant vanishes: $x(x^2 - 1) - x = x(x^2 - 2) = 0$, so $x = 0$ or $x = \pm\sqrt2$ and

$$
E_1 = \alpha + \sqrt2\,\beta, \qquad E_2 = \alpha, \qquad E_3 = \alpha - \sqrt2\,\beta
$$

Since $\beta$ is negative, $E_1$ is the bonding level. Two electrons in it gain $2\sqrt2\,|\beta| = 2.83\,|\beta|$, compared with $2|\beta|$ for a pair shared by two atoms. The pair binds more in total, but the gain is spread over two contacts, about $1.41|\beta|$ for each. The bridge should therefore be weaker and longer, contact by contact, than a terminal bond.

**Check.** The bridging B–H distance is $133\unit{pm}$ and the terminal one $119\unit{pm}$. The stretching vibrations agree: near $2100\unit{cm^{-1}}$ for the bridge and $2500$ for the terminal bonds. Diborane is often called *electron-deficient*. It has too few electrons for a [Lewis structure](../../general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures.md) with a line for each contact, yet all its bonding orbitals are filled.

Not every bridge is of this kind. In the vapour aluminium chloride forms $\mathrm{Al_2Cl_6}$, with two bridging chlorine atoms. There each chlorine gives a lone pair to the second aluminium, so every line is an ordinary two-electron bond and both metal atoms reach an octet.

## Aluminium: a reactive metal in armour

Aluminium is a metal and a strong reducing agent ($E^\circ = -1.66\unit{V}$ for $\mathrm{Al^{3+}/Al}$), yet it is used for windows and saucepans. A dense film of oxide, a few nanometres thick, forms at once in air and stops further attack. Mercury, acids or strong bases that disrupt the film reveal the reactivity underneath. The great stability of the oxide ($\Delta_\mathrm{f}H^\circ = -1676\unit{kJ/mol}$) also lets aluminium take oxygen from other metals. For chromium,

$$
\mathrm{Cr_2O_3(s) + 2\,Al(s) \rightarrow Al_2O_3(s) + 2\,Cr(s)}, \qquad \Delta H^\circ = -1676 - (-1140) = -536\unit{kJ/mol}
$$

The metal itself is obtained from purified bauxite by electrolysis of the oxide dissolved in molten cryolite. Three electrons for a light atom mean a high demand for charge, about $1.07\times10^{4}\unit{C}$ per gram, which is one reason why recycling is worth while.

**The ion in water.** $\mathrm{Al^{3+}}$ is small ($53.5\unit{pm}$) and highly charged. It holds six water molecules so tightly that they lose protons: $\mathrm{[Al(H_2O)_6]^{3+}}$ has $K_\mathrm{a} = 1.4\times10^{-5}$, close to that of ethanoic acid. Adding a base removes three protons in turn and precipitates the hydroxide.

**Amphoterism.** Aluminium hydroxide dissolves both in acids and in an excess of strong base:

$$
\mathrm{Al(OH)_3(s) + 3\,H^+(aq) \rightleftharpoons Al^{3+}(aq) + 3\,H_2O(l)}
$$

$$
\mathrm{Al(OH)_3(s) + OH^-(aq) \rightleftharpoons [Al(OH)_4]^-(aq)}
$$

In the first case it is a base; in the second it acts as a Lewis acid and accepts a pair from hydroxide.

## Worked example: at which pH is aluminium least soluble?

At $25\unit{^\circ C}$ freshly precipitated aluminium hydroxide has $K_{sp} = [\mathrm{Al^{3+}}][\mathrm{OH^-}]^3 = 2\times10^{-32}$, and the second reaction above has $K = 22$. Write $y = [\mathrm{OH^-}]$. If these are the only dissolved forms, the solubility is

$$
s = \frac{K_{sp}}{y^3} + K\,y
$$

The first term dominates in acid, the second in base. At the minimum the derivative is zero:

$$
-\frac{3K_{sp}}{y^4} + K = 0 \quad\Rightarrow\quad y = \left(\frac{3\times2\times10^{-32}}{22}\right)^{1/4} = 7.2\times10^{-9}
$$

which is pH $5.9$, with $s = 5.3\times10^{-8} + 1.6\times10^{-7} \approx 2\times10^{-7}\unit{mol/L}$. At pH $4$ the formula gives $0.02\unit{mol/L}$, a hundred thousand times more, and at pH $11$ again $0.02$. The true minimum is somewhat higher, because intermediate ions such as $\mathrm{[Al(OH)]^{2+}}$ have been left out. The lesson remains. Clays release aluminium into acidified soils and lakes, and bauxite is purified by dissolving its aluminium in hot sodium hydroxide, which leaves iron oxide behind.

Gallium hydroxide is amphoteric too. The hydroxides of indium and thallium are essentially basic, as expected when metallic character grows down a group.

## Down the group: the inert-pair effect

The simple [trends](../../general-chemistry/atoms-and-amounts/periodic-trends.md) predict that $\mathrm{M^{3+}}$ should become ever easier to form. It does not.

| kJ/mol | B | Al | Ga | In | Tl |
|---|---|---|---|---|---|
| $I_1$ | 801 | 578 | 579 | 558 | 589 |
| $I_2 + I_3$ | 6087 | 4561 | 4944 | 4527 | 4851 |

The first number concerns the $np$ electron, the second the pair $ns^2$. After aluminium the cost of the pair rises, falls and rises again. Gallium comes after the ten elements of the $3d$ block, thallium after the $4f$ and $5d$ elements, and these inner electrons screen the nucleus poorly. In thallium there is also a relativistic contribution: electrons that move fast near a heavy nucleus are bound more tightly, $s$ electrons most of all.

This is only half of the explanation. Going from $\mathrm{MX}$ to $\mathrm{MX_3}$ costs $I_2 + I_3$ but earns two more bonds or a stronger lattice. Bonds to the larger, more diffuse atoms are weaker, so from indium to thallium the price increases while the reward decreases. As a result the oxidation number $+1$, rare for aluminium, gains stability in the order

$$
\mathrm{Al^+ < Ga^+ < In^+ < Tl^+}
$$

and thallium(I) is the normal state of thallium in water, with thallium(III) a strong oxidising agent. The name **inert-pair effect** was proposed by Sidgwick in 1927. It is best read as a label for this balance. The pair is not inert in itself: it costs about as much to remove from indium as from aluminium, and yet indium(I) is more accessible than aluminium(I).

$\mathrm{Tl^+}$ has a radius of $150\unit{pm}$, near that of $\mathrm{K^+}$ ($138\unit{pm}$) and $\mathrm{Rb^+}$ ($152\unit{pm}$). It can take the place of potassium in living cells, which is part of the reason why thallium compounds are very poisonous.

## Common mistakes and limits

- **Drawing diborane with a B–B bond and seven lines.** Lines must count electrons, and there are only six pairs.
- **Giving $\mathrm{BF_3}$ first place among the halides as an acid** because of electronegativity alone.
- **Calling aluminium unreactive.** It is protected, not noble.
- **Reading $+3$ or $+1$ from the formula too quickly.** Solid $\mathrm{GaCl_2}$ contains gallium(I) and gallium(III), not gallium(II).
- **Taking the three-orbital model as a calculation.** Equal energies for boron and hydrogen are an approximation; the model explains the number of electrons, not the exact bond strength.

## Connections

Boron's empty orbital continues the theme of [Lewis acids and bases](../../general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases.md). Three-centre orbitals return, with four electrons instead of two, in the xenon fluorides of the *noble gases*. The *carbon group* has exactly as many electrons as orbitals and, at lead, the same inert pair. The electrolysis of alumina belongs to *extraction of metals*, and the replacement of silicon by aluminium in minerals to *silicates and glass*.
