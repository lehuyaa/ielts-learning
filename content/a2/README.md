# A2 Lesson Content (Foundation English)

A2 is built with the same kit as A1 (`content/a1/lesson_kit.py`), with
`level="A2"`: slugs `a2-…`, audio in `frontend/public/audio/a2/`, bundles with
`"cefrLevel": "A2"`, and every exercise sentence at most 15 words (the build
stops otherwise). Syllabus: `docs/foundation-spec.md` §2.4 (8 weeks × 9 lessons +
checkpoint; weeks 4 and 8 are review weeks with 20-item checkpoints).

| File | What it is |
|---|---|
| `build_grammar.py` → `a2-grammar.json` | G15-G24 theory cards (Task D12): `g15-past-continuous`, `g16-used-to`, `g17-present-perfect`, `g18-perfect-vs-past`, `g19-quantifiers`, `g20-obligation-possibility`, `g21-verb-ing-to`, `g22-first-conditional`, `g23-relative-clauses`, `g24-comparison-adverbs`. g15-g18 and g22 count as tense points on the dashboard. The practice bank of each point is in the week builders (exercises tagged `grammar:<slug>`) |
| `build_sounds.py` → `a2-sounds.json` | 7 connected-speech cards (kind CONNECTED): `weak`, `linking`, `jw-link`, `contract`, `elision`, `gonna`, `h-drop` (Task 85); `audio_manifest_sounds.tsv` |
| `build_scenarios.py` → `a2-scenarios.json` | 72 + 8 role-plays (Task D13): `cefrLevel` A2, 10 learner turns (end-of-A2 checkpoint 12), each with a `Problem:` in the situation that the AI partner raises and the learner solves; slugs `a2-wN-<key>` and `a2-wN-checkpoint`; listed after A1 (`orderIndex` 101+). Add a week to `BUILT_WEEKS` once its bundle exists |
| `build_weekN.py` → `week-N.json` | One builder per week (Tasks D14-D17, D22-D25) |
| `writing_prompts.py` | A2 writing prompts (8-12 sentences) |
| `check_import.py` | Checks the A2 bundles and audio (shared with A1) |
| `generate_lesson_audio.sh` | A2 audio at 170 words/min (shared script) |

## Import order

1. `go run ./cmd/seed -only-foundation` (creates the A2 level), then the A2 vocabulary
   Excel file (`content/a2-vocabulary`).
2. `a2-grammar.json`, then `a2-sounds.json`.
3. Week bundles and scenarios, as in A1.

## Writing a week builder

```python
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "a1"))
from lesson_kit import *  # noqa: F401,F403
from lesson_kit import audio, finish, lesson, start_week

start_week(1, dialogue_voices={...}, reading_genres={...}, level="A2")
# … lessons exactly as in content/a1/build_week5.py …
finish(lessons, {"slug": "a2-week-1", "title": "Week 1 · Past and Stories", "track": "CORE", "orderIndex": 1, …}, ROLE_PLAYS)
```

`writing_prompts` resolves to this folder's file (the builder's folder comes
first on `sys.path`). Topic `orderIndex` restarts at 1: weeks are ordered inside
the A2 band level, after all of A1.

## Week builders (Tasks D14-D17, D22-D25)

`build_week1.py` is the model for the other weeks: lessons of about 75 minutes
(`estimatedMinutes`), 12 words each (A2 words plus A1 review words), one grammar
point with a spiral review item, a 60-75 s dialogue (180-210 words) with an
inference question and connected-speech items, a 150-180-word text, 5 writing
prompts a week (8-12 sentences, in `writing_prompts.py`) and the week's
role-plays (`ROLE_PLAYS`, then add the week to `BUILT_WEEKS` in
`build_scenarios.py`). Gap fills use `{{1}}` blanks with `{"1": ["answer"]}`.

```bash
python3 build_week1.py --vocab ../a1-vocabulary/out/a1_rows.json,../a2-vocabulary/out/a2_rows.json
python3 build_scenarios.py
./generate_lesson_audio.sh            # audio for every audio_manifest_*.tsv here
```

Reading genres for A2 include `REVIEW`, `AD` and `RULES`.

## Connected-speech items (Task 85)

`lesson_kit.connected_dictation(key, sentence, ipa, rule, note, spoken=…)` and
`connected_gap_fill(…)` add `payload.connectedSpeech = {spokenIpa, rule, noteVi}`:
the audio says the spoken form (e.g. "I'm gonna call you"), the learner writes
the full sentence, and the feedback shows "Viết … / Nói /…/" with a link to the
rule card (`rule` = a card symbol above). The skill tag is `sound:<rule>`.

```python
connected_dictation(k + "1", "I'm going to call you later.", "/aɪm ˈɡʌnə ˈkɔːl ju ˈleɪtər/", "gonna",
                    "gonna = going to; viết đầy đủ khi chép.", spoken="I'm gonna call you later.")
```

## Workflow

```bash
cd content/a2
python3 build_grammar.py && python3 build_sounds.py && python3 build_scenarios.py
python3 build_week1.py --vocab ../a2-vocabulary/out/a2_rows.json
./generate_lesson_audio.sh
python3 check_import.py --email you@example.com
```

Import order (Admin → Import Lessons): `a2-grammar.json`, `a2-sounds.json`,
`a2-scenarios.json`, `week-1.json` …, then `a2-scenarios.json` again.
The A2 level must exist: run `go run ./cmd/seed -only-foundation` (Task 81).
