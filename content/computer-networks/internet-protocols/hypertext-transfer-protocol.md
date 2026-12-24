---
id: computer-networks/internet-protocols/hypertext-transfer-protocol
title: Hypertext Transfer Protocol
summary: The request and response protocol of the Web, with its methods, status codes and caching rules, and how versions 1.0 to 3 reduced the round trips needed to load a page.
prerequisites: [computer-networks/internet-protocols/transmission-control-protocol, computer-networks/internet-protocols/domain-name-system]
tags: [networks, web, protocols, caching]
aliases: [HTTP, protocollo HTTP, protocollo di trasferimento ipertestuale]
references:
  - title: "Computer Networks: A Systems Approach, section 9.1, Traditional Applications"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/applications/traditional.rst
    license: CC-BY-4.0
    note: Checked the message format, methods, classes of status code, conditional requests, caching, persistent connections, HTTP/2 streams and HTTP/3.
  - title: "Computer Networks: A Systems Approach, section 5.2, Reliable Byte Stream (TCP)"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/e2e/tcp.rst
    license: CC-BY-4.0
    note: Checked QUIC, which runs over UDP, combines the transport and security handshakes and avoids head-of-line blocking between streams.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When a browser opens a page, it has a short conversation with another computer: "give me this document", "here it is". The Hypertext Transfer Protocol (HTTP) fixes the form of the question and of the answer. It is a **request and response** protocol: the client speaks first, and each request receives a response. The same protocol now carries far more than pages, including images, video, and the exchanges between mobile applications and their servers.

HTTP leaves the hard work to others. The [Domain Name System](domain-name-system.md) finds the server's address, and a transport protocol, for most of HTTP's history [TCP](transmission-control-protocol.md), delivers the bytes reliably and in order. HTTP says what the bytes mean.

## From a URL to a request

The things a server offers are called **resources**, and a **URL** says where one is. In `http://www.uni.example/courses/list.html` the part `http` is the scheme, `www.uni.example` the host, and `/courses/list.html` the path. Unless the URL gives a port, plain HTTP uses 80; with the scheme `https`, the port is 443 and the conversation is encrypted.

The browser resolves the host name, opens a connection to the resulting address and sends, in version 1.1, a piece of text:

```text
GET /courses/list.html HTTP/1.1
Host: www.uni.example
Accept-Language: it

```

The first line has a method, a path and a version. **Header fields** follow, one to a line, and an empty line ends them. The host name appears again because one machine with one address may serve many sites, and the TCP connection tells it only the address and port that were contacted. The server might answer:

```text
HTTP/1.1 200 OK
Content-Type: text/html
Content-Length: 5120
Cache-Control: max-age=60

(5120 bytes of HTML)
```

The length is there for a reason that comes from TCP. A TCP connection is a stream of bytes without internal boundaries, so the receiver cannot see where one response ends and the next begins. The length says so. (A server that does not know the length in advance can send the body in chunks, each preceded by its own length, or close the connection at the end of the body.)

## Methods

The **method** says what is to be done with the resource. Two properties matter more than the names. A method is **safe** if the client asks for no change on the server, and **idempotent** if several identical requests are meant to have the same effect on the server as one.

| Method | Purpose | Safe | Idempotent |
|---|---|---|---|
| GET | fetch the resource | yes | yes |
| HEAD | fetch only the header fields | yes | yes |
| PUT | store this content at this URL | no | yes |
| DELETE | remove the resource | no | yes |
| POST | process this content, for example an order | no | no |

Idempotence decides what to do when a connection breaks before the response arrives. The client cannot tell whether the request was lost or only the reply. Repeating a PUT is harmless, since storing the same content twice leaves the same result. Repeating a POST might place a second order, so browsers ask before they reload a page that came from one. These are promises made by the server's author, not laws enforced by the protocol. A site that deletes data in response to a GET violates them, and may lose the data when a search engine follows its links.

## Status codes

A response begins with a three-digit code whose first digit gives its class.

| Class | Meaning | Examples |
|---|---|---|
| 1xx | provisional, continue | 101 Switching Protocols |
| 2xx | success | 200 OK, 201 Created |
| 3xx | something else is needed | 301 Moved Permanently, 304 Not Modified |
| 4xx | the request is at fault | 400 Bad Request, 403 Forbidden, 404 Not Found |
| 5xx | the server failed | 500 Internal Server Error, 503 Service Unavailable |

A program that meets a code it does not know can treat it like the general code of its class, so 4xx as 400. The distinction between 4xx and 5xx is practical: repeating an unchanged request rarely helps after most 4xx codes, while a 503 may disappear in a minute.

## Caching

Many responses are the same as last time. A cache in the browser, or in a machine shared by many users, can keep a response and avoid either the transfer or the whole request. Two mechanisms work together.

**Freshness.** `Cache-Control: max-age=60` allows a copy to be reused for 60 seconds without asking anybody. During that time the server cannot take the copy back.

**Validation.** When the time is over, the copy may still be correct. The client sends a conditional request: "give me this, unless it is still the version I have". The version is identified by its date of modification or by a label chosen by the server, the **entity tag** (ETag). If nothing has changed, the server replies 304 with no body.

The function below plays the part of a server with a single document. It takes the text of a request and returns that of the response.

```python
import hashlib

files = {"/": b"<h1>Courses</h1>" * 100}

def respond(request):
    first, *lines = request.split("\r\n\r\n")[0].split("\r\n")
    method, path, version = first.split()
    fields = dict(line.split(": ", 1) for line in lines)
    if method != "GET":
        return "HTTP/1.1 501 Not Implemented\r\nContent-Length: 0\r\n\r\n"
    if path not in files:
        return "HTTP/1.1 404 Not Found\r\nContent-Length: 0\r\n\r\n"
    body = files[path]
    tag = '"' + hashlib.sha256(body).hexdigest()[:8] + '"'
    if fields.get("If-None-Match") == tag:
        return f"HTTP/1.1 304 Not Modified\r\nETag: {tag}\r\n\r\n"
    return (f"HTTP/1.1 200 OK\r\nETag: {tag}\r\n"
            f"Content-Length: {len(body)}\r\n\r\n" + body.decode())

ask = "GET / HTTP/1.1\r\nHost: www.uni.example\r\n"
r1 = respond(ask + "\r\n")
tag = r1.split("ETag: ")[1].split("\r\n")[0]
r2 = respond(ask + f"If-None-Match: {tag}\r\n\r\n")
files["/"] += b"<p>New</p>"
r3 = respond(ask + f"If-None-Match: {tag}\r\n\r\n")
for r in (r1, r2, r3):
    print(r.split("\r\n")[0], "|", len(r), "bytes")
```

```output
HTTP/1.1 200 OK | 1659 bytes
HTTP/1.1 304 Not Modified | 47 bytes
HTTP/1.1 200 OK | 1669 bytes
```

The second response has 47 bytes instead of 1,659. After the document changes, its tag is different and the full content is sent. Validation saves bytes but not the round trip; only freshness saves both.

## Counting round trips

For small objects over a distant connection, waiting dominates transmission. Let the round-trip time be $R = 50\unit{ms}$, let a page consist of an HTML file and 6 images that are named in it, and neglect transmission time, server time and encryption. Opening a TCP connection costs $1R$ before the first request can leave, and each request with its response costs $1R$.

- **HTTP/1.0** in its original form closes the connection after each response. Fetched one after another, the 7 objects cost $7 \times 2R = 14R = 700\unit{ms}$.
- **HTTP/1.1** keeps the connection open. One connection, with one request at a time, costs $1R + 7R = 8R = 400\unit{ms}$.
- Browsers therefore open several connections. With six, the HTML arrives after $2R$. The connection already open fetches one image in $1R$, the five new ones take $2R$, and the total is $4R = 200\unit{ms}$.
- **HTTP/2** carries many requests at the same time on one connection, as numbered **streams** whose pieces are interleaved. All six images are requested together: $1R + 1R + 1R = 3R = 150\unit{ms}$.

![The four strategies of the example on a common time axis, one row for each connection open at the same time. Grey is the opening of a connection, blue the HTML file and ochre the images. Reusing a connection removes the grey, and multiplexing removes the queue.](../../../figures/computer-networks/internet-protocols/http-round-trips.svg)

With a single object there is nothing to reuse or to interleave, and all four strategies take $2R$. That limiting case shows that keeping connections open and multiplexing gain nothing on the first small request. When transmission time is large, on the other hand, the bandwidth sets the pace and the relative differences shrink.

**HTTP/3** removes two remaining delays by replacing TCP with **QUIC**, a transport protocol that runs over UDP. First, TCP delivers bytes strictly in order, so one lost packet holds up all the data sent after it, whichever HTTP/2 stream they belong to, until it is sent again (**head-of-line blocking**). QUIC knows about streams and holds up only those whose data were lost. Second, an encrypted connection over TCP needs one round trip for TCP and then at least one more for a full handshake to agree on keys. QUIC combines the two in one.

Methods, status codes and header fields keep their meaning in all these versions, except for a few that concern the connection itself, such as code 101, which versions 2 and 3 do not use. What changed is how messages are packed (versions 2 and 3 use a compact binary format in place of lines of text) and what carries them.

## A protocol without memory

HTTP is **stateless**: each request must contain all that is needed to understand it, and the server need not remember earlier ones. Any of several identical servers can thus answer the next request. To recognise a user who has logged in, a server sends an identifier in a `Set-Cookie` field, and the browser returns it in the `Cookie` field of later requests to that site. The memory lies in the application's data, and the protocol only transports the identifier. Whoever obtains the identifier can pass for the user, which is one reason to encrypt.

## Common mistakes

`Cache-Control: no-cache` does not forbid storing a response. It requires validation before each reuse; the directive that forbids storing is `no-store`.

A 404 is not a failure of the network. The name was resolved, the connection succeeded and a server answered; it has nothing at that path, or does not wish to say so.

HTTPS is not another protocol with other methods. It is HTTP inside an encrypted channel, which the later page on certificates and Transport Layer Security explains. The lock shown by a browser says that the channel leads to the named host, not that the host is honest.

Stateless does not mean that servers keep no data. A PUT changes what a later GET returns; what is missing is a memory of the conversation.
