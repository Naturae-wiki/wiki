---
id: physiology/endocrine-physiology/blood-glucose-regulation
title: "Regulation of blood glucose"
summary: "How insulin and glucagon from the pancreatic islets, with other hormones, keep blood glucose within a narrow range between meals and after them."
prerequisites: [physiology/endocrine-physiology/hormone-signalling, physiology/homeostasis/homeostasis-and-feedback]
tags: [physiology, endocrine-system, glucose, insulin, glucagon, pancreas, liver]
aliases: [regolazione della glicemia, omeostasi del glucosio, controllo glicemico]
references:
  - title: "Hypoglycemia Unawareness—A Review on Pathophysiology and Clinical Implications"
    author: "Laura Hölzen, Bernd Schultes, Sebastian M. Meyhöfer, Svenja Meyhöfer"
    url: "https://doi.org/10.3390/biomedicines12020391"
    license: "CC-BY-4.0"
    note: "Insulin falls first, growth hormone from about 3.7 mmol/L; levels that define hypoglycaemia, warning symptoms and how they are lost."
  - title: "Leptin-induced Trafficking of KATP Channels: A Mechanism to Regulate Pancreatic β-cell Excitability and Insulin Secretion"
    author: "V. Cochrane, S.-L. Shyng"
    url: "https://doi.org/10.3390/ijms20112660"
    license: "CC-BY-4.0"
    note: "Introduction only: how the ATP to ADP ratio closes potassium channels and leads to insulin release."
  - title: "The Role of the α Cell in the Pathogenesis of Diabetes: A World beyond the Mirror"
    author: "M. S. Martínez et al."
    url: "https://doi.org/10.3390/ijms22179504"
    license: "CC-BY-4.0"
    note: "Glucagon secretion and its inhibition by insulin and somatostatin within the islet; excess glucagon in type 2 diabetes."
  - title: "GLP-1 and Its Role in Glycogen Production: A Narrative Review"
    author: "J. Lotosky et al."
    url: "https://doi.org/10.3390/biomedicines13071610"
    license: "CC-BY-4.0"
    note: "Glycogen synthase and phosphorylase under insulin, glucagon and catecholamines; GLUT4; the incretins GLP-1 and GIP."
  - title: "The Physiology of Insulin Clearance"
    author: "R. N. Bergman, M. Kabir, M. Ader"
    url: "https://doi.org/10.3390/ijms23031826"
    license: "CC-BY-4.0"
    note: "Passage of insulin through the liver before the general circulation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
We eat a few times a day, but the brain uses glucose every minute and can neither make nor store a useful amount of it. The blood has to bridge the gap, and it carries surprisingly little: about $4\unit{g}$ in an adult, roughly a teaspoonful of sugar. A meal can deliver more than ten times that amount within an hour or two. A long night without food uses about twenty times that amount. Yet the fasting level stays near $4$ to $5.5\unit{mmol/L}$, and in most healthy people it does not go much above $7.8\unit{mmol/L}$ after food.

The blood is thus a corridor, not a warehouse. The warehouse is the **liver**, and two hormones from the pancreas give it opposite instructions. **Insulin** says *store*. **Glucagon** says *release*. The level holds steady because glucose itself controls the two hormones, a clear case of [negative feedback](../homeostasis/homeostasis-and-feedback.md).

## The sensor: a cell that turns glucose into a voltage

The beta cells of the [islets](../../anatomy/nervous-and-endocrine-systems/endocrine-gland-anatomy.md) measure glucose by burning it.

1. Glucose enters the cell. The higher its level in blood, the faster it is broken down.
2. The ratio of ATP to ADP in the cell rises.
3. ATP closes a class of potassium channels, the **KATP channels**, that are open at low glucose and keep the cell electrically quiet.
4. With potassium held in, the membrane depolarises.
5. Voltage-gated calcium channels open, calcium enters, and granules release insulin.

No receptor on the cell surface is needed for this: the chain counts *fuel*. When glucose is low the channels reopen and secretion fades.

Food in the gut adds a signal in advance. The **incretins** GLP-1 and GIP, released by the intestine, strengthen the response of the beta cell to glucose. The same glucose therefore releases more insulin when swallowed than when given into a vein.

The neighbouring **alpha cells** do the reverse. They release glucagon when glucose is low, and they are inhibited when it is high, in part by insulin itself and by *somatostatin* from the delta cells of the same islet. Both hormones drain into the portal vein, so the liver receives them first and at the highest concentration.

## The two instructions

| | insulin (after a meal) | glucagon (between meals) |
|---|---|---|
| liver | takes up glucose, makes glycogen; releases less glucose | breaks down glycogen, makes new glucose |
| muscle | takes up glucose, makes glycogen | little effect |
| fat tissue | takes up glucose, keeps its fat | little effect in people at usual levels |
| blood glucose | falls | rises |

In **muscle and fat** insulin causes transporters called **GLUT4** to move from the inside of the cell to its surface. More doors, more glucose entering. Liver and brain do not need insulin to let glucose in; in the liver insulin acts on what happens next.

In the **liver** the two hormones pull on the same enzymes through [second messengers](../cell-physiology/receptors-and-second-messengers.md). Insulin, by way of the kinase AKT, activates *glycogen synthase*. Glucagon raises cyclic AMP and so activates *glycogen phosphorylase*, which cuts glucose from glycogen. As the stores run down, the liver relies more on **gluconeogenesis**: new glucose from lactate, amino acids and glycerol. Muscle has much glycogen too, but keeps it. It lacks the enzyme that removes the phosphate group from glucose, so the sugar cannot leave.

![Top: two chains. After a meal glucose rises, beta cells release more insulin, liver, muscle and fat store glucose, and glucose comes down. Between meals glucose falls, alpha cells release more glucagon, the liver releases glucose, and glucose is held up. Bottom: a model of a 50 g glucose meal. When insulin follows glucose the curve peaks at 7.8 mmol/L after 25 minutes and is close to 5 again by two hours; when insulin stays at its fasting level it peaks at 13.1 mmol/L after about an hour and needs some four hours to return.](../../../figures/physiology/endocrine-physiology/glucose-two-responses.svg)

## The defences against a fall

A fall is the more urgent danger, since the brain fails within minutes when glucose is very low. The defences are layered. They start in roughly this order as glucose falls.

1. **Insulin secretion falls**, while glucose is still in the normal range. This alone lets the liver release glucose.
2. **Glucagon rises**, a little below that range.
3. **Adrenaline rises** at about the same point. It acts on the liver like glucagon and restrains insulin. When glucose falls further, to about $3.2\unit{mmol/L}$ in one study of ten healthy volunteers, adrenaline and the sympathetic nerves together cause the *warning symptoms*: tremor, a pounding heart, sweating.
4. **Growth hormone and cortisol** rise too, growth hormone at nearly the same level as glucagon. Their effect on glucose takes hours, so they matter in a long fast more than in a sudden fall.
5. **Behaviour**: hunger, and eating.

A value below $3.9\unit{mmol/L}$ is called level 1 *hypoglycaemia* in people with diabetes, and below $3.0\unit{mmol/L}$ level 2. Near this value the brain itself begins to suffer: confusion, odd behaviour, in the end seizures and coma. After repeated episodes the hormonal answer and the warning symptoms start at lower values or fail. This is *hypoglycaemia unawareness*. The layers explain why hypoglycaemia is rare in healthy people but common under insulin treatment: injected insulin does not fall when glucose does, so the first defence is lost.

## Worked example: a night without food

At rest and after an overnight fast an adult uses about $2\unit{mg}$ of glucose per kg of body mass per minute. For $70\unit{kg}$,

$$
2 \times 70 = 140\unit{mg/min} = 8.4\unit{g/h} .
$$

**How long would the blood last alone?** Its $4\unit{g}$ divided by $0.14\unit{g/min}$ gives $29$ minutes. Even with the glucose dissolved in the fluid between the cells, perhaps $12\unit{g}$ in all, the supply would be used up in about an hour and a half.

**What must the liver deliver?** With some help from the kidney, in ten hours $84\unit{g}$, or $21$ times the content of the blood. Part comes from glycogen, part from gluconeogenesis.

**How exact must the balance be?** Suppose release falls short of use by only $10\,\%$, which is $14\unit{mg/min}$ or $0.84\unit{g/h}$. From a pool of $12\unit{g}$ at $5\unit{mmol/L}$, that takes $7\,\%$ per hour, about $0.35\unit{mmol/L}$ each hour. By morning the level would be near $1.5\unit{mmol/L}$. No fixed setting could be accurate enough. Only continuous correction can hold the level.

**Check on units and limits.** Grams divided by grams per minute give minutes. If release equals use, the shortfall is zero and the level never changes, whatever the size of the pool.

## What the model curve shows

In the figure each litre of a $14\unit{L}$ glucose space receives sugar from the meal and loses it in two ways: a slow one that needs no extra insulin, and one proportional to insulin, which follows glucose with a delay of some twenty minutes. The parameters were chosen to be plausible, not fitted to people. Two features do not depend on the exact choice. The insulin response lowers and shortens the peak, and it cannot abolish it, because the hormone starts only after glucose has begun to rise.

When insulin is lacking, or the tissues respond poorly, the real curve moves towards the upper one. *Pathogenesis of diabetes mellitus* takes up this failure. Too much glucagon often adds to it: the liver goes on releasing glucose into blood that already has too much.

## Misconceptions and limits

- **"Insulin is needed for glucose to enter any cell."** Brain, liver and red cells take it up without. Muscle at work also takes up more without extra insulin.
- **"Sugar in the blood comes from the last meal."** After a night's fast most of it has been released by the liver, and a smaller share, about a quarter by some estimates, by the kidney.
- **"Glucagon is insulin's exact mirror."** It acts almost only on the liver, and it shares its task with adrenaline.
- **"Glucose is constant."** It moves all day; what is narrow is the range.
- Threshold values, rates and peaks differ with age, pregnancy, meal, activity and method. The numbers here serve to show proportions, not to judge a result.

## Place in the wiki

The page applies [hormone signalling](hormone-signalling.md) to a loop that needs no pituitary. *Metabolic functions of the liver* describes the warehouse, [Cellular energy metabolism](../cell-physiology/cellular-energy-metabolism.md) what cells do with the glucose, and *Adrenal hormones and the stress response* the hormones that join in under threat.
