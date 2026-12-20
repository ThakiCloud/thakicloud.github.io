---
title: "Filenames Are Not Evidence: How to Decide Whether an Upload Really Is What It Claims"
excerpt: "A filename, an extension, and a Content-Type header are three claims a user gets to make about a file you are about to trust. This post argues that only a successful decode counts as evidence, and walks through what that standard costs in memory, in latency, and in the storage keys you write."
seo_title: "Upload validation: why filenames and Content-Type are not evidence"
seo_description: "Filenames, extensions, and Content-Type headers are attacker-controlled claims. Learn why a successful parse is the only real proof of file type, and how to bound decoding against image and zip bombs."
date: 2026-12-21
last_modified_at: 2026-12-21
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "book"
tags:
  - file-upload
  - validation
  - web-security
  - backend
  - object-storage
  - presigned-url
  - security-engineering
categories:
  - dev
canonical_url: "https://thakicloud.com/tech-blog/en/dev/the-file-pipeline/"
ebook: /assets/ebooks/the-file-pipeline.pdf
ebook_title: "The File Pipeline"
ebook_pages: 34
---

This is for engineers who own an upload, attachment, or avatar feature end to end and will have to explain later why a bad file got in. The payoff is not a library recommendation. It is a rule for deciding which layer of your validation carries weight, so you stop defending the cheap part and defend the part that matters.

The claim up front: everything the client tells you about a file is a claim, not evidence. Filename, extension, and Content-Type are all set by the sender, and none survive contact with an adversary. The first few bytes are closer to evidence but are only half of it. Exactly one thing counts as proof, and it is the thing most upload code skips: your code handed the file to a real parser and the parser succeeded.

That ordering matters, because mistakes grow in one direction. Start from the name and believe it, and you will not be able to say where the breach happened after it does. Start from the content, and every failure names the layer that gave way. So the argument below throws away the three claims people usually lean on, then asks what the remaining evidence is, what it costs to obtain, and how to rebuild the storage key out of it.

## Three claims, and none of them are evidence

The most common mistake is trusting the extension. A name ending in .pdf is a string that anyone can rename with no tooling at all. Operating systems have let one file carry more than one name for a long time, and exploiting that habit requires nothing but a rename.

Content-Type is worse, because it looks like information. A browser that inspected the bytes may have inferred it, but anyone crafting a request directly can put any value there. The moment your server trusts that value to pick a storage path, an attacker is choosing which container to fill. You have handed out a menu of destinations and asked the visitor to pick.

Filenames are the same story. Encoding, length, and character set are sender-controlled, and several distinct holes hide in that field.

The consequence is not confined to one field. Once Content-Type decides which parser you invoke, every file that arrives gets fed to your image decoder, your PDF parser, and your unzipper in turn. Your attack surface becomes the union of every parser you wired up. To the person sending a forged request that is just picking a bucket. On your side, the list of formats you owe validation for has grown.

None of this means the fields are useless. It means demoting them. Use them as hints, never as verdicts. An upload labelled .pdf should not have its storage path chosen by that name, and whether it passes should be decided by content. Where they still earn their keep is cost control: reading Content-Type to reject an obviously wrong body early, before you spend real work on it. That is scheduling, not adjudication.

## The first bytes are half an argument

Most formats begin with a fixed sequence of bytes. These signatures are cheap to check, and a handful covers nearly every format a real product accepts.

| Format | Leading bytes | Worth checking |
|---|---|---|
| JPEG | FF D8 FF | trailer FF D9 |
| PNG | 89 50 4E 47 | 8-byte fixed header |
| GIF | 47 49 46 38 | two variants, 87a and 89a |
| PDF | 25 50 44 46 | version independent |
| ZIP and Office | 50 4B 03 04 | need to look inside |

Office files since the 2007 formats are indistinguishable from plain ZIP at the header. To tell a docx from an xlsx you have to look inside: a word directory means docx, an xl directory means xlsx. That matters because the same format family implies the same validation routine, and running a docx validator on a spreadsheet is a bug waiting to be found.

iPhone photos work the same way. HEIC carries a fixed box near the front followed by a brand code, so you can decide whether to accept it from those bytes rather than asking users to convert their photos first. Telling people their camera produced the wrong format is a bad trade for a four byte check.

Here is the limit of signatures, though. A signature confirms the head of a file, not the body. Plenty of files start with a valid PNG signature and contain nothing after it. And writing that byte sequence is a few lines of code, which means it costs an attacker nothing. A signature is grounds for saying this could be a PNG. It is not grounds for saying this is a PNG.

That is still enough to justify keeping it at the front, and the reason is cost. If one candidate needs tens of megabytes to evaluate and you can reject it for reading a few dozen bytes, you want the cheap gate first. Expensive validation should only run on what survived the cheap one.

## A parser that succeeds is the actual proof

The real check is opening the file. Hand it to an image library and see whether pixels come out. Hand it to a PDF parser and see whether a page count returns. If it is an archive, see whether it opens. When that step fails, the file is not that format, and no metadata to the contrary changes the answer.

What makes this evidence is that you are not the one defining the format. Your code asserting that a file is a PDF is just another claim. The parser returning a page count is a result, and results are the only things that function as evidence. The definition belongs to the tool that consumes the file, which is why the tool cannot be argued with.

There is a second step worth taking: after opening the file, re-encode it and write out the result. Photos carry location metadata and documents carry author names and edit history. Drawing the file back out removes both. If your policy is that you do not keep location data, that policy is enforced by the re-encode, not by your documentation.

The honest objection is that this is slow. It is. So only pay for it once per distinct piece of content: hash the bytes during validation and store the hash, and you can find a user who uploads the same file again without reading it a second time.

Record the outcome while you are there: detected format, byte size, pixel dimensions, content hash, original filename, timestamp, verdict. This is not a performance trick. It is the record you need in a few months when someone asks why a particular file was accepted.

## Opening a file is its own attack surface

Deciding to open files drags two limits in with it: time and memory. Validation without ceilings is not validation, it is self harm.

Image bombs come first. A 5000x5000 pixel JPEG can be a few kilobytes on disk and decode to tens of megabytes in memory. A handful of those is enough to take a process down. The fix is to read the header alone, count the dimensions, and stop before reading the body if the numbers are over your limit.

Archives are the same problem again. docx and xlsx are compressed, and ratios can be extreme enough that one small file demands gigabytes when expanded. The reliable answer is to count rather than extract: sum the declared uncompressed sizes of the entries and bail if the total exceeds your ceiling. If you must extract, stream the read and count bytes as they come out, cutting off the instant the limit is crossed. A library reporting that an archive opened is not a verdict. Opening is not the same question as finishing.

SVG needs its own treatment, because SVG is not an image, it is XML, and XML can carry script. Open it on a page from your own origin and the script runs in the context of your page. That is stored cross-site scripting by construction. Three options: strip script elements and re-serialize, refuse SVG outright, or serve it from a separate host. For a small product, refusing it is the cheapest and usually costs nobody anything.

Malware scanners belong after all of this, not in place of it. Filter by allowlist and signature, confirm the format by decoding, replace the filename with a random key, and only then scan. A scanner inspects files whose structure has already been cleaned up. It does not build the structure for you. Invert that order and the scanner becomes your only defense while everything underneath quietly stops working.

## Rebuild the storage name out of the evidence

Never use the user's string as a path. That single rule is the cheapest win in this whole area, and it closes a family of problems at once.

Path traversal is the famous one. If a relative or absolute path reaches your string concatenation, a file lands somewhere you did not intend. The deeper point is structural: the moment a filename decides where a file is stored, it has become part of your filesystem's map.

Length and character handling are separate holes. Filesystems cap name length and will truncate or fail beyond it. Control characters and null bytes cut a string in the middle. Unicode confusables are subtler still: a Latin a and a Cyrillic a are different characters that render identically, so two entries can look like duplicates and not be.

Suffix tricks are the oldest of the bunch. A file named invoice.pdf.exe displays as invoice.pdf under default Windows settings, which is precisely why people trust it and download it.

One decision closes all of it. Key the object on a content hash or a random identifier, and keep the original filename in its own database column as display-only metadata. When you hand a file back, use the original name for display, after stripping path separators and control characters, and encode it safely into the download header. You have removed the spot where trusting user input could matter, rather than patching it.

The random key also buys more than traversal safety. Because it derives from content, identical content lands in identical places, so deduplication falls out for free. Put the owner in the key prefix and listing becomes a single prefix query, and deleting an account becomes deleting one prefix. One defensive decision resolves several unrelated concerns.

## Where validation runs is decided by the upload route

Whether you can enforce any of the above is not a code question. It is a routing question. If the browser sends the file to your server and your server puts it in object storage, validation finishes before anything is stored. If your server issues a presigned link and the browser uploads straight to storage, your server never touches the bytes and the file is already sitting there before you can look at it.

Relay fits features with narrow formats and small files. An avatar accepts a few types at a few hundred kilobytes each, where seeing everything before storing wins. Direct upload fits features with large files and high volume. A five megabyte avatar and a two gigabyte lecture video both leave your application's memory and bandwidth untouched, which is the whole point.

If you pick direct upload, one question decides whether you can live with it. Is the file invisible to everyone before validation passes? If so, you can, because queueing it and exposing only what passes looks like a slightly slower upload. If a failed validation has to turn the whole upload into an error, relay is the right choice and no amount of downstream care will fix that.

Whichever route you take, the queue is something you operate. A backing up queue grows silently, and every file in it is still unseen. Watch queue depth together with per item cost. Images alone are subsecond. A document you actually open, plus a malware scan, is minutes.

And confirm that a job really deletes abandoned uploads. Without it, your staging bucket fills with orphans and the bill rises quietly. The stricter your validation, the more orphans you generate.

## The failure message is part of the design too

What the screen shows after a rejection is inside the design scope. Sending only upload failed leaves a user choosing between changing the file and giving up, and leaves you a ticket with no cause attached.

Name the reason at the level of the format. List the accepted types and the maximum size in the same sentence. A user who can change the file succeeds, and one who cannot should give up. The information that separates those outcomes belongs in that one message.

Split internal failures into two kinds: the file is damaged and will not open, and the file opened but its content is not allowed. The first deserves a nudge to try again. The second should not create any expectation that reuploading the same file will help, because it will not.

Separate the status codes as well. Body too large is 413. Wrong format is 415. Collapse them into one message and the user gets aimless retries while you get tickets with no cause.

Finally, log the size the client reported next to the size your server observed. When those differ, the upload was truncated in flight, which is the first evidence for whether the cause is the user's network or your configuration. Vague complaints that uploads keep failing turn into one precise sentence only because those two numbers were kept apart.

To summarize: names are not evidence, the leading bytes are half an argument, and the only complete proof is that a parser opened the file. Deciding to open it drags ceilings, quarantine, and queue depth along with it. Files get treated as cheap data, so they reach the places nobody prepared first. Keeping upload for last means the incident arrives last too. For this discipline written down all the way to configuration values, the companion ebook PDF covers it in more depth.
