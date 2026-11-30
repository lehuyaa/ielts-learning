# B1 Vocabulary Content

Source of truth for the B1 Intermediate vocabulary library (Task D26): 1,393 new words and
phrases in 16 topics and 114 lessons (7-16 words each), built the same way as
`content/a1-vocabulary` and `content/a2-vocabulary`.

- `src/*.txt` — authored word lists. `## topic-slug | Title | Vietnamese description | icon | color`
  starts a topic, `### Lesson title` starts a lesson, and each word line is
  `word|partOfSpeech|meaningVi|simple English definition|example|example in Vietnamese`.
- `build_b1.py` — builds the import file, the seed structure and the audio manifest.
- `b1_vocabulary_import.xlsx` — upload at `/admin/vocabularies/import`.
- `generate_audio.sh` + `audio_manifest.tsv` — pronunciation audio (`/audio/vocab/<slug>.m4a`).

Topics ("Cầu nối IELTS"): people and relationships, daily life and home, money and
shopping, health and the body, food and eating out, city/country and transport,
education, work and business, sport/entertainment and events, travel, media and
communication, technology and the internet, society/crime and politics, environment and
nature, opinions and linking language, phrasal verbs and collocations (about 300
phrasal verbs, collocations and fixed phrases in all).

Headwords were chosen with the word index of *English Vocabulary in Use
(Pre-intermediate and Intermediate)* as a reference list, plus our own additions for
IELTS topics (environment, society, technology, linking language). Only the headwords and
topic areas were used: every meaning, definition, example sentence and translation here is
our own writing, and lessons do not follow the book's units. The book PDFs stay in the
git-ignored `content/books/` folder and must never be committed.

Spelling is American, like A1-A2; a few British words that learners meet in IELTS
(`lorry`, `car park`, `cashpoint`…) are marked "(Anh)" in the Vietnamese meaning. IPA
(American English) comes from the CMU Pronouncing Dictionary.

The build rejects (exit code 1, listed under `problems`):

- a word that is already in the A1 or A2 list (so every B1 word is new),
- the same word and part of speech twice,
- a word with no IPA (add it to `OVERRIDE_ARPA`),
- an example of more than 20 words, or one that does not use the word
  (irregular forms are listed in `IRREGULAR`).

## Import order

```bash
cd backend && go run ./cmd/seed -only-foundation     # 1. creates the B1 topics and lessons
# 2. import content/b1-vocabulary/b1_vocabulary_import.xlsx at /admin/vocabularies/import
go run ./cmd/seed -only-foundation                   # 3. builds each lesson's quiz from its words
cd ../content/b1-vocabulary && ./generate_audio.sh   # 4. audio (Mac); until then the browser speaks
```

B1 vocabulary topics are always open, like A2; only the B1 weeks (D29-D44) will wait for
the A2 Week 8 checkpoint.

## Rebuild after editing `src/*.txt`

```bash
cd content/b1-vocabulary
curl -L -o /tmp/cmudict.dict https://raw.githubusercontent.com/cmusphinx/cmudict/master/cmudict.dict
pip install openpyxl
python3 build_b1.py src /tmp/cmudict.dict ../a1-vocabulary/a1_vocabulary_import.xlsx \
  ../a2-vocabulary/a2_vocabulary_import.xlsx out
cp out/foundation_b1.json ../../backend/seeds/data/foundation_b1.json
cp out/b1_vocabulary_import.xlsx out/audio_manifest.tsv .
```

Then run the import order above again (the import updates words by slug).
