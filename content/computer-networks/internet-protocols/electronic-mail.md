---
id: computer-networks/internet-protocols/electronic-mail
title: Electronic mail
summary: How a message travels from server to server until it reaches a mailbox, and how the receiving side can check the sender.
prerequisites: [computer-networks/internet-protocols/domain-name-system, computer-networks/internet-protocols/transmission-control-protocol]
tags: [networks, internet, protocols]
aliases: [posta elettronica, SMTP, email]
references:
  - title: "Computer Networks: A Systems Approach, section on traditional applications"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/applications/traditional.rst
    license: CC-BY-4.0
    note: Checked the message format, MIME, transfer agents, the SMTP dialogue and its reply codes, and mailbox access.
  - title: "DMARC"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/DMARC
    license: CC-BY-SA-4.0
    note: Checked what SPF and DKIM verify, alignment, the three policies, the DNS names, and the effect of forwarding and lists.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Electronic mail works like the post. The sender hands a letter to a local office, offices pass it on, and it waits in a box until the recipient collects it. At no moment do the two people need to be connected at the same time. This principle is called **store and forward**: each server on the way accepts the whole message, keeps it on disk, and takes over the responsibility for the next step. The comparison also explains the main weakness. Anyone can write any return address on an envelope, and the basic protocol does not check it. The checks used today were added later and rest on the domain name system.

## The parts of the system

A person uses a mail program on a phone or computer, or a web page. Servers called **mail transfer agents** move messages. The path of a typical message from ada@example.org to bo@example.com has three legs.

First, Ada's program submits the message to the outgoing server of example.org, after logging in. Second, that server finds the server responsible for example.com and passes the message to it. Third, the message is put in Bo's mailbox, and Bo's program fetches it from there. The first two legs use the **Simple Mail Transfer Protocol**, SMTP, over a [TCP](transmission-control-protocol.md) connection. The last uses another protocol, usually IMAP, which leaves the messages on the server so that several devices see the same mailbox, or the simpler POP. SMTP pushes a message towards its destination, while IMAP and POP pull it when the reader asks.

The second leg needs a lookup. The sending server asks the [domain name system](domain-name-system.md) for the **MX records** of example.com. Each gives a preference number and the name of a server, and lower numbers are tried first. With the records "10 mx1.example.com" and "20 mx2.example.com", the sender connects to mx1 and turns to mx2 if mx1 cannot be reached. If a domain has no MX record at all, the sender tries the address of the domain name itself. The address after the @ thus names a domain, not a machine, and the owner can move the mail service by changing a record.

![The path of a message in three legs: submission to the sender's server, transfer to the server named by the MX record, and retrieval by the recipient's program. The receiving server consults the domain name system to check the sender.](../../../figures/computer-networks/internet-protocols/mail-path.svg)

## The dialogue between servers

SMTP is a conversation in lines of text. The client gives a command, and the server answers with a three-digit code and a remark for humans. In the simplified session below, `C` is the server of example.org, acting as client, and `S` is mx1.example.com.

```text
S: 220 mx1.example.com ready
C: EHLO mail.example.org
S: 250 mx1.example.com
C: MAIL FROM:<ada@example.org>
S: 250 OK
C: RCPT TO:<bo@example.com>
S: 250 OK
C: RCPT TO:<bob@example.com>
S: 550 no such user
C: DATA
S: 354 end with a line containing a single dot
C: From: Ada <ada@example.org>
C: To: bo@example.com
C: Subject: Tuesday
C:
C: Shall we meet at ten?
C: .
S: 250 accepted
C: QUIT
S: 221 bye
```

The first digit carries the meaning. A 2 means success, a 3 asks for more, a 4 reports a temporary failure, and a 5 a permanent one. After a 4 the client keeps the message in its queue and tries again later, often for days; after a 5 it gives up and reports the failure to the sender. Here the message is accepted for one recipient and refused for the other.

The answer 250 after the final dot is the important moment. With it the receiving server accepts responsibility, and the sending server may delete its copy. If the connection breaks after the server has stored the message but before the client reads the answer, the client will send it again, and the recipient may get it twice. This design prefers a duplicate to a loss.

## Envelope and letter

The example contains the sender twice. The addresses in `MAIL FROM` and `RCPT TO` form the **envelope**, which the servers use for delivery and for reporting failures. The lines `From:` and `To:` belong to the message, and the servers do not use them to route it. Mail programs show the reader the letter and not the envelope. The two may differ for good reasons: a blind copy has a recipient on the envelope who appears nowhere in the letter, and a mailing list puts its own address on the envelope so that failures return to it.

The message consists of header lines, an empty line and a body, originally all in ASCII text. The **MIME** standard adds other content without changing the servers: header lines state the type of each part, and binary data is written in base64, which uses 4 characters for each 3 bytes. An attachment of 3,000,000 bytes thus becomes 4,000,000 characters, plus line breaks.

## Checking the sender

Nothing in the dialogue proves that the client may speak for example.org. Three mechanisms, all relying on records that the owner of a domain publishes in the DNS, supply evidence.

**SPF** publishes the network addresses that may send mail for the domain. The receiver takes the domain of the envelope sender and checks whether the address of the connecting client is on the list. **DKIM** adds a digital signature in a header line. It covers the body and chosen header lines, among them `From:`, and names the signing domain, whose public key the receiver fetches from the DNS. A valid signature shows that the signed parts have not been changed since that domain signed them.

Both can succeed for a domain that the reader never sees. **DMARC** closes this gap by looking at the domain in the visible `From:` line. A message passes if SPF or DKIM passes and the domain it verified is **aligned** with the visible one: identical in strict mode, or belonging to the same registered domain in relaxed mode, the default. The domain owner also publishes what receivers are asked to do with failures: nothing except reporting (`none`), treating them as suspicious (`quarantine`), or refusing them (`reject`).

Consider four messages whose visible sender is ada@example.org, under strict alignment.

| message | SPF passes for | DKIM valid for | DMARC |
|---|---|---|---|
| sent directly | example.org | example.org | pass |
| forwarded unchanged by a school | none | example.org | pass |
| through a list that adds a footer | list.example.net | none | fail |
| from a stranger's own domain | example.net | example.net | fail |

In the second row, the forwarding server kept the original envelope sender, and its address is not on example.org's list, so SPF fails; the signature survives because the content is unchanged. In the third, the footer breaks the signature, and SPF passes only for the list's own domain. A legitimate message fails here, which is why some lists replace the `From:` line with their own address. In the last row both checks pass, but for a domain that is not the visible one, and alignment exposes the difference.

## Common mistakes

A pass does not mean that a message is honest. It says that the domain in the `From:` line authorised it. A deceiver can register a similar-looking domain and configure all three mechanisms correctly, so the reader still has to look at the name, and the display name in front of the address is not verified at all.

Protection in transit is also misjudged. Servers commonly encrypt their connection with TLS, but each leg is encrypted separately, and every server on the way handles the message in the clear. Only encryption between the end users hides the content from the servers, and it leaves the envelope visible. Finally, acceptance by the receiving server is not proof of reading, or even of delivery to the inbox, since filtering often takes place afterwards. The contrast with the [hypertext transfer protocol](hypertext-transfer-protocol.md) is instructive: there, the client normally waits for the result of its request, whereas mail trades that immediate answer for delivery that survives hours of failure.
