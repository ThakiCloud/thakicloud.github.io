---
title: "A 250 Response Is Not a Delivery"
excerpt: "A sending API returning 250 does not mean the message arrived. It means the receiving server accepted the connection and nothing more. The real success criterion for transactional email is what appears in the recipient's mailbox, and that number almost never shows up on a dashboard. This post argues the four devices that close the gap."
seo_title: "Email Deliverability Discipline: 250 Does Not Mean Delivered"
seo_description: "Why verification emails and receipts land in spam or the promotions tab, and what to do about it. The three gates, SPF DKIM and DMARC as a minimum condition, reputation as a balance, bounce handling, and seed testing."
date: 2026-12-24
last_modified_at: 2026-12-24
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "book"
tags:
  - email-deliverability
  - transactional-email
  - spf-dkim-dmarc
  - sender-reputation
  - bounce-handling
  - seed-testing
  - dev
categories:
  - dev
canonical_url: "https://thakicloud.com/tech-blog/en/dev/the-email-deliverability-discipline/"
ebook: /assets/ebooks/the-email-deliverability-discipline.pdf
ebook_title: "Email Deliverability Discipline"
ebook_pages: 45
---

This post is for engineers and solo developers who send signup verification mail, password reset links, receipts, and product notifications directly from their own application. What you get from it is one number reclassified: a sending API returning 250 does not mean the message arrived, it means the receiving server agreed to accept the connection and that is the whole claim.

Conclusion first. The success criterion for transactional email is not whether we sent it, it is what the recipient can see in their mailbox. These are two different metrics that fail in two different ways. The first is readable from a log immediately. The second almost never appears on a dashboard at all. That is why the teams that get the complaint are not usually the teams with sloppy code, it is the teams with correct code and the wrong scoreboard.

The report at eleven at night is always the same sentence. "You said you sent the verification email. It never came." The engineer opens the admin console. Status sent, response code 250, latency one second. If the code did not fail, the problem does not exist. But the message did go out, Gmail did accept it, and nothing appeared on the user's screen. Not in spam either. It was lying somewhere in the promotions tab, and that user had never opened that tab in their life.

## Three gates, and we only see the first one

For a message to reach a person, it has to pass through three gates. Each one closes independently, and each one leaves a different kind of trace when it closes.

| Gate | Decided by | If it closes |
|---|---|---|
| Acceptance | receiving mail server | immediate bounce |
| Classification | spam filter | spam folder |
| Placement | mailbox rules | promotions tab |

The first gate is acceptance. This is the point where the receiving server decides to take our connection. If it refuses, a 5xx code comes back and we get a hard bounce in our own records. This gate is loud. It leaves a code, and because it leaves a code you can search for it and put an alert on it.

The second gate is classification. A message can be accepted and still be scored as spam, in which case it goes to the spam folder. Our log still says success. The response code is still 250 and the event still records as delivered. This gap is the first trap: two of the three gates report success while the delivery itself has already failed.

The third gate is placement. Even a message that clears the spam filter can be pushed down into a sub-tab. The promotions tab in Gmail, the other category in Outlook, and equivalent rules at other providers all live here. Passing classification guarantees nothing about the first screen.

Put together: if any single one of the three gates closes, the experience for the user is identical to never sending the message. Yet only the first gate leaves a trace on our side. The other two have to be measured by building accounts and running a schedule ourselves.

## The loud failures are cheap. The silent ones are not.

When someone reports that mail did not arrive, the cause usually sorts into four buckets: DNS and authentication, reputation, content, or the recipient's own settings. Having the taxonomy ready cuts investigation time roughly in half. But none of those four leaves a mark on our dashboard, because the only thing we can see is the trace of the first gate.

That asymmetry decides how you should operate. Loud failures are cheap. A hard bounce is one code, you alert on it, reproduce it, and fix it. Silent failures are expensive. Until a user digs through the spam folder and tells you, the failure has been erased from every metric you own.

This is why teams argue deliverability with bounce rate, and the argument only holds for the first gate. Spam and the promotions tab are not bounces, they are acceptances. A bounce rate near zero is partly evidence that the quiet failures are not being counted.

Filling the hole with open tracking carries the same defect. Privacy proxies fetch images without the user, people skim a preview instead of opening the message, and tracking domains get blocked [estimated]. Opens are a rough proxy for engagement, not engagement itself, and the absence of an open is not proof that placement was fine.

What is left is one method: build the accounts that stand in for the recipient's mailbox and make them look for you. Seed accounts, a repeating schedule, and a check that runs inside the deploy pipeline. Those come back at the end of this post.

## Authentication is a ticket, not a score

Ask why a verification email went to spam and the answer splits two ways. Either reputation is bad or identity was never proven. The first takes months. The second can be finished by lunch. So doing the second one first is the correct order, even if it is the less interesting one.

The three records answer three different questions. SPF says which servers are allowed to send for our domain. DKIM attaches a signature proving the content was not altered in transit. DMARC says what to do when the first two fail. None of them substitutes for the others, and the claim that DKIM makes SPF unnecessary is wrong only in the sense that they are looking at different layers.

The order of turning them on is fairly settled. Attach DKIM first. Then consolidate SPF into exactly one record, and set DMARC to none while you watch the reports, tightening only after you have seen who is actually sending. Going straight to a rejecting policy means you will refuse legitimate mail from senders you do not control.

Failure patterns collapse into three. First, more than one SPF record exists, which makes both of them errors, since SPF must be singular. Second, the DNS lookups exceed ten, where nested includes are the culprit and where a record breaks one day with nobody having changed anything. Third, alignment breaks, the hardest of the three.

Alignment blows up the moment you delegate sending to a provider. The envelope sender becomes the provider's domain, and SPF passes against that domain. The problem is that the header the user actually sees is still your domain. If the signature came from your domain but the envelope is somebody else's, the receiving filter reads them as two different senders. A check that passes on an address the user never sees is not a check that passed for the user.

Here is where teams draw the wrong conclusion: three green records means the inbox is guaranteed. It is not. Authentication is a minimum condition, not a score. When all three records are clean and the message still lands in spam, the cause is almost always history, which is the next section.

## Reputation is a balance, and withdrawals beat deposits

If authentication is fully correct and the mail still gets buried, the cause is history. Reputation behaves like a bank balance, and withdrawals are faster than deposits. One bad day can cancel out a month of good ones. That is why reputation work is mostly a discipline of not withdrawing rather than a program of depositing.

People say their mail server reputation, but there are two accounts. The sending domain reputation records what that name has done in the past. The sending IP reputation records the history of the address that actually accepts the connection. The distinction matters because the failure point and the owner are different. A bad domain score means your configuration and your code. A bad IP score means changing provider or renting a dedicated address, and neither is something you can fix with a template.

A new domain does not start with no score, it starts with an unscored history that gets read as untrustworthy while volume ramps up. That is why early volume discipline matters. Understanding warmup as slowly increasing a number is a half understanding. The correct reading is sequencing. Send first to recipients with confirmed interaction, accounts that just signed up, addresses with a recent open history. Push old dormant addresses to the back of the queue. The same total volume produces different reputation depending purely on order.

The cheapest insurance is subdomain separation. Send product mail from a sending subdomain and bulk mail from another, and when one gets polluted the other keeps its balance. You get most of this benefit before ever renting dedicated infrastructure, and dedicated IPs only pay off when volume is both large and spread evenly. Low traffic means there is not enough material to be scored on, which invites suspicion rather than trust.

Signals come in three kinds. Opens, replies, and messages that stay put build balance. Deletions and spam reports withdraw it. Nothing happening at all is read as a weak negative signal. This third category is the structural weakness of transactional mail. If the user abandoned signup or finished verification some other way, our message generates no signal whatsoever. The send succeeded and contributed nothing to the balance.

Hence the rule about not mixing transactional sending into bulk marketing on the same domain. If you push tens of thousands of promotional messages a day through it, verification mail is not exempt from that reputation. Reputation is not maintained per message type, it is read per domain.

## Read the letters that come back

After sending, things come back. Three of them decide the quality of your list: bounces, complaints, and unsubscribes. They are three different signals and mixing them up destroys the list. A bounce says the address is dead. A complaint says the user objects. An unsubscribe says stop writing.

A hard bounce is a 5xx. The address does not exist, the domain does not exist, or the refusal is permanent. That address must never be contacted again and must be removed from the list. A soft bounce is a 4xx: mailbox full, temporary refusal, greylisting. This is genuinely undecided, which means you need a policy for whether to retry and how many times.

The boundary blurs in practice. A 552 means quota exceeded, yet some servers send it permanently. A 550 means no such user, yet some send it as a temporary refusal. Judging by the code alone produces wrong answers, so read the provider's own classification alongside it.

Retrying forever costs reputation. Knocking repeatedly on a dead address reads as untrusted behaviour. The recommended rule is plain. First retry after a few hours, second one after a day, then give up and remove the address. Removal after giving up should not require reconfirmation.

This rule belongs in the queue, not in a document. Attach a retry counter to each message and emit a removal event once the threshold is crossed. A list that humans clean by hand is always late, and while it is late you keep spending reputation on addresses that will never accept anything.

Complaints and unsubscribes are stronger signals than bounces. One spam report erases the accumulated goodwill of many messages sent to that same person. An unsubscribe must be honored once and immediately, carried in both the body link and the header, and applied across the entire list. Keeping a separate suppression list per campaign means the same person gets the same letter again next week.

## Building an instrument that sees the invisible

Measurement starts with separating what can only be seen after sending from what can be decided before sending. Configuration validation can go in the pipeline. Seed testing, log aggregation, and user reports need a schedule before they can be seen at all.

Configuration validation belongs in the deploy. Do the DNS records exist, does the DKIM selector and key match, is there exactly one SPF record, does alignment hold. This check should stop the deploy when it fails. A checklist left in a document goes stale, and a check wired into the pipeline does not.

Seed testing cannot be done by hand. You need a script that sends the same template at a fixed time every day and records where it landed. Only when results accumulate along a time axis, per provider and per gate, can you treat a problem as a trend instead of an anecdote. How you choose the accounts changes the conclusion, because sending to arbitrary accounts proves nothing. At minimum you need two axes: provider and interaction. Gmail, Outlook, and domestic Korean providers apply different rules, and an account you open routinely is judged differently from one you never touch. Three axes gives a better picture but costs accounts, and two is enough for a practical answer. Seed accounts must stay fully separated from the real sending list.

Four numbers are enough to watch: bounce rate, complaint rate, placement drift, and latency. Define the normal value for each from your own history rather than an outside standard. A new domain may legitimately see the bounce rate tick up in week one, but week two should look the same. Once the baseline comes from your own history, an alert becomes information instead of noise.

Alerts should be tiered so that one response does not serve every breach. A slight overrun means investigate, a definite one means reduce volume and inspect templates, and a complaint spike or a listing means stop sending. Stopping hurts, but recovery after spam reports accumulate is slower, so a short pause beats a long wobble. To resume, verify with seed accounts, send a small batch, then return to normal volume.

Back to the conclusion. 250 is not arrival. It is only the first gate opening. Everything else is a minimum condition of identity, a reputation designed to protect the balance rather than grow it fast, a feedback loop read as code, and an instrument you build so the invisible parts become visible. If you want those four developed into DNS records, queue code, and real failure cases, the ebook Email Deliverability Discipline builds exactly that procedure across forty-five pages.
