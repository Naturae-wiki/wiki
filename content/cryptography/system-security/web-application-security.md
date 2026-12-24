---
id: cryptography/system-security/web-application-security
title: Web application security
summary: Injection, cross-site scripting and request forgery as failures to keep data, code and authority apart, and their remedies.
prerequisites: [computer-networks/internet-protocols/hypertext-transfer-protocol, databases/relational-databases/sql, cryptography/system-security/threat-modelling-and-secure-design]
tags: [security, web, sql]
aliases: [sicurezza delle applicazioni web, SQL injection]
references:
  - title: "SQL Injection Prevention Cheat Sheet"
    author: OWASP Cheat Sheet Series team
    url: https://github.com/owasp/cheatsheetseries/blob/master/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md
    license: CC-BY-SA-4.0
    note: Checked parameterised queries and fixed choices for table and column names.
  - title: "Cross Site Scripting Prevention Cheat Sheet"
    author: OWASP Cheat Sheet Series team
    url: https://github.com/owasp/cheatsheetseries/blob/master/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md
    license: CC-BY-SA-4.0
    note: Checked that output encoding depends on the context and that sanitisers serve user-authored HTML.
  - title: "Cross-Site Request Forgery Prevention Cheat Sheet"
    author: OWASP Cheat Sheet Series team
    url: https://github.com/owasp/cheatsheetseries/blob/master/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md
    license: CC-BY-SA-4.0
    note: Checked tokens, SameSite cookies, Fetch Metadata headers and the effect of cross-site scripting.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A web application spends much of its time writing small programs. It writes SQL for the database and HTML, which may contain scripts, for the browser. These texts mix fixed parts written by the developer with values that came from users. If the receiving interpreter cannot tell the two apart, a value can act as an instruction. That single mistake explains injection and cross-site scripting. Request forgery is its close relative: there the server mistakes a request that the browser sent for a request that the user intended.

## Injection into a query

Suppose a program looks up a patient by surname and builds the query by joining strings. The database receives one string and parses it; which characters came from the user is no longer recorded anywhere. No malice is needed to see the fault. The surname O'Brien contains an apostrophe, the character that ends a text value in [SQL](../../databases/relational-databases/sql.md).

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE patients (id INTEGER, surname TEXT)")
db.executemany("INSERT INTO patients VALUES (?, ?)", [(1, "Rossi"), (2, "O'Brien")])
name = "O'Brien"

try:                                  # unsafe: the value becomes part of the SQL text
    db.execute("SELECT id FROM patients WHERE surname = '" + name + "'")
except sqlite3.OperationalError as error:
    print("pasted:", error)

rows = db.execute("SELECT id FROM patients WHERE surname = ?", (name,))
print("bound:", rows.fetchall())      # safe: the value travels separately
```

```output
pasted: near "Brien": syntax error
bound: [(2,)]
```

In the first query the value ended after the letter O, and `Brien` was read as SQL. Here the result is an error. Text chosen with care could instead form valid SQL and change what the query means, within the privileges of the application's database account. That is **SQL injection**.

![The same surname in two queries, split into the tokens the database sees. Pasted into the text, the name breaks into a short value followed by stray SQL tokens; bound to a placeholder, the statement keeps its structure and the name arrives as one value.](../../../figures/cryptography/system-security/web-injection-parse.svg)

The remedy is a **parameterised query**. The statement with its placeholder `?` is parsed first, which fixes its structure; the value is supplied afterwards and is used as a value whatever characters it holds. This is why binding works for each possible input, while a filter that removes suspicious characters has to foresee them, and would also spoil O'Brien's name.

A placeholder stands for a value, not for a table name, a column name or a keyword such as `DESC`. If users may choose the sorting column, the program should map their choice to one of a fixed list of names that it owns. The account used by the application should also have [least privilege](threat-modelling-and-secure-design.md), so that a query that slips through can do less.

## Cross-site scripting

The second interpreter is the browser. Suppose a site shows comments by pasting them into a page. If a comment contains markup, the browser parses it as markup, and markup can carry scripts. A script delivered in a page runs with the authority of the site's **origin**: the combination of scheme, host and port. The browser's same-origin policy stops scripts of other origins from reading the site's pages, but it does not help here, because the injected script appears to belong to the site. It can read what the user sees and send requests as that user. This is **cross-site scripting**, abbreviated XSS.

The remedy mirrors the first one: the value must reach the browser in a form that can only be data. **Output encoding** replaces the characters that have a meaning in the target language.

```python
from html import escape
comment = "if a<b & b<c then a<c"
print("<p>" + escape(comment) + "</p>")
```

```output
<p>if a&lt;b &amp; b&lt;c then a&lt;c</p>
```

The browser displays the original comment, and none of its characters open a tag. The right encoding depends on the **context**. HTML text, attribute values, scripts, style sheets and URLs have different grammars, so an encoding meant for one may not protect another. For instance, HTML encoding does not make an arbitrary URL safe to use as a link, since the danger may lie in its scheme and not in a special character. Template engines that encode by default remove most of the opportunities to forget, provided that their "insert raw HTML" functions are avoided.

When users are meant to write formatted text, encoding would destroy the formatting. Then a maintained **sanitiser** parses the HTML and keeps an allowed list of harmless elements. As a second layer, a **Content Security Policy** header tells the browser which script sources to accept. It can limit the harm of a mistake; it is not a replacement for encoding.

## Request forgery

HTTP is stateless, so after login a site usually gives the browser a cookie that identifies the session. The browser attaches cookies according to the destination of a request. Historically it did so whichever site had caused the request. A page on another site could therefore submit a form to the bank, and the request would arrive with the user's valid cookie. The cookie proves which browser sent the request; it does not prove that the user meant it. This is **cross-site request forgery**, or CSRF.

The attacker in this model can cause a request but cannot read the bank's pages, thanks to the same-origin policy. The defence uses that gap. The server puts a secret random **token**, tied to the session, into its own forms, and refuses a state-changing request that does not bring it back. Suppose the token has 128 random bits. A forged request must guess it, and one guess succeeds with probability $2^{-128} \approx 2.9 \times 10^{-39}$.

Other protections attack the cause from a different side. The cookie attribute `SameSite` tells the browser to withhold the cookie on cross-site requests: `Strict` in general, `Lax` with an exception for top-level navigation by methods such as GET. A *site* is wider than an origin: other subdomains of the same registered domain normally count as the same site, so the attribute does not stop requests from them. Modern browsers also add headers, among them `Sec-Fetch-Site`, that say whether a request came from the same site, and the server can refuse those that did not. Since `Lax` allows some GET requests through, and since [HTTP](../../computer-networks/internet-protocols/hypertext-transfer-protocol.md) defines GET as safe, operations that change state should not use GET.

One dependency deserves attention. A script injected through XSS runs inside the site's origin, so it can read the token and send a request that looks genuine. CSRF defences therefore presuppose that XSS has been dealt with.

## The common pattern

| Flaw | Who is confused | What it mistakes | Main remedy |
|---|---|---|---|
| SQL injection | database | a value for SQL | parameterised query |
| Cross-site scripting | browser | a value for markup or script | encoding for the context |
| Request forgery | server | a sent request for an intended one | token, `SameSite`, origin checks |

The first two are repaired where the value meets the interpreter, not where it enters the system. At entry, the program does not yet know whether a surname will end up in a query, a page or a file name, and each needs different treatment. Input validation, such as requiring that an age be a whole number from 0 to 150, is still useful: it catches errors early and narrows what later code must handle. It does not replace the remedies in the table, as O'Brien shows, because a perfectly valid value can contain a special character.

## Common mistakes

Trusting data because it comes from the application's own database is a frequent one. A comment stored last month is still text that a user wrote, so it needs encoding when displayed and binding when used in another query. Checking only in the browser is another, since a request can be sent without running the page's scripts. Encrypting the connection does not help either: [TLS](../public-key-cryptography/certificates-and-transport-layer-security.md) protects a message on its way and delivers a harmful value intact. Finally, none of these remedies decides *who may do what*. A perfectly formed request for another patient's record must still be refused by an access check on the server.
