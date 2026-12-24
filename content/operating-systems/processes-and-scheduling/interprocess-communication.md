---
id: operating-systems/processes-and-scheduling/interprocess-communication
title: Interprocess communication
summary: How isolated processes exchange data through pipes, messages and shared memory, what each method copies, and when a process has to wait for the other.
prerequisites: [operating-systems/processes-and-scheduling/processes]
tags: [operating-systems, processes, pipes, shared-memory]
aliases: [comunicazione tra processi, IPC]
references:
  - title: "Operating Systems and Middleware, chapter Virtual Memory"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/vm.tex
    license: CC-BY-SA-3.0
    note: Checked shared memory between processes, its need for synchronisation, and message passing with copies or copy on write.
  - title: "Operating Systems and Middleware, chapter Synchronization and Deadlocks"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/synchronization.tex
    license: CC-BY-SA-3.0
    note: Checked pipes as bounded buffers in which the producer waits when full and the consumer when empty.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two people work in separate locked rooms. If one wants to give the other a list, there are two possibilities. A porter can carry it, page by page, from one door to the other; or the building can knock a hatch through the wall and put a table in it that both can reach. The porter is slower but keeps order; at the table the two may write on the same sheet at once.

[Processes](processes.md) are the rooms. Each has a private address space, and that isolation is what stops a fault in one from spreading to others. It also means that a value computed by one is invisible to the rest. **Interprocess communication** (IPC) is the set of deliberate openings that the kernel offers: the porter is a pipe or a message channel, the table is shared memory.

## Pipes

A **pipe** is a queue of bytes kept in the kernel, with one end for writing and one for reading. The command `ls | sort` makes a shell create a pipe, start two processes, and connect the output of the first and the input of the second to its two ends. The programs run at the same time and neither knows about the other: `ls` writes to its output as it always does.

Three rules define its behaviour, with the default, blocking kind of access.

1. Bytes come out in the order in which they went in, and each is delivered once.
2. A reader that finds the pipe empty blocks until something arrives. If the pipe is empty and *no process has the writing end open*, the read returns zero bytes, which means end of file.
3. The queue has a limited capacity. A writer that finds no room blocks until a reader has made some. If no process has the reading end open any more, the write fails instead.

The third rule makes a pipe a *bounded buffer*. It keeps a fast writer from filling the memory, and it forces two programs of different speeds to advance together.

The Unix system call `pipe` returns two descriptors, small numbers standing for the two ends, and `fork` lets a child inherit them. In Python on a Unix system:

```python
import os

r, w = os.pipe()                    # reading end, writing end
if os.fork() == 0:                  # the child writes
    os.close(r)
    for word in (b"red", b"green", b"blue"):
        os.write(w, word)
    os._exit(0)                     # closes the child's copy of w
os.close(w)                         # the parent only reads
data = b""
while chunk := os.read(r, 100):     # an empty result is the end of file
    data += chunk
os.wait()
print(data)
```

```output
b'redgreenblue'
```

The parent closes its own copy of `w` before reading. If it did not, a writer would still exist, namely the parent itself. After the last byte the parent would wait for more, for ever.

## Streams and messages

The output shows a second property. Three words were written and one unbroken run of bytes came out. A pipe is a **byte stream**: it does not record where one write stopped and the next began, and a read may return half a word or two words together.

A **message** channel, by contrast, preserves boundaries. One `send` corresponds to one `receive`, and the unit delivered is the whole message. Kernels offer message queues with this behaviour; programs can also build it on a stream by an agreed format, a small **protocol**. The simplest is to precede each message with its length:

```python
def pack(messages):                 # each message shorter than 256 bytes
    return b"".join(bytes([len(m)]) + m for m in messages)

def unpack(data):
    out, i = [], 0
    while i < len(data):
        n = data[i]
        out.append(data[i + 1 : i + 1 + n])
        i += 1 + n
    return out

stream = pack([b"red", b"green", b"blue"])
print(stream, len(stream))
print(unpack(stream))
```

```output
b'\x03red\x05green\x04blue' 15
[b'red', b'green', b'blue']
```

The cost is one byte per message, 15 instead of 12. A separator such as a line break also works, provided that it can never occur inside a message.

Message systems differ in when `send` returns. If it waits until the message has been received, communication is **synchronous**, and the sender learns that the two are in step. If it returns once the message has been stored, communication is **asynchronous**, and some buffer must hold what has not yet been collected. A pipe is of the second kind until it is full.

## A fast writer and a slow reader

Let a pipe hold 4 blocks. The writer needs 1 ms to compute each block, then puts it in. The reader takes a block and works on it for 3 ms before taking another. There are 12 blocks.

The writer puts its first block in at 1 ms, and the reader takes it at once. The reader takes further blocks at 4, 7, 10 ms and so on, so its $k$-th at $1 + 3(k-1)$ ms. The writer goes on adding one per millisecond. At 6 ms it has written 6 and the reader has taken 2, so there are 4 inside: the pipe is full. At 7 ms the reader's third take makes room for the seventh block. The block ready at 8 ms is the first that has to wait, until 10 ms.

From then on the writer puts in a block whenever one is removed, and it has written $k + 4$ blocks after the $k$-th take. Its twelfth goes in at the eighth take, at $1 + 3 \times 7 = 22$ ms. The reader takes the twelfth at 34 ms and has finished with it at 37 ms.

![The level of the pipe in the example, computed by simulation. Squares mark the blocks put in and circles the blocks taken out. Once the pipe is full, at 6 ms, a square appears only together with a circle: the writer has been slowed to the pace of the reader.](../../../figures/operating-systems/processes-and-scheduling/pipe-level.svg)

With unlimited capacity the writer would have finished at 12 ms, leaving 8 blocks queued, and the reader would still have ended at 37 ms. A larger buffer does not speed up the slower side when the two rates are constant. It helps when they fluctuate, because blocks stored during a fast spell of the writer keep the reader busy during a slow one.

## Shared memory

With **shared memory**, the kernel arranges that a range of addresses in one process and a range in another refer to the same physical memory. After that arrangement the kernel is no longer involved. A store by one process is an ordinary store instruction, and the other can load the value.

![Left, a pipe: the word written by P is copied into a buffer of the kernel and from there into the memory of Q, which has so far read only the first word. Right, shared memory: there is a single copy, reached from the address spaces of both.](../../../figures/operating-systems/processes-and-scheduling/ipc-mechanisms.svg)

```python
import mmap

private = [10]
shared = mmap.mmap(-1, 1)           # 1 byte, shared with children on Unix
shared[0] = 10
if os.fork() == 0:
    private[0] += 5
    shared[0] += 5
    os._exit(0)
os.wait()
print(private[0], shared[0])
```

```output
10 15
```

The list was copied by `fork`, and the child's change to it was lost. The byte in the shared region was not copied, so the change is visible.

The call to `wait` matters. The parent reads after the child has ended, so there is no doubt about the order. While both run, nothing in shared memory says when a value is complete. A reader may find a record half updated, and two processes that add to the same counter may lose an addition. The data therefore need locks or other synchronisation, the subject of [race conditions and mutual exclusion](../concurrency/race-conditions-and-mutual-exclusion.md). A pipe provides this order by itself, since a byte cannot be read before it has been written.

Pointers stored in a shared region are a further trap. The region may appear at different addresses in the two processes, and then an address that is right for one is wrong for the other. Positions relative to the start of the region avoid the problem.

## What each method costs

Sending $n$ bytes through a pipe normally copies them twice, from the writer to the kernel and from the kernel to the reader, and requires system calls on both sides. Shared memory costs system calls to set up, then no copies and no calls for the transfer itself, apart from those the synchronisation may need. For $100\unit{MB}$ at an assumed copying speed of $10\unit{GB/s}$, the two copies take $2 \times 0.1/10 = 0.02\unit{s}$. For a few hundred bytes the system calls dominate and the difference seldom matters, so the simpler and safer method is usually the better one.

Some kernels avoid copying large messages by a trick used for `fork` too: sender and receiver share the memory for reading only, and a piece is copied if either writes to it.

A **socket** extends the message and stream model to processes on different computers, where sharing memory in this way is not available. The bytes then travel by a network protocol such as [TCP](../../computer-networks/internet-protocols/transmission-control-protocol.md). Within a single machine a socket also gives a channel in both directions, whereas a pipe is portable only as a one-way channel.

## Common mistakes

- **Assuming one read per write.** A program that relies on it may pass every test with short messages and fail when they are longer or the machine is busy.
- **Filling two pipes at once.** A parent sends a large input to a child and only afterwards reads the results. The child fills the output pipe and blocks; it stops reading, so the input pipe fills and the parent blocks as well. Neither can continue. The parent must read and write in turn as each end becomes ready, or use a separate thread for one of them.
- **Leaving ends open.** An unused writing end that some process still holds hides the end of file.

The bounded buffer inside a pipe is built explicitly on the page on [semaphores and monitors](../concurrency/semaphores-and-monitors.md), and the circular wait of the second mistake is analysed on the page on [deadlock](../concurrency/deadlock.md).
