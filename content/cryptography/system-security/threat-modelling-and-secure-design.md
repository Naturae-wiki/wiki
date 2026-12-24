---
id: cryptography/system-security/threat-modelling-and-secure-design
title: Threat modelling and secure design
summary: Listing what can go wrong before it does, and principles such as least privilege and defence in depth.
prerequisites: [cryptography/symmetric-cryptography/security-goals-and-attack-models]
tags: [security, design, threat-modelling]
aliases: [modellazione delle minacce, progettazione sicura]
references:
  - title: "Threat Modeling Cheat Sheet"
    author: OWASP Cheat Sheet Series team
    url: https://github.com/owasp/cheatsheetseries/blob/master/cheatsheets/Threat_Modeling_Cheat_Sheet.md
    license: CC-BY-SA-4.0
    note: Checked the four steps, the six STRIDE categories with the property each violates, and the four responses.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A sound cipher does not make a system secure. The key may sit in a file that every program can read, or a forgotten administration page may skip the login. Threat modelling is the habit of looking for such gaps on paper, while they are still cheap to close. It extends to a whole system the questions asked of a cipher in [security goals and attack models](../symmetric-cryptography/security-goals-and-attack-models.md): what is being protected, from whom, and what can that opponent do?

## Four questions

A threat model answers four questions in turn. What are we building? What can go wrong? What shall we do about it? Did we do a good enough job? The answers are, respectively, a picture of the system, a list of threats, a decision for each threat, and a review.

The picture is often a **data flow diagram**. It shows external parties, the processes that handle data, the stores that keep it, and the flows between them. On it one draws **trust boundaries**: lines where data or control passes between parts that are trusted to different degrees. A browser is under its user's control, so the line between browser and server is a trust boundary. So may be the line between a web server and its database, if the design wants the database to survive a compromise of the web server.

Boundaries matter because a check made on the wrong side of one is worthless. If the browser refuses a negative price, a user can still send the request without that page. The receiving side has to check again, since it is the first place where the system's own rules are enforced by code its owner controls.

## Finding threats with STRIDE

Staring at a diagram and asking "what can go wrong?" finds the threats one already had in mind. A prompt list widens the search. STRIDE, developed at Microsoft, names six kinds of threat, each the violation of a desirable property.

| Threat | Property violated | Question to ask |
|---|---|---|
| Spoofing | authentication | Can someone pretend to be another user or service? |
| Tampering | integrity | Can data or code be changed without permission? |
| Repudiation | accountability | Can someone deny an action because no reliable record exists? |
| Information disclosure | confidentiality | Can data reach someone who should not see it? |
| Denial of service | availability | Can legitimate users be kept out? |
| Elevation of privilege | authorisation | Can someone do more than they are allowed to? |

The list is a prompt, not a proof. Working through six questions for each element makes omissions less likely, but it cannot show that no threat was missed. It also says little about privacy harms caused by the system's legitimate owner, or about misuse of a valid workflow; other techniques exist for those.

## A worked example

Consider an invented online clinic calendar. Patients book through a browser; a web server handles requests; a database holds appointments; a separate reminder service reads the database each night and sends messages. The figure marks two trust boundaries.

![Data flow diagram of the clinic calendar: requests cross boundary 1 from the browser to the web server, and boundary 2 separates the two programs from the database. The label on each database flow is the permission that flow needs, and the reminder service needs only to read two columns.](../../../figures/cryptography/system-security/clinic-data-flow.svg)

Four threats, with likelihood and impact scored from 1 to 5 by judgement, might be recorded like this:

| Threat | Kind | Likelihood | Impact | Product |
|---|---|---|---|---|
| A patient changes an appointment number in a request and sees another patient's record | information disclosure | 4 | 5 | 20 |
| A stolen password is used to log in as a patient | spoofing | 4 | 4 | 16 |
| The reminder service is compromised and alters appointments | tampering | 2 | 4 | 8 |
| A member of staff denies having cancelled a visit | repudiation | 2 | 2 | 4 |

The product orders the discussion. It is not a measurement: the scores are ordinal guesses, and a product of 20 does not mean two and a half times the danger of a product of 8. A rare disaster and a frequent nuisance can also tie, though they call for different treatment.

Each threat then gets a **response**. One can *mitigate* it, reducing its likelihood or its effect; *eliminate* it by removing the feature concerned; *transfer* it, for example by contract or insurance; or *accept* it, in writing and with a reason. For the first threat the mitigation is a check in the web server that the requested appointment belongs to the logged-in patient. For the third, the reminder service gets a database account that can read two columns and write nothing. For the fourth, cancellations are logged with the account and the time.

The review closes the loop with tests. "Patient A requests an appointment of patient B and is refused" is a test that can run on each release. A mitigation that nobody can test is hard to distinguish from a hope.

## Principles that limit the damage

Lists of threats are incomplete, so a design should also behave well against threats nobody listed. A few old principles serve this purpose.

**Least privilege**: each part gets the permissions its task needs, and no others. In the example, count the pairs of operation and table column available to the reminder service. Suppose the appointments table has 8 columns and there are two operations, read and write, on each. A full account gives $8 \times 2 = 16$ permissions; the restricted one gives 2. An attacker who takes over the service inherits 2 rather than 16. The service is no less likely to be broken into, but the break-in is worth less.

**Defence in depth**: place several different protections in the way, so that one failure is not enough. Suppose three layers would each miss a given attack with probability $0.1$. If the misses are independent, all three miss it with probability $0.1^3 = 0.001$. Now suppose instead that all three rely on the same faulty library, so they fail together: the probability is back to $0.1$. The gain comes from the independence, not from the number of layers. Real layers lie somewhere between these cases, so the product should be read as an optimistic figure when failures are positively correlated.

**Fail-safe defaults**: access is refused unless a rule grants it. If a rule is forgotten, someone is wrongly refused and complains, and the fault is found. With the opposite default, a forgotten rule silently lets people in.

**Complete mediation**: each access to a protected object is checked, not only the first. **Separation of duties** requires two people or two components for a dangerous action. **Economy of mechanism** keeps the security-critical part small enough to review. **Open design** assumes that the opponent knows how the system works and puts the secrecy into keys, which can be replaced; this is Kerckhoffs's principle applied beyond ciphers.

## Common mistakes

The first mistake is to model once and file the document away. A new flow or a new supplier changes the diagram, so the model needs updating with the design.

The second is to protect only the outer boundary. If all internal parts trust each other fully, a single compromised part exposes the rest. The boundary around the database in the figure exists for that reason.

The third is to list protections in place of threats. "We use encryption" does not say against whom. Encryption of the disk helps when the disk is stolen; it does nothing against a query sent through the running application, which decrypts the data in the normal course of its work.

The fourth is to confuse acceptance with silence. Accepting a small risk is a legitimate decision, but only someone who has seen it written down can make it.

## Where this leads

The next pages of this section take single threats and study their mechanism. Memory corruption is a failure of a boundary inside one program, web attacks are failures at the boundary between data and commands, and user authentication answers the spoofing row of the table. In each, the pattern above recurs: remove the cause where possible, then limit what remains.
