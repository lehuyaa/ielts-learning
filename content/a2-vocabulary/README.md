# A2 Vocabulary Content

Source of truth for the A2 Elementary vocabulary library (Task D11): 875 new words and
phrases in 13 topics and 72 lessons (8-15 words each), built the same way as
`content/a1-vocabulary`.

- `src/*.txt` — authored word lists. `## topic-slug | Title | Vietnamese description | icon | color`
  starts a topic, `### Lesson title` starts a lesson, and each word line is
  `word|partOfSpeech|meaningVi|simple English definition|example|example in Vietnamese`.
- `build_a2.py` — builds the import file, the seed structure and the audio manifest.
- `a2_vocabulary_import.xlsx` — upload at `/admin/vocabularies/import`.
- `generate_audio.sh` + `audio_manifest.tsv` — pronunciation audio (`/audio/vocab/<slug>.m4a`).

Topics follow the A2 weeks (foundation-spec §2.4): past and life events, travel, work,
money and services, home, food, health, rules and school, plans and weather, people and
feelings, technology and media, opinions and linking words, phrasal verbs and collocations.
The list is based on the CEFR-J Wordlist (A2) plus the words the A2 situations need
(documents, repairs, online meetings…), with 2-3 phrasal verbs or collocations in most
lessons. Spelling is American, like A1; IPA (American English) comes from the CMU
Pronouncing Dictionary.

The build rejects (exit code 1, listed under `problems`):

- a word that is already in the A1 list (so every A2 word is new),
- the same word and part of speech twice,
- a word with no IPA (add it to `OVERRIDE_ARPA`),
- an example of more than 15 words, or one that does not use the word
  (irregular forms are listed in `IRREGULAR`).

## Import order

```bash
cd backend && go run ./cmd/seed -only-foundation     # 1. creates the A2 topics and lessons
# 2. import content/a2-vocabulary/a2_vocabulary_import.xlsx at /admin/vocabularies/import
go run ./cmd/seed -only-foundation                   # 3. builds each lesson's quiz from its words
cd ../content/a2-vocabulary && ./generate_audio.sh   # 4. audio (Mac); until then the browser speaks
```

A2 vocabulary topics are always open, even before A1 is finished; only the A2 weeks wait
for the A1 Week 8 checkpoint.

## Rebuild after editing `src/*.txt`

```bash
cd content/a2-vocabulary
curl -L -o /tmp/cmudict.dict https://raw.githubusercontent.com/cmusphinx/cmudict/master/cmudict.dict
pip install openpyxl
python3 build_a2.py src /tmp/cmudict.dict ../a1-vocabulary/a1_vocabulary_import.xlsx out
cp out/foundation_a2.json ../../backend/seeds/data/foundation_a2.json
cp out/a2_vocabulary_import.xlsx out/audio_manifest.tsv .
```

Then run the import order above again (the import updates words by slug).
