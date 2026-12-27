---
title: "Why the Data You Said You Deleted Is Still There"
excerpt: "A post for the engineers who actually decide what their service stores and when it goes away. By the time a deletion request arrives, whether you can honor it has already been settled, on the day the row was written. This post walks through computing an expiry timestamp at insert time, checking that the sweeper is still alive, and assigning a delete unit to every field."
seo_title: "Writing a Retention Period Down Does Not Delete Anything"
seo_description: "Compute an expiry timestamp at insert time, alert on sweeper freshness rather than success, assign a delete unit per field, and propagate deletions to third parties and model providers. A code-first approach to the data lifecycle."
date: 2026-12-27
last_modified_at: 2026-12-27
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "book"
tags:
  - data-retention
  - privacy-engineering
  - data-lifecycle
  - compliance
  - backend
  - llm-logs
  - deletion
categories:
  - dev
canonical_url: "https://thakicloud.com/tech-blog/en/dev/the-data-retention-discipline/"
ebook: /assets/ebooks/the-data-retention-discipline.pdf
ebook_title: "The Discipline of Borrowed Data"
ebook_pages: 39
---

This post is for the engineer who decides what a service stores and when it goes away. By the end you will know which code to read when a deletion request arrives, and whether the answer you give is true. The conclusion first: data does not disappear because you wrote a retention period in a document. It disappears because you computed an expiry timestamp at insert time, ran a daily job to check that date, alerted when that job dies, and attached a test that fails the build.

In most teams a deletion request starts in an inbox. Someone reads the mail, deletes the user's rows, and replies. That can be done honestly and still rest on three assumptions. The data lives in one store. The backup will never be restored. And some way of proving the deletion exists. Break any one and the reply no longer matches the facts. None of those assumptions is usually written down.

A retention policy document can say 90 days, but nothing in that line guarantees any row goes away. A document is made for people to read. Rows sit there unread. So the discipline has to live in code that breaks when you violate it, not in prose that gets skimmed. Below, that code is built in order: at write time, in the sweeper, in the delete unit, in the request pipeline, and in the AI record.

## The Day You Said You Deleted It, It Was Still There

The first thing you hit when a deletion request arrives is not the technique for deleting. It is the technique for finding. "Delete one user" usually means one table, but you have to count everywhere that value leaked. The log line where the request body got printed. The payload in a retry queue. The cache. The search index built from the original row. Last night's backup. Miss any of those five and the deletion is not complete.

Queues get missed most often. Serialize a whole user record into a retry queue and deleting the source row leaves that payload alive. Storing only a reference removes most of the problem. The cache is risky for the same reason, so invalidate the key at deletion time and do not set a long expiry. A search index can still surface results after the source is gone, so publish a deletion event and reindex.

Backups collide with deletion structurally. Restore from last night's backup and the rows you removed come back. Banning restores is not realistic, so the alternative is a procedure. Keep a change log from the backup point onward, compare the restored copy against the current one, mark the rows that came back, and delete them. Carry the original request timestamp into deleted_at so you can later tell a restored row from a new one.

If you have not written that procedure down, you will write it in a hurry, and in a hurry you leave out two things: the change log needed to identify where a revived row came from, and preserving the original deletion timestamp. Without that one paragraph a request ends up marked handled while the data is still present. That surfaces when the user asks to see their data again.

```mermaid
flowchart TB
    R[Delete request] --> L1[Log line with the request body]
    R --> L2[Retry queue payload]
    R --> L3[Cache of read results]
    R --> L4[Search index built from the source]
    R --> L5[The backup from last night]
    L2 --> A2[Store a reference instead of the whole payload]
    L3 --> A3[Invalidate the key at deletion time]
    L4 --> A4[Publish a deletion event and reindex]
    L5 --> A5[Compare against the change log and delete revived rows]
```

*Deletion is not complete while any one of the five still holds the value.*

## The Expiry Timestamp Is Computed at Write Time

The first point where a written retention period becomes real is deciding where the expiry calculation lives. Working out whether a row is 90 or 900 days old means reading the signup time, the account state, and the legal basis. Leave that to the write path and one call site will skip it. Instead, add a column that computes the expiry once at insert time, and index it.

```sql
ALTER TABLE user_events ADD COLUMN expires_at timestamptz;
CREATE INDEX idx_events_expires ON user_events (expires_at);

-- computed at insert; policy changes apply to new rows only
INSERT INTO user_events (user_id, kind, payload, created_at, expires_at)
VALUES ($1, $2, $3, now(), now() + interval '90 days');
```

There are two reasons. First, reads get faster. One index on the expiry column selects the rows to remove, whereas computing from the creation timestamp scans every row. Second, the blast radius of a policy change shrinks. Cutting retention from 90 days to 30 would need a migration to backfill existing rows, but a precomputed expiry attaches the new period only to new rows.

If a backfill is genuinely required, run it as an explicit migration and record what changed and when. A nightly job alone is too slow to defend: a user who deletes the app at 2 p.m. should not have data sitting there until that night. So split the paths. An immediate path enqueues at the moment of closure or a deletion request; a batch path drains that queue. Enqueue inside the same transaction, because the immediate path can fail.

## Judge the Sweeper by Freshness, Not by Success

The sweeper usually runs nightly and usually fails. The network drops, the batch is too large, a transaction runs long. Once failures stack up the next run has to catch up, and if the code is not idempotent it will delete the same row twice or touch a row it should leave alone. So the first requirement is not speed. It is that running twice produces the same result.

The heart of idempotency is recording the run.

```python
def expire_once(run_date):
 key = f"expire:{run_date}"
 if job_log.exists(key):
 return job_log.status(key) # a finished day is not run again

 batch = job_log.start(key, run_date)
 try:
 deleted = 0
 while True:
 rows = db.run("DELETE FROM user_events WHERE id IN "
 "(SELECT id FROM user_events WHERE expires_at < now() "
 "LIMIT 500) RETURNING id")
 if not rows:
 break
 deleted += len(rows)
 job_log.finish(batch, deleted=deleted, state="done")
 except Exception as exc:
 job_log.finish(batch, state="failed", error=str(exc))
 raise
 return batch
```

Three things show care here. The run date is the key, so a second call on the same day only returns the existing result. The batch size is fixed at 500 so no transaction runs long. And the deleted count is recorded at the end, which is the same axis the deletion verification uses later.

But dying is worse than failing quietly. Nothing gets removed for three weeks and nobody notices, and if a deletion request arrives in that window you will look at the surviving rows and reply that they are gone. So define completion two ways. Did today's run finish, and has at least one run finished in the last 24 hours. The second is the practical one. A success condition alone alerts every morning before the job runs.

The freshness condition measures time since the last success, so it only fires once the job has been dead a while. Do not use email for alerts. A message that arrives once a day stops being read by day three. What proves the data is gone is the report: three numbers, due, deleted, remaining, printed daily. If remaining is not zero, stop. A report saying 3 instead of 0 is a failed report.

```sql
-- lagging verification: rows expired more than an hour ago
SELECT count(*) FROM user_events WHERE expires_at < now() - interval '1 hour';
```

That query exists so you do not have to trust the job's own claim. Without it, the sweeper declares its own success.

## Assign a Delete Unit to Every Field

Deletion needs more than one mode. Outcomes differ completely depending on what you do, so without a delete unit per field the request-handling code grows into a pile of conditionals.

| Unit | What it does | Where it applies |
| --- | --- | --- |
| hard_delete | removes the row | account closure, user-requested deletion |
| null_out | blanks the value | keep the statistic, drop the identifier |
| truncate | drops the source, keeps the aggregate | signup time or address used only for distribution |
| pseudonymize | swaps the key | temporary freeze for an investigation |
| none | does nothing | aggregate results in the derived store |

Marking the none case explicitly is the most important cell in that table. Derived data does not disappear when you delete the source. A daily aggregate or cohort metric cannot be traced to a person, so it is not a deletion target, but if you do not write that into code it gets skipped without an owner. The rule is simple: what traces back to a person is source, and what cannot is derived.

## Treat Requests as a Pipeline, Not as Email

Handling a deletion request as a single email means repeating the same mistake on the next one. An inbox does not compute deadlines, so build a ledger with one row per request first. Separating user_id from kind is the point: if one user asks for access and deletion together, there are two rows and each has its own deadline.

```sql
CREATE TABLE dsar_requests (
 id text PRIMARY KEY,
 user_id text NOT NULL,
 kind text NOT NULL, -- access, delete, rectify
 state text NOT NULL,
 received_at timestamptz NOT NULL,
 due_at timestamptz,
 actor text NOT NULL, -- person or automated job name
 evidence_uri text -- where the evidence lives
);
```

A request moves through fixed stages: received, identity verified, in progress, completed, rejected, expired. Without named stages you cannot say where a request is, and without that you cannot say whether the deadline was met. Declare the states in code with the allowed transitions. Blocking the path from completed back to in progress stops a finished request from quietly coming alive again.

Assume partial failure for each item. Unit of work is one store, one table. Running the same work twice must produce the same result, and the request only reaches completed once every task is done. Retries are limited to transient errors and capped; beyond the cap it goes to a person. Unlimited retries produce quiet failure, where a task fails daily and nobody looks.

Data that has left your database is removed differently by every company. One exposes an endpoint you call, leaving the response behind. One has only a dashboard, so a person deletes it and records what happened, checked quarterly. One you cannot confirm, so it stays marked unconfirmed. That third case is the most uncomfortable and the most dangerous to hide. An unconfirmed item blocks completion, and if you cannot declare completion you write that into the ledger and tell the user the same sentence.

## Adding AI Adds Traces in Three Places

Adding an AI feature creates a new path through the lifecycle. A user's input passes through three places. The log you operate. The record kept by an external model provider under its own retention policy. The training data that flows away once you collect samples for an eval set. Their natures differ, so the responses differ. Shrink your own log. Handle the provider through the contract. For training data, decide up front whether inclusion is acceptable.

Prompt logs are needed for incident response, but the full text you keep is usually more than you need. Reproducing a problem needs the structure and length of the input. Reading a user's content verbatim is rare.

```python
def log_llm_call(ctx, prompt, response):
 ctx.log.info({
 "event": "llm_call",
 "user_key": ctx.pseudonym(ctx.user_id), # pseudonym only
 "prompt_hash": sha256(prompt).hexdigest(),
 "prompt_len": len(prompt),
 "model": ctx.model_name,
 "latency_ms": ctx.latency,
 "finish": response.finish_reason,
 # no full prompt or response text
 })
```

There is a reason for the pseudonym in user_key. Put the real identifier in and the log becomes data of the same grade as the source store. A pseudonymized key means only whoever holds the key can find a specific user again, and the log can then be handled at a much lower retention grade.

Traces left at the provider are handled by contract, not code. Three clauses matter. How long the provider keeps request logs. Whether your input improves the model, and if so how it is excluded. And how you notify them when a user request arrives. The third is most often missing, and if you have not fixed that, the provider silently ends up on your deletion list.

Training data is where documentation matters most. Delete the source and the model built from it survives. Rebuild the dataset and the same content can be reused. If you hide that the model cannot be undone, saying you deleted it means it persists until the next retrain. Write the limitation down instead: no user identifiers, versions and snapshots tracked, samples removed on request, retrain timing stated.

## Discipline Exists Only When the Build Fails

Once you have the registry, the schema, and the functions, attach tests that fail when the rules are broken. Tests are stronger than documents. A document nobody reads causes no harm. A test nobody reads still breaks. So discipline is not maintained by people remembering it. It is maintained by a structure where violating it fails the build.

```python
def test_all_columns_registered():
 declared = {c for c in db.columns("users")}
 registered = {f.name for f in registry.fields_for("users")}
 assert declared <= registered, f"unregistered columns: {declared - registered}"

def test_delete_request_removes_everything():
 user = seed_user()
 run_dsar(user.id, kind="delete")
 for table, column in primary.user_columns(user.id):
 assert db.get(table, column) is None, f"leftover: {table}.{column}"
```

The second test is the one with the most value. Seed a user, run the deletion pipeline, then sweep every remaining column. If it passes, deletion becomes a verified operation. If it fails, you find out before deploy. The first test stops new columns from appearing unregistered, so a column with no stated purpose breaks the build.

Tests alone are not enough. Run the same checks again before deploy. Before a migration, confirm every new column is registered and has a retention period, and block the deploy if not. Check the remaining count daily and third-party delete paths quarterly. Once the gate is in place the conversation changes. "Can we add this column?" becomes "What is this column's purpose and retention period?" Change the question and the answer changes with it.

Finally, leave one page behind. What you collect. When you delete it. Who deletes it. How far it spreads. Which test stops you. Those five lines should never run past a hundred. Past that they go unread, and unread means unenforced. User data is borrowed, and the discipline around it is kept by code. Making "we deleted it" true is decided not on the day you reply. It was decided on the day the data was stored.
