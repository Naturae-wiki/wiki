---
id: anatomy/body-organization/body-planes-and-sections
title: "Body planes and sections"
summary: "The sagittal, coronal and transverse planes that divide the body and define the sections used in dissection and medical imaging."
prerequisites: [anatomy/body-organization/anatomical-position-and-directional-terms]
tags: [anatomy, body-organization, anatomical-terminology, anatomical-planes, medical-imaging]
aliases: [piani anatomici, piani e sezioni del corpo, piano sagittale]
references:
  - title: "Anatomical plane"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Anatomical_plane"
    license: "CC-BY-SA-4.0"
    note: "Sagittal, median and parasagittal, coronal, transverse planes; longitudinal planes; 'sagittal' meaning arrow-like; quadruped and rodent brain usage; DICOM patient axes."
  - title: "Coronal plane"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Coronal_plane"
    license: "CC-BY-SA-4.0"
    note: "Frontal plane as synonym; perpendicular to sagittal and transverse planes; name from Latin corona, after the direction of the coronal suture."
  - title: "Transverse plane"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Transverse_plane"
    license: "CC-BY-SA-4.0"
    note: "Axial and horizontal as synonyms; superior and inferior parts; vertical in quadrupeds; named transverse planes (transpyloric, subcostal, umbilical) and their levels."
  - title: "CT scan"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/CT_scan"
    license: "CC-BY-SA-4.0"
    note: "Axial images shown as if viewed from the patient's feet, patient's right on the image's left; multiplanar reconstruction of transverse data into sagittal and coronal planes."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
To see inside a solid object you must cut it, and the picture you get depends on the direction of the cut. A loaf sliced lengthwise and a loaf sliced across show different shapes, though the bread is the same. The body is no different: a dissector's knife, a microscope slide or a scanner's image always shows a flat **section**, and it can be interpreted only if one knows the plane in which it was taken. Anatomy therefore names three reference planes, at right angles to each other, defined relative to the [anatomical position](anatomical-position-and-directional-terms.md). This page defines them, shows how they relate to the directional terms, and explains how sections in these planes are used in dissection and in medical imaging.

## The three cardinal planes

All three planes are defined for a body in the anatomical position, standing upright and facing forwards.

- A **sagittal plane** is vertical and runs from front to back. It separates parts on the left from parts on the right. The one sagittal plane that passes through the midline, through the nose, the sternum, the umbilicus and the vertebral column, is the **median** (or midsagittal) plane, and it divides the body into right and left halves that are roughly mirror images. Any other sagittal plane, parallel to it, is **parasagittal** and divides the body into unequal right and left parts. The name means "like an arrow", traditionally after the sagittal suture of the skull, which runs from front to back along the top of the head.
- A **coronal plane**, also called a **frontal plane**, is vertical and runs from side to side. It separates anterior (front) parts from posterior (back) parts. The name comes from the Latin *corona*, "crown", because the plane runs in the same direction as the coronal suture, which crosses the top of the skull from one side to the other.
- A **transverse plane**, also called a **horizontal** or **axial** plane, is parallel to the ground. It separates superior (upper) parts from inferior (lower) parts.

Sagittal and coronal planes are both vertical and are grouped together as **longitudinal planes**; transverse planes are perpendicular to them. A plane that is not parallel to any of the three is **oblique**.

The cut surface produced along a plane is named after it: a sagittal section, a coronal section, a transverse section. A transverse section is also called a **cross-section**, and a section along the length of a limb or organ a **longitudinal section**.

![A block model of trunk and head, seen from the front, cut in each of the three cardinal planes with the two parts pulled apart. Left: the median sagittal plane separates right from left; the hatched cut surface is a sagittal section. Middle: a coronal plane separates anterior from posterior. Right: a transverse plane separates superior from inferior. The arrow in each panel is the axis perpendicular to the plane.](../../../figures/anatomy/body-organization/body-planes.svg)

The figure shows each plane as a cut through a simplified body, with the two parts separated so that the section, hatched, can be seen.

## Planes, axes and directional terms

The planes are tied to three axes, each running between a pair of opposite directional terms:

| Axis | Runs between | Perpendicular to | Contained in |
|---|---|---|---|
| left–right (transverse axis) | right and left, medial and lateral | sagittal planes | coronal and transverse planes |
| anteroposterior axis | anterior and posterior | coronal planes | sagittal and transverse planes |
| longitudinal (vertical) axis | superior and inferior | transverse planes | sagittal and coronal planes |

Each plane is perpendicular to one axis and contains the other two. So moving along the axis perpendicular to a plane takes you from one of its parts to the other: crossing a sagittal plane means moving medially or laterally, crossing a coronal plane means moving anteriorly or posteriorly, and crossing a transverse plane means moving superiorly or inferiorly. In the language of geometry, a plane is fixed by a point it passes through and a normal vector perpendicular to it. Writing $\vec r$ for the position of a point and $\vec r_0$ for one point of the plane, the plane is the set of points with

$$
\vec n \cdot (\vec r - \vec r_0) = 0 ,
$$

and the three cardinal planes are those whose normal $\vec n$ points along the left–right, the anteroposterior or the longitudinal axis. An oblique plane has a normal with components along two or three axes.

Imaging software uses exactly this description. In the DICOM standard for medical images, the patient's $x$ axis runs from right to left, $y$ from front to back and $z$ from the feet towards the head. A sagittal plane is then a plane of constant $x$, a coronal plane one of constant $y$, and a transverse plane one of constant $z$. A point with coordinates $(x_1, y_1, z_1)$ appears in exactly one image of each stack: the sagittal image at $x = x_1$, the coronal image at $y = y_1$ and the transverse image at $z = z_1$.

## Sections in imaging

Computed tomography (CT) and magnetic resonance imaging (MRI) produce stacks of sections, and the names of the planes are the everyday language for describing them. CT is usually acquired as transverse ("axial") slices. By convention these are displayed as if the viewer were standing at the patient's feet looking towards the head, with the anterior surface at the top of the image. The patient's right therefore appears on the left of the image, as it does when one faces a person. In a normal axial image of the upper abdomen the liver, which lies mostly on the right, appears on the left side of the screen.

Modern scanners collect data in nearly equal resolution in all directions, so the stack of transverse slices can be recomputed into sagittal and coronal sections, a step called multiplanar reconstruction.

**Worked example: a reconstructed section.** Suppose a CT of the trunk uses a $400\unit{mm}$ wide field of view divided into a $512 \times 512$ grid, with slices $1.25\unit{mm}$ apart, over a scan length of $600\unit{mm}$.

- Each pixel in a transverse image is $400/512 \approx 0.78\unit{mm}$ wide.
- The number of transverse slices is $600 / 1.25 = 480$.
- A reconstructed sagittal image takes one column of pixels, running anteroposteriorly, from each slice. It is $512$ pixels wide and $480$ pixels tall, and each of its pixels measures $0.78\unit{mm}$ anteroposteriorly by $1.25\unit{mm}$ superoinferiorly.

As a check, the reconstructed image measures $512 \times 0.78 \approx 400\unit{mm}$ by $480 \times 1.25 = 600\unit{mm}$, the field of view and the scan length, as it must. If the slice spacing were much larger than the pixel width, say $5\unit{mm}$, the sagittal image would have only $120$ rows and would look stretched and blocky in the vertical direction: the reconstruction cannot add detail along the longitudinal axis that the slices did not record.

## Oblique sections and how shapes change

A structure looks different in different planes, and an oblique cut changes its apparent shape and size. Take a roughly cylindrical limb segment of diameter $d = 10\unit{cm}$. A true cross-section, perpendicular to its long axis, is a circle $10\unit{cm}$ across. A plane tilted by an angle $\theta$ from the cross-section cuts an ellipse whose short axis is still $d$ but whose long axis is $d / \cos\theta$:

- at $\theta = 30^\circ$ the long axis is $10 / \cos 30^\circ \approx 11.5\unit{cm}$, about 15% longer;
- at $\theta = 60^\circ$ it is $20\unit{cm}$, twice the diameter;
- as $\theta \to 0$ it returns to $d$, the circle, and as $\theta \to 90^\circ$ the ellipse grows without limit because the plane becomes a longitudinal section along the cylinder.

The same geometry explains why a blood vessel or a bowel loop that runs obliquely through a slice looks oval rather than round, and why measurements of a tubular structure are made in a plane perpendicular to its own axis.

## Common mistakes and limits

- **Confusing coronal and sagittal.** A coronal section shows the body as you see it from the front, with both left and right sides in view; a sagittal section shows it in profile, with front and back in view.
- **Reading the image's left as the patient's left.** In standard axial and frontal views the patient's right is on the viewer's left. Labels on the image, not intuition, decide.
- **Thinking "median" and "sagittal" mean the same thing.** The median plane is one particular sagittal plane; there are infinitely many parasagittal ones.
- **Applying human words to other animals.** In a four-legged animal the transverse plane is vertical and the plane that corresponds to the human coronal plane is horizontal; it is called the dorsal plane. Even in human neuroanatomy, the bends of the brain mean that planes named for the brain do not coincide exactly with body planes.
- **Forgetting the posture.** As with the directional terms, the planes refer to the anatomical position. A transverse section of a person lying on a scanner table is still called transverse, although it is vertical in the room.

## Connections

The planes rest on the [anatomical position and directional terms](anatomical-position-and-directional-terms.md), which give the directions that each plane separates. Several transverse planes have their own names because they pass through useful landmarks, for instance the transpyloric plane, typically at the level of the lower border of the first lumbar vertebra, and the subcostal plane along the lowest edge of the ribs. Planes like these, together with the median plane, are used to divide the trunk into body cavities and regions, the subject of the next page in this section. Later pages on organs and systems describe structures as they appear in these sections, and every page that uses medical images assumes the conventions described here.
