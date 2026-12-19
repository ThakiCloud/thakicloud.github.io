---
title: "A Question Mark in Your Log Means the Data Is Already Gone"
excerpt: "When a Korean name turns into question marks in a log line, the data was not corrupted. It was deleted, and the log is the only place it ever existed. This article argues for one rule that prevents the whole class of bugs: ban lenient substitution at every boundary where bytes turn into text."
seo_title: "Ban Lenient Text Handling: Encoding, Normalization, and Truncation Discipline"
seo_description: "Why a question mark in a log means unrecoverable loss while mojibake means a fixable misreading. Covers the six boundaries that decide your encoding, strict decoding code, NFC normalization, and why truncation deletes data when the units disagree."
date: 2026-12-20
last_modified_at: 2026-12-20
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "book"
tags:
  - text-encoding
  - unicode
  - normalization
  - debugging
  - utf-8
  - backend-engineering
  - python
categories:
  - dev
canonical_url: "https://thakicloud.com/tech-blog/en/dev/text-encoding-discipline/"
ebook: /assets/ebooks/text-encoding-discipline.pdf
ebook_title: "Text Encoding Discipline"
ebook_pages: 39
---

This is for the engineer who ships a service alone and whose users type Korean, emoji, or accented Latin into your forms. You will get one rule that prevents most corrupted text bugs, plus a short ordered procedure for the ones that still get through. The conclusion comes first, because everything else depends on it.

Text bugs do not stay long because teams lack encoding knowledge. They stay long because the loss gets erased from the record before anyone can look for it. A pipeline that silently replaces characters it cannot handle turns a diagnosable defect into an undiagnosable one.

So the argument is narrow. Ban lenient substitution wherever bytes become text. Declare the encoding explicitly instead of inheriting a default. Normalize once, in one place. Count in the unit the limit is actually written in. Everything below is a consequence of those four sentences.

## A Question Mark and Strange Letters Are Not the Same Failure

You add a signup endpoint, create one test account with a Korean name, and check the log the next morning. The name field is three question marks.

```
INFO auth.signup user=??? email=a@b.example
```

The first instinct is to call this corruption. It is the opposite. The data is already gone. Encoding a character into a set that has no slot for it usually overwrites it with a question mark, and that overwrite travels in one direction only.

So all you have is that there are three of them. You cannot tell whether the original was three characters or one character that expanded into three. The screen shows something and tells you nothing, which is why this is the heaviest kind of loss.

There is a second face, and it looks worse while being far cheaper. This time you see letters like Ã© where you expected one. The bytes were written one way and are being decoded another.

```
$ printf 'caf\xc3\xa9' | xxd
00000000: 6361 66c3 a9
```

Those five bytes are café in UTF-8. Read them as cp1252 and the last two become Ã and ©. The data is intact; only the glasses are wrong.

The two faces have different recovery properties. The question mark means the writer threw the character away. The mojibake means the writer was fine and the reader opened the file with the wrong charset. The second can be recovered from the bytes at any time; the first cannot be recovered by anyone. You can tell them apart in thirty seconds with one hex dump. Bytes missing means find the writer, bytes present means find the reader, and skipping that step is how a one hour investigation becomes a three day one.

## Lenient Substitution Moves the Bug Instead of Fixing It

Nobody adds a lenient fallback by accident. They add it out of goodwill. The endpoint should not return a server error. The nightly batch should not stop halfway. If you cannot carry this character, swap in a placeholder and let the request through. The user sees a success screen and your error rate improves.

What you actually got was a relocation. The request that passed today returns as a support ticket in three weeks, and by then the original bytes are gone. Lenient substitution does not remove the defect, it removes the chance of finding it. You are buying an availability metric and paying with observability.

There is a counterexample. Substitution inside a log writer is sometimes correct, because invalid bytes should not take down your logger. The distinction is not about the code path. It is about whether the original bytes still exist somewhere. If they do, substitution is a presentation problem. If they do not, it is destruction of evidence.

That gives a three line policy. Fail strictly at the boundary. Work only with already decoded strings inside. Keep the raw bytes of anything that failed.

```python
def decode_body(raw: bytes) -> str:
 try:
 return raw.decode("utf-8", errors="strict")
 except UnicodeDecodeError:
 log.warning("bad body bytes=%d sha=%s", len(raw), sha256(raw).hexdigest())
 raise
```

The third line is the one people drop, and it is the one that matters. Keep the request body as raw bytes, or at minimum log the hash and the byte length. Either makes the incident reproducible, and an incident you cannot reproduce stays a theory.

## Six Places Decide Your Encoding, and Only Five Are Yours

A string leaves your process by crossing something, and every crossing is a point where an encoding gets chosen. In a solo project you typically have six of them.

| Boundary | Who decides | What breaks when undeclared |
| --- | --- | --- |
| HTTP response | charset in Content-Type | Client guesses and renders wrong |
| JSON body | Spec fixes it as UTF-8 | Usually safe, confusing when not |
| File read | Argument to open, or locale | Result changes with the machine |
| Database connection | charset in connection string | Writer and reader use different sets |
| CSV export | Presence of a BOM | Excel shows it as garbage |
| Log file | Argument to the handler | Lines vanish from search |

Five of the six are yours to set. The problem is that the response header lives in a web framework, the connection string in a config file, the file open in a batch script, and the log handler in a logging config. Each has a reasonable default for its own context. Rely on the default everywhere and your result is the product of defaults.

One default deserves special attention, because it is the source of the phrase "works on my machine". The default encoding for reading a file comes from the locale of the machine running the process, which usually resolves to UTF-8 on macOS and Linux and to something else on Windows. If the code did not change and the output did, suspect the environment first.

Do not guess. Print the locale, print what Python thinks the preferred encoding is, and run the same commands in your container and on your laptop. Container images often ship with an empty locale, so the image answers differently than the base image did. Setting the locale in the build step is cheaper than debugging the difference later.

Declaring an encoding costs almost nothing. What it must not cost is inconsistency. Declaring it in three of six places is worse than declaring it nowhere, because the line between declared and undeclared becomes the next place things break.

## Strict Code Is Short Code

Strictness does not make your code long. It makes one call explicit and turns one flag on.

```js
const decoder = new TextDecoder("utf-8", { fatal: true });
const text = decoder.decode(payload);
```

With the fatal flag set, invalid bytes raise instead of being replaced by a substitution character. That flag is the whole difference between a loud failure and a quiet one, and the replacement character does not eliminate the fault. It forwards the fault to the next stage.

Keeping the original is also short. Code that normalizes, truncates, transforms, and then throws away the input makes every future rule change irreversible.

```python
raw = request.body
digest = hashlib.sha256(raw).hexdigest()
store.put(f"raw/{digest}", raw)
db.execute("INSERT INTO uploads (sha256, nbytes) VALUES (?, ?)", digest, len(raw))
```

Put the original in object storage under its hash name and keep only the hash and the byte length in the database. Now, if you picked the wrong encoding, you restart from the original instead of asking every user to reupload. Text is small and the hash deduplicates, so the cost is small. Skipping it means re-requesting data you may no longer be able to request.

Decide the role of the log at the same time. If you see replacement characters in a log line, do not fix the log. Fix whatever runs before it. The log is the only evidence of a past incident.

## Normalization Is the Same Failure in a Different Costume

A customer cannot log in with an account they created. You open the database and find two rows with the same email, and the two name values look identical on screen. Yet lookup by name returns one row, and delete removes one row.

A single syllable can be written two ways. A Hangul syllable can be stored precomposed as one code point, or as its initial and medial jamo as separate ones. A human sees the same letter. A computer sees different bytes.

```python
import unicodedata as ud

a = "\uac00" # one precomposed syllable
b = ud.normalize("NFD", a)

len(a), len(b) # 1 vs 2
a.encode() # 3 bytes
b.encode() # 6 bytes
```

Precomposed is three bytes, decomposed is six. When both forms coexist in a column, two people who typed the same name become two different records. Equality fails, a unique constraint sees two distinct values, and sorting separates them. A constraint does not save you, because both rows may already be stored differently.

This is the same family of failure as encoding with a different surface. Two values look identical and are not, and a human eye silently papers over the difference. But you cannot fix an encoding problem by normalizing harder. You fix it by canonicalizing in exactly one place.

```python
def canonical(text: str) -> str:
 return ud.normalize("NFC", text.strip())
```

Put that function in one spot, immediately before saving, and route validation, comparison, cache keys, and filenames through it. Forget normalization on the cache key alone and you get the worst pattern here: write the normalized value, then look it up unnormalized.

Now the connection back to substitution. Compatibility normalization folds compatibility characters along with composition marks, turning fullwidth letters into halfwidth ones and splitting ligatures into pairs. It looks helpful and that step throws information away. Rewriting what a user typed is an edit, not a normalization. Blanket removal of zero width characters is the same mistake. It is fine on identifier fields, but wrong on free text, because an emoji family stands on a zero width joiner. Strip that character and the picture falls apart. Broad cleanup rules turn the cleanup into a new defect.

## When the Units Disagree, Truncation Becomes Deletion

You put a twenty character limit on a bio field. A user types a sentence, hits save, and the value stops after the sixth character. The screen looks fine. Only the stored value is half a sentence.

Four things are being counted. The developer counts characters, the storage limit counts bytes, the screen counts grapheme clusters, and the model counts tokens. Nothing goes wrong while all four agree. The moment one disagrees, exactly one gets satisfied and the other three drift.

```python
s = "\U0001F468\u200D\U0001F469\u200D\U0001F467" # one emoji family
len(s) # 5 code points
len(s.encode()) # 18 bytes
```

None of those numbers is wrong. They answer different questions. In a Latin only product the gap stays harmless, and emoji widen it until it becomes a bug. Truncating at a code point boundary then makes it worse than merely ugly. Cut through the middle of a multi byte sequence and the leftover bytes cannot form any character, so decoding raises. The screen shows a box, but in code this is an exception.

```python
import regex

def truncate(text: str, max_bytes: int) -> str:
 out, used = [], 0
 for chunk in regex.findall(r"\X", text):
 size = len(chunk.encode("utf-8"))
 if used + size > max_bytes:
 break
 out.append(chunk)
 used += size
 return "".join(out)
```

Recording that a cut happened matters as much as making the cut. If you show a character counter, the counter and the limit must count the same unit. Count characters and enforce bytes, and the user feels lied to. Append an ellipsis afterwards and you blow past the limit, so subtract its bytes from the budget first.

The same discipline breaks more quietly in model calls. Cut the head of a system instruction and the instruction is wrong. Cut the middle of a conversation and the context is gone, yet the response still reads plausibly. If the output hits its budget, the sentence stops mid clause and a call expecting JSON fails to parse.

```python
resp = client.messages.create(max_tokens=1024, messages=msgs)
if resp.stop_reason == "max_tokens":
 log.warning("truncated output tokens=%d", resp.usage.output_tokens)
```

Without that check, a truncated response looks like a syntax error while the cause is a budget. A truncation you did not log is a quality regression nobody can reproduce.

## The Order to Investigate In

The most expensive mistake when an incident lands is starting without an order. Open the database, screenshot the screen, clear the cache. When none of the three changes anything, you finally start looking for a cause. Fixing the order turns a half day investigation into an hour.

First, draw the path. List every hop the input makes on its way to the log: browser, gateway, application, queue, database, log shipper. Write the encoding next to each hop. The blanks are what you are looking for, and they are almost always in code you never touched. The work is not exploring unknown territory, it is naming the blank.

Second, look at bytes rather than characters. A hex dump in the terminal, or a hex string in code. One look splits the problem in half. Bytes missing means find the writer. Bytes present means find the reader.

Third, collapse the declarations into one rule: decode once at the boundary, then use a single encoding inside. Adding conversion points does not remove a bug, it relocates it. Converging on one conversion point means the next bug can only come from that place.

Fourth, keep a set of hostile inputs in one file. These are values that look fine on screen and behave differently in code: the empty string, whitespace only, jamo decomposed input, an emoji family, a name with a zero width space, a name near 255 bytes, a value cut mid UTF-8 sequence, and a non standard Unicode space. Eight cases is enough. A list of a hundred will not get run.

Fifth, pick one thing to check today. Open a log file you can reach and find where its encoding is declared. If there is no declaration, that file is where the next incident will happen. The discipline is not built from hard knowledge. It is built from one decision: whether you will allow loss to be erased from the record.
