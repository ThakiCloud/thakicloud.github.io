---
title: "Count the Queries Before You Tune Them"
excerpt: "If you were told a screen got slow and your first move was to open the query log, run this one calculation before you touch an index. In most cases the bottleneck is not a slow query but the number of queries one request produces. Here is the procedure: count, split the request into layers, change one thing, and leave a number behind."
seo_title: "Slow Queries Are Usually a Counting Problem, Not an Index Problem"
seo_description: "A product list screen ran 1.8 seconds slow while every query averaged 0.13 ms, because the screen sent 312 queries per request. A procedure for finding the real bottleneck by counting, and for proving the fix worked."
date: 2026-12-25
last_modified_at: 2026-12-25
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "book"
tags:
  - database
  - query-tuning
  - postgresql
  - n-plus-one
  - pagination
  - performance
  - backend
  - observability
categories:
  - dev
canonical_url: "https://thakicloud.com/tech-blog/en/dev/the-query-discipline/"
ebook: /assets/ebooks/the-query-discipline.pdf
ebook_title: "The Query Discipline"
ebook_pages: 31
---

This is for the engineer who was told a screen got slow and opened the query log as the first move. What you get is a five-minute procedure for telling three different failures apart: a query that is genuinely expensive, a request that fires hundreds of cheap queries, and a bottleneck that is not in the database at all. The conclusion first. For slow query problems the first tool is not an index. It is a counter.

Suppose a product list screen got slow by 1.8 seconds. You sum every execution time the database recorded and find each query averaging 0.13 milliseconds, which read alone says there is nothing to fix. Then you look at how many queries that screen sends per request and find 312. Multiply, and the database turns out to own 40 milliseconds. The other 1.76 seconds leaked somewhere else entirely. The figures here are illustrative, but the shape of the mistake is not.

Skip that step and you spend three days on indexes. The screen gets slightly faster, so you conclude you found the cause. The real bottleneck was somewhere else, and the index you added now charges you on every write while giving almost nothing back on reads. Choosing between the query and the request as your unit of analysis is not bureaucracy. Get the unit wrong and you have no way to check whether the fix worked, and an improvement you cannot check gets quietly reverted by the next deploy.

## The average hides the bottleneck

An average is an average because everything gets folded into one number. Mix a 0.2 ms lookup, a 2 second aggregate, and a 5 ms lookup into the same dashboard and the mean lands somewhere in between, looking healthy. All three contributed to that mean, but only the 2 second one makes the screen slow.

This is why an average produces exactly two wrong conclusions, depending on which way it leans. A low average says our database is fine, so you go hunting for a bottleneck that is not there. A high average says every query in there is a bit bad, so you start tuning queries that were never a problem. The information that separates those two cases is not inside the average.

Two numbers replace it. How many queries does one request send, and what do those queries add up to. With those two you can answer whether the database owns 78 percent of the screen's time or only 4 percent. If the answer is 4 percent, three days of work buys you about 70 milliseconds.

Of course some queries genuinely are the culprit. A query that pulls 612 paid orders out of a 2.4 million row table can spend 8.4 seconds doing it, because the plan reads the table end to end and keeps 612 rows. Counting queries tells you nothing there. You need the plan and the row counts inside it.

Those two cases are not in conflict. The point is that separating them has to be cheap. All it takes is a few lines of execution time from a log and one counter, and the teams that never pay that cost keep picking the wrong unit.

## Split one request into three buckets

Time spent in a single request splits into three buckets: the time the application spends computing and serializing, the time the database spends executing, and the time lost in the round trips between them. The way to split it is not complicated. Take total request time, subtract the application timers, add up the execution times in the query log, and treat whatever is left as round trips and everything else.

Go back to the screen from the top. Database time totals 40 milliseconds out of 1.8 seconds, which leaves 1.76 seconds unaccounted for. Two candidates produced it: 312 round trips and a loop in the application. If each round trip leaks even 3 milliseconds, 312 of them is about a second on its own. Someone reading queries one at a time never does this arithmetic, which is why the query looks innocent.

| Layer | Typical signal | Where to look | First move |
| --- | --- | --- | --- |
| Query execution | One query owns the time | Slow query log, execution plan | Reduce rows read |
| Round trip count | Every query is fast, but there are many | Query count per endpoint | Batch the reads |
| Application work | Database share of total time is very low | Profiler, code timers | Inspect loops and serialization |
| Waiting | Median is fine, only the tail spikes | Lock views, pool metrics | Look at resources and concurrency |

Everything in the right hand column is a switch you can already flip. Add execution time to your framework's query logger and enable whatever automatic slow query recording your database ships with. In PostgreSQL that is `pg_stat_statements`, in MySQL the slow query log. Neither requires learning anything new, which is why they get ignored.

Get the layer wrong and every tool you open misleads you. Add an index to a problem that is not a query problem and you only make writes slower. Rewrite queries for a waiting problem and the numbers will not move. The common failure is hunting an index for three days and finding a connection pool setting, because a tail-only spike usually means resources or locks, not query shape.

## The counters are already switched on

Look at this code.

```python
orders = Order.objects.filter(status="paid")
for order in orders:
 user = User.objects.get(id=order.user_id)
 render(order, user.email)
```

It reads like one query. In reality it is 1 + N, where N is the number of orders. Two hundred orders means 201 queries, three hundred means 301. Lazy loading is a convenience feature and using it is not a mistake. The mistake is that nobody counts how many times it runs inside one request.

The places to count already exist. Turn on a query counter in development and queries per request print as you work. In production, pull query counts per endpoint out of the logs.

The execution plan carries a count too.

```
 -> Nested Loop (actual time=0.03..3560.9 rows=58213 loops=1)
 -> Index Scan using order_items_order_id_idx on order_items i
 (actual time=0.03..0.06 rows=2 loops=58213)
```

The inner query takes 0.06 milliseconds, which is already fast. Run it 58,213 times and you have 3.5 seconds. The question is not whether the inner query is slow, because it is not. The outer side let 58,213 rows through, and if you cut that to 200 the inner loop shrinks with it and the total drops by a large factor.

Two different layers, one lesson. Either a query is slow, or queries are being sent many times, or one query already reads far too much, or some combination. Every number needed to tell those apart is already in the logs.

## Fix it, then count again

There are three ways to fix the loop above. Collect the ids and fetch them in a single query, then join the results in memory. Join, if the screen always needs the related table. Prefetch, if the relationship is to many.

```python
users = {u.id: u for u in
 User.objects.filter(id__in=[o.user_id for o in orders])}
orders = Order.objects.filter(status="paid").prefetch_related("items")
```

The choice is simple. One related row means a join, many related rows means a batch fetch. A join cannot spread a one to many relationship without multiplying rows, so 200 orders with 30 items each becomes 6,000 rows when you need three columns. Reaching for DISTINCT to tidy that up costs a sort and a hash while the scan stays as large.

After the fix, count again. Until you can say 201 became three, you cannot honestly write that the screen no longer depends on database time. If you only write that you switched to a join, then in two months there is nothing to pick up from.

This is also why caching is not the first move. A cache is a curtain that hides structural waste, not a wall that removes it. The waste behind it is still there and replays on another screen. Reduce the number of reads first, then consider paying the cost up front.

## The same work done twice

Waste also arrives from the other direction. A screen counts the whole set once to display a total, reads it again to render the list, and reads it a third time to compute page numbers. Each of those three queries is reasonable on its own. Together they are a wasted triple scan.

The common shapes are three. Count, list, and summary each scan the same condition separately. The same predicate keeps getting repeated inside subqueries. A statistic that never updates gets recomputed every time the screen opens. None of these look bad as individual queries, so they never surface in a slow query log.

Counting everything is the loudest version.

```sql
SELECT count(*) FROM orders WHERE status = 'paid';
```

If paid orders are 3 percent of the table, that query walks 72,000 rows. An index does not rescue it, because the index still has to be walked end to end across that range, so the cost grows with the data. When several people open the screen at once, each pays it again on their own connection.

Four options exist. Use an approximation from planner statistics or a histogram. Maintain a small counter table updated on writes so reads become constant time. Drop the total and show only that a next page exists. Cache the exact number for a few seconds.

The third option is the cheapest and the one most often skipped. Read the product requirement again and you will find the exact total is usually not required. A badge that reads roughly 72,000 is fine, and that roughness is far cheaper than an exact COUNT(*). Spending precision only where precision is actually required is the discipline.

## Queries that get more expensive with depth

The third face does not come from how many times a query runs, but from where in the data it runs.

```sql
SELECT id, created_at FROM orders
ORDER BY created_at DESC
LIMIT 20 OFFSET 100000;
```

This query reads 100,020 rows to return 20 and throws the first 100,000 away. Counting an offset requires ordering, so you pay the full sort as well. An index does not save you. It supplies order, but skipping 100,000 rows is still skipping 100,000 rows, so an index makes ordering cheap while leaving movement expensive. That is why adding an index can leave deep pages just as slow as before.

Keyset pagination fixes the shape.

```sql
SELECT id, created_at FROM orders
WHERE created_at < :last_seen_at
ORDER BY created_at DESC, id DESC
LIMIT 20;
```

The client passes back the last row value from the previous response. The database jumps to one position in the index, reads 20 rows, and stops, so page 10,000 and page 1,000,000 cost the same. The ordering key has to be unique, because rows sharing a timestamp get split at the boundary and either disappear or repeat. Adding id makes ties safe, and the index has to be `(created_at DESC, id DESC)`, same columns, same direction as the query.

The costs are real. You cannot jump to an arbitrary page, and rows inserted in between can make a range you already passed appear again. That last one is a product decision, so define acceptable behavior up front or you will get a report that old orders suddenly showed up. If jumping is required, keep the offset but cap it, say at page 100, which puts a ceiling on the cost.

The difference shows up in blocks read, not in the name of a plan node. Turn on BUFFERS and rerun with offset 0 and then 100000. The first reads a few dozen blocks, the second reads tens of thousands, and once cause and effect are tied to a number, changing pagination stops being a matter of taste.

## Change one thing and write the number down

Once the tools are in place, people want to change two things at once. If you add an index, rewrite the query, and switch pagination style together, you will not know which one worked or what to revert first. One change, one measurement, one written record. Those three beats, repeated, are the fast path.

Measurement has to use the same method to count as a comparison. Same reproduction environment, same data, same number of runs. If you load ten rows locally, declare it faster, and deploy, the plan can be completely different at a million rows. When you build a reproduction environment, match at least four things: row count, value distribution, index state, and version plus settings. With a different distribution, the same query and index can flip from index scan being right to sequential scan being right.

Five lines of record are enough.

```
date and screen
the offending query
what caused it
the one change
latency before and after
```

The last line is the one most often left out, and "added an index" is half a record. You need the milliseconds before and after to judge whether that index was worth carrying later. If 300 ms became 320 ms, that is a success. If 300 ms became 290 ms, something else came along with it. Miss that and you credit the index for work it did not do.

The last way to keep repetition down is a budget. Set a ceiling on queries per screen and on p95, and fail the deploy when they are exceeded. Measuring afterwards is already too late, while a budget makes you keep the promise in advance. Add a regression check that the intended index appears in the plan, and run it against a copy holding ten times the data so growth warns early.

What is left is small. Pick the most recent screen that was slow, write down its query count and its p95, and attach one line of hypothesis to the worst query. With those three lines you decide between adding an index, batching reads, and changing pagination on evidence instead of instinct. The full material behind this post, including plan output, the order of index decisions, and statistics maintenance, is attached as a PDF below.
