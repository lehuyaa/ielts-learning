# B1 Lesson Content (Foundation English)

B1 is built with the same kit as A1-A2 (`content/a1/lesson_kit.py`), with
`level="B1"`: slugs `b1-…`, audio in `frontend/public/audio/b1/` (185 words/min),
bundles with `"cefrLevel": "B1"`, and every exercise sentence at most 20 words.
Syllabus: `docs/foundation-spec.md` §2.6 (16 weeks × 9 lessons + checkpoint;
weeks 4, 8, 12 and 16 are review weeks, week 8 ends with the mid-B1 test and
week 16 with the end-of-B1 test). Vocabulary: `content/b1-vocabulary`.

| File | What it is |
|---|---|
| `build_grammar.py` → `b1-grammar.json` | G25-G39 theory cards (Task D27): `g25-narrative-tenses`, `g26-future-forms`, `g27-present-perfect-continuous`, `g28-passive-simple`, `g29-passive-perfect-modal`, `g30-modals-deduction`, `g31-second-conditional`, `g32-reported-statements`, `g33-reported-questions`, `g34-non-defining-relatives`, `g35-phrasal-verbs`, `g36-third-conditional`, `g37-wish`, `g38-used-to-be-used-to`, `g39-linking-contrast`. Each has a Vietnamese summary, formula, 5 examples and 5 typical Vietnamese-learner mistakes (sentences ≤ 20 words). g25, g26, g27, g31 and g36 count as tense points on the dashboard. The practice bank of each point is written in the week builders (exercises tagged `grammar:<slug>`) |
| `build_sounds.py` → `b1-sounds.json` | 12 sound cards of kind CONNECTED (orderIndex 201+, shown as "Nói tự nhiên … (B1)"): `weak-aux`, `modal-have`, `future`, `ing-ending`, `fam-stress`, `compound`, `phrasal`, `chunking`, `reported`, `feelings`, `contrast`, `rhythm`; `audio_manifest_sounds.tsv` (67 phrases) |
| `check_import.py` | Checks the B1 bundles and audio (shared with A1-A2) |
| `generate_lesson_audio.sh` | B1 audio at 185 words/min (shared script) |

Which card goes with which week (spec §2.6 "Sounds and connected speech"):

| Week | Cards |
|---|---|
| 1 | `weak-aux` (had /əd/, I'd, she'd), `rhythm` |
| 2 | `future` ('ll, going to /ɡənə/), `feelings` (offers and promises) |
| 3 | `weak-aux` (been /bɪn/), `ing-ending` |
| 5 | `fam-stress` |
| 6 | `compound`, `weak-aux` (been, be in passives) |
| 7, 13 | `modal-have` (must've, would've, should've), `weak-aux` ('d = would) |
| 8, 9 | `chunking` |
| 10 | `reported`, `chunking` (pauses around non-defining clauses) |
| 11 | `phrasal` |
| 14 | `feelings` |
| 15 | `contrast`, `rhythm` |

Connected-speech items link to a card with `rule` = its symbol, for example
`connected_dictation(k + "1", "I'd already left when she called.", "/aɪd ɔːlˈredi ˈleft wen ʃi ˈkɔːld/", "weak-aux", "I'd = I had (sau đó là V3).")`.

## Import order

1. `go run ./cmd/seed -only-foundation` (creates the B1 level), then the B1
   vocabulary Excel file (`content/b1-vocabulary`) and the seed again.
2. `b1-grammar.json`, then `b1-sounds.json`.
3. Week bundles and scenarios (D28-D44), as in A2.

## Workflow

```bash
cd content/b1
python3 build_grammar.py && python3 build_sounds.py
./generate_lesson_audio.sh            # audio for every audio_manifest_*.tsv here
python3 check_import.py --email you@example.com
```

Week builders follow `content/a2/README.md` with `level="B1"` and the B1 kit
helpers (Task 92: `tfng`, `headings`, `note_completion`, `long_turn`,
monologue `listening(…, genre=…)`, `review_pool`); check each built week with
`python3 ../a1/check_week.py week-N.json`.
