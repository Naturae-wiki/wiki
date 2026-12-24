---
id: programming-languages/language-concepts/exceptions-and-error-handling
title: Exceptions and error handling
summary: Reporting failures by unwinding the stack or by returning them as values, and what each choice asks of the code in between.
prerequisites: [programming-languages/language-concepts/scope-and-binding, programming-languages/language-concepts/type-systems]
tags: [programming-languages, errors, control-flow]
aliases: [eccezioni, gestione degli errori]
references:
  - title: "Error Handling Cheat Sheet"
    author: OWASP Cheat Sheet Series team
    url: https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Error_Handling_Cheat_Sheet.md
    license: CC-BY-SA-4.0
    note: Checked that technical details shown in error responses can help an attacker.
  - title: "Operating Systems and Middleware, chapter on transactions"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/transactions.tex
    license: CC-BY-SA-3.0
    note: Checked that an operation may fail after part of its work, and that an exception can make a transaction abort.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A function that reads a port number from a configuration file can meet text that is not a number. It knows that something is wrong but not what to do about it: a server might stop, an editor might underline the line, a test might expect exactly this. The place that detects a failure and the place that can decide on a response are often several calls apart. Error handling is the way a language carries the news from one to the other. There are two main designs. An exception jumps up the chain of calls until some caller has declared itself ready. An error value is returned like any other result, and each caller on the way passes it on explicitly.

## What raising an exception does

While a program runs, each active call has a frame on the stack, with the caller's frame below that of the function it called. A handler is a piece of code attached to a region of a function (in Python, the `except` part of a `try` statement) and to a set of exception types. When an exception $e$ is raised, control is transferred as follows.

1. Look in the current frame for the innermost `try` block that is active at this point and has a handler whose type matches $e$.
2. If there is one, run that handler, and then continue after the whole `try` statement.
3. If there is none, abandon the frame, along with the rest of that function, and repeat from step 1 in the caller, at the point of the call.
4. If the last frame is abandoned, the program (or thread) ends with an error report.

Abandoning the frames one after another is called unwinding the stack. On the way out, clean-up code runs: `finally` blocks in Python and Java, destructors of local objects in C++. The abandoned calls are not resumed. In this model, used by most current languages with exceptions, execution goes on after the `try` statement, not at the point where the failure occurred.

Handlers are thus found through the chain of calls at run time, not through the nesting of the program text. In the terms of [scope and binding](scope-and-binding.md), the search for a handler behaves like dynamic scope, even in languages where names have static scope.

## An example to follow by hand

```python
log = []

def parse_port(text):
    log.append("parse " + text)
    n = int(text)                       # raises ValueError if not a number
    log.append("parsed")
    return n

def load(text):
    log.append("open")
    try:
        n = parse_port(text)
        log.append("loaded")
        return n
    finally:
        log.append("close")

def start(text):
    try:
        port = load(text)
        log.append("listening")
    except ValueError:
        port = 8080
        log.append("default")
    return port

print(start("80x"), log)
log.clear()
print(start("443"), log)
```

```output
8080 ['open', 'parse 80x', 'close', 'default']
443 ['open', 'parse 443', 'parsed', 'loaded', 'close', 'listening']
```

With the text `80x`, the call `int(text)` raises a `ValueError`. The function `parse_port` has no handler, so its frame is dropped and "parsed" is never logged. In `load` the call sits inside a `try` with a `finally` but no handler: "close" is logged, and the search continues. In `start` the handler matches, the default is chosen, and the function returns normally. With the text `443` nothing is raised, and `finally` runs all the same.

![The call of start with the text 80x under the two designs. Left: the exception leaves parse_port and load, running only the finally block of load, and stops at the handler in start. Right: with result values, each function returns to its caller, which tests the result and passes it on.](../../../figures/programming-languages/language-concepts/unwinding-and-results.svg)

## Returning failures as values

In the second design a function returns either a success with a value or a failure with a description. In Haskell and Rust this is a sum type, written here $\mathrm{Result}(A, E) = \mathrm{Ok}(A) \mid \mathrm{Err}(E)$. The type of `parse_port` then changes from $\mathrm{String} \to \mathrm{Int}$ to $\mathrm{String} \to \mathrm{Result}(\mathrm{Int}, \mathrm{Error})$, and the [type system](type-systems.md) does the reminding: a `Result` is not an integer, so it cannot be added to one before the caller has looked inside.

The cost is that intermediate functions must forward errors by hand. This pattern, "if it failed return the failure, otherwise go on with the value", can be written once:

```python
def then(result, step):
    tag, content = result
    return step(content) if tag == "ok" else result

def parse(text):
    return ("ok", int(text)) if text.isdecimal() else ("err", "not a number: " + text)

def in_range(n):
    return ("ok", n) if 1 <= n <= 65535 else ("err", "out of range: " + str(n))

for text in ["443", "80x", "70000"]:
    print(then(parse(text), in_range))
```

```output
('ok', 443)
('err', 'not a number: 80x')
('err', 'out of range: 70000')
```

For `80x`, `parse` yields a failure, `then` returns it unchanged and `in_range` is not called. A chain of any number of steps behaves in the same way: the first failure becomes the result of the chain. Some languages offer syntax for this, such as the `?` operator of Rust, which returns early from the enclosing function when it meets a failure.

A third, older convention is a special return value, such as $-1$ or a null pointer. It is cheap, but the type does not distinguish the special value from an ordinary one, so a forgotten test lets the program carry on with a wrong value.

## Choosing between them

Exceptions keep the normal path of the code clear, and intermediate functions need no changes. The price is that a call can end in a way that is not visible where it is written, and often not in its type either. Java's checked exceptions are a compromise: the exception types in that class must be either handled or declared in the method's signature.

Result values make the failures declared in the type visible at each call, at the price of more text and a test at each level. They suit outcomes that the caller should expect, such as a key missing from a dictionary or malformed user input. Exceptions suit failures that few callers can treat, such as a full disk. A mistake in the program itself, such as an index out of range because of a wrong loop, is a different matter: usually there is no sensible local response, and stopping with a clear report is better than continuing in an unknown state.

Speed can matter too. Many implementations make entering a `try` block nearly free and raising an exception comparatively expensive, so exceptions are a poor choice for an outcome that occurs on most calls in a hot loop. The balance depends on the language: in Python's iterator protocol the end of a sequence is signalled by an exception.

## Leaving things in a consistent state

An exception may interrupt a function halfway. Suppose a transfer of 30 first subtracts it from an account holding 100, leaving 70, and then fails before adding it to the second account, holding 50. The total has dropped from 150 to 120. If a caller catches the exception and goes on, it goes on with corrupt data.

Code is said to give the strong guarantee if a failed operation leaves the state as it was before the call, and the basic guarantee if the state may have changed but still satisfies its invariants. A usual way to the strong guarantee is to do everything that can fail first, on copies or in local variables, and only then to make the changes by steps that cannot fail. Database transactions provide the same property for stored data, and a common arrangement is that an exception leaving the transaction's block causes it to be rolled back.

Resources need similar care. A lock that is taken and not released because an exception skipped the release can block other threads for good. This is the reason for `finally`, for Python's `with` statement and for C++ destructors, which tie the release to leaving the block, by whatever route.

## Common mistakes

Catching too much is the most harmful. A handler for every exception type, with an empty body, hides misspelt names and broken invariants along with the failure it was written for. Handlers should name the narrowest type they can deal with, and enclose few statements.

A `return` inside `finally` discards an exception in flight, in Python as in Java, so the failure disappears silently. When a handler translates an error into another, the original should be kept as its cause (`raise ... from e` in Python), or the trace will lead to the wrong place.

Finally, a report for the developer is not a message for the user. A stack trace shown on a public web page can reveal the software and versions in use, which helps an attacker; the details belong in a log, and the user should see a general message.

## Connections

Result values are an application of [algebraic data types](algebraic-data-types-and-pattern-matching.md), and the function `then` is a [higher-order function](higher-order-functions.md). Unwinding gives up a call for good; the next page, on [coroutines and generators](coroutines-and-generators.md), describes functions that are left and later re-entered.
