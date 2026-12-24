---
id: anatomy/tissues/connective-tissue
title: "Connective tissue"
summary: "Tissues made of scattered cells in an extracellular matrix of fibres and ground substance, ranging from loose tissue and fat to tendon and blood."
prerequisites: [anatomy/tissues/tissue-types]
tags: [anatomy, histology, connective-tissue, extracellular-matrix, collagen, tendon, adipose-tissue]
aliases: [tessuto connettivo, connettivo propriamente detto, tessuti connettivi]
references:
  - title: "Connective tissue"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Connective_tissue"
    license: "CC-BY-SA-4.0"
    note: "Components, loose and dense, regular and irregular, special types, three fibre types and their sites, mesenchyme, type I collagen 25% of protein, scurvy, Marfan and Ehlers-Danlos."
  - title: "Innovative Strategies in Tendon Tissue Engineering"
    author: "Eleonora Bianchi, Marco Ruggeri, Silvia Rossi, Barbara Vigani, Dalila Miele, Maria Cristina Bonferoni, Giuseppina Sandri, Franca Ferrari"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC7827834/"
    license: "CC-BY-4.0"
    note: "Pharmaceutics 2021. Tendon hierarchy, water about 68%, few vessels, parallel fibres, strength 5-100 MPa, failure strain 10-15%, Young's modulus 20-1200 MPa."
  - title: "Hyaluronic Acid: Redefining Its Role"
    author: "G. Abatangelo, V. Vindigni, G. Avruscio, L. Pandis, P. Brun"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC7409253/"
    license: "CC-BY-4.0"
    note: "Cells 2020. Hyaluronic acid hydrates the matrix and resists compression; proteoglycans such as aggrecan bind it into very large, gel-forming complexes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Take away the epithelia, the muscles and the nerves, and the body would still keep much of its shape. What remains is **connective tissue**: the framework that holds organs together, the cables that tie muscle to bone, the padding under the skin, the skeleton itself and, less obviously, the blood.

The picture to keep in mind is reinforced gel. A few cells live in a large volume of material that they or their predecessors made, the **extracellular matrix**. Fibres run through a watery gel; the fibres resist being pulled and the gel resists being squeezed. The proportions of the ingredients, and above all the **direction of the fibres**, decide whether the result is a tendon, a layer of fat or the deep layer of the skin. This reverses the rule for epithelium, where [the cells do the work and the matrix is thin](tissue-types.md).

## The three ingredients

**Cells.** The resident cell of most connective tissues is the **fibroblast**, which makes the fibres and the ground substance. **Adipocytes** store fat. **Macrophages**, **mast cells**, plasma cells and other white blood cells live in loose connective tissue or pass through it, and start inflammatory and immune responses there.

**Fibres.** There are three kinds.

- **Collagen fibres**, mostly type I collagen, are strong in tension and stretch little. They dominate tendons, ligaments, the dermis and bone. Type I collagen alone is about a quarter of the body's protein.
- **Elastic fibres** can be stretched and recoil. They are plentiful in the walls of large arteries and in a few ligaments, such as the ligamenta flava of the vertebral column.
- **Reticular fibres**, made of type III collagen, are fine and form a branching mesh that supports the cells of the liver, bone marrow and lymphoid organs.

**Ground substance.** This is the clear, viscous material between the fibres. It consists of water held by **glycosaminoglycans**, long sugar chains such as hyaluronic acid, and by **proteoglycans**, proteins that carry many such chains. Together they form very large, hydrated complexes, which is why the matrix behaves as a gel and resists compression. Nutrients and wastes diffuse through it between capillaries and cells.

## Classification

| Group | Tissue | Matrix | Example |
|---|---|---|---|
| Connective tissue proper, loose | areolar | much ground substance, few fibres in all directions | beneath epithelia |
| | adipose | little matrix, large fat cells | under the skin |
| | reticular | mesh of type III collagen | lymph nodes, bone marrow |
| Connective tissue proper, dense | regular | tightly packed parallel collagen | tendons, ligaments |
| | irregular | tightly packed collagen in many directions | deep dermis |
| Specialised | cartilage | firm gel with fibres | joint surfaces, ear |
| | bone | collagen hardened by mineral | skeleton |
| | blood, lymph | liquid | in vessels |

Loose and dense differ in the ratio of ground substance to fibres. Regular and irregular differ only in the arrangement of the fibres, and that difference is worth working out, because it explains most of what the dense tissues do.

What unites so varied a list is origin. Almost all connective tissue develops from **mesenchyme**, a loose embryonic tissue that comes mainly from the mesoderm.

## From molecule to tendon

Collagen shows how strength is built in steps. Three protein chains wind into a rod-like triple helix. Rods assemble side by side, with a regular stagger, into **fibrils** 10 to 500 nm in diameter; fibrils bundle into **fibres** a few micrometres thick; and in a tendon, fibres are grouped into **fascicles** wrapped in thin connective tissue that carries nerves and vessels. Cross-links between molecules let the load pass from one to the next.

The cells that make this chain need vitamin C. In **scurvy**, prolonged lack of the vitamin, collagen synthesis fails and connective tissue weakens. Inherited defects of matrix proteins, as in many forms of Ehlers–Danlos syndrome and in Marfan syndrome, also affect several organs at once, because the same matrix proteins are used throughout the body.

## Why fibre direction matters: a model

Pull a piece of tissue so that it lengthens by a small fraction $\varepsilon$ (the **strain**, a pure number). Consider a straight fibre at an angle $\theta$ to the pull, and ignore any change of width.

1. **Stretch of the fibre.** The fibre lengthens by the fraction $\varepsilon\cos^2\theta$. One factor $\cos\theta$ appears because only part of its length lies along the pull, the other because only part of the displacement lies along the fibre.
2. **Stress in the fibre.** If the fibre has Young's modulus $E_f$ (in $\mathrm{Pa}$), the stress along it is $E_f\,\varepsilon\cos^2\theta$.
3. **Share in the pull.** Only the component $\cos\theta$ of its force acts along the pull, and a tilted fibre crosses fewer sections per unit area by another factor $\cos\theta$.

If fibres fill a fraction $\varphi$ of the volume, the stress they carry is therefore

$$
\sigma = \varphi\,E_f\,\varepsilon\,\langle\cos^4\theta\rangle ,
$$

where the brackets mean the average over all fibres. Now compare arrangements.

- **All fibres parallel, pulled along them** ($\theta = 0$): the average is $1$.
- **All fibres parallel, pulled at an angle $\alpha$**: $\cos^4\alpha$, which is $0.25$ at $45^\circ$ and $0$ at $90^\circ$.
- **Fibres in all directions of a plane**: since $\cos^4\theta = \tfrac38 + \tfrac12\cos 2\theta + \tfrac18\cos 4\theta$ and the last two terms average to zero, the result is $\tfrac38$, whatever the direction of pull.
- **Fibres in all directions of space**: $\int_0^{\pi/2}\cos^4\theta\,\sin\theta\,\dd\theta = \tfrac15$.

![Left, drawings of the fibres in dense regular tissue, all parallel, and in dense irregular tissue, running in many directions of a plane. Right, stiffness relative to parallel fibres pulled lengthwise, against the angle of pull from 0 to 90 degrees. The solid curve for parallel fibres falls from 1 through 0.25 at 45 degrees to 0; the dashed line for fibres in all directions stays at 0.375. They cross at 38.5 degrees](../../../figures/anatomy/tissues/fibre-direction-stiffness.svg)

A tendon, pulled always along one line, puts every fibre on that line. Skin, which may be pulled any way, gives up more than half of the possible stiffness to be equally strong in every direction. Beyond about $38.5^\circ$ (where $\cos^4\alpha = \tfrac38$) from the fibre axis, the irregular arrangement is the stiffer of the two.

## Worked example: a loaded tendon

Take illustrative values: a tendon of cross-section $A = 60\unit{mm^2}$ and length $150\unit{mm}$, pulled with $F = 3000\unit{N}$, with a modulus $E = 1000\unit{MPa}$ along its fibres.

- Stress: $\sigma = F/A = 3000\unit{N}/60\unit{mm^2} = 50\unit{N/mm^2} = 50\unit{MPa}$.
- Strain: $\varepsilon = \sigma/E = 50/1000 = 0.05$, so the tendon lengthens by $0.05 \times 150 = 7.5\unit{mm}$.

**Check.** Reported tensile strengths of tendon and ligament range from $5$ to $100\unit{MPa}$, with failure at strains of about $10$ to $15\,\%$ and moduli of $20$ to $1200\unit{MPa}$. Our load is high but within the range of what strong tendons bear. If the same fibres ran in all directions of a plane, the same $5\,\%$ stretch would be reached at $\tfrac38 \times 3000 \approx 1100\unit{N}$.

**Limits.** Real collagen fibres are wavy at rest, so tendon is soft at first and stiffens as they straighten. Fibres also turn towards the pull and slide past each other, and tissue is viscoelastic: its response depends on how fast it is loaded.

## Common mistakes

- **"Connective tissue only connects."** It also stores energy (fat), transports (blood) and hosts much of the immune defence.
- **"Loose means weak and useless."** Loose tissue lets organs slide and carries the vessels that feed epithelia.
- **"Tendons and ligaments are the same thing."** Both are mostly dense regular tissue, but tendons join muscle to bone and ligaments join bone to bone.
- **"Collagen is elastic like rubber."** Collagen resists stretch; the easy, reversible stretch belongs to elastic fibres.
- **"All connective tissue heals quickly."** Tendon has few vessels, and cartilage has none.

## Place in the wiki

This page builds on [the four basic tissue types](tissue-types.md). *Structure of bone and cartilage* takes up the two stiff specialised tissues, and *Skin and the integumentary system* shows loose, dense and adipose tissue stacked under an epithelium. *Muscle attachments and actions* uses tendons as cables. *Tissue regeneration and repair* explains how fibroblasts fill a wound with new matrix, and malignant tumours of connective tissue are the **sarcomas** of *Neoplasia and tumour nomenclature*.
