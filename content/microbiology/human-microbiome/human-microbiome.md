---
id: microbiology/human-microbiome/human-microbiome
title: "The human microbiome"
summary: "The communities of microorganisms living on and in the human body, their composition at different body sites and how they are studied."
prerequisites: [microbiology/bacteria/microbial-diversity-and-classification]
tags: [microbiology, microbiome, microbiota, commensals, metagenomics, 16s-rrna]
references:
  - title: "Revised estimates for the number of human and bacteria cells in the body (PLoS Biology 14:e1002533, 2016)"
    author: "R. Sender, S. Fuchs, R. Milo"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4991899/"
    license: "CC-BY-4.0"
    note: "Reference man; 3.8e13 bacteria, 3.0e13 human cells, ratio 1.3; 0.92e11 bacteria per g stool, 0.4 L colon contents; Table 1 counts by site; Luckey 1972 origin of 10:1."
  - title: "Human microbiome"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Human_microbiome"
    license: "CC-BY-SA-4.0"
    note: "Definition; Human Microbiome Project (242 volunteers, 15 or 18 sites, 2012); amplicon vs shotgun methods; host DNA; gut phyla; skin phyla percentages; infant colonisation."
  - title: "Microbiome"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Microbiome"
    license: "CC-BY-SA-4.0"
    note: "Microbiota vs microbiome; Whipps 1988, Lederberg 2001 and Berg 2020 definitions; commensal, mutualist, pathogen."
  - title: "Skin flora"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Skin_flora"
    license: "CC-BY-SA-4.0"
    note: "Sebaceous, moist and dry skin sites and their dominant genera (Grice et al. 2009)."
  - title: "Vaginal flora"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Vaginal_flora"
    license: "CC-BY-SA-4.0"
    note: "Lactobacillus dominance, lactic acid, normal pH under 4.5 (range 3.8 to 4.4)."
  - title: "Gut microbiota"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gut_microbiota"
    license: "CC-BY-SA-4.0"
    note: "Few bacteria in stomach and small intestine; obligate anaerobes about 99 % in the colon; fermentation to short-chain fatty acids; stability within a person."
aliases: [microbioma umano, microbiota umano, flora batterica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A healthy person is never sterile. From the first hours of life, the skin, the mouth, the gut and other surfaces open to the outside are colonised by bacteria, archaea, fungi, protists and viruses, and these communities stay for life. The **human microbiome** is the name for these communities and the places they occupy. The picture to keep in mind is ecological: not a scattering of germs on a clean body, but a set of distinct habitats, each with its own resident community shaped by its temperature, moisture, oxygen, acidity and food supply, much as a coastline, a desert and a forest each carry their own flora.

## Microbiota and microbiome

The two words are often used interchangeably, but they can be kept apart. The **microbiota** is the set of living microorganisms present in a defined habitat: the organisms themselves, from all the groups described in [microbial diversity and classification](../bacteria/microbial-diversity-and-classification.md). The **microbiome** is, in the definition first given by Whipps and colleagues in 1988 and restated by Berg and colleagues in 2020, the characteristic microbial community of a reasonably well-defined habitat together with its "theatre of activity": its genes, its metabolites and the conditions of the habitat. Joshua Lederberg's widely cited 2001 wording calls it the ecological community of commensal, symbiotic and pathogenic microorganisms within a body space. In genomics "microbiome" is also used for the collective genomes of the community, which some authors call the human metagenome. The older term "flora" survives in phrases such as "skin flora", but it is a misnomer: microorganisms are not plants.

Relations between microbes and the host are described with three ecological words. A **commensal** lives on the host without clear benefit or harm to it; a **mutualist** benefits the host as well as itself; a **pathogen** causes disease. These are not fixed labels of a species: the same organism can be a harmless resident in one site and the cause of disease in another, or when the host's defences fail. That distinction is the subject of *Colonisation, infection and disease*.

## How many microbes, and where

For decades textbooks repeated that bacteria in the body outnumber human cells ten to one. The ratio came from a 1972 back-of-the-envelope estimate by T. D. Luckey, who assumed about $10^{11}$ bacteria per gram of gut contents and about a litre of contents. In 2016 Ron Sender, Shai Fuchs and Ron Milo repeated the estimate for a "reference man" (aged 20 to 30, 70 kg, 170 cm) with modern data.

The mechanism behind their result is simple: almost all the bacteria live in one place. Because of the low pH of the stomach and the fast flow of contents through it and the small intestine, these sites hold relatively few bacteria; the colon, where contents stay longest and oxygen is nearly absent, holds almost all of them. Sender and colleagues give order-of-magnitude bounds by site: about $10^{14}$ in the colon, $10^{12}$ in dental plaque, $10^{11}$ each in the ileum, saliva and skin, and $10^{7}$ each in the stomach and in the duodenum and jejunum. In the colon about 99 % of the bacteria are obligate anaerobes.

![Order-of-magnitude upper bounds on the number of bacteria at each body site, on a logarithmic scale: colon $10^{14}$, dental plaque $10^{12}$, ileum, saliva and skin $10^{11}$ each, stomach and upper small intestine $10^{7}$ each; the diamond marks the best estimate for the colon, about $3.7 \times 10^{13}$](../../../figures/microbiology/human-microbiome/bacteria-by-body-site.svg)

The figure plots these bounds on a logarithmic axis, where each grid line is a factor of ten. Every site other than the colon lies at least a hundred times lower. Note that these are upper bounds, not estimates: the best estimate for the colon, marked by the diamond, lies below the end of its bar, as the worked example shows.

## Worked example: the ratio of bacterial to human cells

From 14 published studies Sender and colleagues derived a mean of about $0.92 \times 10^{11}$ bacteria per gram of wet stool, and they estimated the volume of colon contents as about $0.4\unit{L}$. Taking the density of the contents as close to that of water, $1\unit{g/mL}$, the colon holds

$$
N_\text{colon} \approx 0.92 \times 10^{11}\ \mathrm{g^{-1}} \times 400\unit{g} \approx 3.7 \times 10^{13}
$$

bacteria. Adding the other sites changes little: even taking every upper bound in the figure at face value, they total about $1.3 \times 10^{12}$, a few per cent of the colon. The authors' total is $N_\text{B} \approx 3.8 \times 10^{13}$ bacteria, with an uncertainty of about 25 %. Their count of human cells is $N_\text{H} \approx 3.0 \times 10^{13}$, about 84 % of them red blood cells (compare the cell count in [levels of organisation of the human body](../../anatomy/body-organization/levels-of-organization.md)). So

$$
\frac{N_\text{B}}{N_\text{H}} \approx \frac{3.8 \times 10^{13}}{3.0 \times 10^{13}} \approx 1.3 .
$$

**Check.** Luckey's inputs give $10^{11}\ \mathrm{g^{-1}} \times 1000\unit{g} = 10^{14}$ bacteria; divided by $10^{13}$ human cells, a round figure inside the range of $10^{12}$ to $10^{14}$ found in older sources, this reproduces the old ratio of 10. The change therefore comes from the inputs ($0.4\unit{L}$ of colon contents instead of about a litre, and a measured count of human cells instead of a round one), not from the arithmetic. The ratio is dimensionless, as it must be: grams cancel against "per gram". And it is fragile: each defecation removes a quarter to a third of the colon contents, so the ratio can swing by that much within a day. The robust statement is that bacterial and human cells are of the same order of magnitude. By mass the bacteria are a small part of the body: about $0.2\unit{kg}$ wet, roughly 0.3 % of the reference man's 70 kg, because bacterial cells are far smaller than most human cells.

## Composition at different body sites

Each habitat selects a different community.

- **Gut.** The colon holds hundreds of bacterial species, mostly from two phyla, Bacillota (formerly Firmicutes) and Bacteroidota (formerly Bacteroidetes), with smaller contributions from Pseudomonadota, Actinomycetota, Verrucomicrobiota and others, plus methane-producing archaea. Gut bacteria ferment dietary fibre that human enzymes cannot digest, producing short-chain fatty acids such as acetate, propionate and butyrate, which the host absorbs; butyrate is a fuel for the cells lining the colon.
- **Skin.** Communities follow the microenvironment. Oily (sebaceous) sites are dominated by *Cutibacterium* (formerly *Propionibacterium*) and *Staphylococcus*; moist sites by *Corynebacterium* and *Staphylococcus*; dry sites carry more mixed communities. In one study of ten people at twenty sites each, Actinomycetota made up about 52 % of sequences, Bacillota 24 %, Pseudomonadota 17 % and Bacteroidota 6 %.
- **Mouth.** Saliva and dental plaque carry dense, diverse communities, including streptococci and anaerobes such as *Fusobacterium*, *Veillonella* and *Actinomyces*; *Streptococcus mutans* contributes to tooth decay.
- **Vagina.** In most healthy adults of reproductive age the community is dominated by *Lactobacillus* species, whose lactic acid keeps the pH below about 4.5 and is thought to protect against colonisation by pathogens.

Within one adult the gut community is fairly stable over time, while between people it varies widely, even when they are healthy. The infant gut is colonised at birth, and the route of delivery affects which organisms arrive first; an adult-like community develops over roughly the first three years.

## How the microbiome is studied

Many resident microbes have never been grown in a laboratory, so culture alone gives a distorted picture. Modern studies sequence DNA extracted directly from a sample:

- **Amplicon (marker-gene) sequencing** copies one gene from every organism present, usually the 16S rRNA gene for bacteria and archaea (the gene whose conserved and variable regions make it a molecular ruler, as described in the prerequisite page) and the ITS region for fungi. Counting the sequence variants tells which taxa are present and in what proportions. It is cheap and fast but resolves organisms often only to genus, and says nothing directly about function.
- **Shotgun metagenomics** sequences all the DNA in a sample. It identifies organisms more finely, including viruses and fungi, and shows which genes, and so which metabolic capacities, the community carries. A problem peculiar to human samples is contamination by the host's own DNA, which can swamp the microbial signal in samples such as skin swabs or tissue.
- RNA, protein and metabolite studies add what the community is actually doing rather than what it could do.

The largest early survey, the US Human Microbiome Project, collected more than 5,000 samples from 242 healthy volunteers, at 15 body sites in men and 18 in women, and published its first reference results in 2012. One headline from such work is that the bacteria of the human microbiota together carry on the order of two million genes, about a hundred times the roughly 20,000 human genes.

## Common mistakes

- **"Ten bacterial cells for every human cell."** The figure was a rough 1972 guess; the modern estimate is closer to one to one. (Roughly ten to one does hold against nucleated human cells alone, because most human cells are red blood cells.)
- **Treating relative abundance as absolute.** Sequencing gives proportions. If one taxon doubles, all the others fall in percentage terms even if their numbers did not change.
- **Treating a stool sample as the whole gut.** Stool reflects the colon; the small intestine, with its own community, is poorly represented.
- **Reading association as cause.** Differences in microbiome composition between people with and without a disease do not show which caused which; that needs the kind of evidence discussed under *Koch's postulates*.
- **Calling residents "good bacteria" and others "bad".** Whether an organism is harmless depends on site and host state.

## Connections

This page builds on the domains and groups of [microbial diversity and classification](../bacteria/microbial-diversity-and-classification.md), and on 16S rRNA as a classifying molecule. The pages that follow use it: *Gut microbiota* looks in detail at the densest community, its metabolism and its development, and *Colonisation resistance* explains how resident communities keep incoming pathogens from gaining a foothold, for instance why disturbing the gut community can let *Clostridioides difficile* establish itself.
