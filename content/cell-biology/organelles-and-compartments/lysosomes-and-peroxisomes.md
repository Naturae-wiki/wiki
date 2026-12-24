---
id: cell-biology/organelles-and-compartments/lysosomes-and-peroxisomes
title: "Lysosomes and peroxisomes"
summary: "Two small organelles that break molecules down: acid hydrolases in lysosomes, oxidative enzymes and catalase in peroxisomes."
prerequisites: [cell-biology/organelles-and-compartments/golgi-apparatus]
tags: [cell-biology, lysosome, peroxisome, autophagy, catalase]
aliases: [lisosomi, perossisomi, lisosomi e perossisomi]
references:
  - title: "Biology 2e, Eukaryotic Cells"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66449/index.cnxml"
    license: "CC-BY-4.0"
    note: "Acidic lysosomes and their substrates, plant vacuoles, single membrane of peroxisomes, oxidation, hydrogen peroxide, glyoxysomes, sphingolipids in Tay-Sachs disease."
  - title: "Biology 2e, The Endomembrane System and Proteins"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66452/index.cnxml"
    license: "CC-BY-4.0"
    note: "Lysosomes as part of the endomembrane system, fusion with vesicles holding engulfed pathogens, recycling of organelles."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A cell must take molecules apart as well as build them. Some of this chemistry is dangerous to its surroundings: enzymes that digest proteins would digest the cell's own, and some oxidations release hydrogen peroxide. Lysosomes and peroxisomes confine such reactions behind a single membrane. Under the microscope both can look like small round bags, but they work differently. A lysosome is an acid bath in which water splits large molecules. A peroxisome is an oxidation chamber that uses oxygen and disposes of the peroxide it makes.

## Lysosomes: digestion by water and acid

The lysosome contains several dozen kinds of **hydrolase**, enzymes that break a bond by adding water. Between them they cut proteins, polysaccharides, nucleic acids and lipids. Most work best near pH 5, and are called **acid hydrolases**. The lumen is kept at about pH 4.5 to 5, while the cytosol is near 7.2.

Three features of the membrane make this possible.

1. **A proton pump.** The V-ATPase uses ATP to move $\mathrm{H^+}$ from the cytosol into the lumen. Other ions must move too, or the charge carried in would soon build a voltage that stops the pump.
2. **A protected surface.** The lumenal side of the membrane proteins is covered with sugar chains, which slow their digestion.
3. **Transporters.** Amino acids, sugars and other small products are carried out to the cytosol and used again. A lysosome is therefore a recycling plant more than a dustbin.

The enzymes are made on the rough [endoplasmic reticulum](endoplasmic-reticulum.md) and pass through the [Golgi apparatus](golgi-apparatus.md), where in vertebrates most soluble ones receive the mannose 6-phosphate tag. A receptor gathers them into vesicles bound for endosomes. There the lower pH makes the receptor let go, and it can return for another load. The endosome matures and fuses with lysosomes.

## Three ways in for the material

- **Endocytosis.** Material taken up at the cell surface travels through endosomes, which become more acidic on the way, and reaches lysosomes.
- **Phagocytosis.** Cells such as macrophages engulf a bacterium in a large vesicle, which then fuses with lysosomes.
- **Autophagy.** In its best-known form, a double membrane grows around a portion of the cell's own cytoplasm, perhaps a damaged mitochondrion, and closes. The outer membrane fuses with a lysosome, and the contents are digested. Starvation increases autophagy, which supplies building blocks from the cell's own stock.

Lysosomes are typical of animal cells. In plants and yeasts a large vacuole with acid hydrolases does much of the same work, besides storage.

## Peroxisomes: oxidation with its own safety system

Peroxisomes contain **oxidases**, which take two hydrogen atoms from a substrate, written $\mathrm{RH_2}$, and give them to oxygen:

$$
\mathrm{RH_2 + O_2 \rightarrow R + H_2O_2}.
$$

The hydrogen peroxide can damage proteins, lipids and DNA. The enzyme **catalase**, abundant in most peroxisomes, destroys it close to where it is made:

$$
\mathrm{2\,H_2O_2 \rightarrow 2\,H_2O + O_2}.
$$

Take the first reaction twice and add the second. The peroxide cancels, and so does one $\mathrm{O_2}$:

$$
\mathrm{2\,RH_2 + O_2 \rightarrow 2\,R + 2\,H_2O}.
$$

Peroxide is thus an intermediate and not a net product. Catalase can also use it to oxidise small molecules such as ethanol, although in the human liver most ethanol is normally handled by other enzymes.

The contents vary with the organism and tissue. Mammalian peroxisomes shorten very long fatty acids and carry out early steps in making plasmalogens, ether lipids abundant in myelin. In germinating oily seeds, specialised peroxisomes called **glyoxysomes** help convert stored fat into sugar. In leaves, peroxisomes take part in photorespiration.

Peroxisomes do not receive their matrix enzymes from the Golgi. These are made on free ribosomes in the cytosol and imported afterwards, often already folded. Existing peroxisomes grow and divide, and some of their membrane comes from the ER; how much forms anew in this way is still studied.

![Left: modelled activity of an acid hydrolase against pH, a bell curve with its maximum near pH 4.75; the activity is 90% of the full value at the lysosome's pH of 4.7 and 6% at the cytosol's 7.2. Right: the peroxisome's cycle, in which an oxidase passes hydrogen from a substrate to oxygen, and catalase turns the peroxide into water and returns half of the oxygen.](../../../figures/cell-biology/organelles-and-compartments/acid-hydrolase-and-peroxide-cycle.svg)

## Worked example: what the pH difference does

**The gradient.** With a lumen at pH 4.7 and cytosol at 7.2, the proton concentrations differ by a factor $10^{7.2-4.7} = 10^{2.5} \approx 316$.

**The cost.** Ignoring any voltage, moving one mole of protons inwards at $310\unit{K}$ needs at least

$$
\Delta G = RT\ln 10 \times \Delta\mathrm{pH} = 8.314 \times 310 \times 2.303 \times 2.5 = 14.8\unit{kJ/mol}.
$$

ATP hydrolysis in a cell gives roughly $50\unit{kJ/mol}$, so one ATP could at best pay for about three protons. A lumen that is electrically positive raises the cost.

**The number of free protons.** A sphere of radius $0.25\unit{\mu m}$ has a volume of $6.5\times10^{-17}\unit{L}$. At $10^{-4.7} = 2.0\times10^{-5}\unit{mol/L}$ it holds only about 790 free protons. The pump must move far more than that, because proteins and other buffers bind most of them. If the buffering capacity were $50\unit{mmol/L}$ per pH unit, an assumed value, lowering the pH by 2.5 units would take $0.125\unit{mol/L}$, or about 5 million protons.

**The safety factor.** Suppose an enzyme works only when one group is deprotonated ($pK_1 = 3.5$) and another still protonated ($pK_2 = 6.0$). The active fraction is

$$
f = \frac{1}{1 + 10^{\,pK_1-\mathrm{pH}} + 10^{\,\mathrm{pH}-pK_2}}.
$$

At pH 4.7, $f = 1/(1+0.063+0.050) = 0.90$. At pH 7.2, $f = 1/(1+0.0002+15.8) = 0.059$. An enzyme that leaks into the cytosol loses about 93% of its activity in this model, and is greatly diluted as well. A small leak is therefore tolerable, but a massive rupture can still kill the cell.

## Worked example: shortening a long fatty acid

In mammals a chain of 26 carbons is first shortened in peroxisomes. Suppose it leaves with 8 carbons. Each round of β-oxidation removes 2 carbons as acetyl-CoA, so there are $(26-8)/2 = 9$ rounds. In each, the first step passes hydrogen to oxygen and makes one $\mathrm{H_2O_2}$. The nine peroxides consume 9 $\mathrm{O_2}$, and catalase returns 4.5, a net use of 4.5.

In mitochondria the corresponding step passes its electrons to the respiratory chain, which conserves part of their energy as ATP. In the peroxisome that energy is released as heat. The products, acetyl-CoA and the shorter chain, can still go on to mitochondria.

## Check: what happens when a part is missing

Inherited defects test these ideas, because each missing part has the effect its role predicts.

- **One hydrolase missing.** In Tay–Sachs disease the enzyme that trims a certain sphingolipid, the ganglioside GM2, is defective. The lipid accumulates in lysosomes, above all in neurons, while other substrates are still digested.
- **The tag missing.** In I-cell disease the mannose 6-phosphate tag is not made. Many hydrolases are secreted instead of delivered, and many substrates accumulate at once.
- **Peroxisome assembly failing.** In disorders of the Zellweger spectrum the import of peroxisomal enzymes is defective, and very long fatty acids build up in the blood.

## Common mistakes and limits

- **"Lysosomes and peroxisomes are two versions of one organelle."** They differ in chemistry, in pH and in the origin of their enzymes. Lysosomes belong to the endomembrane system fed by the Golgi.
- **"Peroxisomes hydrolyse their substrates."** Their characteristic reactions are oxidations.
- **"All proteins are broken down in lysosomes."** Many cytosolic and nuclear proteins, especially short-lived ones, are tagged with ubiquitin and cut by proteasomes.
- **"Peroxisomes make ATP from fat."** Their β-oxidation is not coupled to a respiratory chain.
- **Limits of the model.** Real hydrolases have different optima, and some stay active for a time at neutral pH. Lysosomes also differ in pH within one cell.

## Connections

The page follows two products of earlier pages: enzymes tagged in the Golgi, and proteins that never enter it. *Protein sorting* explains the signal that sends enzymes to peroxisomes, *Vesicle transport* the fusion of carriers with lysosomes, and *Endocytosis and exocytosis* the supply of material from outside. *Mitochondria* carry out the other, energy-conserving branch of fatty acid oxidation.
