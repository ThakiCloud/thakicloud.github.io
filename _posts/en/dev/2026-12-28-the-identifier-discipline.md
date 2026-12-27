---
title: "Your Storage Key and Your Public Name Want Opposite Things"
excerpt: "A support ticket says order 4821 and nobody on the team can say which column that number lives in. This article argues one position, that the key you join on and the name you hand to customers must be two different columns, and it prices that decision honestly. You also get the conditions under which one column really is enough."
seo_title: "Split Your Storage Key From Your Public Identifier"
seo_description: "Why the column you join on and the name customers bookmark cannot be the same column, the three late-arriving bills that prove it, when a single integer is genuinely enough, and the five-release procedure for adding a public id to a table that already has a million rows."
date: 2026-12-28
last_modified_at: 2026-12-28
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "book"
tags:
  - identifier-design
  - database-schema
  - postgresql
  - backend-engineering
  - api-design
  - data-modeling
  - migrations
categories:
  - dev
canonical_url: "https://thakicloud.com/tech-blog/en/dev/the-identifier-discipline/"
ebook: /assets/ebooks/the-identifier-discipline.pdf
ebook_title: "The Identifier Discipline"
ebook_pages: 37
---

If you run a service where one order number shows up in the admin screen, the server logs, and a nightly reconciliation file sent to a payment provider, then check whether you can immediately say which database column that number lives in. This article gives you one rule for answering it, and it also tells you when you do not need the rule.

Here is the position. The key you join on and the name you hand to the outside world have opposite requirements, so they must be two columns. The price is one column, one unique index, and one index lookup on every insert. That is the whole bill, and it is cheap.

The reason it is cheap is that the alternative is not expensive now. It is expensive later, and the invoice arrives after the value has already left your building. A customer reads the number over the phone, a partner stores it in a system you do not control, and a bookmark keeps a copy of a URL you have rewritten. Every copy is a vote against changing your mind.

## Which Column Is Order 4821

At eleven on a Monday morning a message arrives in the support channel. Order 4821 was charged twice. The admin screen is sorted newest first, so you page through several screens to find it, and the search box has a field for the order number but nothing for the internal id.

You open the server logs and 4821 appears in three places. The request path, the body you sent to the gateway, and the file you reconcile against the processor each morning. The same number means the same thing in all three. But which column is it. It could be orders.id. It could be orders.order_no.

The way this distinction disappears is always the same. Two names hold the same value for months, one day they diverge, and nobody remembers there was ever a difference. On the day the number the agent reads out and the number in the log stop matching, whoever is investigating has usually never seen the schema.

Using one column for everything is genuinely cheaper. The schema is shorter, the join condition is obvious, and there are fewer words to explain. The problem is that this cheapness gets billed about six months later, and the invoice includes a migration, a legacy parser you maintain forever, and an alias table nobody dares to delete. That is why the argument starts at a support ticket rather than a schema diagram. Whoever wrote the migration knows the schema; whoever pages through screens does not.

## A Storage Key and a Public Name Want Opposite Things

Start with definitions. A storage key is the cheapest possible name for a row inside your store, and nobody outside looks at it. You use it to join, to traverse an index, and to find one row again in a restore. Its users are the engine and the queries on top of it. The value can leak and the format can change, because when it changes you fix a query.

A public name is what appears in API paths, web addresses, support tickets, and the spreadsheet you email a partner. The reader is not your code. A user bookmarks it, a customer pastes it into an email thread, another company stores it for three months. This is a contract, and a contract is hard to change after you send it.

Put the two requirements side by side and the conflicts become visible. The first is ordering. Inside, you want numbers that only grow, because then new rows land on the rightmost index page and the rest of the tree stays untouched. Outside, you want the opposite, because a sequence starting at 1 is free information that a competitor can read every night.

The second conflict is mutability. Inside, the key has to be changeable, because moving regions, restoring from backup, and merging an acquired company all mean renumbering everything. Outside, nothing is changeable. There is no way to recall a name you already shipped. The only mechanism is an alias table, a permanent asset nobody deletes.

| Name | Who reads it | What changes when it changes | Reversible |
| --- | --- | --- | --- |
| Storage key | Engine and queries | You fix a query | Yes |
| Public name | Customers, partners, bookmarks | You maintain a legacy parser forever | No |
| Domain key | The real world | You add a value-update path | The world decides |

The last column is the entire argument. The reversible side can be fixed as many times as you like, and the irreversible side only has to be wrong once. Put both roles in one column and the irreversible side drags the reversible side down, so the whole thing stops being movable.

Domain keys are the third role and they behave differently. An email address, a card payment reference, a student number. The world decided these before you did and you wrote them down. Uniqueness is guaranteed by the world, but immutability is not, since users change emails and institutions change numbering schemes. So domain keys are rarely foreign keys. Give them a unique index for lookup and treat them as columns that get updated.

## Three Bills That Arrive Late

Merge first. You buy a company and attach two datasets. Both sides created rows with auto-increment, so the same number points at two different orders. Renumbering storage keys is a few days of work. Renumbering public names is different, because those names cannot be reissued. You issue new ones and leave the old ones in an alias table, which becomes permanent.

Format upgrade next. Someone asks to change the identifier format in API v2. Now you have to answer how v2 accepts a string that v1 emitted. If you never shipped public names outside, you never answer it. If you did, you maintain a legacy parser permanently, and the cost is not lines of code. It is explaining the same answer every time the question comes up.

Staging last. You clone production to build a development environment, copy the auto-increment values across, and now production and development numbers are indistinguishable. Somebody reproduces a support ticket in staging and touches production data. A mapping table fixes this, but if you lose it there is no way back.

All three share one condition. Has the value already left? Your code can be fixed whenever you like; a value in someone else's system cannot. The bills arrive late not because the code takes six months to write, but because in those six months the value spread outside your building.

## When One Column Is Actually Enough

Start with the counterexample, because skipping it makes the argument useless. Not every table needs two names. The first case is a column whose value never leaves. Internal aggregates, event logs, cache mirrors. If the only readers are your own queries, an integer storage key is cheapest, and in most schemas this is the majority of tables.

The second case is about who creates rows. If exactly one database creates rows and you have no plan to merge data, auto-increment is the cheapest answer and you need no extra column, no unique index, and no issuance logic. Four questions decide it. Who creates the row, do you plan to move, do you need to hide volume, and does the identifier have to guarantee ordering? If all four are no, auto-increment wins.

The problem is that this exception comes back with a different face. The conclusion "nobody has seen it yet, so we do not need a public name" reliably turns into regret. So change the question. Will a customer read this number over the phone. Will it appear in a file you send to a partner. Will a bookmark store it. Any yes means you have an unsigned contract.

Accept in advance that the day will come when you want to switch from integers to strings. Three months ago id was an integer. Then you put public names in the path and some screen code still casts to an integer. You fixed three places and could not find the fourth, and the log now contains this line.

```
ValueError: invalid literal for int() with base 10: 'ord_9f3c1a7e5b8d20461c'
```

So do not defer the decision. Label it instead. Write storage, public, or domain beside every id column. A column you cannot label is a column whose role was never decided, and checking once what it is doing in production makes the next migration noticeably lighter.

## What Splitting Actually Costs

Count the cost before accepting the argument. One column, one unique index, one index lookup per insert. Only the last item is actually charged to you. At ten million rows that lookup starts to dominate write time, and several unique constraints stack their penalties. So you do not put unique constraints everywhere. You put them where being wrong is unrecoverable, meaning money, accounts, and orders.

```sql
create table orders (
 id bigint generated always as identity primary key,
 public_id text not null unique,
 order_no text not null,
 created_at timestamptz not null default now()
);
create unique index orders_order_no_key on orders (order_no);
```

The three columns own three kinds of incident. If id changes you fix a query. If public_id changes you acquire a support burden. order_no is not yours to decide. Teams that never write this down open a meeting every time something breaks, because nobody can say whose problem it is.

On a new table this cost is near zero. On a table already holding a million rows it is not. Adding a public name cannot happen in one transaction, so it happens in five releases.

First, add the column as nullable and create the unique index concurrently. Second, backfill by id range. Filling everything at once stacks lock time on top of replica lag, so a loop that inserts a few thousand rows and sleeps is safer. Keep a progress marker so you can resume where you stopped.

Third, new rows fill both columns. Public name generation must be allowed to fail without taking the existing path down, so a broken new value does not stop the service. Fourth, flip a flag and route a fraction of traffic to the new path. Fifth, drop the old column weeks later, since dropping is irreversible.

The code takes a day. Whether each step is safe is something you only learn by observing. So the expensive part of this procedure is not code volume but the waiting period between steps. Skip that and the backfill reaches the dual-write stage half-finished, with the old path asking for a dropped column.

## Uniqueness Is a Promise Over Time, Not a Snapshot

Friday evening brings a different kind of message. A customer needs a refund for an order deleted last March. The agent looks for it and finds nothing on screen, which is correct. Then you open the database and find a new row sitting on that number, created this month.

The link that pointed at last year's order now opens this year's order. The refund button is on that screen, so a wrong click sends money to the wrong person. The cause is number reuse. Uniqueness is not a snapshot taken when an insert succeeds. It is a promise lasting as long as everything that remembered the old number still points at one row.

Reuse shows up most subtly in the data warehouse. A reused name looks like a new row, so yesterday's record loads again under today's date and the aggregate goes up twice. The query is fine and yet the dashboard doubled.

Deletion has to satisfy two things at once. Deleting the whole row makes its number available for reuse again. The pattern that usually works is keeping the row and emptying only the personal fields.

```sql
update users
 set email = null,
 phone = null,
 display_name = 'deleted user',
 deleted_at = now()
 where id = :user_id;
```

This satisfies three things at once. The id is never reused, the deletion timestamp remains so auditing works, and the email constraint is gone so the same address can sign up again. Even when you really delete a row, do not roll the sequence back.

One confusion is worth heading off. The idempotency key a client sends is not a row identifier. Constraining user_id and client_key to stop payment retries is correct. But using that key as the row id puts retry and reuse in the same code path, and that code will get both wrong.

## The Discipline Fits in Six Lines

Identifier conventions scattered across code will inevitably leak. Collecting them in one place is cheaper, and six lines is enough.

```
public_id
 type text, lowercase
 format 4-char prefix + 20 hex chars
 example ord_9f3c1a7e5b8d20461c
 never reissued, never reused after deletion
 ordering matches issuance order
```

With those six lines the integer parsing bug from earlier does not come back. The client team knows the format in advance and one fewer question reaches whoever joins. Prefixes serve the same purpose. With usr_, ord_, and pay_ in front, one field on a support ticket tells you which table a value came from. It costs a few characters and saves debugging time, and since prefixes are convention, keeping them as constants reduces typos.

Naming is discipline too. Call the storage key id everywhere and the outbound value public_id everywhere. If one table calls it uuid and another external_id, whoever joins next gets the joins wrong. Suffixes help as well. _id means a reference, _at a timestamp, _no a human-readable number, and _key a domain key.

Finally, go check the schema. Put one of the three labels next to every id column. If they are already mixed up, you do not have to fix them all today, you just pick an order. Create the public names first, constrain the domain keys second, and clean up column names last. The first two change values you cannot undo, and the third can be rolled back.

The discipline does not come from hard knowledge. It comes from deciding whether to write down that people outside your team read these numbers. Writing that line takes thirty seconds. Skip it and redraw the schema instead, and the bill arrives six months later.
