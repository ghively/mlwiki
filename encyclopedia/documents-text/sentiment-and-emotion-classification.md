# Sentiment and emotion classification

*Family: [Documents & text](README.md) · 19 entries · maturity: mature · researched 2026-12-02*

Labels text as positive, negative or neutral, or as one or more emotions such as joy, anger or sadness.

**Uses:** Review and support-ticket triage; Social-media and brand monitoring; Financial-news tagging; Chat and call-centre escalation signals; Mood tagging in journaling or companion apps

## State of play

A swept category: the practical answer has barely moved for years. Fine-tuned encoders in the 60-300M range (the Cardiff NLP Twitter-RoBERTa family, DistilBERT multilingual students, SamLowe's GoEmotions RoBERTa, j-hartmann's emotion DistilRoBERTa) are what people download, and they run on CPU. Domain models (FinBERT for finance) matter because sentiment is domain-dependent. Lexicon tools (VADER, TextBlob) survive for quick social-media scoring. Newer entries are LLM-flavoured: Microsoft's 7B Sentiment-Analysis-7B and small-LLM prompting, which commentary suggests is a sweet spot at mid sizes but still behind fine-tuned encoders on narrow tasks. Open problems are emotion taxonomy disagreement (GoEmotions has 28 labels with several near-zero on rare ones), sarcasm, domain shift, calibration of confidence, and licences: several popular models are non-commercial. Single-language models (German, Russian, Spanish, Bangla and others) account for much of real download volume, so check for a native-language model before reaching for a multilingual one.

## What's still missing

No modern, permissively licensed, multilingual emotion classifier with good rare-class behaviour; most emotion models still derive from GoEmotions or Twitter emotion data.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [bert-base-multilingual-uncased-sentiment](#bert-base-multilingual-uncased-sentiment) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [distilbert-base-multilingual-cased-sentiments-student](#distilbert-base-multilingual-cased-sentiments-student) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [emotion-english-distilroberta-base](#emotion-english-distilroberta-base) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | not declared on the card | maintained |
| [Financial sentiment alternatives (FinTwitBERT, DistilRoBERTa financial-news)](#financial-sentiment-alternatives-fintwitbert-distilroberta-financial-news) | neural-model | 0.25 GB | ≤16 GB | cpu, nvidia | MIT (FinTwitBERT), Apache-2.0 (DistilRoBERTa) | maintained |
| [FinBERT](#finbert) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [german-sentiment-bert](#german-sentiment-bert) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [pysentimiento models (robertuito, bertweet-base-sentiment-analysis)](#pysentimiento-models-robertuito-bertweet-base-sentiment-analysis) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | not declared on the cards | maintained |
| [roberta-base-go_emotions (and ONNX int8)](#roberta-base-go_emotions-and-onnx-int8) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | MIT | maintained |
| [Sentiment-Analysis-7B](#sentiment-analysis-7b) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [sentiment-roberta-large-english (SiEBERT)](#sentiment-roberta-large-english-siebert) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | not declared on the card | maintained |
| [SetFit ABSA (aspect-based sentiment)](#setfit-absa-aspect-based-sentiment) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [tabularisai multilingual-sentiment-analysis](#tabularisai-multilingual-sentiment-analysis) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (non-commercial) | maintained |
| [TextBlob](#textblob) | library | 50 MB | ≤16 GB | cpu | MIT | maintained |
| [Tiny English emotion classifiers (distilbert-base-uncased-emotion, tinybert-emotion-balanced)](#tiny-english-emotion-classifiers-distilbert-base-uncased-emotion-tinybert-emotion-balanced) | neural-model | 0.1 GB | ≤16 GB | cpu, browser, phone | Apache-2.0 | maintained |
| [twitter-roberta-base-sentiment-latest](#twitter-roberta-base-sentiment-latest) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | CC-BY-4.0 (per Hub metadata) | maintained |
| [twitter-xlm-roberta-base-sentiment (multilingual)](#twitter-xlm-roberta-base-sentiment-multilingual) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | not declared on the card | maintained |
| [ultrabert-380M-go-emotions](#ultrabert-380m-go-emotions) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [VADER](#vader) | classical-method | <1 MB | ≤16 GB | cpu, mcu, phone, browser | MIT | maintained |
| [rubert-tiny-sentiment-balanced](#rubert-tiny-sentiment-balanced) | neural-model | 0.1 GB | ≤16 GB | cpu, phone | not stated on the card | stale |

## Entries

### bert-base-multilingual-uncased-sentiment

**neural-model** · by nlptown · 167M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · maintained

- **What it does:** Predicts 1 to 5 stars for product reviews in six languages.
- **Good at:** Star-rating style output for reviews.
- **Weak at:** Tuned to product reviews; adjacent star ratings are easily confused.
- **Research note (no link, unverified):** A perennial pick for review scoring.
- **Links:** [Hugging Face](https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment)
- **Popularity:** 502 Hugging Face likes · 487,783 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a bert-base-multilingual-uncased model finetuned for sentiment analysis on product reviews in six languages: English, Dutch, German, French, Spanish, and Italian.” [source](https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment)

### distilbert-base-multilingual-cased-sentiments-student

**neural-model** · by lxyuan · 135M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2023-05 · maintained

- **What it does:** A multilingual DistilBERT distilled from a zero-shot teacher on multilingual sentiment data, with an ONNX build.
- **Good at:** Small, Apache-licensed, multilingual three-way sentiment.
- **Weak at:** Student of a noisy teacher, so label quality is bounded by the teacher.
- **Research note (no link, unverified):** Over a million monthly downloads suggest it is a common pick when a permissive multilingual model is needed.
- **Links:** [Hugging Face](https://huggingface.co/lxyuan/distilbert-base-multilingual-cased-sentiments-student)
- **Popularity:** 317 Hugging Face likes · 1,042,165 recent downloads · licence on record: apache-2.0

### emotion-english-distilroberta-base

**neural-model** · by Jochen Hartmann · 82M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not declared on the card · released 2022 · maintained

- **What it does:** Ekman's six emotions plus neutral from DistilRoBERTa trained on several emotion datasets; very widely used for quick emotion tagging.
- **Good at:** Small and fast; seven classes are easy to explain.
- **Weak at:** Single-label; known to misfire on some inputs.
- **What people say:** A Hub user showed the model scoring near-certain 'surprise' for 'I feel lonely and hopeless. Nothing seems to bring me joy', a reminder to test on your own text; the discussion tab is also flooded with automated safetensors pull requests.
- **Links:** [Hugging Face](https://huggingface.co/j-hartmann/emotion-english-distilroberta-base)
- **Discussion:** [1](https://huggingface.co/j-hartmann/emotion-english-distilroberta-base/discussions/3011)
- **Popularity:** 507 Hugging Face likes · 353,211 recent downloads
- **When to use it, from the project's page** (picked by a model, not rewritten): “With this model, you can classify emotions in English text data.” [source](https://huggingface.co/j-hartmann/emotion-english-distilroberta-base)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48801992)

### Financial sentiment alternatives (FinTwitBERT, DistilRoBERTa financial-news)

**neural-model** · by StephanAkkerman, mrm8488 · 82M-110M params · needs about 0.25 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (FinTwitBERT), Apache-2.0 (DistilRoBERTa) · released 2022-2023 · maintained

- **What it does:** Permissively licensed finance sentiment models, one tuned for finance tweets and one for news headlines.
- **Good at:** Commercial-friendly alternatives to the non-commercial FinBERT.
- **Weak at:** Small public training sets.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis)
- **Popularity:** 480 Hugging Face likes · 84,699 recent downloads · licence on record: apache-2.0

### FinBERT

**neural-model** · by Prosus AI · 109M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2019 (Hub repo 2022-03) · maintained

- **What it does:** BERT further pre-trained on financial text and fine-tuned on Financial PhraseBank for positive, negative and neutral sentiment of financial statements and news.
- **Good at:** Financial news and reports, where general models misread words like 'liability' or 'volatile'.
- **Weak at:** Non-commercial licence; provided as-is with no updates; English only.
- **What people say:** A mainstay of finance NLP tutorials; the card itself disclaims support and flags licence responsibility.
- **Links:** [Hugging Face](https://huggingface.co/ProsusAI/finbert)
- **Discussion:** [1](https://arxiv.org/pdf/2605.09469)
- **Popularity:** 1,295 Hugging Face likes · 3,328,524 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FinBERT is a pre-trained NLP model to analyze sentiment of financial text.” “It is built by further training the BERT language model in the finance domain, using a large financial corpus and thereby fine-tuning it for financial sentiment classification.” [source](https://huggingface.co/ProsusAI/finbert)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47196059) · [2](https://news.ycombinator.com/item?id=44151487)

### german-sentiment-bert

**neural-model** · by oliverguhr · 109M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2022 · maintained

- **What it does:** A German BERT three-way sentiment classifier, one of the most downloaded single-language sentiment models on the Hub, with ONNX and safetensors builds.
- **Good at:** Dependable German sentiment on a CPU; companion pip package.
- **Weak at:** German only; three coarse classes; trained on specific review and social data so domain shift hurts.
- **Research note (no link, unverified):** Hub shows about 13M downloads and 75 likes, indicating heavy use inside pipelines.
- **Links:** [Hugging Face](https://huggingface.co/oliverguhr/german-sentiment-bert)
- **Popularity:** 75 Hugging Face likes · 345,141 recent downloads · licence on record: mit

### pysentimiento models (robertuito, bertweet-base-sentiment-analysis)

**neural-model** · by pysentimiento / finiteautomata · 109M-125M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: not declared on the cards · released 2021-2022 · maintained

- **What it does:** Sentiment (and emotion) models for Spanish tweets (RoBERTuito), English tweets (BERTweet) and other languages, bundled in the pysentimiento toolkit.
- **Good at:** Spanish and Latin-American social text.
- **Weak at:** Undeclared licences; older training.
- **Research note (no link, unverified):** Standard in Spanish-language sentiment work.
- **Links:** [Hugging Face](https://huggingface.co/pysentimiento/robertuito-sentiment-analysis)
- **Popularity:** 112 Hugging Face likes · 488,484 recent downloads

### roberta-base-go_emotions (and ONNX int8)

**neural-model** · by Sam Lowe · 125M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2022-09 · maintained

- **What it does:** RoBERTa fine-tuned on Google's GoEmotions Reddit comments to output 28 independent emotion probabilities per text; a quantised ONNX build cuts file size by about three quarters.
- **Good at:** Fine-grained, multi-label emotion tagging with a permissive licence.
- **Weak at:** Rare emotions (grief, relief, pride) barely work at the default 0.5 threshold; per-label thresholds help; dataset labels are noisy.
- **What people say:** The author documents label-by-label limits and recommends tuning thresholds per label; Hub threads are about fine-tuning and DOI requests.
- **Links:** [Hugging Face](https://huggingface.co/SamLowe/roberta-base-go_emotions) · [Paper](https://ai.googleblog.com/2021/10/goemotions-dataset-for-fine-grained.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=29029297)
- **Popularity:** 704 Hugging Face likes · 243,194 recent downloads · licence on record: mit

### Sentiment-Analysis-7B

**neural-model** · by Microsoft · 7.2B (Mistral-7B-Instruct-v0.2 fine-tune) params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-10 · active

- **What it does:** A prompted LLM that labels a user message as negative, neutral or positive towards a defined target (a service, product or agent) and can add a short explanation; quantised builds exist for llama.cpp, Ollama and LM Studio.
- **Good at:** Target-directed sentiment with explanations; label-only mode with max_new_tokens=3.
- **Weak at:** Trained on only about 300 internal examples; needs the card's system prompt defining the target; English only; far heavier than encoder classifiers.
- **Research note (no link, unverified):** The card is frank that generalisation is unverified.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Sentiment-Analysis-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Mistral-7B-Instruct-v0.2](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2)
- **Popularity:** 37 Hugging Face likes · 2,339 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Sentiment-Analysis-7B is a 7B-parameter autoregressive language model fine-tuned for sentiment classification of user messages directed at a service, product, or agent (the "Target").” [source](https://huggingface.co/microsoft/Sentiment-Analysis-7B)

### sentiment-roberta-large-english (SiEBERT)

**neural-model** · by siebert (Hartmann et al.) · RoBERTa-large (about 0.35B, not stated on card) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: not declared on the card · released 2022 · maintained

- **What it does:** Binary positive/negative English sentiment trained across 15 datasets to generalise between text types.
- **Good at:** General English across reviews and tweets.
- **Weak at:** Binary only; largest model in this list; undeclared licence.
- **Research note (no link, unverified):** Used as a robust general baseline; the card reports leaving out a dataset lowers accuracy a few points, which is the authors' own generalisation caveat.
- **Links:** [Hugging Face](https://huggingface.co/siebert/sentiment-roberta-large-english)
- **Popularity:** 162 Hugging Face likes · 22,474 recent downloads
- **When to use it, from the project's page** (picked by a model, not rewritten): “It enables reliable binary sentiment analysis for various types of English-language text.” [source](https://huggingface.co/siebert/sentiment-roberta-large-english)

### SetFit ABSA (aspect-based sentiment)

**neural-model** · by Hugging Face (Tom Aarsen) · 33M (bge-small based pairs) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-12 · maintained

- **What it does:** Few-shot aspect extraction plus per-aspect polarity using SetFit, with example restaurant models.
- **Good at:** Aspect-level sentiment from a few examples.
- **Weak at:** Needs a labelled seed set; example models are domain-specific.
- **Research note (no link, unverified):** A pointer for anyone who needs aspect-level rather than document-level sentiment.
- **Links:** [Hugging Face](https://huggingface.co/tomaarsen/setfit-absa-bge-small-en-v1.5-restaurants-polarity) · [Repo](https://github.com/huggingface/setfit)
- **Family** (as declared on Hugging Face): fine-tuned from [bge-small-en-v1.5](../ecosystems-hubs-catalogs/hugging-face-hub.md#bge-small-en-v15)
- **Popularity:** 2,874 GitHub stars · 715 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/setfit/pull/265)

### tabularisai multilingual-sentiment-analysis

**neural-model** · by tabularis.ai · 135M (DistilBERT multilingual) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-12 · maintained

- **What it does:** Five-class sentiment (very negative to very positive) across 23 languages, trained on synthetic LLM-generated data.
- **Good at:** Fine-grained five-class output in many languages.
- **Weak at:** Non-commercial licence; synthetic training data; one Hub user reported correct labels but low confidence scores.
- **What people say:** Popular on the Hub; a user thread notes low confidence despite correct labels, and the card tells users to validate on real data.
- **Links:** [Hugging Face](https://huggingface.co/tabularisai/multilingual-sentiment-analysis)
- **Family** (as declared on Hugging Face): fine-tuned from [distilbert/distilbert-base-multilingual-cased](https://huggingface.co/distilbert/distilbert-base-multilingual-cased)
- **Discussion:** [1](https://huggingface.co/tabularisai/multilingual-sentiment-analysis/discussions/7)
- **Popularity:** 399 Hugging Face likes · 48,147 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It’s built on the ModernBERT architecture and trained on a mix of real and synthetic data, with LLM-based label correction applied to public datasets to fix human annotation errors.” “This model is a fine-tuned version of distilbert/distilbert-base-multilingual-cased for multilingual sentiment analysis.” [source](https://huggingface.co/tabularisai/multilingual-sentiment-analysis)

### TextBlob

**library** · by Steven Loria · n/a (pattern lexicon / Naive Bayes) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2013 · maintained

- **What it does:** A simple Python NLP API whose sentiment property returns polarity and subjectivity from a lexicon.
- **Good at:** Three-line quick start; spaCy plugin (spacytextblob) exists.
- **Weak at:** Crude compared with fine-tuned encoders.
- **What people say:** Old HN threads show it as the beginner's first sentiment tool, often named alongside VADER and Flair in comparison posts.
- **Links:** [Repo](https://github.com/sloria/TextBlob)
- **Discussion:** [1](https://news.ycombinator.com/item?id=6685082) · [2](https://news.ycombinator.com/item?id=24799686)
- **Popularity:** 9,556 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “TextBlob is a Python library for processing textual data.” [source](https://github.com/sloria/TextBlob)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It provides a simple API for diving into common natural language processing (NLP) tasks such as part-of-speech tagging, noun phrase extraction, sentiment analysis, classification, and more.” [source](https://github.com/sloria/TextBlob)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9737129) · [2](https://github.com/sloria/TextBlob/issues/215) · [3](https://github.com/sloria/TextBlob/issues/137) · [4](https://github.com/sloria/TextBlob/issues/401) · [5](https://github.com/sloria/TextBlob/issues/99)

### Tiny English emotion classifiers (distilbert-base-uncased-emotion, tinybert-emotion-balanced)

**neural-model** · by bhadresh-savani, AdamCodd · 14M-67M params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 · released 2022-2023 · maintained

- **What it does:** Six-emotion classifiers on the Twitter emotion dataset, small enough for phones and browsers.
- **Good at:** Tiny size, permissive licence.
- **Weak at:** Six coarse emotions; English tweets only.
- **Research note (no link, unverified):** Common in tutorials.
- **Links:** [Hugging Face](https://huggingface.co/bhadresh-savani/distilbert-base-uncased-emotion)
- **Popularity:** 164 Hugging Face likes · 50,092 recent downloads · licence on record: apache-2.0

### twitter-roberta-base-sentiment-latest

**neural-model** · by Cardiff NLP · 125M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: CC-BY-4.0 (per Hub metadata) · released 2022 · maintained

- **What it does:** RoBERTa-base fine-tuned on tens of millions of tweets and then on TweetEval sentiment, with three labels (negative, neutral, positive). The most downloaded sentiment model on the Hub.
- **Good at:** Short informal text, emoji and slang; a good default for social media.
- **Weak at:** Drifts on long, formal or domain-specific text; three-class only; sarcasm.
- **What people say:** A 2026 finance paper reports it did best among compared models partly because its tokenizer keeps emojis; another 2026 study found LoRA fine-tuning it improved results on both tweets and Amazon reviews. Hub threads are mostly safetensors and API chatter.
- **Links:** [Hugging Face](https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39856561) · [2](https://arxiv.org/pdf/2605.09469)
- **Popularity:** 844 Hugging Face likes · 2,345,158 recent downloads · licence on record: cc-by-4.0

### twitter-xlm-roberta-base-sentiment (multilingual)

**neural-model** · by Cardiff NLP · 0.28B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: not declared on the card · released 2022 · maintained

- **What it does:** XLM-RoBERTa trained on multilingual tweets for three-way sentiment, with a newer 'multilingual' sibling.
- **Good at:** Many languages on social text.
- **Weak at:** Larger than monolingual versions; undeclared licence needs checking.
- **Research note (no link, unverified):** Widely downloaded as the multilingual default for tweets.
- **Links:** [Hugging Face](https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual)
- **Popularity:** 36 Hugging Face likes · 166,892 recent downloads

### ultrabert-380M-go-emotions

**neural-model** · by cirimus · 0.38B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A recent encoder fine-tuned on GoEmotions as an update to the RoBERTa-base baseline.
- **Good at:** A newer backbone than the RoBERTa-base baseline, same 28 labels.
- **Weak at:** New with few users; inherits GoEmotions noise.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/cirimus/ultrabert-380M-go-emotions)
- **Family** (as declared on Hugging Face): fine-tuned from [dmis-lab/UltraBERT-380M](https://huggingface.co/dmis-lab/UltraBERT-380M)
- **Popularity:** 2 Hugging Face likes · 145 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Data Bias: The dataset is based on Reddit comments, which may not generalize well to other domains or cultural contexts.” “Underrepresented Classes: Certain labels like "grief" and "relief" have very few examples, leading to lower performance for those classes.” [source](https://huggingface.co/cirimus/ultrabert-380M-go-emotions)

### VADER

**classical-method** · by C.J. Hutto and E. Gilbert · n/a (lexicon and rules) params · needs about <1 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: MIT · released 2014 · maintained

- **What it does:** A rule-and-lexicon sentiment scorer tuned for social media, handling negation, intensifiers, capitals and emoticons; ports exist for C# (VaderSharp) and other languages.
- **Good at:** No training, instant, interpretable; decent on short social text.
- **Weak at:** English only; no context beyond rules; misses sarcasm.
- **What people say:** Frequently suggested as the zero-cost baseline; the HN thread on the C# port drew interest for easy reuse outside Python.
- **Links:** [Repo](https://github.com/cjhutto/vaderSentiment)
- **Discussion:** [1](https://news.ycombinator.com/item?id=14522694) · [2](https://news.ycombinator.com/item?id=24799686)
- **Popularity:** 5,108 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “VADER (Valence Aware Dictionary and sEntiment Reasoner) is a lexicon and rule-based sentiment analysis tool that is *specifically attuned to sentiments expressed in social media*.” [source](https://github.com/cjhutto/vaderSentiment)
- **Discussions that name it:** [1](https://github.com/cjhutto/vaderSentiment/issues/8) · [2](https://github.com/cjhutto/vaderSentiment/issues/67) · [3](https://github.com/cjhutto/vaderSentiment/issues/70) · [4](https://github.com/cjhutto/vaderSentiment/issues/99)

### rubert-tiny-sentiment-balanced

**neural-model** · by cointegrated · tiny (rubert-tiny, ~12M class) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: not stated on the card · released 2022 · stale

- **What it does:** A fine-tune of the very small rubert-tiny for negative/neutral/positive Russian sentiment, with a -1 to +1 score option.
- **Good at:** Tiny and fast on CPU; fits where a 100M+ model is too heavy.
- **Weak at:** Russian only; short texts; licence not stated; no recent updates.
- **Research note (no link, unverified):** Hub shows about 229k downloads and 18 likes.
- **Links:** [Hugging Face](https://huggingface.co/cointegrated/rubert-tiny-sentiment-balanced)
- **Popularity:** 18 Hugging Face likes · 230,796 recent downloads

## Where to watch

- cardiffnlp and SamLowe on the Hub
- tweet and finance NLP papers on arXiv
- pysentimiento releases
- HN threads on local sentiment tooling
