---
id: microbiology/viruses/baltimore-classification
title: "Baltimore classification of viruses"
summary: "The grouping of viruses into seven classes by genome type and by the route each uses to make messenger RNA."
prerequisites: [microbiology/viruses/virus-structure-and-replication]
tags: [microbiology, viruses, baltimore-classification, rna-viruses, dna-viruses, reverse-transcription]
aliases: [classificazione di Baltimore, classificazione dei virus]
references:
  - title: "Baltimore classification"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Baltimore_classification"
    license: "CC-BY-SA-4.0"
    note: "The seven groups and their routes to messenger RNA, history (six groups in 1971, seventh added later), relation to formal taxonomy, hepatitis D virus."
  - title: "Viroplasms: Assembly and Functions of Rotavirus Replication Factories"
    author: "G. Papa, A. Borodavka, U. Desselberger"
    url: "https://doi.org/10.3390/v13071349"
    license: "CC-BY-4.0"
    note: "Rotavirus: 11 double-stranded RNA segments; polymerase and capping enzyme inside the particle, which releases plus-strand transcripts."
  - title: "Parvovirus RNA Processing: Compact Genomic Organization and Unique Alternative mRNA Processing Mechanisms"
    author: "L. K. Uhl, O. O. Fasina"
    url: "https://doi.org/10.3390/v17070984"
    license: "CC-BY-4.0"
    note: "Single-stranded DNA genome converted to a double-stranded template for transcription in the nucleus; strand polarity packaged; dependence on S phase."
  - title: "Insight into Influenza: A Virus Cap-Snatching"
    author: "C. De Vlugt, D. Sikora, M. Pelchat"
    url: "https://doi.org/10.3390/v10110641"
    license: "CC-BY-4.0"
    note: "Influenza A: eight negative-sense segments with bound viral polymerase, transcription in the nucleus."
  - title: "Using the Hepatitis C Virus RNA-Dependent RNA Polymerase as a Model to Understand Viral Polymerase Structure, Function and Dynamics"
    author: "E. Sesmero, I. F. Thorpe"
    url: "https://doi.org/10.3390/v7072808"
    license: "CC-BY-4.0"
    note: "Plus-strand genome copied through a minus-strand intermediate; error rate of RNA polymerases without proofreading."
  - title: "The C-Terminal Domain of HIV-1 Integrase: A Swiss Army Knife for the Virus?"
    author: "C. Rocchi, P. Gouet, V. Parissi, F. Fiorini"
    url: "https://doi.org/10.3390/v14071397"
    license: "CC-BY-4.0"
    note: "Reverse transcriptase and integrase are packaged in HIV-1 virions; RNA to double-stranded DNA to provirus; transcription by RNA polymerase II."
  - title: "A Role for the Host DNA Damage Response in Hepatitis B Virus cccDNA Formation—and Beyond?"
    author: "S. Schreiner, M. Nassal"
    url: "https://doi.org/10.3390/v9050125"
    license: "CC-BY-4.0"
    note: "Hepatitis B virus: gapped circular DNA of about 3 kb, repair in the nucleus, transcription by RNA polymerase II, reverse transcription of pregenomic RNA."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Viruses store their genes in more ways than cells do. The genome may be DNA or RNA, with one strand or two, and a single strand may be readable directly or only as its complement. This variety looks chaotic until one asks the question that David Baltimore asked in 1971: **how does this virus make messenger RNA?**

The question works because it concerns the one thing no virus can avoid. A virus has no ribosomes. Its proteins are made by the host's ribosomes, and these read only one kind of message. Whatever the genome is made of, the virus must get from there to messenger RNA. The number of possible starting points is small, and so is the number of routes.

## The convention: plus and minus

Messenger RNA is by definition the **plus** strand, written (+). A ribosome can read it. The complementary strand is the **minus** strand, (−). A strand of DNA with the same sequence as the messenger, with T in place of U, is also called plus.

Every nucleic acid is copied from its complement. So the immediate template for (+) messenger RNA is always a (−) strand, of DNA or of RNA. The classes differ in where this minus strand comes from.

## The seven classes

| class | genome in the particle | route to messenger RNA | example |
|---|---|---|---|
| I | double-stranded DNA | transcribed directly | herpesviruses |
| II | single-stranded DNA | made double-stranded, then transcribed | parvoviruses |
| III | double-stranded RNA | minus strand transcribed into (+) RNA | rotaviruses |
| IV | (+) single-stranded RNA | genome serves as messenger; more made through a (−) copy | hepatitis C virus |
| V | (−) single-stranded RNA | transcribed directly into (+) RNA | influenza viruses |
| VI | (+) single-stranded RNA | copied into DNA, inserted in the host genome, transcribed | HIV |
| VII | double-stranded DNA with a gap | gap repaired, then transcribed; genome remade from RNA | hepatitis B virus |

![Seven rows, one for each Baltimore class, lead from the genome in the particle to plus-strand messenger RNA. Straight blue lines are DNA, wavy red lines RNA; plus strands point right and minus strands left. Classes I, III and V reach messenger RNA in one step. Class II first makes double-stranded DNA; class IV can use its genome as messenger and makes more through a minus strand of RNA; class VI copies RNA into double-stranded DNA; class VII repairs the gap in its DNA.](../../../figures/microbiology/viruses/baltimore-routes.svg)

Three questions place almost any virus. Is the genome DNA or RNA? Has it one strand or two? If it is one strand of RNA, is it plus or minus? Then one more detail is needed for classes VI and VII: does the virus copy RNA into DNA? This step is **reverse transcription**.

## Who supplies the enzyme

The class of a virus says which polymerase it needs, and here lies its practical value. A cell has enzymes that make RNA from DNA. It does not offer the virus an enzyme that makes messenger RNA from an RNA genome, or DNA from one. A virus that needs such an enzyme must bring the gene, and sometimes the enzyme itself.

- **Classes I and II** can use the host's DNA-dependent RNA polymerase in the nucleus. Parvoviruses depend on the host so far that most of them replicate their DNA only in cells that are themselves copying DNA. Poxviruses are an exception in class I: they carry a transcription system of their own.
- **Classes III and V** face a problem of order. Their genome cannot be translated, and no host enzyme will transcribe it. The first messenger can be made only by a viral **RNA-dependent RNA polymerase**, but that is a viral protein, and to make it one would need messenger. The way out is to pack the finished enzyme into the particle. The rotavirus core holds its polymerase together with 11 segments of double-stranded RNA, and it releases messenger into the cytoplasm without ever setting its genome free. In influenza A virus each of the eight segments travels with a polymerase bound to it.
- **Class IV** needs no enzyme at the start. Its genome *is* messenger, so the polymerase is among the first products. Then the genome is copied into minus strands, and these into many plus strands.
- **Class VI** also has a plus-strand genome, but uses it as a template and not as a message at first. Retroviruses carry **reverse transcriptase** and integrase in the particle. The DNA made is joined to a host chromosome as a *provirus*, and host RNA polymerase II transcribes it.
- **Class VII** goes the other way round. The particle contains DNA of about 3 kb with one incomplete strand. In the nucleus it is repaired to a closed circle, which the host's RNA polymerase II transcribes. One of the transcripts is packed into new capsids and there reverse-transcribed into DNA. Unlike a retrovirus, hepatitis B virus does not need to integrate its DNA.

**A test of this logic.** Purified genomes, stripped of all proteins, should start an infection on their own in class IV, but not in classes III and V. That is the expected behaviour of each class, and it is why the terms *positive* and *negative* RNA virus say more than a detail of chemistry.

## Worked example: reading a genome

The start of a gene is invented here for illustration. Its messenger is

$$
5'\text{-AUG GCU UAA-}3'
$$

which a ribosome reads as methionine, alanine, stop.

**Class IV.** The genome contains this same sequence. It is read as it stands.

**Class V.** The genome contains the complement. Pairing A with U and G with C gives $3'\text{-UAC CGA AUU-}5'$, or in the usual direction

$$
5'\text{-UUA AGC CAU-}3' .
$$

If a ribosome were to read this, the codons would mean leucine, serine, histidine: a different message with no start codon. The virus must first transcribe it.

**Class I.** One DNA strand is $5'\text{-ATG GCT TAA-}3'$ and the other, the template, $5'\text{-TTA AGC CAT-}3'$.

**A second clue: composition.** In a double-stranded genome every A faces a U (or T) and every G a C, so their amounts must be equal. Suppose that an RNA genome is found to contain 30 % A, 20 % U, 28 % G and 22 % C. Since $30 \ne 20$, it cannot be double-stranded, and class III is excluded. The converse is not safe: a single strand might happen to have equal amounts. And composition cannot tell plus from minus. For this one must ask whether the RNA can be translated.

**Check.** Copying the class V sequence once more by the same rules returns AUG GCU UAA. Two complementary copies restore the original, which is why every single-stranded genome is replicated through its opposite strand.

## What the classification explains

**Drug targets.** Enzymes that the host does not use on its own behalf are attractive targets. Both HIV and hepatitis B virus depend on reverse transcription, although one is counted as an RNA virus and the other as a DNA virus, and nucleoside analogues can inhibit this step in both.

**Mutation.** Viral RNA polymerases generally do not correct their mistakes. Published estimates lie between one error per $10^3$ and one per $10^7$ nucleotides, against one per $10^9$ to $10^{10}$ in *E. coli*. A genome of $10^4$ nucleotides copied with one error per $10^5$ would carry a new mutation in about one copy in ten. Coronaviruses are a well-known exception with a correcting enzyme.

## Common mistakes and limits

- **"The classes are families of relatives."** They describe a chemical route, not descent. Formal taxonomy, which follows evolutionary relationships, uses realms, orders and families. One Baltimore class may contain unrelated viruses, and related viruses may fall into different classes.
- **"HIV is class IV, since its genome is (+) RNA."** What counts is the route. HIV goes through DNA, so it is class VI.
- **"Hepatitis B virus is class I."** It has DNA, but remakes it from RNA. The class was added after Baltimore's original six.
- **"Minus-strand means only minus genes."** Some viruses placed in class V are *ambisense*: part of a segment is coded in one direction and part in the other.
- **Not everything fits.** Hepatitis D virus has a small circular minus-strand RNA that is copied by the host's own polymerase.
- **The class says nothing about the disease.** Hepatitis C and hepatitis B viruses infect the same organ and belong to classes IV and VII.

## Place in the wiki

The step expanded here is the "synthesis" stage of [virus structure and replication](virus-structure-and-replication.md). *Major families of DNA viruses* and *major families of RNA viruses* fill the classes with members, *Retroviruses* follows class VI in detail, and *antiviral drugs* takes up the polymerases as targets.
