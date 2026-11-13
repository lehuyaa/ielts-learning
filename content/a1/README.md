# A1 Lesson Content (Foundation English)

Skill lessons for the A1 level, imported at `/admin/content/import`
(format: `docs/foundation-spec.md` §8.2).

| File | What it is |
|---|---|
| `build_grammar.py` → `a1-grammar.json` | The 14 A1 grammar theory cards (G1-G9 for weeks 1-4, G10-G14 for weeks 5-7). **Import first** |
| `build_sounds.py` → `a1-sounds.json` | The 40 sound cards (IPA chart) + the always-open "Sound Lab" topic: 178 minimal pairs, ending -s / -ed, 2-syllable stress. **Import first** |
| `audio_manifest_sounds.tsv` | Words and minimal-pair audio for the sound cards and Sound Lab |
| `lesson_kit.py` | Shared helpers for the week builders: exercise / activity helpers, role-plays, writing tasks, checkpoint pool, output files |
| `build_week1.py` … `build_week8.py` | Authoring source for each week (edit these, not the JSON) |
| `build_scenarios.py` → `a1-scenarios.json` | The 80 AI role-play scenarios (weeks 1-8): 9 per week (Task D10) + one per weekly checkpoint (Task 75): role, task, target patterns, max turns, opening line. **Import before the week bundles** |
| `writing_prompts.py` | The 40 A1 writing prompts (5 a week) with frames and model answers (Task D9); weeks add them with `writing_activity(key)` |
| `week-1.json` | Generated bundle: 18 passages (9 dialogues, 9 reading texts), 1 topic, 9 situation lessons + review, 69 activities (5 optional writing tasks, 9 optional AI role-plays), 229 exercises |
| `week-2.json` | Generated bundle: 18 passages, 1 topic, 9 situation lessons + review, 69 activities (5 optional writing tasks, 9 optional AI role-plays), 297 exercises |
| `week-3.json` | Generated bundle: 18 passages, 1 topic, 9 situation lessons + review, 69 activities, 307 exercises |
| `week-4.json` | Generated bundle: 18 passages, 1 topic, 9 situation lessons + review, 69 activities, 301 exercises |
| `week-5.json` | Generated bundle: 18 passages, 1 topic, 9 situation lessons + review, 69 activities, 302 exercises |
| `week-6.json` | Generated bundle: 18 passages, 1 topic, 9 situation lessons + review, 69 activities, 300 exercises |
| `week-7.json` | Generated bundle: 18 passages, 1 topic, 9 situation lessons + review, 69 activities, 303 exercises |
| `week-8.json` | Generated bundle: 18 passages, 1 topic, 9 situation lessons + A1 final test (20 items), 69 activities, 304 exercises |
| `audio_manifest_week-N.tsv` | Sentences/words to synthesise (`path<TAB>text[<TAB>voice]`) |
| `check_import.py` | Checks that every bundle is imported (import preview: nothing left to create, no warnings) and every audio file exists |
| `check_week.py` | Checks a built `week-N.json` against its level before importing (any level: `python3 ../a1/check_week.py week-3.json`): passage lengths, long sentences, every error-correction item with its fix, TFNG / heading / notes items, long turns, writing prompts |
| `generate_lesson_audio.sh` | Creates the `.m4a` files with macOS text-to-speech |

## Workflow

```bash
cd content/a1
python3 build_grammar.py
python3 build_scenarios.py
python3 build_sounds.py --cmu path/to/cmudict.dict                  # CMU dict: github.com/cmusphinx/cmudict
python3 build_week1.py --vocab ../a1-vocabulary/out/a1_rows.json   # --vocab optional: checks word slugs
python3 build_week2.py --vocab ../a1-vocabulary/out/a1_rows.json
python3 build_week3.py --vocab ../a1-vocabulary/out/a1_rows.json
python3 build_week4.py --vocab ../a1-vocabulary/out/a1_rows.json
python3 build_week5.py --vocab ../a1-vocabulary/out/a1_rows.json
python3 build_week6.py --vocab ../a1-vocabulary/out/a1_rows.json
python3 build_week7.py --vocab ../a1-vocabulary/out/a1_rows.json
python3 build_week8.py --vocab ../a1-vocabulary/out/a1_rows.json
./generate_lesson_audio.sh                                          # → frontend/public/audio/a1/{w1,…,w8,sounds,words}/*.m4a
```

Then upload `a1-grammar.json`, `a1-sounds.json` and `a1-scenarios.json`, then `week-1.json` … `week-8.json`, and `a1-scenarios.json` once more (it links each scenario to its week's dialogue) at **Admin → Import Lessons**
(Preview, then Confirm import). GRAMMAR activities link to their theory card
through `content.grammarPointSlug`; exercises practise a card through the skill
tag `grammar:<slug>`, which also drives the learner's mastery on `/grammar`.
LISTENING / READING activities point to a passage with `passageSlug`; each
dialogue line is its own audio file (one passage segment, voiced per speaker),
which gives the player sentence replay, 0.75x speed and dictation items.
PRONUNCIATION activities list their sounds in `content.phonemes` (symbols as on
the sound cards); the player shows those cards above the exercises and
`/pronunciation/:symbol` lists the lessons that teach each sound.
Re-importing updates lessons in place (matched by slug; exercises by position),
so learner progress is kept. Every exercise is self-checked on import: the
expected answer must grade as correct, otherwise the item is skipped.

Prerequisites: `go run ./cmd/seed -only-foundation` and the A1 vocabulary import
(VOCABULARY activities reference words such as `a1-hello`).

## Week 1 · Meeting People

| # | Lesson | Sounds | Grammar |
|---|---|---|---|
| 1 | Greetings | /iː/ – /ɪ/ | to be: am / is / are |
| 2 | Introducing yourself | /e/ – /æ/ | I'm…, live in, from |
| 3 | Introducing others | /ʌ/ – /ɑː/ | This is…, He/She is… |
| 4 | Asking for personal information | /uː/ – /ʊ/ | Questions and negatives with to be |
| 5 | Talking about your family | /ɜːr/ – /ə/ | Plurals, a / an |
| 6 | Talking about hobbies | -s endings /s/ /z/ /ɪz/ | my / your / his / her |
| 7 | Describing your job | Word stress (jobs) | a / an with jobs |
| 8 | Finding places in the building | thirteen vs thirty | There is / there are + prepositions |
| 9 | Borrowing things at work | Review | this / that / these / those, Can I…? |
| R | Week 1 review | | Checkpoint: 15 random items from an 86-item pool + a role-play without hints (70 to pass; unlocks Week 2) |

Reading and speaking activities are optional. Each lesson has a read-aloud
activity (slug `read-aloud`, SPEAK items scored by Azure when configured, otherwise a self-check) and an AI role-play "Nói chuyện với AI" (slug
`speaking`, `scenarioSlug` → `a1-scenarios.json`) that passes when the learner
completes the scenario task.

## Week 2 · Work and Money

| # | Lesson | Sounds | Grammar |
|---|---|---|---|
| 1 | Daily work schedule | /eɪ/ – /aɪ/ | Present simple: I work / she works, always / usually |
| 2 | Asking for leave | /aʊ/ – /oʊ/ | Present simple: don't / doesn't |
| 3 | Scheduling a meeting | /p/ – /b/ | Present simple: Do / Does questions; on Monday, at two |
| 4 | Booking a table | /t/ – /d/ | There is / there are, Is there…? |
| 5 | Ordering food | /k/ – /ɡ/ | Present simple: like / want / have |
| 6 | Paying the bill | /ɔɪ/ vs /aɪ/ | Wh- questions: How much does…? Where do…? |
| 7 | Asking prices | fifteen vs fifty (stress) | Prepositions of place: on, under, next to, between |
| 8 | Choosing a size | 2-syllable word stress | Present continuous: I'm looking for… |
| 9 | Returning items | Week review | Present simple or present continuous? |
| R | Week 2 review | | Checkpoint: 15 random items + a role-play without hints (70 to pass; unlocks Week 3) |

## Week 3 · Travel and Health

| # | Lesson | Sounds | Grammar |
|---|---|---|---|
| 1 | Asking for directions | /θ/ – /ð/ | Can you tell me…? + directions (imperatives) |
| 2 | Taking a taxi | /s/ – /z/ | Adjectives: position, very / too |
| 3 | Buying tickets | /ʃ/ – /ʒ/ | Comparatives: cheaper than, more expensive than |
| 4 | Airport check-in | /tʃ/ – /dʒ/ | must / mustn't |
| 5 | Hotel check-in and check-out | /f/ – /v/ | Can I…? / Can you…? |
| 6 | Train and bus times | /l/ – /r/ | Superlatives: the fastest, the most expensive |
| 7 | Describing symptoms | Final consonant clusters | should / shouldn't |
| 8 | Buying medicine | /s/ – /ʃ/ | can / must / should review |
| 9 | At the bank | Week review | Comparatives + can / must review |
| R | Week 3 review | | Checkpoint: 15 random items + a role-play without hints (70 to pass; unlocks Week 4) |

## Week 4 · Plans and Problems

| # | Lesson | Sounds | Grammar |
|---|---|---|---|
| 1 | Phone messages | /m/ – /n/ at the end of words | will: I'll tell him, I'll call you back |
| 2 | Invitations | /w/ vs /v/ | be going to (plans) |
| 3 | Arranging to meet | /h/ and /j/ | will or going to? Let's… |
| 4 | Changing plans | Past -ed: /t/ /d/ /ɪd/ | won't, not going to, can't |
| 5 | Weather small talk | Sentence stress | was / were, will (predictions) |
| 6 | Your weekend | Linking sounds | Past simple: regular and irregular |
| 7 | Sending a parcel | /n/ vs /ŋ/, -ing | Past simple questions: Did…? |
| 8 | Reporting a problem | Stress on can't / didn't | Past simple negatives: didn't |
| 9 | Emergency help | Week review | Past simple + will review |
| R | Week 4 review | | Checkpoint: 15 random items + a role-play without hints (70 to pass; unlocks Week 5) |

## Week 5 · Home and Neighbourhood

New grammar: G10 Wh- questions · G11 object pronouns and possessives. Review: G1-G3, G5.

| # | Lesson | Sounds | Grammar |
|---|---|---|---|
| 1 | Describing your home | /iː/ – /ɪ/ in sentences | Where…? How many…? |
| 2 | Your neighbourhood | /uː/ – /ʊ/ | Is there…? Are there any…? How far…? |
| 3 | Household chores | 3rd person -s: /s/ /z/ /ɪz/ | How often…? + adverbs of frequency |
| 4 | Meeting a new neighbour | /e/ – /æ/ | Object pronouns: me, him, her, us, them |
| 5 | At the supermarket | Plural -s in sentences | it / them for things; Where can I find…? |
| 6 | Paying bills | 2-syllable word stress | my bill / ours, Whose…? How much…? |
| 7 | Calling a repair service | /ʌ/ – /ɑː/ | What's wrong? When can you come? Who + verb |
| 8 | Lost keys | /iː/ – /ɪ/ and -s review | mine, yours, his, hers |
| 9 | A typical Sunday | Week review | Wh- questions + pronouns + present simple review |
| R | Week 5 review | | Checkpoint: 15 random items + a role-play without hints (70 to pass, 85 to skip the week early; unlocks Week 6) |

## Week 6 · Food, Clothes and Health

New grammar: G12 some / any, How much / How many · G13 like / love + -ing, would like. Review: G3-G4, G6.

| # | Lesson | Sounds | Grammar |
|---|---|---|---|
| 1 | Cooking at home | /eɪ/ – /e/ | some / any, countable and uncountable |
| 2 | Healthy habits | /aɪ/ – /eɪ/ | like / love / hate + -ing |
| 3 | Breakfast at a café | Final /t/ – /d/ | I'd like…, Would you like…? |
| 4 | Clothes shopping | Initial clusters: dr, tr, cl, sk | I'm looking for…, comparatives |
| 5 | Describing clothes | /oʊ/ – /ɔː/ | She's wearing… + adjective before noun |
| 6 | At the pharmacy | Final /k/ – /ɡ/ | anything for…? How many / How much |
| 7 | Making a doctor's appointment | Final /p/ – /b/ | would like + to + verb |
| 8 | Feeling sick at work | /aʊ/ – /oʊ/ | I'm feeling…, should |
| 9 | Food you like and dislike | Week review | like + -ing, would like, some / any review |
| R | Week 6 review | | Checkpoint: 15 random items + a role-play without hints (70 to pass, 85 to skip the week early; unlocks Week 7) |

## Week 7 · Free Time and Travel

New grammar: G14 imperatives and Let's. Review: G6 comparatives / superlatives, G7 can / must, G8 past simple.

| # | Lesson | Sounds | Grammar |
|---|---|---|---|
| 1 | Sports you play | /θ/ – /s/ | can / can't (ability); play / go / do |
| 2 | Going to the cinema | /ð/ – /d/ | Let's…, Let's not…, How about…? |
| 3 | A day trip | /l/ – /r/ | Imperatives: Bring…, Don't forget… |
| 4 | At the museum | Past -ed /ɪd/ | Rules: Please…, Don't…, mustn't |
| 5 | Renting a bike | Clusters pl / pr, cl / cr, fl / fr | Imperatives for instructions; How much |
| 6 | Asking a stranger to take a photo | /θ/ and /ð/ review | Could you…? + short imperatives |
| 7 | Camping weekend | Past -ed /t/ – /d/ | Superlatives: the cheapest, the most beautiful, the best |
| 8 | Talking about a trip you took | Linking with -ed | Past simple review: went, saw, took, was |
| 9 | Buying souvenirs | Week review | Comparatives, How much, Let's review |
| R | Week 7 review | | Checkpoint: 15 random items + a role-play without hints (70 to pass, 85 to skip the week early; unlocks Week 8) |

## Week 8 · Real Life Review

No new grammar: each lesson mixes G1-G14. The checkpoint is the A1 final test.

| # | Lesson | Sounds | Grammar |
|---|---|---|---|
| 1 | Birthday party | Sentence stress | will / going to, would like, object pronouns |
| 2 | Tết holiday | Question intonation (yes/no ↗, wh- ↘) | Present simple, Wh- questions |
| 3 | Plans for next month | Linking consonant → vowel | going to, will, want to |
| 4 | Writing a postcard | Weak forms: to, for, and, at, of | Present continuous + past simple |
| 5 | Shopping online | thirteen vs thirty | Comparatives, How much / many, some / any |
| 6 | A job fair | Word stress in job words | to be, past simple, can, would like to |
| 7 | Helping a tourist | Intonation: Sorry? Can I help you? | Imperatives, there is, prepositions, should |
| 8 | A busy day at work | Contractions: I'm, she's, I'll, didn't | Present simple vs continuous vs past |
| 9 | About me: then and now | A1 sounds review | Past, present, future, comparatives |
| R | A1 final test | | Checkpoint: 20 random items from all 14 grammar points + a role-play without hints (70 to pass; completes A1) |

## Sound cards and Sound Lab

`build_sounds.py` holds the 40 cards (Vietnamese mouth notes and typical
mistakes), the minimal pairs and the ending/stress word sets. IPA comes from the
CMU dictionary converted to our Oxford NAmE style; every minimal pair is checked
to differ in exactly the two sounds it teaches (the script stops otherwise), and
`IPA_OVERRIDES` fixes words CMU gets wrong for this style. Minimal-pair audio
uses neutral file names (`sounds/mp-…`) so the answer is not visible in the URL.

## Kit helpers for B1 (Task 92)

`lesson_kit.py` serves every level. Besides the A1-A2 helpers it has:

| Helper | Gives |
|---|---|
| `tfng(statement, True / False / None, explanation, tag="reading")` | True / False / Not Given item (`MULTIPLE_CHOICE`, `format: TFNG`) |
| `headings(correct, distractors, explanations=None, seed=0)` | One matching-heading item per paragraph (A = `correct[0]`…), the same shuffled list i, ii, iii… with 1-3 distractors; `reading()` then letters the paragraphs (one paragraph per line of text) and stops when a paragraph is missing |
| `note_completion(text, blanks, explanation, tag="listening", max_words=2)` | Note / sentence completion on the activity's passage (`LISTEN_GAP_FILL`, `format: NOTES`, no own audio); every answer within `max_words`. Tag `reading` for a text |
| `listening(key, title, lines, exercises, genre="TALK")` | A monologue (ANNOUNCEMENT, TALK, PODCAST, VOICEMAIL, MONOLOGUE): slug `…-listening`, no speaker labels; B1 listening plays at 0.85 / 1.0 |
| `long_turn(title, prompts, prompt_vi, phrases=())` and `long_turn_activity(card)` | A topic card (`LONG_TURN`) and the SPEAKING activity holding it; add a card to a review checkpoint's exercises too (it is always given) |
| `review_pool(weeks)` | The grammar and sound items of earlier weeks for a review week's test (A2 weeks 4 and 8 use it) |
| `writing_prompts.paragraph_plan((title, hintVi, [frames]), …)` | A B1 paragraph plan; a prompt with `minWords` / `maxWords` has its model answer checked (length, one line per paragraph of the plan) |

Limits per level (`MAX_WORDS`, `PASSAGE_WORDS`, `LISTENING_SPEEDS`) are checked when a week is built and again by `check_week.py`.
