# Foundation English Spec (CEFR A1 → B2)

Status: A1 done (Milestones 13-21, Tasks 49-77). A1 extended to 8 weeks and A2 (8 weeks) in §1.1, §2.3-§2.5 (Part 3: Milestones 22-27, Tasks 78-87). B1 (16 weeks, bridge to IELTS) drafted in §1.2, §2.6 (Part 4: Milestones 28-31, Tasks 88-94). B2 reuses the same model with new content.

This spec is the source of truth for Part 2 of `docs/tasks.md`. Table and endpoint summaries are mirrored in `docs/database-v2.md` §14 and `docs/api-v2.md` §23. Coding rules from `AGENTS.md` still apply (module pattern, React Query, axios only, validation contracts on both sides, Swagger after endpoint changes).

Content is for private, personal study only.

---

## 1. Goals

The learner is a Vietnamese adult who has lost their English foundation. After A1 they can:

- introduce themselves and talk about work, family and daily routine in simple sentences;
- handle 72 everyday situations (office, shopping, travel, health, phone, home, free time);
- read and pronounce any word from its IPA, including final sounds;
- understand slow, clear speech and short texts (messages, notices, menus, schedules);
- write a 5-7 sentence paragraph with no tense mistakes.

Non-goals for A1: placement test UI, multi-user content authoring, mobile app.

### 1.1 A2 goals

After A2 the learner can:

- tell what happened and what used to be true (childhood, last job, a holiday, a small accident);
- talk about experience and recent news (*Have you ever…? I've just…*), e.g. in a job interview or a stand-up;
- handle 72 more situations around home, work, services and social life, including problems (repairs, complaints, delays, negotiating);
- follow everyday conversations at a natural but clear speed (1-2 minutes) and texts of 150-250 words (emails, ads, rules, reviews);
- recognise connected speech: weak forms, contractions, linking and *gonna / wanna* when listening;
- write an 8-10 sentence email or story (80-120 words) with past, present perfect and future forms used correctly.

### 1.2 B1 goals

B1 is the bridge from everyday English to the IELTS course (B1 ≈ IELTS 4.0-5.0). After B1 the learner can:

- tell detailed stories and explain how things have changed (narrative tenses, present perfect continuous);
- describe processes, products and rules (passives), guess and speculate (*it must be…*), talk about imaginary and past situations (second and third conditionals, *wish*);
- report what other people said and asked;
- handle 108 more situations at work, in services, travel, money and the community, and give and defend an opinion in a discussion;
- follow conversations and short talks of 2-3 minutes at normal speed, and texts of 250-400 words, including IELTS-style question sets (True / False / Not Given, matching headings, sentence and note completion);
- speak for 1-2 minutes on a topic card after one minute of preparation (IELTS Speaking Part 2 shape);
- write a 120-150 word email or letter in paragraphs, and a 150-180 word opinion essay with an introduction, two body paragraphs and a conclusion (IELTS Writing Task 2 shape);
- know about 3,300 words and phrases in total (about 1,400 new in B1, of which about 300 are phrasal verbs and collocations).

---

## 2. Course Structure

### 2.1 Courses

The platform gets a second course next to the IELTS course.

| Course | `slug` | `kind` | Band levels |
|---|---|---|---|
| IELTS Vocabulary Roadmap | `ielts-vocabulary-roadmap` | `IELTS` | 5.0, 6.0, 7.0, 8.0 |
| Foundation English | `foundation-english` | `CEFR` | A1, A2, B1, B2 |

- `courses.kind` (`IELTS` | `CEFR`) and `band_levels.cefr_level` (`A1`… `C2`, null for IELTS) are added.
- CEFR band levels keep a numeric `band_score` for ordering only: A1 = 1.0, A2 = 2.0, B1 = 3.0, B2 = 4.0. The UI shows `cefr_level`, never the number.
- The roadmap page gets a course switcher. The selected course is remembered per user (`users.active_course_id`, nullable → first published course).
- Migration (Task 49): the temporary "A1 Foundation" band level created by Task 44 moves to the new course by updating `band_levels.course_id`. IDs do not change, so existing progress, flashcards and quiz history are kept.

### 2.2 Tracks inside a level

A CEFR level has two kinds of topics, stored in `topics.track`:

| Track | Purpose | Unlocking |
|---|---|---|
| `CORE` | Week 1…8: one lesson per everyday situation, each lesson = a sequence of skill activities | Sequential inside the level (finish lesson n to unlock n+1); a week's checkpoint must be passed to unlock the next week |
| `VOCABULARY` | Theme word banks (the 14 topics / 92 lessons from Task 44) for flashcards and quick quizzes | Always unlocked, no effect on CORE unlocking |

IELTS topics are `CORE` (default), so the IELTS roadmap behaves exactly as today.

Roadmap rule change: the "previous lesson completed" chain is computed **per course and per track**, not across the whole database.

### 2.3 A1 syllabus

8 weeks × 9 situation lessons + 1 checkpoint per week = 80 CORE lessons. Weeks 1-4 teach G1-G9; weeks 5-8 add five small A1 points (G10-G14) and recycle G1-G9 in new situations with longer texts (A1+ stretch: dialogues up to 60 s, reading up to 120 words, writing up to 8 sentences).

Every situation lesson contains, in this order (activities marked * are optional):

1. `PRONUNCIATION` — 1-2 sounds or one pronunciation rule
2. `VOCABULARY` — 8-12 words for the situation (linked to existing vocabulary rows)
3. `GRAMMAR` — the week's grammar point (theory card on first use, then exercises)
4. `LISTENING` — model dialogue for the situation
5. `READING`* — a short real-life text for the situation
6. `WRITING`* — 3-7 sentences using the lesson's patterns
7. `SPEAKING` — AI role-play of the situation

| Week | Grammar points | Situations (lessons) | Sounds |
|---|---|---|---|
| 1 | G1 *to be* + subject pronouns · G2 nouns, plurals, a/an/the, possessives | Greetings · Introducing yourself · Introducing others · Personal information · Family · Hobbies · Describing your job · Finding places in the building · Borrowing things | /iː/–/ɪ/ · /e/–/æ/ · /ʌ/–/ɑː/ · /uː/–/ʊ/ · /ɜːr/–/ə/ · plural -s /s/ /z/ /ɪz/ |
| 2 | G3 present simple · G4 present continuous · G5 *there is/are* + prepositions | Daily work schedule · Asking for leave · Scheduling a meeting · Booking a table · Ordering food · Paying the bill · Asking prices · Choosing a size · Returning items | /eɪ/ /aɪ/ /ɔɪ/ · /aʊ/ /oʊ/ · /p/–/b/ · /t/–/d/ · /k/–/ɡ/ · word stress (2 syllables) |
| 3 | G6 adjectives, comparatives, superlatives · G7 *can / must / should* | Asking for directions · Taking a taxi · Buying tickets · Airport check-in · Hotel check-in/out · Train and bus times · Describing symptoms · Buying medicine · At the bank | /θ/–/ð/ · /s/–/z/ · /ʃ/–/ʒ/ · /tʃ/–/dʒ/ · /f/–/v/ · /l/–/r/ · final consonant clusters |
| 4 | G8 past simple (regular + 20 irregular) · G9 future: *will / be going to* | Phone messages · Invitations · Arranging to meet · Changing plans · Weather small talk · Your weekend · Sending a parcel · Reporting a problem · Emergency help | /m/ /n/ /ŋ/ · /h/ /w/ /j/ · past -ed /t/ /d/ /ɪd/ · sentence stress · linking sounds |


Weeks 5-8 (consolidation: new A1 points G10-G14 plus review):

| Week | Grammar | Situations (lessons) | Sounds (review in context) |
|---|---|---|---|
| 5 · Home and Neighbourhood | G10 *Wh-* questions (*what, where, when, why, who, which, how, how old / long / often*) · G11 object pronouns (*me, him, them*), possessive adjectives and pronouns (*my / mine*), *whose* · review G1-G3, G5 | Describing your home · Your neighbourhood · Household chores · Meeting a new neighbour · At the supermarket · Paying bills · Calling a repair service · Lost keys · A typical Sunday | long/short vowels in sentences · plural and 3rd person -s · word stress (2 syllables) |
| 6 · Food, Clothes and Health | G12 *some / any*, countable and uncountable nouns, *How much / How many* · G13 *like / love / hate + -ing*, *would like* + noun / *to*-infinitive · review G3-G4, G6 | Cooking at home · Healthy habits · Breakfast at a café · Clothes shopping · Describing clothes · At the pharmacy · Making a doctor's appointment · Feeling sick at work · Food you like and dislike | diphthongs in sentences · /p/–/b/ /t/–/d/ /k/–/ɡ/ in final position · consonant clusters |
| 7 · Free Time and Travel | G14 imperatives (*Turn left. Don't touch.*) and *Let's …* · review G6-G8 | Sports you play · Going to the cinema · A day trip · At the museum · Renting a bike · Asking a stranger to take a photo · Camping weekend · Talking about a trip you took · Buying souvenirs | /θ/–/ð/ · /l/–/r/ · past -ed in sentences |
| 8 · Real Life Review | review G1-G14 | Birthday party · Tết holiday · Plans for next month · Writing a postcard · Shopping online · A job fair · Helping a tourist · A busy day at work · About me: then and now | sentence stress · linking sounds · intonation of questions |

Checkpoint lesson (end of each week): one `CHECKPOINT` activity mixing exercises from the week (grammar, listening, reading) and one speaking role-play without hints. Pass mark 70.

### 2.4 A2 syllabus

Same shape as A1: 8 weeks × 9 situation lessons + 1 checkpoint per week = 80 CORE lessons in band level A2 (`band_score = 2.0`, `cefr_level = A2`), plus VOCABULARY topics with the A2 word list. Slugs are prefixed `a2-`; grammar points continue the numbering (G15…G24), so `grammar_points` stays one list. A2 does not have more lessons than A1: each lesson is longer and denser (about 75 minutes instead of 55).

Differences from A1 inside a lesson:

| Part | A1 | A2 |
|---|---|---|
| `VOCABULARY` | 8-12 words | 10-14 words, incl. 2-3 collocations/phrasal verbs (*fill in, look for, pick up*) |
| `GRAMMAR` | one point, controlled practice | one point + one review item from an earlier point (spiral) |
| `LISTENING` | slow dialogue, rate 0.85 | dialogue 60-120 s at rate 0.95, with connected speech; 4-6 questions incl. one inference question |
| `READING`* | 40-80 words | 150-250 words (email, notice, ad, review, rules) |
| `WRITING`* | 5-7 sentences | 8-10 sentences / 80-120 words; email, message or short story with a frame |
| `SPEAKING` | max 10-word AI turns | A2 rules in §6.1; the task has a small problem to solve (e.g. the room is not ready) |
| Time per lesson | about 55 min | about 75 min |
| Checkpoint pass mark | 70 | 70 |

| Week | Grammar points | Situations (lessons) | Sounds and connected speech |
|---|---|---|---|
| 1 · Past and Stories | G15 past continuous + *when / while* · G16 *used to* + 40 more irregular verbs | Your childhood · Telling what happened · Describing a holiday · Lost property · Your last job · Life events · A funny story · Witness report · Catching up with an old friend | schwa /ə/ in unstressed syllables · weak *was / were* · word stress (3+ syllables) |
| 2 · Experiences | G17 present perfect: *ever / never, just / already / yet* | Travel experiences · Sharing news · Food you have tried · Films and books you have seen · Checking tasks before a trip · Visiting a friend's new home · Hotel problems · Lost luggage · Video call with family | contractions *I've, she's, hasn't* · weak *have / has* (h-dropping) |
| 3 · Work | G18 present perfect vs past simple, *for / since* | Job interview · Talking about your experience · First day at a new job · Progress update (stand-up) · Complaining about a delay · Renewing documents · Opening a bank account · Getting to know a colleague · Performance review | linking consonant → vowel · intonation: yes/no vs wh- questions |
| 4 · Review 1 | G15-G18 mixed, longer texts | Reporting a stolen phone · An insurance claim · Telling a travel story at work · Customer service follow-up · Applying for a course · Medical history at the doctor's · A school reunion · Introducing a guest · My year so far | /ɔː/–/ɑː/ · past -ed in fast speech · review of weeks 1-3 |
| 5 · Home and Food | G19 quantifiers: *much / many / a lot of / a few / a little / too much* (extends A1 G12) · G21 verb + *-ing* / *to*-infinitive (*enjoy, finish, decide, want, hope…*) (extends A1 G13) | Grocery shopping · Following a recipe · At the market · Ordering food online · Renting a flat · Asking for repairs · Moving house · Planning a party · Asking a neighbour for a favour | initial clusters /str/ /spl/ /skr/ · weak *to* /tə/ · weak *of* /əv/ |
| 6 · Rules, Health and Services | G20 *have to / don't have to / mustn't* + *might / could* (possibility) | Workplace rules · Joining a gym · Doctor's follow-up · At the dentist · Pharmacy advice · Building rules · At the repair shop · Parent-teacher meeting · Visa appointment | *can / can't* in fast speech · silent letters · /ʃ/–/tʃ/ review |
| 7 · Plans and People | G22 first conditional + *when / as soon as* · G23 relative clauses *who / which / that / where* | Planning a trip · Making suggestions · Weather and plans · Booking a tour · Describing people · Recommending places · Introducing your team · Explaining how something works · Online meeting problems | sentence stress for contrast · intonation in lists and offers |
| 8 · Opinions and Review 2 | G24 *too / enough*, *(not) as … as*, adverbs of manner · review G15-G23 | Comparing options · Giving opinions on a film · Negotiating a price · Choosing a phone plan · The room is too small · Weekend debate · Feedback on a service · A farewell party · Looking back: then and now | linking /j/ /w/ · elision (*nex(t) day*) · *gonna / wanna / gotta* (recognition only) |

Rules:

- A2 Week 1 unlocks when the A1 Week 8 checkpoint is passed (same `weekgate` rule across levels inside the course). A2 VOCABULARY topics are always open.
- Weeks 4 and 8 are review weeks: their checkpoints draw from all weeks since the previous review (mid-level and end-of-level test, `itemCount` 20 instead of 12).
- Exercises reuse the A1 types (§5); sentences may be up to 15 words. Connected-speech items use `DICTATION` and `GAP_FILL` on the listening transcript; relative clauses and conditionals use `TRANSFORM` (join two sentences) and `REORDER`.
- Role-play scenarios: 72 + 8 checkpoint scenarios with `cefrLevel = A2`, 10 learner turns (`maxTurns = 10`).
- Writing prompts use `minSentences = 8`, `maxSentences = 12` and are graded with the A2 rubric (§6.3: tense consistency and linking words *because, so, but, then, after that* count).

### 2.5 Study time and fast track

Target hours follow Cambridge guided learning hours: A1 about 90-100 hours from zero, A2 about 180-200 hours from zero (90-100 more after A1), B1 about 350-400 hours from zero (about 180-200 more after A2).

| Level | Lessons | One content week | Weeks at 2 h/day, 6 days |
|---|---|---|---|
| A1 | 72 + 8 checkpoints | 9 × ~55 min + checkpoint + flashcard/mistake review ≈ 11-12 h | ~8 weeks (~95 h) |
| A2 | 72 + 8 checkpoints | 9 × ~75 min + checkpoint + review ≈ 14 h | ~8-9 weeks at 2 h every day (~110 h) |
| B1 | 144 + 16 checkpoints | 9 × ~75 min + checkpoint + review ≈ 12-13 h | ~16 weeks (~190-200 h) |

Weeks are content units, not calendar weeks: the app never blocks by date. Progress is gated by mastery, so a fast learner moves on sooner:

- Vocabulary: spaced repetition already spreads known words out (an "Easy" card comes back after days, then weeks).
- Skip a lesson ("Tôi biết rồi"): a 6-item quick test drawn from the lesson's exercises; ≥ 90 marks the lesson done (XP for the test only) and unlocks the next one. Wrong items go to the mistake log.
- Skip a week: the week's checkpoint can be taken from the first day of the week; ≥ 85 (instead of 70) completes every lesson of the week and unlocks the next week. One early attempt per day.

### 2.6 B1 syllabus

16 weeks × 9 situation lessons + 1 checkpoint per week = 160 CORE lessons in band level B1 (`band_score = 3.0`, `cefr_level = B1`, title "B1 Intermediate"), plus VOCABULARY topics with the B1 word list. Slugs are prefixed `b1-`; grammar points continue the numbering (G25…G39). Four blocks of four weeks; the last week of each block is a review week (weeks 4, 8, 12, 16). Week 8 ends with the mid-B1 test and week 16 with the end-of-B1 test.

Direction: everyday situations stay the core, and IELTS task shapes come in step by step — longer texts and essays in blocks 1-2, IELTS-style question sets and the long turn from block 3 (week 9).

Differences from A2 inside a lesson:

| Part | A2 | B1 |
|---|---|---|
| `VOCABULARY` | 10-14 words | 8-10 entries, incl. 2-3 phrasal verbs or collocations and one word family (*decide – decision – decisive*) |
| `GRAMMAR` | one point + one review item | one point + two review items from earlier levels (spiral); sentences up to 20 words |
| `LISTENING` | dialogue 60-120 s, rate 0.95 | dialogue 2-3 min at rate 1.0; from week 5 every other lesson is a monologue (announcement, talk, podcast, voicemail); 5-7 questions incl. one inference and one note / form completion; from week 9 IELTS-style sets |
| `READING`* | 150-250 words | blocks 1-2: 250-300 words; blocks 3-4: 300-400 words (article, report, blog, review, guide); from week 9 one IELTS-style set per text: True / False / Not Given, matching headings, sentence completion (no more than two words) |
| `WRITING`* | 8-12 sentences / 80-120 words | blocks 1-2: email, letter or story of 120-150 words in 2-3 paragraphs; blocks 3-4: opinion paragraph, then essay of 150-180 words (introduction, two body paragraphs, conclusion) |
| `SPEAKING` | role-play, 10 learner turns, a problem to solve | role-play with 12 learner turns (B1 rules in §6.1); the partner asks *why / how* follow-ups and disagrees once; from week 9 one `LONG_TURN` per week: topic card, 1 min preparation, 1-2 min talk, AI feedback |
| Time per lesson | about 75 min | about 75 min |
| Checkpoint | 12 items (20 in review weeks), role-play 10 turns | 12 items (20 in review weeks), role-play 12 turns (14 in weeks 8 and 16); weeks 8 and 16 add a long turn |

| Week | Grammar points | Situations (lessons) | Sounds and connected speech |
|---|---|---|---|
| 1 · Life Stories | G25 narrative tenses: past perfect with past simple and past continuous (*had already left when…*) | Your background · A turning point in your life · A memorable day · Meeting someone at a conference · Telling a story at dinner · Explaining why you were late · A misunderstanding with a friend · Family history · Comparing generations | weak *had* /əd/, contractions *I'd, she'd* · rhythm in long sentences |
| 2 · Plans and Arrangements | G26 future forms: *will / going to /* present continuous / present simple for timetables, *will* for promises and offers | Planning a business trip · Making arrangements by phone · Timetables and connections · Organising a team event · Changing a booking · Predicting traffic and weather · New Year resolutions · Planning a wedding · Rescheduling an appointment | *'ll* and *going to* /ɡənə/ in fast speech · intonation of offers and promises |
| 3 · Changes and Habits | G27 present perfect continuous (*I've been waiting for…*), with *for / since*, vs present perfect simple | Learning a new skill · Getting fit · Explaining a long wait · How the neighbourhood has changed · Your career path · Renovating a flat · Complaining about noise · Back after a long trip · Tracking a project | weak *been* /bɪn/ · *-ing* endings in fast speech |
| 4 · Review 1 | G25-G27 mixed, longer texts | Reporting an accident · Why I changed jobs · Planning a reunion · A travel diary · Explaining a delay to a client · Telling a doctor about a long problem · A podcast interview · A life update email · My last six months | review of weeks 1-3 · word stress in long words |
| 5 · Work and Study | G28 passive: present and past simple, *by* + agent | How a product is made · Company history · Office procedures · Applying for a scholarship · Enrolling on a course · A factory tour · Explaining an exam system · Reporting a broken machine · An award ceremony | word families and stress shift (*PHOtograph – phoTOgraphy*) |
| 6 · Technology | G29 passive with present perfect, *will* and modals (*has been sent, can be done*) + *have something done* | Calling tech support · Getting your phone repaired · Online security · A smart home · Comparing apps · A product launch · Returning an online order · Video meeting etiquette · Getting your car serviced | compound noun stress (*SMARTphone, PASSword*) · weak *been, be* in passives |
| 7 · Problems and Possibilities | G30 modals of deduction (*must / might / can't be*) · G31 second conditional (*If I had…, I would…*) | Guessing what's wrong · A missing parcel · What would you do? · Lifestyle advice · At the hospital · A strange noise at night · If I were you… · Winning the lottery · Choosing health insurance | *must've, might've, can't have* · *'d* = *would* /əd/ |
| 8 · Review 2 | G25-G31 mixed; mid-B1 test | A product complaint call · A B1 job interview · Planning a charity event · A medical emergency · A news report · Choosing between two job offers · Moving to a new city · A tech problem in a presentation · Halfway: what I've learned | review of weeks 5-7 · chunking and pausing |
| 9 · Travel and Culture | G32 reported statements (*said / told*, tense backshift, *here → there*) | What the guide said · Reporting a conversation · Cultural differences · Travel advice from locals · A tour that went wrong · Festivals around the world · Complaining about a hotel · Asking for local recommendations · Passing on a message | thought groups in long sentences · linking in reported speech |
| 10 · News and Media | G33 reported questions and commands (*asked if…, told me to…*) · G34 non-defining relative clauses and *whose* | Talking about the news · Reporting a job interview · Instructions from your manager · Social media habits · A celebrity story · Spotting fake news · Describing a documentary · A survey interview · Summarising an article | intonation in reported questions · pauses around non-defining clauses |
| 11 · Environment and City Life | G35 phrasal verbs: separable and inseparable (*turn it off, look after*) | Recycling at home · Saving energy · Air pollution · Volunteering · Public transport problems · Extreme weather · Cleaning up the neighbourhood · Green products · A community meeting | stress in phrasal verbs (*pick it UP*) · linking verb + particle |
| 12 · Review 3 | G25-G35 mixed | Reporting a theft to the police · A complaint to the city council · A travel blog · Interviewing a volunteer · Retelling a news story · Planning an eco trip · A cultural exchange evening · Guiding a tourist group · Looking back at the last three months | review of weeks 9-11 |
| 13 · Money and Choices | G36 third conditional (*If I had known…, I would have…*) and *should have* | Making a budget · A bad purchase · A problem with the bank · Saving for a goal · Asking for a pay rise · A missed opportunity · An online scam · An insurance claim · Comparing loans | *would've, should've, shouldn't have* in fast speech |
| 14 · Society and Education | G37 *wish / if only* (present and past) · G38 *used to / be used to / get used to* | Education systems · Living abroad · Work-life balance · Getting used to a new job · Things people regret · Housing problems · Childcare · Working from home · City or countryside? | intonation for feelings (regret, surprise, relief) |
| 15 · Opinions and Arguments | G39 linking for argument and contrast (*although, however, despite, whereas, on the other hand, in addition, as a result*) | Debating a proposal · A balanced opinion · A town hall meeting · Arguing for a change at work · Children and screens · A panel discussion · Persuading a friend · Responding to criticism · Planning a for-and-against essay | contrastive stress in arguments · rhythm of linking words |
| 16 · Review 4 | G25-G39 review; end-of-B1 test | A promotion interview · A short presentation · A difficult customer · Planning a long trip · A debate night · Saying goodbye to a mentor · Learning from a mistake · Advising a new learner · My English journey | review of B1 sounds |

Rules:

- B1 Week 1 unlocks when the A2 Week 8 checkpoint is passed (same `weekgate` rule across levels). B1 VOCABULARY topics are always open. Passing the B1 Week 16 checkpoint completes B1 (Task 86) and suggests the IELTS course (Task 93).
- Weeks 4, 8, 12 and 16 are review weeks: their checkpoints draw 20 items from the weeks since the previous review.
- Vocabulary: about 1,400 entries — about 1,100 single words at B1 that are not in A1 or A2, and about 300 phrasal verbs and collocations — in about 16 VOCABULARY topics.
- Exercises reuse the A1-A2 types (§5); sentences may be up to 20 words. True / False / Not Given is a `MULTIPLE_CHOICE` with the three fixed options; matching headings is one `MULTIPLE_CHOICE` per paragraph with the heading list as options; sentence and note completion use `LISTEN_GAP_FILL` / gap fill on the text.
- IELTS-style sets (Task 91): `MULTIPLE_CHOICE` with `payload.format` `"TFNG"` (options exactly `T` True, `F` False, `NG` Not Given; the item shows a one-line explanation of Not Given) or `"HEADING"` (`payload.paragraph` = the letter, at least 3 headings as options). A READING activity with `content.paragraphLabels: true` letters the passage's paragraphs A, B, C… (a paragraph is a line of `bodyText`). Listening monologues use the genres ANNOUNCEMENT, TALK, PODCAST and VOICEMAIL; longer texts REPORT, BLOG and GUIDE. B1 audio is generated at natural speed (185 words/min) and played at 1.0 with 0.85 as the slow option. Imports warn when a passage is longer than its level expects (A1 150 words, A2 300 listening / 280 reading, B1 450 / 400).
- New exercise type `LONG_TURN` (speaking, Task 89): a topic card with 3-4 prompts, 60 s preparation, 1-2 min recording, transcript plus AI feedback on fluency and coherence, vocabulary, grammar and pronunciation (word level), with the mistakes added to the mistake log.
- Role-play scenarios: 144 + 16 checkpoint scenarios with `cefrLevel = B1`, 12 learner turns (`maxTurns = 12`, 14 for the week 8 and 16 checkpoints).
- Writing prompts use `minWords` / `maxWords` (120-150, then 150-180) and paragraphs, graded with the B1 rubric (§6.3, Task 90).

---

## 3. Data Model

All new tables follow `docs/database-v2.md` §2 conventions (snake_case, plural, uint IDs, `utf8mb4`, string enums as varchar). GORM models live in `internal/models/`.

### 3.1 Changes to existing tables

```txt
courses            + kind varchar(20) default 'IELTS'
band_levels        + cefr_level varchar(5) null
topics             + track varchar(20) default 'CORE'
users              + active_course_id uint null
quiz_questions     (unchanged — vocabulary quizzes keep using it)
ai_conversation_scenarios
                   ~ user_id becomes nullable (null = system scenario)
                   + is_system bool default false
                   + cefr_level varchar(5) null
                   + role text, task text            (role the AI plays, learner's task)
                   + target_patterns_json json       (["I work as a ...", "I'm from ..."])
                   + max_turns int default 8
ai_conversation_messages
                   + session_id uint null index
```

### 3.2 Activities and exercises

`lesson_activities` — the steps of a CORE lesson.

```txt
id uint pk
lesson_id uint index not null
slug varchar(150) not null              unique (lesson_id, slug)
type varchar(30) not null               VOCABULARY | PRONUNCIATION | GRAMMAR | LISTENING | READING | WRITING | SPEAKING | CHECKPOINT
title varchar(255) not null
instructions_vi text                    shown above the activity
grammar_point_id uint null              GRAMMAR
passage_id uint null                    LISTENING / READING
scenario_id uint null                   SPEAKING / CHECKPOINT
content_json json null                  type-specific settings, see §4
pass_score int default 70
xp_reward int default 10
is_required bool default true
order_index int default 0
status varchar(20) default 'PUBLISHED'  DRAFT | PUBLISHED
created_at, updated_at, deleted_at
```

`exercises` — scored items inside an activity. Kept separate from `quiz_questions` because answers are not always options (typed text, reordering, audio) and grading needs private answer data.

```txt
id uint pk
activity_id uint index not null
type varchar(40) not null               see §5
prompt text not null                    question shown to the learner
payload_json json not null              PUBLIC data needed to render the item
answer_json json not null               PRIVATE: accepted answers, correct option, grading flags — never sent before answering
explanation_vi text                     shown after answering
skill_tag varchar(80) null              e.g. grammar:present_simple, sound:th, vocab:a1-office
points int default 10
order_index int default 0
created_at, updated_at
```

`user_activity_progresses`

```txt
id uint pk
user_id uint                            unique (user_id, activity_id)
activity_id uint
status varchar(20) default 'IN_PROGRESS' IN_PROGRESS | PASSED | FAILED
score int null                          last score 0-100
best_score int null
attempts int default 0
passed_at datetime null
last_attempt_at datetime null
created_at, updated_at
```

`user_exercise_answers` — one row per answered item (for mistakes and review).

```txt
id uint pk
user_id uint index
exercise_id uint index
activity_attempt int                    attempt number from user_activity_progresses.attempts
answer_json json                        what the learner submitted
is_correct bool
score_ratio decimal(4,3)                1.000 = fully correct; partial credit for dictation / AI grading
answered_at datetime
```

### 3.3 Skill content

`grammar_points`

```txt
id uint pk
slug varchar(100) unique                g1-to-be, g3-present-simple
cefr_level varchar(5)
title varchar(255)                      "Present simple"
title_vi varchar(255)                   "Thì hiện tại đơn"
summary_vi text                         when to use it, in Vietnamese
formula_md text                         "S + V(s/es) + O"; markdown table allowed
examples_json json                      [{ "en": "...", "vi": "...", "audioUrl": "..." }]
common_mistakes_json json               [{ "wrong": "He work here.", "right": "He works here.", "noteVi": "..." }]
order_index int
created_at, updated_at
```

`user_grammar_progresses` — (user_id, grammar_point_id) unique; `mastery` 0-100, `correct_count`, `wrong_count`, `last_practiced_at`. Mastery = rolling score of the last 20 answers tagged `grammar:<slug>` (exercises, writing and speaking mistakes).

`phonemes`

```txt
id uint pk
symbol varchar(10) unique               "iː", "θ", "eɪ"
kind varchar(20)                        VOWEL | DIPHTHONG | CONSONANT
voiced bool null                        consonants only
example_words_json json                 [{ "word": "see", "ipa": "/siː/", "audioUrl": "..." }]
minimal_pairs_json json                 [{ "a": "ship", "b": "sheep" }]
mouth_vi text                           lips, tongue, jaw — in Vietnamese
mistakes_vi text                        typical Vietnamese-learner mistakes
audio_url varchar(500)
image_url varchar(500) null
order_index int
```

Phoneme set: American English as transcribed in our vocabulary data (Oxford NAmE style): 11 vowels (iː ɪ e æ ɑː ɔː ʊ uː ʌ ɜːr ə), 5 diphthongs (eɪ aɪ ɔɪ aʊ oʊ), 24 consonants. Total 40 cards; r-coloured vowels (ɪr, er, ʊr, ɑːr, ɔːr) are taught as combinations, not separate cards.

`user_phoneme_progresses` — (user_id, phoneme_id) unique; `accuracy` 0-100 (rolling average from pronunciation scoring), `attempts`, `last_practiced_at`.

`passages` — text and/or audio used by LISTENING and READING.

```txt
id uint pk
slug varchar(150) unique
cefr_level varchar(5)
genre varchar(30)                       DIALOGUE | MESSAGE | EMAIL | NOTICE | MENU | SCHEDULE | ARTICLE | PROFILE | MONOLOGUE | REVIEW | AD | RULES | ANNOUNCEMENT | TALK | PODCAST | VOICEMAIL | REPORT | BLOG | GUIDE
title varchar(255)
body_text text                          full transcript / reading text
audio_url varchar(500) null
segments_json json null                 [{ "index": 0, "speaker": "A", "start": 0.0, "end": 2.4, "text": "Hi, I'm Lan." }]
glossary_json json null                 [{ "word": "colleague", "vocabularyId": 12 }] — tap-to-translate overrides
source varchar(255)                     book / unit / page, or "generated"
word_count int
created_at, updated_at
```

`segments_json` is what makes sentence replay, dictation and shadowing possible. It comes from Whisper (Task 64) for real recordings, or from the TTS step for generated dialogues.

### 3.4 Writing, speaking, pronunciation, mistakes

`writing_submissions`

```txt
id uint pk
user_id uint index
activity_id uint index
text text
status varchar(20)                      GRADED | REWRITE_REQUIRED | COMPLETED
score int                               0-100
report_json json                        AI grading result, see §6.3
rewrite_text text null
completed_at datetime null
created_at, updated_at
```

`ai_conversation_sessions`

```txt
id uint pk
user_id uint index
scenario_id uint index
activity_id uint null                   set when started from a lesson
status varchar(20)                      IN_PROGRESS | FINISHED | ABANDONED
turn_count int default 0
hint_count int default 0
score int null
report_json json null                   see §6.2
started_at datetime, finished_at datetime null
created_at, updated_at
```

`pronunciation_attempts`

```txt
id uint pk
user_id uint index
reference_text varchar(500)
source varchar(30)                      WORD | SHADOWING | READ_ALOUD | EXERCISE
exercise_id uint null
accuracy int, fluency int, completeness int, pronunciation int   0-100 from Azure
words_json json                         per-word and per-phoneme scores (IPA)
created_at
```

Audio is scored and discarded; it is not stored.

`learner_mistakes` — one row per distinct mistake, counted when it repeats.

```txt
id uint pk
user_id uint index
source varchar(20)                      EXERCISE | WRITING | SPEAKING | PRONUNCIATION
skill_tag varchar(80) index             grammar:past_simple, sound:th, vocab:word-choice, spelling
wrong_text varchar(500)
correct_text varchar(500)
explanation_vi text
occurrences int default 1
status varchar(20) default 'OPEN'       OPEN | REVIEWING | FIXED
vocabulary_id uint null                 flashcard created for this mistake (Task 73)
last_seen_at datetime
created_at, updated_at
unique (user_id, skill_tag, correct_text)
```

---

## 4. Activity Types

`content_json` per type. Unknown keys are ignored; missing optional keys use the defaults shown.

| Type | `content_json` | Completed when |
|---|---|---|
| `VOCABULARY` | `{ "vocabularySlugs": ["a1-hello", …], "quizSize": 5 }` | learner flips every card once and scores ≥ pass_score on the mini quiz (built from these words, MEANING_CHOICE) |
| `PRONUNCIATION` | `{ "phonemes": ["iː","ɪ"], "rule": null }` or `{ "phonemes": [], "rule": "ending-s" }` | exercises ≥ pass_score |
| `GRAMMAR` | `{ "showTheory": true }` | exercises ≥ pass_score; theory card shown first when `showTheory` |
| `LISTENING` | `{ "speeds": [0.75, 1.0], "transcript": "AFTER_ANSWER" }` (`HIDDEN` / `BLURRED` / `AFTER_ANSWER`) | exercises ≥ pass_score |
| `READING` | `{ "tapToTranslate": true, "readAloud": false }` | exercises ≥ pass_score |
| `WRITING` | see §4.1 | AI score ≥ pass_score **and** rewrite submitted |
| `SPEAKING` | `{ "hintsAllowed": true }` | session finished with `taskCompleted = true` and score ≥ pass_score |
| `CHECKPOINT` | `{ "fromActivityTypes": ["GRAMMAR","LISTENING","READING"], "itemCount": 15, "speaking": true }` | exercises ≥ pass_score and speaking passed without hints |

Activity score = round(100 × Σ(points × score_ratio) / Σ points). Retries are unlimited; `best_score` is kept.

Lesson completion (CORE lessons that have activities): all `is_required` activities are `PASSED`. This sets `user_lesson_progresses.status = COMPLETED` and `score = average of required activity best scores`, and awards the lesson XP once (`LESSON_COMPLETED`). Lessons without activities (IELTS and VOCABULARY track) keep the existing quiz-pass rule.

### 4.1 Writing prompt

```json
{
  "promptVi": "Giới thiệu bản thân: tên, công việc, nơi sống và một sở thích.",
  "promptEn": "Introduce yourself.",
  "frame": ["My name is ...", "I am a ...", "I live in ...", "I like ..."],
  "minSentences": 4,
  "maxSentences": 7,
  "targetGrammar": ["g1-to-be", "g3-present-simple"],
  "targetVocabulary": ["a1-name", "a1-job", "a1-live"],
  "modelAnswer": "My name is Huy. I am a developer. I live in Hanoi. I like football."
}
```


B1 prompts (Task 90) give the length in words and may give a paragraph plan instead of sentence limits:

```json
{
  "promptVi": "Trẻ em dưới 12 tuổi có nên dùng điện thoại thông minh không? Nêu quan điểm, lý do và ví dụ.",
  "minWords": 150,
  "maxWords": 180,
  "paragraphPlan": [
    { "title": "Introduction", "hintVi": "Nhắc lại đề và nêu quan điểm.", "frame": ["These days, many people believe that ...", "In my opinion, ..."] },
    { "title": "Body 1", "hintVi": "Lý do thứ nhất + ví dụ.", "frame": ["Firstly, ...", "For example, ..."] },
    { "title": "Body 2", "hintVi": "Lý do thứ hai + ví dụ.", "frame": ["Secondly, ...", "As a result, ..."] },
    { "title": "Conclusion", "hintVi": "Tóm tắt, nhắc lại quan điểm.", "frame": ["In conclusion, ..."] }
  ],
  "modelAnswer": "…"
}
```

A paragraph is a line the learner ends with Enter. Texts from 70% of `minWords` to 150% of `maxWords` are graded (the AI marks the length down outside the range). The grader gets the paragraphs numbered, the word and paragraph counts and the plan; the report adds `paragraphNotes` (one Vietnamese comment per paragraph, paragraph tasks only), `wordCount`, `paragraphCount` and each mistake's `paragraph`.
---

## 5. Exercise Types

`payload_json` is public; `answer_json` is private (never in GET responses). All typed answers are normalised before comparison (§5.2).

| Type | Skill | payload_json | answer_json | Grading |
|---|---|---|---|---|
| `MULTIPLE_CHOICE` | any | `{ "options": [{ "id": "a", "text": "…" }], "audioUrl"?, "imageUrl"? }` | `{ "correct": "a" }` | exact |
| `TRUE_FALSE` | reading, listening | `{ "statement": "…" }` | `{ "value": true }` | exact |
| `FILL_BLANK` | grammar | `{ "sentence": "She ___ (work) in a bank.", "hint"? }` | `{ "accepted": ["works"] }` | normalised match |
| `REORDER` | grammar | `{ "tokens": ["name","is","My","Huy"] }` (shuffled) | `{ "accepted": ["My name is Huy."] }` | normalised match |
| `ERROR_CORRECTION` | grammar | `{ "tokens": ["He","work","here","."] }` | `{ "wrongIndex": 1, "accepted": ["works"] }` | both parts right = 1, index only = 0.5 |
| `TRANSFORM` | grammar | `{ "sentence": "I like coffee.", "instruction": "NEGATIVE" }` (`NEGATIVE` / `QUESTION` / `PAST` / `THIRD_PERSON`) | `{ "accepted": ["I don't like coffee.", "I do not like coffee."], "aiFallback": true }` | match, else AI (§6.4) |
| `TRANSLATE_VI_EN` | grammar, vocab | `{ "sourceVi": "Tôi làm việc ở Hà Nội." }` | `{ "reference": ["I work in Hanoi."], "aiGraded": true }` | match, else AI |
| `DICTATION` | listening | `{ "audioUrl", "passageId"?, "segmentIndex"?, "wordCount" }` | `{ "accepted": ["I usually take the bus."] }` | word-level diff → score_ratio |
| `LISTEN_GAP_FILL` | listening | `{ "audioUrl", "text": "I start work at {{1}} o'clock." }` | `{ "blanks": { "1": ["nine","9"] } }` | per blank |
| `LISTEN_PICK_IMAGE` | listening | `{ "audioUrl", "options": [{ "id", "imageUrl", "label" }] }` | `{ "correct": "b" }` | exact |
| `LISTEN_NUMBERS` | listening | `{ "audioUrl", "format": "TIME" }` (`NUMBER` / `TIME` / `PRICE` / `PHONE` / `DATE`) | `{ "accepted": ["7:30"] }` | format-aware normalisation |
| `MINIMAL_PAIR` | pronunciation | `{ "audioUrl", "options": [{ "id": "a", "word": "ship", "ipa": "/ʃɪp/" }, …] }` | `{ "correct": "b" }` | exact |
| `IPA_TO_WORD` | pronunciation | `{ "ipa": "/wɜːrk/", "options": [{ "id", "word" }] }` | `{ "correct": "a" }` | exact |
| `WORD_TO_IPA` | pronunciation | `{ "word": "work", "audioUrl", "options": [{ "id", "ipa" }] }` | `{ "correct": "c" }` | exact |
| `ENDING_SOUND` | pronunciation | `{ "word": "watched", "audioUrl", "options": ["/t/","/d/","/ɪd/"] }` | `{ "correct": "/t/" }` | exact |
| `WORD_STRESS` | pronunciation | `{ "word": "computer", "syllables": ["com","pu","ter"], "audioUrl" }` | `{ "stressIndex": 1 }` | exact |
| `SPEAK` | pronunciation, shadowing | `{ "text": "I'm from Vietnam.", "audioUrl", "ipa"? }` | `{ "minAccuracy": 70 }` | Azure accuracy ≥ minAccuracy (Task 71); before Task 71: self-check, always 1 |
| `LONG_TURN` | speaking (B1, Task 89) | `{ "title": "Describe a trip you enjoyed", "prompts": ["where you went", "who you went with", "…"], "phrases"?: ["The best part was…"], "prepSeconds"?: 60, "minSeconds"?: 60, "maxSeconds"?: 120 }` | `{ "minScore"?: 60 }` | answer `{ "attemptId" }` from `POST /exercises/:id/long-turn` (§6.8); correct when the talk's score ≥ minScore, score ratio = score / 100. Only in SPEAKING and CHECKPOINT activities; a checkpoint always gives its long turns after the drawn items; never in lesson test-outs |

### 5.1 Answer submission

```json
{ "exerciseId": 31, "answer": { "text": "works" } }
{ "exerciseId": 32, "answer": { "optionId": "b" } }
{ "exerciseId": 33, "answer": { "tokens": ["My","name","is","Huy"] } }
{ "exerciseId": 34, "answer": { "index": 1, "text": "works" } }
{ "exerciseId": 35, "answer": { "blanks": { "1": "nine" } } }
{ "exerciseId": 36, "answer": { "stressIndex": 1 } }
```

### 5.2 Normalisation

Applied to typed answers and accepted answers before comparing:

1. trim, collapse whitespace, lower-case;
2. curly quotes/apostrophes → straight; strip final `. ! ?`;
3. expand contractions both ways (`I'm` ≡ `I am`, `don't` ≡ `do not`, `can't` ≡ `cannot`, `it's` ≡ `it is`, …);
   forms typed without the apostrophe count too when they are not other words (`im`, `dont`, `cant`, … but not `its`, `were`, `well`, `ill`), and the spoken `gonna / wanna / gotta` ≡ `going to / want to / got to` (Task 87);
4. numbers: `nine` ≡ `9` for `LISTEN_NUMBERS` and gap-fills; times `7.30` ≡ `7:30` ≡ `seven thirty`.

Dictation score_ratio = 1 − (word edit distance / reference word count), floored at 0; ≥ 0.9 counts as correct.

---

## 6. AI Usage

All AI calls go through one backend client (`internal/shared/ai`, extracted from `aiconversation/openai_client.go`) with:

- model from config (`OPENAI_MODEL`), timeout 30 s, one retry on 5xx;
- `response_format: { type: "json_schema", strict: true }` for every call that returns data;
- Vietnamese explanations, English corrections;
- the API key never leaves the backend.

### 6.1 Speaking role-play system prompt (per CEFR level)

```txt
You are {role}. Situation: {situation}.
The learner is a Vietnamese adult at CEFR {level}. Their task: {task}.
Useful patterns for this lesson: {targetPatterns}.

Rules for {level}:
A1: max 10 words per sentence, only A1 words, one question per turn, speak slowly and clearly.
A2: max 15 words per sentence, A1-A2 words, one or two questions per turn.
B1: max 20 words per sentence, natural everyday English and common idioms, ask follow-up "why/how" questions, disagree politely once and let the learner defend their view.
B2: natural speed and vocabulary, challenge the learner's opinions politely.

Always:
- Stay in role. Never switch to Vietnamese unless asked for a hint.
- If the learner makes a mistake, do not stop the conversation; repeat their idea correctly in your reply (recast).
- If the learner is silent, off-topic or writes Vietnamese, give one short English sentence they can copy.
- End naturally after {maxTurns} learner turns or when the task is complete, with a closing line.
```

### 6.2 Speaking feedback report (session finish)

```json
{
  "taskCompleted": true,
  "scores": { "grammar": 6, "vocabulary": 7, "fluency": 5, "taskAchievement": 8 },
  "overall": 65,
  "mistakes": [
    { "said": "I go to office yesterday", "correct": "I went to the office yesterday",
      "skillTag": "grammar:g8-past-simple", "explanationVi": "Hành động đã xảy ra trong quá khứ nên dùng 'went'." }
  ],
  "goodPhrases": ["Could I have the bill, please?"],
  "newWords": ["receipt"],
  "tipVi": "Bạn hay quên chia động từ ở quá khứ."
}
```

`overall` = 10 × average of the four scores. Every mistake is upserted into `learner_mistakes`.

### 6.3 Writing grading

```json
{
  "scores": { "taskAchievement": 8, "grammar": 6, "vocabulary": 7, "coherence": 7 },
  "overall": 70,
  "correctedText": "My name is Huy. I am a developer. I live in Hanoi.",
  "mistakes": [
    { "start": 18, "end": 20, "wrong": "is", "correct": "am",
      "skillTag": "grammar:g1-to-be", "explanationVi": "Chủ ngữ 'I' đi với 'am'." }
  ],
  "usedTargets": { "grammar": ["g1-to-be"], "vocabulary": ["a1-live"] },
  "feedbackVi": "Bài viết rõ ràng. Chú ý động từ to be.",
  "rewriteRequired": true
}
```

`start`/`end` are character offsets into the learner's text, used to draw the diff. `rewriteRequired` is true whenever there is at least one mistake.

### 6.4 Short-answer grading (TRANSFORM, TRANSLATE_VI_EN)

Only called when normalised matching fails.

```json
{ "isCorrect": false, "scoreRatio": 0.5, "suggested": "I don't like coffee.", "explanationVi": "Thiếu trợ động từ 'do'." }
```

### 6.5 Hint (speaking)

Input: last 6 turns + task. Output: `{ "hintVi": "Hãy nói tên và công việc của bạn.", "sayThis": "My name is Huy and I'm a developer." }`. Each hint increments `hint_count`; checkpoints disallow hints.

### 6.8 Long turn (Task 89)

`POST /exercises/:exerciseId/long-turn` (multipart): `audio` = 16 kHz mono WAV of at most 3 minutes, or `transcript` = the talk typed by a learner without a microphone. The recording is transcribed (Whisper, audio not stored), then the AI returns `{ scores: { fluencyCoherence, vocabulary, grammar } (1-10), missedPrompts, mistakes[{ wrong, correct, skillTag, explanationVi }] (≤ 8), improvedSentences[{ original, improved }], feedbackVi }` for the card and the level (B1 ≈ IELTS 4-5), with the speaking time, word count and words per minute in the prompt. The backend adds `pronunciation` (1-10) from Whisper's word confidence (`avg_logprob` of the segments; none for a typed talk), caps fluency at 5 below `minSeconds` (3 below half of it), and sets overall = 10 × average of the scores. A typed talk counts 2 words per second of speech. Mistakes go to the mistake log (`SPEAKING`); the attempt is stored in `long_turn_attempts` and submitted as the answer `{ "attemptId" }`. Errors: `NO_SPEECH`, `TALK_TOO_SHORT` (under 15 words), `AI_UNAVAILABLE`, `AI_LIMIT_REACHED` (`AI_LONG_TURN_DAILY_LIMIT`, default 20 a day).

### 6.6 Content generation (admin only, Task 74 and content pipeline)

Input: activity type, CEFR level, grammar point / situation / phonemes, allowed vocabulary list, count. Output: a JSON array of exercises in the §5 format, always saved as `DRAFT`. A second call validates: one correct answer per item, no words above the level, sentences ≤ 12 words at A1.

### 6.7 Cost guard

- Speaking: send at most the last 20 messages plus the system prompt.
- Per-user daily limits from config: 200 AI chat turns, 30 writing gradings, 20 long turns, 300 short-answer gradings. Exceeding returns `AI_LIMIT_REACHED`.

---

## 7. Pronunciation Scoring

- Provider: Azure Speech Pronunciation Assessment, `en-US`, `PhonemeAlphabet = IPA`, granularity `Phoneme`, scripted mode with the reference text.
- The browser records with `MediaRecorder` (WebM/Opus or WAV 16 kHz mono); the backend converts if needed and calls Azure. The key stays on the backend (`AZURE_SPEECH_KEY`, `AZURE_SPEECH_REGION`).
- Response stored in `pronunciation_attempts.words_json`; every phoneme score updates `user_phoneme_progresses` (rolling average of the last 30 occurrences).
- UI colours: ≥ 80 green, 60-79 amber, < 60 red, per word and per phoneme in the IPA.
- Phonemes with accuracy < 60 after ≥ 5 attempts become `learner_mistakes` (`sound:<symbol>`).

---

## 8. Content Pipeline

### 8.1 Source files

Content lives in the repo as JSON, one folder per level:

```txt
content/
  a1-vocabulary/            (Task 44 / D1-D4, Excel import)
  a1/
    grammar-points.json
    phonemes.json
    passages/*.json
    scenarios.json
    lessons/week-1.json … week-4.json
    audio/                   (generated, git-ignored, copied to frontend/public/audio/a1/)
```

### 8.2 Bundle format

`POST /admin/content/import/preview` and `POST /admin/content/import` accept one JSON bundle (same preview/commit pattern as the vocabulary import). Everything is upserted by slug.

```json
{
  "version": 1,
  "courseSlug": "foundation-english",
  "cefrLevel": "A1",
  "grammarPoints": [ { "slug": "g1-to-be", "titleVi": "Động từ to be", "...": "..." } ],
  "phonemes": [ { "symbol": "iː", "kind": "VOWEL", "...": "..." } ],
  "passages": [ { "slug": "a1-w1-greetings-dialogue", "genre": "DIALOGUE", "...": "..." } ],
  "scenarios": [ { "slug": "a1-first-day", "role": "a friendly new colleague", "task": "...", "...": "..." } ],
  "topics": [
    {
      "slug": "a1-week-1", "title": "Week 1 - Meeting People", "track": "CORE",
      "lessons": [
        {
          "slug": "a1-w1-l1-greetings", "title": "Greetings",
          "activities": [
            { "type": "PRONUNCIATION", "slug": "sounds", "title": "/iː/ and /ɪ/",
              "content": { "phonemes": ["iː","ɪ"] },
              "exercises": [ { "type": "MINIMAL_PAIR", "prompt": "Bạn nghe thấy từ nào?",
                               "payload": { "...": "..." }, "answer": { "correct": "b" },
                               "explanationVi": "...", "skillTag": "sound:iː" } ] },
            { "type": "GRAMMAR", "slug": "grammar", "grammarPointSlug": "g1-to-be", "exercises": [] },
            { "type": "SPEAKING", "slug": "speaking", "scenarioSlug": "a1-first-day" }
          ]
        }
      ]
    }
  ]
}
```

Validation (preview reports per item): unknown references (grammarPointSlug, passageSlug, scenarioSlug, vocabularySlugs), duplicate slugs, exercise payload/answer shape per type, MULTIPLE_CHOICE correct id present in options, at least one accepted answer.

### 8.3 Tools

| Tool | Task | What it does |
|---|---|---|
| `cmd/contentgen` | 74 + content | AI-generates draft exercises (§6.6) into a bundle file for review |
| `cmd/tts` | D7 | Generates dialogue/sentence audio (OpenAI TTS or macOS `say`) and fills `segments_json` timings |
| Audio import (admin page) | 64 | Upload mp3 → Whisper (`verbose_json`, segment timestamps) → passage draft |
| PDF / image import (admin page) | 65 | Upload pages → vision model extracts exercises into a bundle draft |

### 8.4 Sources (personal study)

Grammar: *Essential Grammar in Use* (units for A1 points G1-G14; A2 points G15-G24 from the same book and *English Grammar in Use* for review). A2 vocabulary: CEFR-J Wordlist A2 entries. A2 listening/reading: *English File Pre-intermediate*, BBC Learning English *6 Minute English*, VOA Learning English Level 2. Listening/reading: *English File Elementary* audio + transcripts, BBC Learning English, VOA Learning English. Pronunciation: *Ship or Sheep?*, *English Pronunciation in Use Elementary*. Sentences: Tatoeba. Everything imported is stored with `source` so it can be traced.

---

## 9. API Summary

All endpoints are under `/api/v1`, protected unless noted, using the standard response envelope. Admin endpoints use `middleware.RequireAdmin()`.

| Method | Path | Task | Purpose |
|---|---|---|---|
| GET | `/courses` | 49 | Published courses with progress summary |
| PATCH | `/me/active-course` | 49 | `{ "courseId": 2 }` |
| GET | `/roadmap?courseSlug=` | 49 | Existing roadmap, scoped to a course, with `cefrLevel` and `track` |
| GET | `/lessons/:lessonId/activities` | 50 | Activities + user progress (no exercise answers) |
| GET | `/activities/:activityId` | 51 | Activity detail, exercises with `payload` only, linked grammar point / passage / scenario |
| POST | `/activities/:activityId/answers` | 51 | Check one exercise (§5.1) → `{ isCorrect, scoreRatio, correctAnswer, explanationVi }` |
| POST | `/activities/:activityId/complete` | 52 | Close the attempt → score, status, XP, lesson completion |
| GET | `/grammar-points/:slug` | 54 | Theory card + user mastery |
| GET | `/grammar-points` | 56 | List with mastery, weakest first option |
| GET | `/phonemes` · `/phonemes/:symbol` | 57 | IPA chart and sound cards with user accuracy |
| GET | `/passages/:passageId` | 60 | Text, audio, segments, glossary |
| POST | `/writing/submissions` | 66 | `{ activityId, text }` → AI report |
| POST | `/writing/submissions/:id/rewrite` | 66 | `{ text }` → completes when no new mistakes |
| POST | `/ai-conversations/sessions` | 69 | `{ scenarioSlug, activityId? }` start a session |
| POST | `/ai-conversations/sessions/:id/messages` | 69 | Chat turn (replaces scenario-level thread for sessions) |
| POST | `/ai-conversations/sessions/:id/hint` | 70 | Vietnamese hint |
| POST | `/ai-conversations/sessions/:id/finish` | 69 | Feedback report, XP, mistakes |
| POST | `/pronunciation/assess` | 71 | multipart `audio` + `referenceText` (+ `exerciseId`) → scores |
| POST | `/exercises/:exerciseId/long-turn` | 89 | multipart `audio` or `transcript` → long-turn feedback (§6.8) |
| GET | `/mistakes` · PATCH `/mistakes/:id` | 73 | Mistake log, mark fixed |
| POST | `/practice/generate` | 74 | AI extra practice for a skill tag (cached per user/day) |
| GET | `/foundation/summary?level=A1` | 76 | Per-skill progress and A1 checklist |
| POST | `/admin/content/import/preview` · `/admin/content/import` | 53 | Content bundle import |
| POST | `/admin/passages/transcribe` | 64 | Whisper import |
| POST | `/admin/content/extract` | 65 | PDF/image extraction |

Error codes added: `ACTIVITY_LOCKED`, `EXERCISE_NOT_IN_ACTIVITY`, `INVALID_ANSWER_SHAPE`, `AI_UNAVAILABLE`, `AI_LIMIT_REACHED`, `SESSION_FINISHED`, `AUDIO_INVALID`, `NOT_LONG_TURN`, `NO_SPEECH`, `TALK_TOO_SHORT`.

---

## 10. Frontend

| Route | Page | Task |
|---|---|---|
| `/roadmap` | course switcher, CEFR band labels, CORE weeks + VOCABULARY library | 49 |
| `/lessons/:lessonId/learn` | **Lesson Player**: stepper of activities, resumes at first unfinished one | 52 |
| `/grammar` · `/grammar/:slug` | grammar list with mastery, theory card | 54, 56 |
| `/pronunciation` · `/pronunciation/:symbol` | IPA chart, sound card | 57 |
| `/mistakes` | mistake log and review | 73 |
| `/foundation` | A1 dashboard; level tabs A1/A2 | 76, 83 |

Components (in `src/features/`): `activity/` (player shell, progress, result), `exercise/` (one renderer per exercise type, registered in a map keyed by type), `audio/` (player with speed, sentence replay, blurred transcript; reuses `lib/pronunciation.ts`), `writing/` (editor, diff view), `speaking/` (existing session page upgraded), `pronunciation/` (recorder, coloured IPA).

UI language: instructions and feedback in Vietnamese, content in English.

---

## 11. Open Questions

- Azure free tier (5 audio hours/month) is enough for one learner; confirm before Task 71.
- Whether CHECKPOINT failures should re-lock the following week or only block it (current rule: only block).
- A2 syllabus in §2.4; B1 syllabus drafted in §2.6 (16 weeks, bridge to IELTS); B2 is not yet defined.
- Long-turn pronunciation feedback is word-level only (OpenAI scoring); fluency is judged from the transcript and the speaking time.
- A2 Week 1 locked until A1 is finished (current rule); the fast track (§2.5) is the way to go faster.
- With OpenAI pronunciation scoring (word-level only), A2 connected-speech items are checked by listening exercises, not by recording.
