---
title: "2-Bit Vocabulary, 4-Bit Transformer: Two Mixed-Precision EmbeddingGemma 2 Text Towers"
seo_title: "EmbeddingGemma 2 Text Tower Hybrid Quantization: 119 MB and 129 MB Releases"
seo_description: "ThakiCloud released two EmbeddingGemma 2 text-tower checkpoints that keep the transformer at 4 bits and drop the vocabulary table to 2 bits. The 129 MB release showed no held-out regression against the 4-bit release at 85% of its size. The 119 MB release beat uniform 3-bit on all 8 cells at the same size, with a real loss against 4-bit."
excerpt: "Half of EmbeddingGemma 2's text-tower weights are the vocabulary table. We dropped that table to 2 bits, kept the transformer at 4 bits, and released two checkpoints for teams that want a smaller query encoder without re-indexing. The numbers and limits below are copied from the model cards."
date: 2026-12-13
last_modified_at: 2026-12-13
header:
  image: /assets/images/eg2-text-hybrid-vocab-2bit-fig-title-en.webp
  teaser: /assets/images/eg2-text-hybrid-vocab-2bit-fig-title-en.webp
tags:
  - embeddinggemma-2
  - quantization
  - mixed-precision
  - gptq
  - embeddings
  - retrieval
  - query-encoder
  - on-device
  - hugging-face
  - open-weight
categories:
  - owm
  - product
author_profile: true
toc: true
toc_label: "Contents"
permalink: /en/owm/eg2-text-hybrid-vocab-2bit/
canonical_url: "https://thakicloud.com/tech-blog/en/owm/eg2-text-hybrid-vocab-2bit/"
---

If you already run a search system, you know what re-indexing costs. Millions of documents have to be embedded again, and you have to check that retrieval quality holds while you do it. The side that turns queries into vectors, on a user's device or a small server, should be as light as possible. If you could keep the index and shrink only the query encoder, both problems go away at once.

For that job, ThakiCloud released two quantized text towers of [EmbeddingGemma 2](/tech-blog/en/owm/embeddinggemma-2-multimodal-embedding/) on Hugging Face. [`eg2-text-hybrid-129m`](https://huggingface.co/ThakiCloud/eg2-text-hybrid-129m) is 85% the size of our existing 4-bit release, and its held-out multilingual neighbor retention @10 is 0.850, indistinguishable from the 4-bit release's 0.849.

[`eg2-text-hybrid-119m`](https://huggingface.co/ThakiCloud/eg2-text-hybrid-119m) is smaller and gives up a measurable amount of quality to get there.

![EG2-Text-Hybrid 119M and 129M release](/assets/images/eg2-text-hybrid-vocab-2bit-fig-title-en.webp)
*EG2-Text-Hybrid 119M and 129M release*

Below: how each model splits its bits, what the model-card evaluations show and do not show, and how to choose between them. Every number in this post comes from the two model cards. "119M" and "129M" are weights-file sizes in megabytes, not parameter counts.

## Half of the text tower is the vocabulary, so we split the bits

EmbeddingGemma 2's text tower has two main parts: the transformer layers that read the sentence, and the token embedding table that maps each of its 262,144 tokens to a vector. According to the model cards, the vocabulary table holds about half of the text tower's weights.

Uniform 3-bit quantization spends the same bits on both parts. But most vocabulary rows are tokens that rarely show up in real queries. At a fixed budget, spending more on the computation that runs every time looks like the better deal. That is where both models start.

![Bit allocation of uniform 3-bit and the two hybrids](/assets/images/eg2-text-hybrid-vocab-2bit-fig-arch-en.webp)
*Uniform 3-bit spends the same bits on the transformer and the vocabulary. Both hybrids keep the transformer at 4 bits and drop the vocabulary to 2 bits; 129M restores 30% of rows to 4 bits.*

119M is the simplest allocation. Transformer linear layers are 4-bit GPTQ, and all 262,144 vocabulary rows are 2-bit RTN. GPTQ rounds weights while correcting error with a small calibration set; RTN (round-to-nearest) simply rounds each weight. The file is 119,152,312 bytes, at 3.51 effective bits per parameter.

129M adds one step. It takes the 30% of vocabulary rows that score highest on "token frequency × 2-bit reconstruction error" and restores them to 4 bits: the rows that are used often and break badly at 2 bits. The file is 129,532,796 bytes, at 3.82 effective bits. By share of quantized parameters, the transformer is 50.5%, the 2-bit vocabulary rows 34.6%, and the restored 4-bit rows 14.8%.

Token frequencies were counted on the FLORES-200 dev split (all 204 languages) plus an internal Korean corpus. The card states that no evaluation text was used, and that the selected rows were frozen before any held-out evaluation. Both models used a 256-sentence Korean calibration set for GPTQ, and no weights were trained or fine-tuned.

Mixed precision is not new, and the cards say so. What they claim is a specific allocation for this model, measured against uniform quantization at a matched byte budget.

## The index stays BF16; only the query side is quantized

Every number in both cards is asymmetric. The document index is built with the original BF16 model, and only the queries are embedded with the quantized model. That is exactly the setting these checkpoints are meant for.

```mermaid
flowchart TB
  D["Documents"] --> B["EmbeddingGemma 2 BF16"]
  B --> I["Existing index (not rebuilt)"]
  Q["User query"] --> H["EG2-Text-Hybrid text tower"]
  H --> V["768-dim query vector"]
  V --> S["Cosine search"]
  I --> S
  S --> R["Top-10 results"]
```

There are two metrics. Margin is the mean gap between a query's similarity to its correct document and its similarity to the hardest negative. Neighbor retention @10 is how many of the quantized query's top-10 BF16-corpus neighbors overlap with the BF16 query's own top-10, divided by 10. A value of 1.000 means the same results as the original.

![Multilingual neighbor retention @10 for three query encoders](/assets/images/eg2-text-hybrid-vocab-2bit-fig-io-en.webp)
*The same queries embedded by three query encoders and searched against a BF16 index: how much of the original top-10 comes back. Multilingual held-out result from the 129M card.*

The held-out set has three slices. Multilingual uses FLORES-200 devtest sentences as queries in 16 languages retrieving their English source. Code retrieves HumanEval docstrings and functions in both directions. Rare identifiers are templated queries built around tokenizer pieces stratified across the vocabulary. The cards say the held-out set was built and hashed before the configuration was chosen, and used once.

The decision rule was fixed in advance too. Each quantized arm was built 6 times and the median reported, and a difference counts only if it exceeds twice the larger build-to-build spread of the two arms. Quantization results move when you change only the calibration order or the group offset, so without such a rule you cannot tell a gain from noise.

## 129M is 23 MB smaller than 4-bit with no regression

The 129M card's held-out set has 9,792 multilingual queries (1,012-document pool), 164 code pairs in each direction, and 1,000 rare-identifier queries. Each cell below is margin / neighbor retention @10.

| Arm | Size | Multilingual | Code doc→fn | Code fn→doc | Rare identifiers |
|---|---|---|---|---|---|
| BF16 (upstream) | original | 0.1234 / 1.000 | 0.0884 / 1.000 | 0.0908 / 1.000 | 0.1226 / 1.000 |
| 4-bit RTN (`eg2-text-q4`) | 152.5 MB | 0.1154 / 0.849 | 0.0850 / 0.890 | 0.0871 / 0.888 | 0.1152 / 0.818 |
| **Hybrid-129M** | **129.5 MB** | **0.1147 / 0.850** | **0.0825 / 0.878** | **0.0877 / 0.885** | **0.1088 / 0.799** |
| Uniform 3-bit RTN | 118.7 MB | 0.0855 / 0.652 | 0.0683 / 0.780 | 0.0676 / 0.766 | 0.0876 / 0.631 |
| Same layout, random 30% of rows at 4-bit | 129.4 MB | 0.1005 / 0.750 | 0.0811 / 0.864 | 0.0825 / 0.862 | 0.0993 / 0.717 |

Against uniform 3-bit, which is 10 MB smaller, 129M is higher on all 8 cells and every difference exceeds twice the build spread. Against the 4-bit release, which is 23 MB larger, no cell regresses beyond twice the spread. Measured as a fraction of the 3-bit to 4-bit gap, the loss is at most 0.233, on rare-identifier margin. Multilingual, both code directions, and rare-identifier retention stay within 0.16.

![Multilingual neighbor retention @10 from the 129M card](/assets/images/eg2-text-hybrid-vocab-2bit-fig-bars129-en.webp)
*129M is indistinguishable from the 4-bit release (0.849) and well above restoring a random 30% of rows at the same size (0.750).*

Which rows you restore matters. Restoring a random 30% of rows at the same size gives multilingual retention of 0.750. Rows chosen by frequency and reconstruction error give 0.850. Same bytes, very different results depending on where they go.

On the internal Korean retrieval set used during development (n = 100), 129M measured 0.1731 / 0.946 and the 4-bit release 0.1723 / 0.940. That set was seen during development, so the card does not treat it as held-out evidence.

## 129M can query a frozen BF16 multimodal index

EmbeddingGemma 2 puts images, video, and audio in the same space as text. So the 129M card measured one more thing: with an image, video, or audio index built by the upstream BF16 model and frozen, does search still work when only the text query encoder is swapped for 129M?

The answer is mixed. Neighbor retention @10 was indistinguishable from the 4-bit query encoder in all four lanes. On both image lanes, though, margin dropped for real. Korean and English image retrieval (1,008 queries) showed a margin difference of -0.0007, 1.55 times the floor. Image retrieval in 15 languages (600 queries) showed -0.0025, 4.45 times the floor. In both cases the paired bootstrap 95% confidence interval excludes zero, so both are recorded as regressions.

Video (1,000 queries) and audio events (36 queries) were not distinguishable. The card asks readers to treat "no regression" on audio, with only 36 queries, as insufficient power rather than evidence of equality. It attributes the weak multilingual image result to the row-selection corpus being FLORES rather than image captions.

## Pick 119M only if the file must be under 120 MB

The 119M card opens with a warning. If 119 MB is not a hard constraint, use 129M (10 MB larger) or the 4-bit release (33 MB larger). This checkpoint exists for the case where the file has to fit under 120 MB.

119M was evaluated on a separate held-out set: 3,520 multilingual queries, 489 code pairs in each direction, and 511 rare-identifier queries. Against uniform 3-bit at the same size it is higher on all 8 cells, 6 of them beyond twice the build spread. No cell regresses.

![Multilingual neighbor retention @10 from the 119M card](/assets/images/eg2-text-hybrid-vocab-2bit-fig-bars119-en.webp)
*119M beats uniform 3-bit at the same size (0.652), but the gap to the 4-bit release (0.848) is real. Different held-out set from the 129M chart.*

The loss against 4-bit is real, not borderline. Multilingual retention is 0.707 against 0.848. As a fraction of the 3-bit to 4-bit gap, it gives up 0.31 on code and 0.73 on multilingual and rare identifiers. Most of the 4-bit advantage on multilingual retrieval is gone.

The GPTQ transformer helps only a little. The same allocation with an RTN transformer is slightly behind on 7 of 8 cells, but no cell clears twice the spread, so the card calls it directional. On the internal Korean set (n = 100), 119M measured 0.1391 / 0.878 and the 4-bit release 0.1723 / 0.940; again, not held-out evidence.

The two cards' tables come from different held-out sets and cannot be compared cell by cell. What they share is that each was measured against the same 4-bit arm inside its own job.

## The file-size constraint decides which one to use

| Situation | Use | Why |
|---|---|---|
| Size is loose, quality first | `eg2-text-q4` (152.5 MB) | The 4-bit reference release |
| Smaller than 4-bit, quality nearly unchanged | `eg2-text-hybrid-129m` | No held-out regression; BF16 multimodal index compatibility measured |
| File must be under 120 MB | `eg2-text-hybrid-119m` | Above same-size 3-bit, but a clear loss against 4-bit |

Neither model loads with `AutoModel.from_pretrained` alone. The bundled `eg2_quant.py` unpacks the codes and builds a standard EmbeddingGemma 2 text model.

```python
import sys
from huggingface_hub import snapshot_download

path = snapshot_download("ThakiCloud/eg2-text-hybrid-129m")
sys.path.insert(0, path)
from eg2_quant import load_quantized_text_model, QUERY_PREFIX, DOC_PREFIX

model, processor = load_quantized_text_model(path)
```

Use `"task: search result | query: "` for queries and `"title: none | text: "` for documents, then mean pooling and L2 normalization. If you truncate dimensions Matryoshka-style, re-normalize afterwards. According to the cards, reloaded weights match the in-memory quantized model bit for bit. The 129M loader checks that every vocabulary row is claimed exactly once and fails loudly otherwise.

## In Metis and Paxis, this fits the query-encoder slot

ThakiCloud's Metis serves models in customer environments, and Paxis runs work on top of it by retrieving documents and skills. Both build a large index once and use it for a long time, so the option to lighten only the query side without re-indexing matters. In on-premises or air-gapped sites where GPUs are scarce, the size of the query encoder can decide whether a deployment is possible at all.

These checkpoints have not been serving-validated yet. No inference endpoint has been run on them, and there are no latency, memory, or device numbers. Measure in your own environment before putting them into a product. Read this release as a measured answer to where the bits should go at a fixed byte budget.

## Five things to know before using them

First, these are not 3-bit models. They mix 2 and 4 bits, at about 3.51 effective bits for 119M and about 3.8 for 129M. Do not line them up against "Q3" checkpoints by name.

Second, the multilingual results may be optimistic. 129M selected rows using FLORES-200 dev, which comes from the same distribution as the test sentences, although the sentences differ. Languages or domains far from FLORES may recover less. GPTQ calibration also used Korean text only.

Third, rare identifiers are the weakest case. Tokens absent from the frequency corpus can be selected only through the reconstruction-error term. The code sets are small: 164 pairs for 129M and 489 for 119M.

Fourth, the results are not independently reproducible. The evaluation data and harness are internal and not released. Cross-modal compatibility was not measured for 119M.

Fifth, they are text only. The vision and audio towers are not in the files.

Both models are released under the Apache License 2.0, inherited from the base model, with a copy included as `LICENSE`. Base model © Google DeepMind. These are independently quantized derivatives and are not endorsed by Google. Modifications to the base model: transformer linear layers quantized with 4-bit GPTQ, the token embedding table quantized to 2-bit RTN (with 30% of rows kept at 4-bit RTN for 129M), and the vision and audio towers removed. No weights were trained or fine-tuned.

## Closing

In EmbeddingGemma 2's text tower, the vocabulary table is half the weights, yet most of its rows rarely appear in queries. Giving the transformer 4 bits, the vocabulary 2 bits, and restoring only the rows that matter beat uniform 3-bit at the same bytes. 129M is 23 MB smaller than the 4-bit release with no held-out regression; 119M trades a clear amount of quality to fit a 120 MB limit.

If you already serve a BF16 EmbeddingGemma 2 index, the first experiment is simple. Swap only the query encoder for 129M and check how much the top-10 results overlap on a few hundred of your common queries.

Both models and the loader are on Hugging Face at [`eg2-text-hybrid-129m`](https://huggingface.co/ThakiCloud/eg2-text-hybrid-129m) and [`eg2-text-hybrid-119m`](https://huggingface.co/ThakiCloud/eg2-text-hybrid-119m). Other lightweight models in the EmbeddingGemma 2 line are covered in the [usage guide](/tech-blog/en/tutorials/eg2-edge-usage-guide/).
