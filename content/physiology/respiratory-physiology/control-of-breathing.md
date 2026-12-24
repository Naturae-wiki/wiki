---
id: physiology/respiratory-physiology/control-of-breathing
title: "Control of breathing"
summary: "How brainstem respiratory centres set the rhythm of breathing and adjust it to signals from central and peripheral chemoreceptors."
prerequisites: [physiology/respiratory-physiology/carbon-dioxide-transport, physiology/homeostasis/homeostasis-and-feedback]
tags: [physiology, brainstem, prebotzinger-complex, chemoreceptors, carotid-body, ventilation, feedback]
aliases: [controllo della respirazione, regolazione della ventilazione, centri respiratori]
references:
  - title: "Inspiratory Off-Switch Mediated by Optogenetic Activation of Inhibitory Neurons in the preBötzinger Complex In Vivo"
    author: "S. Hülsmann, L. Hagos, V. Eulenburg, J. Hirrlinger"
    url: "https://doi.org/10.3390/ijms22042019"
    license: "CC-BY-4.0"
    note: "Excitatory preBötzinger neurons needed for rhythm, inhibitory neurons and pons in ending inspiration (mice), vagal stretch feedback through the nucleus of the solitary tract."
  - title: "Sudden Unexpected Death in Epilepsy: Central Respiratory Chemoreception"
    author: "A. S. Dereli, A. Apaire, R. El Tahry"
    url: "https://doi.org/10.3390/ijms26041598"
    license: "CC-BY-4.0"
    note: "Central chemoreceptor regions: retrotrapezoid nucleus, raphe, nucleus of the solitary tract, locus coeruleus, hypothalamus."
  - title: "Analysis of Hypoxic and Hypercapnic Ventilatory Response in Healthy Volunteers"
    author: "S. Goldberg, H. M. Ollila, L. Lin et al."
    url: "https://doi.org/10.1371/journal.pone.0168930"
    license: "CC-BY-4.0"
    note: "Rise of ventilation per 1% carbon dioxide and per point of oxygen saturation in 551 young adults; site of peripheral chemoreceptors."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The heart has its own pacemaker and beats even when its nerves are cut. The breathing muscles do not: they are skeletal muscles, and without orders from the brain they stay still. These orders come from a network of nerve cells in the brainstem that works day and night without attention. The network does two things. It produces a **rhythm**, and it adjusts the depth and rate of breathing so that the gases in arterial blood stay nearly constant.

The surprise is which gas it watches most closely. At sea level the breathing of a healthy person follows *carbon dioxide*, and oxygen takes command only when it falls well below normal.

## The rhythm

The rhythm arises in the medulla. A small group of excitatory neurons on each side, the **preBötzinger complex**, fires in bursts, and each burst starts an inspiration. Experiments in rodents show that these cells are indispensable for the rhythm.

1. The burst is passed to premotor neurons lower in the medulla, and from there to the motor neurons of the spinal cord. Those of the phrenic nerve drive the diaphragm.
2. Inhibitory neurons, helped by cell groups in the **pons**, end the burst. In anaesthetised mice, exciting inhibitory cells of this region during inspiration cut the breath short, and exciting them during expiration delayed the next breath.
3. In quiet breathing expiration follows by itself, since the stretched lungs recoil. Neurons that drive the expiratory muscles become active when much air has to be moved.

Stretch receptors in the airways report the filling of the lungs through the vagus nerve and help to end inspiration (*Hering–Breuer reflex*). The cortex can take over for a while, as in speaking, singing or holding the breath, but only until the chemical drive becomes too strong.

## The chemical sensors

**Central chemoreceptors** lie in the brainstem. Carbon dioxide crosses easily from the blood into the brain, whereas hydrogen ions and bicarbonate cross slowly. In the fluid around the cells it forms acid, as in [blood](carbon-dioxide-transport.md) but with far less protein to buffer it. The sensors respond to this acidity. An important group is the *retrotrapezoid nucleus* on the ventral side of the medulla, which excites the rhythm generator. The raphe nuclei and other regions also react to carbon dioxide, and how the work is divided among them is still debated.

**Peripheral chemoreceptors** are mainly the **carotid bodies**, small organs at the fork of each common carotid artery. They respond to a low *pressure* of oxygen, and more strongly when the blood is acid; more carbon dioxide or acid also excites them. Their signals travel to the *nucleus of the solitary tract* in the medulla. They react within seconds. In people the increase in breathing caused by lack of oxygen depends on them: it has not been seen after both carotid bodies were removed, although many animals recover part of it.

![Left: a block diagram. In the medulla the preBötzinger complex produces the rhythm; it receives input from the pons, from central sensors for carbon dioxide and hydrogen ions, and from the nucleus of the solitary tract, which relays the carotid body and lung stretch. The cortex can act on the medulla voluntarily. The rhythm drives motor neurons and muscles, these ventilate the lungs, and the lungs set the arterial blood gases, which act back on the sensors. Right: alveolar ventilation against arterial carbon dioxide pressure from 30 to 60 mmHg. A rising controller line crosses three falling curves: rest at point 1, 40 mmHg; 2 per cent carbon dioxide inhaled at point 2, 43.7 mmHg; doubled production at point 3, 47.1 mmHg. Open point 4 lies on the doubled curve at 40 mmHg.](../../../figures/physiology/respiratory-physiology/control-of-breathing.svg)

*Right-hand curves calculated from the equations below.*

## Two lines that must cross

The loop has two halves, and each gives a relation between the arterial carbon dioxide pressure $P$ and the alveolar ventilation $\dot V_A$.

**The lungs.** More ventilation means less carbon dioxide. From the page on [alveolar gas](alveolar-gas-exchange.md), with $P_I$ the pressure in the inhaled air (normally almost zero):

$$
P = P_I + \frac{863\,\dot V_{\mathrm{CO_2}}}{\dot V_A}.
$$

**The controller.** More carbon dioxide means more ventilation. Above a threshold the measured response is close to a straight line of slope $S$. Around the resting point $(P_0, \dot V_0)$:

$$
\dot V_A = \dot V_0 + S\,(P - P_0).
$$

The body settles where both hold, at the crossing of the curves. To see how firm this point is, let the lung's relation be disturbed so that $P$ would rise by $d$ if ventilation did not change. A small extra ventilation $\Delta\dot V$ lowers $P$ by $(P_0/\dot V_0)\,\Delta\dot V$, which is the slope of the hyperbola at rest. With $\Delta\dot V = S x$, where $x$ is the remaining deviation,

$$
x = d - \frac{P_0}{\dot V_0}\,S\,x \quad\Rightarrow\quad x = \frac{d}{1+G}, \qquad G = \frac{S P_0}{\dot V_0}.
$$

This is the general result for [negative feedback](../homeostasis/homeostasis-and-feedback.md), now with a loop gain made of measurable quantities.

## Worked example

**The gain.** In a study of 551 healthy young adults, 369 of whom completed this test, ventilation rose on average by about $3\unit{L/min}$ for each additional 1% of carbon dioxide in the exhaled air. At sea level, 1% of the dry gas is $0.01\times(760-47) = 7.1\unit{mmHg}$, so $S \approx 3/7.13 = 0.42\unit{L/min}$ per mmHg. With $P_0 = 40\unit{mmHg}$ and $\dot V_0 = 863\times0.200/40 = 4.3\unit{L/min}$,

$$
G = \frac{0.42\times40}{4.3} \approx 3.9 .
$$

**Inhaling 2% carbon dioxide.** Now $P_I = 0.02\times713 = 14.3\unit{mmHg}$. With unchanged breathing, $P$ would rise to $54.3$. The linear formula predicts a rise of $14.3/4.9 = 2.9\unit{mmHg}$. The exact crossing lies at $43.7\unit{mmHg}$ with $\dot V_A = 5.9\unit{L/min}$ (point 2). The rise is a quarter of what it would have been. Check: $14.3 + 172.6/5.87 = 43.7$.

**Doubling production.** With $400\unit{mL/min}$ of carbon dioxide the lines cross at $47.1\unit{mmHg}$ (point 3). In real moderate exercise, however, arterial carbon dioxide stays close to its resting value (point 4), and breathing increases with the very first movements. The chemical loop cannot be the main driver, because its error signal is missing. The drive comes largely from the brain's own motor commands and from nerve endings in the working muscles. The chemoreceptors remain as a fine correction.

**Limiting cases.** If $S=0$, $G=0$ and the full disturbance remains. A very large $S$ would hold $P$ almost fixed, but with the delay between lung and sensor it would also make the loop swing.

## When oxygen is low

In the same volunteers ventilation rose by about $0.3\unit{L/min}$ in women and $0.4$ in men for each point by which the oxygen saturation fell. From $100$ to $60\unit{mmHg}$ of oxygen the saturation drops by only some 8 points, so the predicted increase is just 2 to $3\unit{L/min}$. Below that the [dissociation curve](oxygen-transport-by-haemoglobin.md) is steep, and the response grows quickly. The carotid body itself senses pressure and not saturation; it only happens that the response plots as a straight line against saturation.

The two loops can also oppose each other. At high altitude, low oxygen stimulates breathing, which washes out carbon dioxide and so quietens the central sensors. The net increase is smaller than the lack of oxygen alone would call for. During sleep this conflict often leads to *periodic breathing*, waves of deeper breaths separated by pauses.

## Sleep and disease

In deep, non-REM sleep the influences of wakefulness fall away, and breathing depends heavily on the chemical drive. In *congenital central hypoventilation syndrome*, caused by mutations of the gene *PHOX2B*, the response to carbon dioxide is weak or absent, and people with the condition may breathe adequately while awake but far too little when asleep. Opioids depress the brainstem network, which is the main danger of an overdose. Periodic breathing is also common in advanced heart failure. It is attributed mainly to chemical reflexes that respond too strongly, together with a slower circulation, which delays the signal from the lungs to the sensors.

## Common misconceptions and limits

- **"We breathe because we run out of oxygen."** In ordinary life the urge to breathe during a breath-hold comes mostly from rising carbon dioxide. Vigorous overbreathing before a dive is therefore dangerous: it lowers carbon dioxide and delays the urge, while oxygen may fall to the point of fainting.
- **"The carotid body measures oxygen content."** It responds to the pressure. In anaemia or carbon monoxide poisoning the content may be very low while this signal hardly changes.
- **"One centre controls breathing."** Several groups on both sides of the brainstem cooperate, and much of what is known about them comes from rodents.
- The slope $S$ varies widely (standard deviation about half of the mean) and was measured as total ventilation with extra oxygen in the gas; using it for alveolar ventilation is a simplification. The model holds for a steady state, reached only after minutes.

## Place in the wiki

This page closes the loop opened by [alveolar gas exchange](alveolar-gas-exchange.md) and is one of the examples announced in [homeostasis and feedback](../homeostasis/homeostasis-and-feedback.md). *Acid–base balance* joins it with the work of the kidney.
