---
title: "Extracting Strings Is Not Internationalization"
excerpt: "If you filled in every translation file and the English build still looks wrong, the problem is probably not the translation but the locale judgments still living in your code. This post sorts those judgments by type, argues where each one belongs instead, and covers the checks that prove the move actually happened."
seo_title: "Internationalization Is Not String Extraction: Moving Locale Judgment Out of Code"
seo_description: "Translation files alone do not internationalize a product. Move hardcoded plurals, string assembly, text direction, sort order, and time zones into data, then verify it in CI."
date: 2026-12-23
last_modified_at: 2026-12-23
author_profile: true
toc: true
toc_label: "Contents"
toc_icon: "book"
tags:
  - internationalization
  - localization
  - message-format
  - plural-rules
  - rtl-layout
  - collation
  - pseudo-locale
  - continuous-integration
categories:
  - dev
canonical_url: "https://thakicloud.com/tech-blog/en/dev/the-i18n-discipline/"
ebook: /assets/ebooks/the-i18n-discipline.pdf
ebook_title: "The i18n Discipline"
ebook_pages: 38
---

This post is for engineers and solo developers who shipped a product in one language and now need to open it to German, French, or Arabic. What you get is one claim: building the translation files and internationalizing the product are two different jobs, and a team that finishes only the first still ships a broken screen on the day the second language opens.

Conclusion first. Cutting strings out of the code and dropping them into a locales folder is the start of internationalization, not the end. Internationalization means pulling judgments about locale out of your code, and extraction tooling cannot do that part for you. A tool scans for string literals. It does not scan for the branch that counts plural forms, the property that says which side a margin belongs to, or the index that sorts by byte order.

This post sorts those judgments by type, argues where each belongs instead, and covers the checks that prove one is actually gone without a human reading every screen. If you plan to stay monolingual, the last section is enough. If you are preparing a second language, everything below gets more expensive the longer you postpone it.

## Judgments live in code in more shapes than strings

A signup screen written in Korean only was opened in English, and the button said `signup.confirm.button`. The translation file was not empty. The sentence had been living inside the code as a literal, so it was never a candidate for extraction. Two other buttons on the same screen rendered correctly. The difference was that one went through the translation function and the other had its text typed directly into a loading branch.

That is not an accident. An extraction tool scans string literals, and what code does is much wider. Where does this sentence appear, in what order is this list sorted, which side of a card does this padding go on. All of those are answered in code, none of them is a string, and none shows up in a scan.

So the team finishes the extraction project and says that it is internationalized. Then someone opens the English build and the plurals are wrong, the list order is strange, and a button label is clipped. The translation is not at fault. A judgment that was never a translation target is still sitting on the screen. Moving the strings was not a treatment; the condition simply moved with them.

| Judgment left in code | Example | Where it belongs | Breaks in |
| --- | --- | --- | --- |
| Plural form | `count === 1` | Message format | Arabic at 11 |
| Sentence assembly | Name plus particle concatenated | Named placeholder | German, Turkish |
| Text direction | `margin-left` | Logical property | Arabic, Hebrew |
| Word order | Byte-order `ORDER BY` | Locale collation | Hungarian |
| Time zone | `KST` | IANA identifier | DST transition day |
| Money | Float storage | Integer minor units | Yen, three-decimal currencies |
| Tax display | Code constant | Per-country policy table | Any law change |

There is one way to read that table. Every row on the left works perfectly in a monolingual product, which is why these judgments look like features rather than bugs. The failure arrives all at once on the day a second language ships, by which point the work is spread across thirty screens and six email templates.

## A monolingual product never throws an error

Why does nobody catch these at design time? The answer is in the failure mode. What these judgments produce is not an exception but a screen that looks subtly wrong.

Take the plural branch. Writing `count === 1` on a Korean screen is not wrong, because Korean effectively has one plural form. That code never errors for a Korean user, the tests pass, and nothing reaches the log. Code that never errors is what accumulates into a habit rather than a rule.

Well-designed code is the opposite. It complains early. The moment you declare that every sentence must pass through a translation function, an untranslated key breaks the build. That breakage is unpleasant and valuable at once, because it stops a postponed judgment from quietly staying where it is.

The distinction between internationalization and localization comes from the same place. Internationalization is the structural work of removing locale from code. Localization is the content work of filling the hole you left with sentences. The first is finished by reading code; the second only by opening a screen.

Miss that distinction and you get a specific illusion. If code never lifts the sentence out, the translation file connects to nothing. If the code is clean but the folder is empty, the screen prints key names.

That is why front-loading the cost is correct. Catching a problem before it fails and excavating it afterwards differ by a multiple. The second route means reopening every screen and rewriting sentences into function calls one at a time.

## Plurals: `count === 1` answers one cell of a six-row table

The most common place a judgment stays in code is the shape of a sentence. Say a cart screen has this.

```js
const label = count === 1 ? 'Added to cart' : `${count} items added`;
```

Nothing is wrong in English. Yet move that branch into a translation file unchanged and it is wrong in French, Russian, and Arabic too. CLDR, the standard for internationalization data, maintains a table of how many plural forms each language uses. The categories are `zero`, `one`, `two`, `few`, `many`, and `other`. English uses `one` and `other` only. French treats 0 as `one` and so has three, Russian goes up to four, Arabic fills all six, and Korean and Japanese use `other` alone.

`count === 1` is code that answers exactly one cell of that table. An Arabic user gets the wrong form for 11 and a different wrong form for 3. The strange failure you notice on large numbers comes from here. The fix is delegation: hand the whole plural to a message format and the table gets read by data instead of by code.

```json
{
 "cart.items.added": "{count, plural, =0 {Your cart is empty} one {1 item in your cart} other {# items in your cart}}",
 "cart.items.added.de": "{count, plural, =0 {Ihr Warenkorb ist leer} one {1 Artikel im Warenkorb} other {# Artikel im Warenkorb}}"
}
```

A branch matching a value exactly, like `=0`, applies before any category check, so you can give zero its own sentence. Category selection happens at runtime against that locale's rules, so adding a language does not touch the code.

Gender works the same way. In languages where nouns carry gender, a phrase like "the user who saved it" splits in two. Passing gender as a template variable works, but it forces you to store and forward a gender value. Restructuring the sentence so the user is not the subject is usually better: "the user saved the document" becomes "the document was saved," which removes the gender and a personal data field at once.

```js
// Bad: word order and particle choice are hardcoded
const msg = `Welcome, ${name}. You just shared ${item}.`;

// Better: the whole sentence is one key, and only the values are interpolated
const msg = t('share.welcome', { name, item });
```

In German, Turkish, or Finnish, where a noun's form changes with its role in the sentence, concatenation cannot work. Korean itself picks particles by final consonant. Assembling a sentence from fragments takes away the translator's ability to reorder it. Name your variables too: write `{recipientName}` and `{dueDate}` rather than `{0}` and `{1}`, because the name is the documentation and the check follows the name when you rename it.

## Direction and order: judgments that cannot be extracted

From here on, extraction is not just incomplete but impossible. These items cannot go into a file.

Start with CSS. `margin-left` stays on the left when the writing direction flips; `margin-inline-start` lands the padding on the correct side. Ban physical properties for anything with a defined left and right, allow only logical properties, and this class of bug nearly disappears.

Understanding Arabic and Hebrew support as mirroring the layout fails most of the time. What has to flip is not the direction of the glyphs but the rule for interpreting a run whose direction is undefined. Digits, punctuation, and Latin letters run left to right, so when they mix into an Arabic sentence you get an undefined span. That is where parentheses and percent signs appear backwards. The fix is isolation: `<bdi>` in HTML and `unicode-bidi: isolate` in CSS. Isolate anything derived from user input, or one username drags the whole sentence after it.

Sorting is the same problem at another layer. Put strings in a database, run `ORDER BY`, and you generally get byte order.

```js
const names = ['zsolt', 'anna', 'zoli', 'aron'];
[...names].sort(); // code point order
[...names].sort(new Intl.Collator('hu').compare); // Hungarian dictionary order
```

In UTF-8, byte order equals code point order, and code point order is close to nothing like Latin dictionary order. Hungarian reorders accented words and case together, and code point order detects none of it. The harder problem is that you cannot fix it on the screen. A collator can correct the displayed list, but the index cannot, and re-sorting means discarding the index and reading everything again. Decide the storage collation before the screen. Search splits on normalization.

```python
import unicodedata

def search_key(text: str) -> str:
 decomposed = unicodedata.normalize('NFKD', text)
 stripped = ''.join(c for c in decomposed if not unicodedata.combining(c))
 return stripped.casefold()
```

Those three lines strip accents and erase case, and they mark the point where the word the user saw becomes the word the index holds. Skip this and results come back empty, which is a churn problem rather than a quality one.

## Where you cannot remove the judgment, record the decision

The argument above has a limit. You cannot move every judgment into data. In some places the answer is not removal but a recorded decision.

Tone is one. Some languages distinguish formal and informal second-person pronouns; others require you to decide whether to attach an honorific to the name you are addressing. Hand a translator the words "friendly and concise" and you get a different result per locale. The fix is to write the tone as one sentence, something like "polite but not stiff, written register." That line goes into the brief for every locale identically. Keep a banned list alongside it: exaggerations, slang, and where emoji are allowed.

Time zones belong to the same family. Use IANA identifiers rather than abbreviations. `Asia/Seoul` is right and `KST` is not. Abbreviations get shared across regions and their definitions have changed historically. With an identifier you can recompute a past timestamp under the rules that applied at that time. Add the rule that storage and arithmetic are always UTC and only display is converted, and the judgment lives in data rather than code.

Law works the same way. Must the price shown to a consumer include tax? Must the currency code appear next to it? When must an auto-renewing charge be disclosed? None of these are constants; they are policy. Move them into a per-country table and a legal change becomes a data change, and the questions for a new country appear as a list, so an omitted item is visible.

An undecided state is the worst one. Do statistics buckets cut at UTC midnight or local midnight? Is a day with a DST transition 23 hours or 25? Do you round for display and for billing with the same function? None of this is technically hard. It is just that if it is not written down, nobody remembers deciding it, and it surfaces on the billing screen months later.

That is why naming things matters. Splitting display rounding from payment rounding into two functions reduces the chance someone reuses the wrong one later. Store money as an integer in the smallest currency unit and never in a float, and the bug where 1234.56 in a yen account renders as 1235 disappears. Letting a function name state its intent is the same work as pulling a judgment out of code.

## Prove the judgment is gone, in code

One question is left. How do you know the judgment is out of the code? Checks done by eye get skipped, so the answer has to be automated.

First, check that no source-language literal remains.

```bash
# fail the build if any source file still contains a hardcoded UI string
grep -rnE --include='*.ts' --include='*.tsx' '"[^"]*[A-Za-z]{4,}[^"]*"' src/ \
 | grep -vE 'locales/|__tests__|\.test\.' \
 && { echo "hardcoded UI strings found"; exit 1; }
exit 0
```

`console.log`, test fixtures, and comments are false positives, so exclude them by pattern. One check in the workflow stops someone typing a screen sentence directly next sprint. Frame it to the team as the easy path rather than a trap. The next three look at the translation files: key coverage, untranslated ratio, placeholder parity.

```python
import json, re, pathlib

base = json.loads(pathlib.Path('locales/en.json').read_text())
ph = lambda s: sorted(re.findall(r'\{(\w+)\}', s))

for loc in pathlib.Path('locales').glob('*.json'):
 other = json.loads(loc.read_text())
 missing = base.keys() - other.keys()
 extra = other.keys() - base.keys()
 drift = {k for k in base.keys() & other.keys() if ph(base[k]) != ph(other[k])}
 if missing or extra or drift:
 raise SystemExit(f'{loc.name}: missing {sorted(missing)} extra {sorted(extra)} vars {sorted(drift)}')
```

That script catches three things: a key went missing, a key appeared that is not in the source, or a variable name drifted. The third is the most frequent, because you renamed a variable and the translation file is still holding the old one. Untranslated ratio only means something as a number, so decide in advance how far it can fall before a release is held.

The fifth check is width. And if you can inspect the layout before the translation arrives, that inspection is the cheapest device you have. The method is the pseudo-locale: swap the source text for something deliberately long and odd, and see whether the screen copes.

```python
def pseudo_locale(text: str, width: float = 1.4) -> str:
 lookalike = {'a': '@', 'e': '3', 'i': '1', 'o': '0', 's': '$'}
 mapped = ''.join(lookalike.get(c, c) for c in text)
 pad = int(len(mapped) * (width - 1))
 return mapped + ' ' + 'x' * pad
```

Drop that into the resource loader and you can inspect the whole UI without a single translated file. A pseudo-locale catches clipped sentences, concatenated sentences, hardcoded character-count checks, characters the font cannot cover, and layouts that do not flip. A 30 to 40 percent expansion is the usual target, though that figure is an [estimate]; tune it to your own slack. It cannot catch translation quality or anything culturally off.

## The day you open a second language is the day you get audited

To sum up. The cost of internationalization is not proportional to the number of languages. The cost of adding one more is proportional to how many judgments you already removed from the code.

If you removed them, what remains is finite. Copy the key set into a new file, check how many plural forms that language has, render numbers and dates and currency, check the font's character coverage, check that the sort collation does not fight the existing index, and run the pseudo-locale test. You do not reopen code.

The list for the other case is long. Reopen every screen, walk the loading and error branches and the seeded default data to find sentences and turn each into a function call, move plural branches into message format, collapse concatenated sentences into single keys, convert physical properties to logical ones, and rebuild the index. Translating on top of all that is an additional cost, not an alternative.

That is why the same product differs by a multiple between the two routes. The difference is not technical difficulty but timing. One path adds a language; the other re-does screens.

To be honest about the other case: if you intend to stay monolingual, most of this post can be skipped. But write the decision down, because leaving it undecided is the most expensive option. When a second language becomes necessary, that decision should already have been reversed, and reversing it costs about what everything in this post costs.

And if you attach a model that handles multilingual input and output, the same logic adds one more case. Putting "answer in English" in a prompt is also a locale judgment hardcoded in code. When it is violated the pattern is fixed: short answers come back in the source language, long answers switch midway, and comments inside code blocks stay in English. Make the user's setting the primary data and detection the fallback, retry once on a mismatch, and check only the sentence that reaches the screen.
