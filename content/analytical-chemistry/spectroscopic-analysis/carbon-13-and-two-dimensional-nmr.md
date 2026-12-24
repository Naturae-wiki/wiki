---
id: analytical-chemistry/spectroscopic-analysis/carbon-13-and-two-dimensional-nmr
title: "Carbon-13 and two-dimensional NMR"
summary: "Spectra of a rare, weakly magnetic nucleus with proton decoupling, and correlation experiments that map which nuclei are neighbours."
prerequisites: [analytical-chemistry/spectroscopic-analysis/spin-spin-coupling-in-nmr]
tags: [nmr, carbon-13, proton-decoupling, two-dimensional-nmr, structure-determination]
aliases: [NMR del carbonio-13, NMR bidimensionale, spettroscopia di correlazione]
references:
  - title: "High Resolution NMR Spectroscopy as a Structural and Analytical Tool for Unsaturated Lipids in Solution"
    author: "Eleni Alexandri, Raheel Ahmed, Hina Siddiqui, Muhammad I. Choudhary, Constantinos G. Tsiafoulis, Ioannis P. Gerothanassis"
    url: "https://doi.org/10.3390/molecules22101663"
    license: "CC-BY-4.0"
    note: "Abundance, gyromagnetic ratio and receptivity of carbon-13, shift range of 200 ppm, quantitative conditions, what HSQC and HMBC detect, 145 Hz and 8 Hz settings. Shifts of ethyl ethanoate not covered."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Proton spectra say little about carbon atoms that carry no hydrogen, and in a large molecule the proton signals crowd into some ten parts per million. Looking at the carbon skeleton itself solves both problems. The main isotope, $\mathrm{^{12}C}$, has no spin and is invisible, but about one carbon atom in ninety is $\mathrm{^{13}C}$, which has spin $\tfrac12$ like the proton. Its signals are weak, but they are spread over about 200 ppm and, once the coupling to hydrogen is switched off, each kind of carbon gives a single sharp line.

The second idea of this page is to combine the two nuclei. A **two-dimensional** spectrum has two frequency axes, and a spot in it means "the nucleus with this shift is coupled to the nucleus with that shift". A list of lines becomes a map of connections.

## A rare and weakly magnetic nucleus

The gyromagnetic ratio of $\mathrm{^{13}C}$ is $\gamma_\mathrm{C}=6.73\times10^7\unit{rad\,s^{-1}\,T^{-1}}$, one quarter of the proton value $\gamma_\mathrm{H}$. From $\nu=\gamma B/2\pi$, in a magnet of $9.40\unit{T}$ carbon resonates near $101\unit{MHz}$, where protons resonate at $400\unit{MHz}$.

The strength of the signal suffers more than the frequency does. Three factors of $\gamma$ enter for a nucleus of spin $\tfrac12$ in a given field:

1. the excess population of the lower level is proportional to $\Delta E$, so to $\gamma$;
2. the magnetic moment of each nucleus in excess is proportional to $\gamma$;
3. the voltage induced in the coil is proportional to the frequency of precession, again to $\gamma$.

Together with the natural abundance of 1.07 %, the signal per carbon atom relative to that per hydrogen atom is

$$
0.0107\times\left(\frac{\gamma_\mathrm{C}}{\gamma_\mathrm{H}}\right)^3=0.0107\times(0.2515)^3=1.7\times10^{-4},
$$

or about one part in 5900. (If the noise, too, is taken to change with frequency the exponent is somewhat smaller.) The remedy is patience: when $N$ scans are added the signal grows as $N$ and random noise as $\sqrt N$, so their ratio grows as $\sqrt N$. A hundred scans gain a factor of 10.

Rarity has one advantage. The chance that two given neighbouring carbon atoms are both $\mathrm{^{13}C}$ is $0.0107^2=1.1\times10^{-4}$, so splitting of carbon by carbon is practically absent from ordinary spectra.

## Proton decoupling

Coupling to hydrogen is not rare at all. A $\mathrm{^{13}C}$ is split by the protons bonded to it, with one-bond constants $^1J_\mathrm{CH}$ of the order of $125$ to $160\unit{Hz}$ for common sp3 and sp2 carbons, and more finely by those two or three bonds away. By the [n + 1 rule](spin-spin-coupling-in-nmr.md) a methyl carbon would be a quartet, each line of which is split again, and in a real molecule these patterns overlap.

In **broadband decoupling** the protons are irradiated over their whole range of frequencies while the carbon signal is recorded. Their spins are turned over so fast, compared with $J$, that each carbon feels only the average of the "up" and "down" shifts. As $\nu=\nu_\mathrm{C}\pm J/2$ averages to $\nu_\mathrm{C}$, each multiplet collapses into a line at its centre. All the intensity is now in one line, which helps the sensitivity as well.

The irradiation has a side effect, the **nuclear Overhauser enhancement**. Disturbing the proton populations also shifts those of the carbon, through the direct magnetic interaction between the two spins. In small molecules that tumble fast the carbon signal can grow by a factor of up to $1+\gamma_\mathrm{H}/2\gamma_\mathrm{C}=2.99$. The gain is welcome, but it differs from carbon to carbon: atoms without hydrogen profit little, and relax slowly too, so their lines tend to be small. In a routine carbon spectrum the areas are therefore **not** a count of atoms. Counting needs a special measurement, with long waiting times and with decoupling applied only during acquisition.

## Reading a carbon spectrum

Shifts are again measured from TMS, whose carbon line is the zero. The trends follow those of protons:

- alkyl carbons, about 0 to 50 ppm;
- carbons bonded to oxygen by a single bond, about 50 to 90 ppm;
- alkene and aromatic carbons, about 100 to 160 ppm;
- carbonyl carbons of acids and esters, about 160 to 185 ppm; those of aldehydes and ketones, about 190 to 220 ppm.

The number of lines is the number of inequivalent carbons, and comparing it with the formula reveals symmetry. The three dimethylbenzenes, $\mathrm{C_8H_{10}}$, are a neat case. The 1,2 isomer has three kinds of ring carbon and one of methyl, hence 4 lines; the 1,3 isomer has four and one, hence 5; the 1,4 isomer has two and one, hence 3. The number of lines alone identifies each of them.

How many hydrogens a carbon carries, lost in decoupling, can be recovered with sequences of pulses in which the $^1J_\mathrm{CH}$ coupling acts for a fixed time before detection. In the common version called DEPT-135, CH and $\mathrm{CH_3}$ point up, $\mathrm{CH_2}$ points down, and carbons without hydrogen are missing.

## How a second dimension arises

In a one-dimensional experiment a pulse is followed by the recorded decay, a function of one time $t_2$. In a two-dimensional experiment there are at least two pulses. After the first the spins precess for a time $t_1$, during which nothing is recorded. The next pulses transfer magnetisation from each nucleus to those coupled to it, and then the signal is recorded during $t_2$.

The experiment is repeated for many values of $t_1$, increased in regular steps. Suppose a nucleus precesses with frequency $\nu_1$ during $t_1$, and passes its magnetisation to one that precesses with $\nu_2$. The recorded signal is, apart from its decay,

$$
s(t_1,t_2)\propto\cos(2\pi\nu_1t_1)\,\cos(2\pi\nu_2t_2).
$$

The first factor changes only from one repetition to the next. A Fourier transform over $t_2$ and another over $t_1$ give a peak at the point $(\nu_1,\nu_2)$, a **cross peak**. Without coupling there is no transfer, and no cross peak.

## Three correlation experiments

- **COSY** has proton shifts on both axes. Magnetisation that was not transferred gives peaks on the diagonal, and cross peaks off it join protons that couple with each other, mostly those on adjacent carbons.
- **HSQC** has protons on one axis and carbons on the other, and shows pairs joined by **one bond**. The delay for the transfer is set by $1/(2J)$: for a typical $J=145\unit{Hz}$ it is $3.4\unit{ms}$.
- **HMBC** has the same axes but selects the small couplings over **two or three bonds**. For $J=8\unit{Hz}$ the same rule gives $62\unit{ms}$. It reaches across oxygen atoms and to carbons with no hydrogen.

In modern HSQC and HMBC the proton signal is the one recorded, and the carbon frequency is encoded in $t_1$. The signal gains from the larger $\gamma$ of the proton, so such a map often takes less time than a plain carbon spectrum.

![Map of ethyl ethanoate with proton shifts across and carbon shifts down. Filled circles, one-bond HSQC peaks, join each group to its own carbon. Open squares, HMBC peaks, join H a and H c to the carbonyl carbon b, H c to C d and H d to C c.](../../../figures/analytical-chemistry/spectroscopic-analysis/ethyl-ethanoate-hsqc-and-hmbc-map.svg)

## Worked example: ethyl ethanoate

The proton spectrum has a singlet at 2.05 ppm (3 H), a quartet at 4.12 ppm (2 H) and a triplet at 1.26 ppm (3 H). The decoupled carbon spectrum has four lines near 171, 60, 21 and 14 ppm.

HSQC assigns the carbons that bear hydrogen: 2.05 goes with 21, 4.12 with 60, 1.26 with 14 ppm. The line at 171 ppm has no partner, so it carries no hydrogen, and its position is that of an ester. COSY links 4.12 with 1.26 ppm, so these are the two halves of an ethyl group.

The pieces are now $\mathrm{CH_3}$, $\mathrm{C{=}O}$ and $\mathrm{OCH_2CH_3}$, and HMBC joins them. The singlet at 2.05 ppm correlates with 171 ppm: this methyl group is two bonds from the carbonyl carbon ($\mathrm{H{-}C{-}C}$). The quartet at 4.12 ppm correlates with 171 ppm as well, over three bonds through oxygen ($\mathrm{H{-}C{-}O{-}C}$). The structure is $\mathrm{CH_3COOCH_2CH_3}$. Connections alone would not settle it, because HMBC does not tell two bonds from three: in the isomer methyl propanoate, $\mathrm{CH_3CH_2COOCH_3}$, the singlet and the quartet also both correlate with the carbonyl carbon. The shifts decide which group is on oxygen. Here it is the $\mathrm{CH_2}$, at 4.12 and 60 ppm; in methyl propanoate it would be the singlet of 3 H, near 3.7 ppm.

## Common mistakes and limits

- **Integrating a routine carbon spectrum** as if it were a proton spectrum.
- **Reading an absent peak as proof.** A coupling that happens to be close to zero, as a three-bond coupling at an unfavourable angle can be, leaves no HMBC peak.
- **Assuming the distance in HMBC.** The map does not tell two bonds from three, and weak four-bond peaks occur, especially in conjugated systems.
- **Confusing coupling with closeness in space.** COSY, HSQC and HMBC follow bonds. Contacts through space are seen by another experiment, NOESY, based on the Overhauser effect.
- **Mistaking the solvent.** $\mathrm{CDCl_3}$ contains carbon and gives a $1:1:1$ triplet near 77 ppm, split by deuterium, which the proton decoupler does not affect.

## Connections

The page rests on [spin-spin coupling](spin-spin-coupling-in-nmr.md), and on the shielding explained in [NMR spectroscopy](nmr-spectroscopy.md). Together with the molecular formula from *mass spectrometry* and the functional groups seen by infrared absorption, these maps are the main tool of *structure determination from combined spectra*.
