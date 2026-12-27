---
title: "Harmless Twice: Why Pipeline Reliability Comes From Idempotency"
excerpt: "In any system that retries, data arriving more than once is the normal case, and the transport layer cannot promise exactly once. The only reliability a pipeline really has is that a second run produces the same result. Where duplicates come from, how to choose the key, and how to verify it by running the batch twice."
seo_title: "Harmless Twice: Designing Idempotent Data Pipelines - Thaki Cloud"
seo_description: "Starting from the premise that exactly-once delivery cannot be promised: the four paths duplicates arrive through, the traps in key design, the winner rule in an upsert, how to treat deletes, and the two-run test that proves a batch is clean."
date: 2026-12-22
last_modified_at: 2026-12-22
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "book"
tags:
  - data-engineering
  - data-pipelines
  - idempotency
  - etl
  - data-quality
  - batch-processing
  - backfill
categories:
  - dev
canonical_url: "https://thakicloud.com/tech-blog/en/dev/the-data-pipeline-discipline/"
ebook: /assets/ebooks/the-data-pipeline-discipline.pdf
ebook_title: "The Pipeline Discipline"
ebook_pages: 36
---

If you move data between systems for a living, you have probably read "exactly once delivery" in a design document and wondered what it commits to. The conclusion up front: you cannot get it. What you can get is worth more. Make the same input, run through the same batch, produce the same rows three times in a row. Real reliability is not "delivered exactly once." It is "harmless no matter how many times it is delivered." That property lives in the processing code, not in the transport layer.

This post is for people who write the code that moves data, and for anyone who found out only after a backfill that the numbers had drifted. By the end you will know what constraint to put on the target table, how to define the key that decides whether two rows are the same, when it is safe to turn retries on, and how to check with one query whether your pipeline is clean right now.

The claim in one sentence: duplicates are not an accident that occasionally happens, they are the normal output of a distributed system. So the design standard should not be "send it correctly once" but "it must be safe to send it twice." A pipeline that does not meet that standard cannot be repaired, because you cannot run it again.

## Why exactly once cannot be promised

The reason is structural, not a matter of sloppy implementation. When a sender gets no response, it cannot tell whether the request was processed or never arrived. If it does not resend, it may lose data. If it does resend, it may deliver something the receiver already applied. Two parties trying to reach agreement over a channel they cannot trust have this problem in a classical form, and the answer is that they cannot. A data pipeline is the same problem with the cast renamed.

That leaves two honest labels: you may lose data, or you may receive it more than once. Systems default to the second because the costs are asymmetric. Lost data can usually be fetched again if the source still holds it. A number applied twice has already contaminated the next aggregate before anyone locates the error. Loss is recoverable and duplication is often not, which is what pushes idempotency into the default position.

Someone will reasonably push back. Some stream processors advertise exactly once. They checkpoint state to a log, replay from the same offset after a failure, and commit the progress marker and the state update inside one transaction, so the state they produce really does look exactly once. Two phase commit can make a write atomic across a pair of databases.

The concession has a boundary. Inside it, meaning one engine and the storage that engine manages, you can get there. The problem starts the moment a side effect leaves it. Send one email, request one charge, fire one webhook, write one row into a warehouse another team reads, and the guarantee drops back to at least once. Whatever the engine achieved internally is invisible to whatever sits on the other side of that call.

So the contract you are left with is clear. Assume at least once delivery, and write processing code whose second invocation does nothing. Idempotency is a property of your code rather than of the network, which is precisely why it is something you can fix.

## Duplicates arrive from four places

The first path is the retry. The sender got no response, so it sends again, and the receiver applies something it already applied. Both sides did their jobs correctly, and that is the cause. Writing better code does not fix it, because the other side's retry policy is usually fixed by the time you decide yours.

The second path is partial failure. Suppose a batch processing a million rows dies at row eight hundred thousand. The re-run normally processes everything again, and if the target is a table that only accepts inserts, those first eight hundred thousand rows are now present twice. You can shrink the window by remembering where the batch stopped, but that memory is itself state, and it only defends you while it is intact.

The third path is retransmission from the counterparty. The same file arrives twice. One day of data is split across two uploads. A correction turns up next to the original instead of replacing it. This is not the other team's carelessness; they are running a system with retries too, and their failures are designed to land in your data.

The fourth path is the one you create, and it is the most destructive. A backfill. A change to the key definition. A schema fix. Re-running a transformation that was wrong. People treat the first three as accidents and the fourth as routine operations, yet the fourth is what causes a pipeline to run twice most often. If the first three are unguarded, the fourth leaves you no way to recover.

None of these four requires a bug in your code. All four are what a distributed system does when working. Treating duplicates as exception handling is a category error, because an exception is supposed to be rare and here the exception is the normal case. The question is not whether duplicates will arrive. It is whether your target can tell them apart.

```mermaid
flowchart TB
    A[Retry<br/>driven by the sender policy] --> K{Same key?}
    B[Re-run after partial failure] --> K
    C[Retransmission<br/>same file, corrections] --> K
    D[Backfill, key change, reprocessing] --> K
    K -->|no| X[Both pass through<br/>indistinguishable in the target]
    K -->|yes| Y[Upsert<br/>winner decided by version or event time]
    Y --> Z[Deletes go to a deleted_at column]
    Y --> W[Primary key and UNIQUE on the target]
```

*All four paths converge on the same question. Only rows with the same key can be told apart.*

## Without a key, nothing is deduplicated

To filter a duplicate you first have to decide that the two arrivals are the same thing. That decision is the key. If the keys differ, identical content becomes two rows and both pass through. No amount of careful deduplication logic helps when the key is wrong.

There are three usual candidates: the source identifier the counterparty provides, a combination of fields, and a hash of the whole row. The third is the most convenient and the most dangerous.

| Key candidate | When it fits | What goes wrong |
| --- | --- | --- |
| Source identifier | The upstream system issues one | It gets reissued and old rows stop linking |
| Field combination | No identifier is available | A small value change makes the row look new |
| Row hash | The field list is pinned | Mixing in processing time defeats it forever |

The hash is dangerous because of what gets mixed into it. Fold in values that change on every execution, such as the time you received the record, the time you processed it, or a batch number, and the same content arriving twice produces two keys. Duplicates are never filtered, and you can believe you fixed the code while the number stays wrong. Hash the content alone, and keep arrival time and attempt count in separate columns.

Normalization is the other easy miss. One space, one capital letter, one extra decimal place changes the key. The value 1.0 and the value 1.00 are different strings, which bites often when numbers are handled as text. Put the key fields into one canonical form before hashing. And do not hash the serialized row. Name the field list explicitly, because without it the day a counterparty adds one field makes every row that day look new.

One counterexample is worth knowing. Some event logs legitimately carry many events under one key. There you need a sequence number or a version in the key, so that retransmissions are filtered while genuine new events pass. Preventing duplicates and accepting multiple events are different requirements, and attending to only one of them fails at both.

Finally, if you change the key, rows written before it become different rows under the new definition. Re-running blindly leaves the old rows in place and stacks new ones on top. A key definition is not something you settle once. It is something you settle together with the procedure for cleaning up after it changes.

## Update instead of insert, and write down the winner rule

The mechanical answer is to update rather than insert. If the key exists, overwrite it; if it does not, add the row. An upsert is those two operations in one statement.

What you actually have to decide is not the syntax but the winner. Letting the incoming value always win is usually right, because a late correction gets to fix a past row. It also means a stale record arriving late can overwrite a newer one. Deciding whether a version number or an event timestamp should arbitrate, and putting that in the update clause, is where the design work sits.

That rule has to be written down as a line somewhere in the code. If it lives only in someone's head, it will drift the moment the target or the person changes. Written down, you fix one line. Not written down, you start by asking why it drifted. The absence of a written rule costs more than a bug, because a bug at least has a shape.

Deletions need separate treatment. A row disappearing upstream is information. Ignore it and the order that no longer exists stays in your store, and that ghost row keeps contributing to the aggregates. Prefer a deleted-at column over a physical delete: a delete event that arrives late or twice then produces the same result, readers filter on the column being empty, and the history survives if anyone needs it.

The last line of defense is a constraint on the target. Everything above is a rule code enforces, and code can be wrong. A primary key or a unique constraint on the target table does not bend when your code is wrong. A target without one will eventually accept a mistake, because there is nothing left to refuse it. Clean up the existing duplicates first, then add the constraint. Reverse that order and the duplicates inside block you.

## Retries are only safe on idempotent code

Retries sound like resilience, but on non-idempotent code they are an amplifier. Running the same code twice does not repeat the failure, it multiplies the damage. A balance deduction that runs twice removes the balance twice. A notification that runs twice goes to the same customer twice.

Non-idempotent code tends to show up in three shapes. It mixes the current time or a row sequence number into the result. It reads, decides, then writes, leaving a gap between the two. It only ever adds to the target instead of setting it. The third is the most insidious, because an aggregate table looks correct after one run and looks correct after two, when it is now double.

Side effects outside the warehouse are a separate problem. For work you cannot undo, such as an email, a charge, or a call into a partner system, record the key before you act. Write the intent down, execute, then mark the result. You also need a procedure for clearing a half-written marker when the process dies in between, or the next run waits forever on a record that never completes.

If you cannot make it idempotent, turn retries off. Data you did not receive can be received, because the source still has it. Data you applied wrongly usually cannot be recovered, because you already overwrote the true value and have no way back. An unstable retry is worse than no retry, and wrong data is worse than missing data.

## Run it twice and check

There is always a gap between the design and the implementation. A wrong key or a missing constraint lets duplicates through quietly while the code still reads perfectly. So verify the result rather than the intention. Counting rows is faster and more accurate than re-reading the code.

The cheapest strong test is also the simplest: run the same batch twice and compare. If the second run produces the same row count, you passed. If it does not, something is appending. This belongs in the pipeline test as a handful of lines, and it is the gate a backfill should clear before touching anything you care about.

After loading, look at the result table directly.

```sql
SELECT order_key, count(*) AS n
FROM orders
GROUP BY order_key
HAVING count(*) > 1
ORDER BY n DESC
LIMIT 20;
```

If that returns no rows, the batch is clean. If it returns rows, separate the two possibilities: was the key wrong, or was the target touched twice? Fix the key and roll back the target, in that order. Reverse it and the duplicates stay behind you.

Record how many duplicates you rejected. A small number is normal, and a permanently zero number is suspicious, because duplicates do arrive in real environments and zero can simply mean the filter is dead. A sudden jump means either the counterparty retransmitted more or your own retries increased, and you can only tell those apart by also storing the attempt number.

Idempotency and checkpoints work together. Retry without a checkpoint and you reprocess everything, accumulating duplicates each time. With one, you reprocess only the tail, so the blast radius is smaller. Either alone blocks half the damage; you need both.

## So order is everything

To summarize, order is the whole problem. Put the constraint on the target first. If duplicates already exist, remove them before you add it. Check idempotency before turning retries on. Get the order wrong and the retries create the incident, then you spend the cleanup, and the constraint is still missing.

Idempotency buys something beyond correctness: the ability to run it again. A backfill, a key change, a schema fix, reprocessing a bad transformation, restoring from last week of raw files. Every one of those is running the pipeline again, and if a second run is not harmless, every one becomes something you cannot afford to do.

The freedom you give up by chasing exactly once comes back, larger, when you make repeated delivery harmless. That trade is worth making before the first backfill, not after the first incident.

Duplicates cannot be eliminated. The transport layer can resend at any time, and there is usually no device that tells you it did. What you can do is make them harmless instead of making them impossible. That is the practical definition of idempotency, and it is the line between a pipeline you can repair and one for which you can only apologize.

## Sources

- [Two Generals' Problem](https://en.wikipedia.org/wiki/Two_Generals%27_problem) · the classic result that an acknowledgement can be lost exactly as easily as the message it confirms, so no algorithm can guarantee agreement over an unreliable path. Referenced by "Why exactly once cannot be promised".
- [Two-phase commit protocol](https://en.wikipedia.org/wiki/Two-phase_commit_protocol) · the atomic commitment protocol that coordinates all participants of a distributed transaction on whether to commit or roll back. Referenced by the paragraph on two-phase commit.
- [Apache Flink docs, Stateful Stream Processing](https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/stateful-stream-processing/) · "A streaming dataflow can be resumed from a checkpoint while maintaining consistency (exactly-once processing semantics) by restoring the state of the operators and replaying the records from the point of the checkpoint." Referenced by the paragraph on stream engines that claim exactly once.
