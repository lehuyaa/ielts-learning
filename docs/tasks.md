# Task Breakdown - React + Go Gin + MySQL + GORM

## 1. Guiding Rule for Codex / AI Agent

Do not ask the AI to build everything at once.

Bad prompt:

```txt
Build the IELTS app.
```

Good prompt:

```txt
Implement Task 04 only. Follow docs/prd.md, docs/database.md, docs/api.md, docs/architecture.md, and AGENTS.md. Do not modify unrelated files.
```

Frontend UI task rule:

- Every frontend UI task must be checked against `docs/ui-review-checklist.md` before completion.
- Every frontend UI task must be checked against `docs/design-review-checklist.md` before completion.
- Every frontend UI task must check `docs/screenshots/README.md` when it exists.
- For every frontend UI task, analyze the reference screenshot in `docs/screenshots/` before coding when one exists.
- The screenshot is the source of truth for layout, section order, component hierarchy, spacing hierarchy, typography hierarchy, colors, and interaction placement.
- Do not redesign a page when a screenshot exists.
- The final task summary should mention that the UI review checklist was considered for frontend UI work.
- The final task summary should mention screenshot/design review and report visual differences before marking frontend UI work complete.

Validation contract rule:

- Every task that implements a user-facing form must check `docs/validation-contracts.md` before implementation.
- If the form does not have a validation contract, add one before implementing the form.
- If the form submits to the backend, implement both frontend Zod validation and backend request DTO validation from the same contract.
- Never implement validation on only one side for backend-submitted forms.
- Any validation change must update `docs/validation-contracts.md`, the frontend Zod schema, and backend request DTO validation.

Frontend API consumption rule:

- Every frontend task that consumes backend APIs must use React Query.
- Do not fetch API data inside `useEffect`.
- Do not manage loading/error state manually with `useState` + `useEffect` when React Query can handle it.
- API modules must stay in `frontend/src/api`.
- React Query hooks should live in the relevant feature folder, for example `frontend/src/features/roadmap/hooks/useRoadmap.ts`.
- Pages and components should consume React Query hooks instead of calling API modules directly.

Backend Swagger/OpenAPI rule:

- Every backend API task must add Swagger annotations above each Gin handler.
- Protected endpoints must include `@Security BearerAuth`.
- Annotations must document summary, description, tags, path params, query params, request body, success response, and error responses as applicable.
- Request and response DTO changes must be reflected in Swagger annotations.
- After adding or changing endpoints, Swagger docs must be regeneratable with:

```bash
cd backend
swag init -g cmd/api/main.go
```

- Backend API task acceptance criteria must include:
  - Swagger annotations are added.
  - Protected endpoints include BearerAuth.
  - `swagger.json` and `swagger.yaml` can be regenerated.
  - Endpoint appears in Swagger UI.
  - Endpoint can be imported into Postman through `swagger.json`.

---

## 2. Milestone 1 - Project Setup

### Task 01 - Create Monorepo Structure

Goal:

Create base project folders.

Structure:

```txt
ielts-vocab-app/
├── frontend/
├── backend/
├── docs/
├── AGENTS.md
├── docker-compose.yml
└── README.md
```

Acceptance criteria:

- Root structure exists
- README explains how to run frontend/backend/database

---

### Task 02 - Setup Frontend React App

Goal:

Create React.js app with Vite and TypeScript.

Requirements:

- Vite
- React
- TypeScript
- Tailwind CSS
- ESLint
- react-router-dom
- axios
- @tanstack/react-query

Acceptance criteria:

- `pnpm dev` runs frontend
- Home page loads
- Tailwind works
- Shared frontend folders exist:
  - `src/api`
  - `src/contexts`
  - `src/types`

---

### Task 03 - Setup shadcn/ui and Base Components

Install and configure:

- shadcn/ui
- lucide-react
- class-variance-authority
- clsx
- tailwind-merge
- react-hook-form
- zod
- @hookform/resolvers

Acceptance criteria:

- Button component works
- Card component works
- Badge component works
- Input component works
- Form component works

---

### Task 04 - Setup Backend Go Gin App

Goal:

Create Go backend project.

Requirements:

- Gin server
- Health check endpoint
- CORS middleware
- Environment config
- Basic logger

Endpoint:

```txt
GET /health
```

Response:

```json
{
  "status": "ok"
}
```

Acceptance criteria:

- `go run ./cmd/api` starts server
- `/health` works
- CORS allows frontend origin

---

### Task 05 - Setup MySQL with Docker Compose

Goal:

Create MySQL local environment.

Requirements:

- docker-compose.yml
- MySQL 8
- Database: ielts_vocab
- Root password: password for local dev

Acceptance criteria:

- `docker compose up -d` starts MySQL
- Backend can connect to MySQL

---

## 3. Milestone 2 - Database and Seed

### Task 06 - Add GORM Models

Goal:

Implement GORM models from `docs/database.md`.

Requirements:

- Create `backend/internal/models`
- Add all core models
- Add enum string constants
- Add JSON fields for synonyms/antonyms/collocations

Acceptance criteria:

- Backend compiles
- Models match database docs

---

### Task 07 - Setup GORM MySQL Connection and AutoMigrate

Goal:

Connect backend to MySQL and migrate schema.

Requirements:

- `backend/internal/database/mysql.go`
- `backend/internal/database/migrate.go`
- AutoMigrate all models

Acceptance criteria:

- Backend connects to MySQL
- Tables are created
- No migration error

---

### Task 08 - Seed Initial Data

Goal:

Create seed data.

Requirements:

- Course
- Band levels
- Topics
- Lessons
- Vocabulary
- LessonVocabulary
- Quiz questions
- Quiz options
- Achievements
- Demo user

Acceptance criteria:

- Seed command works
- At least 50 vocabulary items exist
- Demo user can login later

---

## 4. Milestone 3 - Auth

### Task 09 - Backend Auth APIs

Implement:

```txt
POST /api/v1/auth/register
POST /api/v1/auth/login
GET  /api/v1/auth/me
```

Requirements:

- bcrypt password hashing
- JWT generation
- Auth middleware
- Validation
- Backend request DTO validation must match `docs/validation-contracts.md`
- Return field-level validation errors for validation failures
- Standard response shape

Acceptance criteria:

- User can register
- User can login
- Protected me endpoint works with JWT
- Password hash is never returned
- Register/Login backend validation matches the auth validation contracts
- Swagger annotations are added.
- Protected endpoints include BearerAuth.
- `swagger.json` and `swagger.yaml` can be regenerated.
- Endpoints appear in Swagger UI.
- Endpoints can be imported into Postman through `swagger.json`.

---

### Task 10 - Frontend Auth Pages

Create:

- Register page
- Login page
- Auth context in `frontend/src/contexts/auth`
- ProtectedRoute
- Logout
- Shared axios instance in `frontend/src/api/api.ts`
- Auth API module in `frontend/src/api/auth.ts`
- Shared auth types in `frontend/src/types/auth.ts`
- Check `docs/validation-contracts.md`
- Frontend Zod schemas must match the Register/Login validation contracts

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.

Acceptance criteria:

- User can register from frontend
- User can login from frontend
- Token is stored
- Protected routes redirect if not logged in
- Logout works
- Frontend API calls use axios only
- No frontend code uses `fetch`
- No shared types are placed in feature folders
- Register/Login frontend validation matches the auth validation contracts
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

## 5. Milestone 4 - Layout and Core UI

### Task 11 - Frontend Layouts

Create:

- Marketing layout
- Auth layout
- Dashboard layout
- Sidebar
- Topbar

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.

Acceptance criteria:

- `/` uses marketing layout
- `/login` and `/register` use auth layout
- `/dashboard` uses dashboard layout
- Responsive navigation works
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

### Task 12 - Landing Page

Create landing page based on design system.

Sections:

- Hero
- Stats
- Features
- Roadmap preview
- Testimonials
- Pricing placeholder
- Footer

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.

Acceptance criteria:

- Looks polished
- CTA buttons work
- Responsive
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

### Task 13 - Roadmap Page UI

Frontend page:

```txt
/roadmap
```

Goal:

Create the main learning roadmap page using mock data first.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Use the existing Dashboard layout.
- Show band levels:
  - Band 5.0
  - Band 6.0
  - Band 7.0
  - Band 8.0
- Show topic cards under each band.
- Show topic locked, unlocked, in-progress, and completed states.
- Show topic progress percentage.
- Topic cards route to `/topics/:topicId`.
- Use polished UI based on `docs/design-system.md`.
- Check `docs/ui-review-checklist.md`.
- Use mock data only in this task.
- Do not implement backend API in this task.
- Do not implement Topic Detail, Lesson Detail, quiz, or flashcard functionality.

Acceptance criteria:

- User can open `/roadmap`.
- Roadmap is visually clear and responsive.
- Locked topics are visually disabled.
- Completed topics show a clear completed state.
- Mock data structure is easy to replace with real API data later.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

### Task 14 - Roadmap API

Backend endpoint:

```txt
GET /api/v1/roadmap
```

Goal:

Return real roadmap data from MySQL.

Requirements:

- Protected endpoint.
- Use authenticated user ID from JWT context.
- Return course.
- Return band levels.
- Return topics.
- Return topic progress.
- Return locked/unlocked/completed states.
- Return progress percentages.
- Avoid hardcoded user ID.
- Avoid N+1 query problems where reasonable.
- Use standard API response shape.

Acceptance criteria:

- Endpoint returns nested roadmap data.
- Works for demo user.
- Uses authenticated user topic progress.
- Does not expose unrelated user data.
- Frontend can consume the response directly in Task 15.
- Swagger annotations are added.
- Protected endpoint includes BearerAuth.
- `swagger.json` and `swagger.yaml` can be regenerated.
- Endpoint appears in Swagger UI.
- Endpoint can be imported into Postman through `swagger.json`.

---

### Task 15 - Connect Roadmap Page to API

Frontend page:

```txt
/roadmap
```

Goal:

Replace roadmap mock data with real backend data.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Add roadmap API function in `frontend/src/api/roadmap.ts`.
- Add shared roadmap types in `frontend/src/types/roadmap.ts`.
- Use axios through the shared API client.
- Do not use fetch.
- Show loading state.
- Show error state.
- Show empty state if no roadmap data exists.
- Keep existing UI from Task 13.
- Topic cards navigate to `/topics/:topicId`.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- Roadmap page fetches real API data.
- Loading and error states work.
- The page remains responsive.
- No mock roadmap data remains in production page logic.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

## 6. Milestone 5 - Lesson and Vocabulary

### Task 16 - Lesson Detail Page UI

Frontend page:

```txt
/lessons/:lessonId
```

Goal:

Create the lesson detail page using mock data first.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Use Dashboard layout.
- Show lesson title.
- Show topic/band information.
- Show lesson description.
- Show estimated minutes.
- Show required score.
- Show XP reward if available.
- Show vocabulary preview list.
- Show progress card.
- Show CTA buttons:
  - Start Flashcards
  - Start Quiz
- Show right sidebar summary.
- Use mock data only in this task.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- User can open `/lessons/:lessonId`.
- Page looks polished and responsive.
- CTA buttons route to expected pages:
  - `/lessons/:lessonId/flashcards`
  - `/lessons/:lessonId/quiz`
- No backend integration required yet.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

### Task 17 - Topic Detail / Lesson List UI

Frontend page:

```txt
/topics/:topicId
```

Goal:

Create the Topic Detail page using mock data first.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Use Dashboard layout.
- Show topic title, icon, band, and description.
- Show topic progress.
- Show statistics:
  - Progress percentage
  - Completed lessons
  - Total XP
- Show lesson list.
- Show locked lessons.
- Show unlocked lessons.
- Show in-progress lessons.
- Show completed lessons.
- Lesson cards route to `/lessons/:lessonId`.
- Use mock data only in this task.
- Do not integrate backend API.
- Do not modify Lesson Detail UI except for route compatibility if needed.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- User can open `/topics/:topicId`.
- Page closely matches the Topic Detail screenshot.
- Lesson cards route to Lesson Detail.
- Locked lessons are visually disabled and show unlock reason when available.
- In-progress lessons show progress percentage.
- Page is responsive.
- No backend integration required yet.

---

### Task 18 - Topic Detail API

Backend endpoint:

```txt
GET /api/v1/topics/:topicId
```

Goal:

Return Topic Detail data from MySQL.

Requirements:

- Protected endpoint.
- Use authenticated user ID from JWT context.
- Return topic metadata.
- Return parent band level.
- Return topic summary:
  - progressPercentage
  - completedLessons
  - totalLessons
  - totalXP
- Return lessons for the topic.
- Return lesson status:
  - LOCKED
  - UNLOCKED
  - IN_PROGRESS
  - COMPLETED
- Return lesson card fields:
  - id
  - title
  - description
  - wordCount
  - estimatedMinutes
  - xpReward
  - status
  - progressPercentage
  - lockedReason
- Query progress only for authenticated user.
- Avoid hardcoded user ID.
- Avoid N+1 query problems where reasonable.
- Use standard API response shape.

Acceptance criteria:

- Endpoint returns Topic Detail data.
- Works for demo user.
- Uses authenticated user progress.
- Does not expose unrelated user data.
- Missing topic returns NOT_FOUND.
- Frontend can consume the response directly in Task 19.
- Swagger annotations are added.
- Protected endpoint includes BearerAuth.
- `swagger.json` and `swagger.yaml` can be regenerated.
- Endpoint appears in Swagger UI.
- Endpoint can be imported into Postman through `swagger.json`.

---

### Task 19 - Connect Topic Detail API

Frontend page:

```txt
/topics/:topicId
```

Goal:

Replace Topic Detail mock data with real backend data.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Add topic API function in `frontend/src/api/topic.ts`.
- Add shared topic types in `frontend/src/types/topic.ts`.
- Add React Query hook in `frontend/src/features/topic/hooks/useTopicDetail.ts`.
- Use axios through shared API client.
- Do not use fetch.
- Show loading state.
- Show error state.
- Show not found/empty state.
- Keep existing UI from Task 17.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- Topic Detail page fetches real API data.
- Loading and error states work.
- Lesson cards route correctly to `/lessons/:lessonId`.
- No mock topic data remains in production page logic.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

### Task 20 - Lesson Detail API

Backend endpoints:

```txt
GET  /api/v1/lessons/:lessonId
POST /api/v1/lessons/:lessonId/start
```

Goal:

Return lesson detail and allow starting a lesson.

Requirements:

- Protected endpoints.
- Use authenticated user ID from JWT context.
- `GET /lessons/:lessonId` returns:
  - lesson detail
  - topic
  - band level
  - vocabulary list
  - user lesson progress
  - user vocabulary progress where available
- `POST /lessons/:lessonId/start`:
  - creates or updates user_lesson_progresses
  - sets status to IN_PROGRESS when appropriate
  - sets started_at if not already set
  - sets last_studied_at
- Handle locked lessons if lock logic already exists.
- Use standard API response shape.

Acceptance criteria:

- Lesson loads from database.
- Start endpoint updates progress.
- No hardcoded user ID.
- Missing lesson returns NOT_FOUND.
- Swagger annotations are added.
- Protected endpoints include BearerAuth.
- `swagger.json` and `swagger.yaml` can be regenerated.
- Endpoints appear in Swagger UI.
- Endpoints can be imported into Postman through `swagger.json`.

---

### Task 21 - Connect Lesson Detail Page to API

Frontend page:

```txt
/lessons/:lessonId
```

Goal:

Replace mock lesson data with real API data.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Add lesson API functions in `frontend/src/api/lesson.ts`.
- Add shared lesson types in `frontend/src/types/lesson.ts`.
- Use axios through shared API client.
- Do not use fetch.
- Show loading state.
- Show error state.
- Show not found/empty state.
- Start button should call `POST /lessons/:lessonId/start` if needed.
- Keep existing UI from Task 16.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- Lesson detail page fetches real API data.
- Start lesson action works.
- CTA buttons route correctly.
- No mock lesson data remains in production page logic.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

### Task 22 - Vocabulary List and Detail UI

Frontend pages:

```txt
/vocabulary
/vocabulary/:vocabularyId
```

Goal:

Create vocabulary browsing UI and the full Vocabulary Detail / Word Detail page using mock data first.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- `/vocabulary/:vocabularyId` must match `docs/screenshots/vocabulary-detail.png` when that screenshot exists.
- Keep Lesson Detail vocabulary cards; they are still used for lesson learning.
- Lesson Detail "Full Detail" actions can route to `/vocabulary/:vocabularyId`.

Vocabulary list page:

- Search input.
- Difficulty filter.
- Band filter if useful.
- Vocabulary cards or table.
- Difficulty badges.
- Progress/status badges.
- Empty state.
- Responsive layout.

Vocabulary detail page:

- Top navigation with back button.
- Word hero section.
- Topic badge.
- Band badge.
- Word title.
- IPA.
- Part of speech.
- Listen button placeholder.
- Rating/frequency visual.
- Tabs:
  - Meaning
  - Examples
  - Synonyms
  - Collocations
  - IELTS Usage
- Meaning cards.
- Related forms.
- Quick actions sidebar:
  - Add to Flashcards
  - Practice in Quiz
- Word stats:
  - IELTS Band
  - Frequency
  - Topic
  - User Status
- Mastery Score card.
- Synonyms.
- Antonyms.
- Collocations.
- IELTS usage.
- User progress status placeholder.

Use mock data only in this task.

Acceptance criteria:

- `/vocabulary` page works with mock data.
- `/vocabulary/:vocabularyId` page works with mock data.
- Vocabulary Detail page matches `docs/screenshots/vocabulary-detail.png` when available.
- Lesson Detail vocabulary cards are not removed.
- Full Detail navigation path is supported from Lesson Detail to Vocabulary Detail when applicable.
- UI is responsive.
- Check `docs/ui-review-checklist.md`.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

### Task 23 - Vocabulary APIs

Backend endpoints:

```txt
GET /api/v1/vocabularies
GET /api/v1/vocabularies/:vocabularyId
```

Goal:

Return vocabulary list and vocabulary detail from database.

Requirements:

- Protected endpoints.
- Use authenticated user ID from JWT context.
- Support query params:
  - q
  - difficulty
  - targetBand
  - status
  - page
  - limit
- Return pagination metadata.
- Include user progress status where available.
- Detail endpoint returns full vocabulary data.
- Never expose unrelated user data.

Acceptance criteria:

- Search works.
- Filters work.
- Pagination works.
- Detail endpoint works.
- Works for demo user.
- Swagger annotations are added.
- Protected endpoints include BearerAuth.
- `swagger.json` and `swagger.yaml` can be regenerated.
- Endpoints appear in Swagger UI.
- Endpoints can be imported into Postman through `swagger.json`.

---

### Task 24 - Connect Vocabulary Pages to API

Frontend pages:

```txt
/vocabulary
/vocabulary/:vocabularyId
```

Goal:

Replace mock vocabulary data with real backend data.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Add vocabulary API functions in `frontend/src/api/vocabulary.ts`.
- Add shared vocabulary types in `frontend/src/types/vocabulary.ts`.
- Use axios through shared API client.
- Do not use fetch.
- Search and filters update API query params.
- Show loading, error, and empty states.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- Vocabulary pages load real API data.
- Search and filters work.
- Pagination works if implemented.
- No mock vocabulary data remains in production page logic.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

## 7. Milestone 6 - Flashcards and Review

### Task 25 - Flashcard Learning UI

Frontend pages:

```txt
/lessons/:lessonId/flashcards
/reviews
```

Goal:

Create flashcard learning and review UI using mock data first.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Show one card at a time.
- Front side:
  - word
  - IPA
  - part of speech if available
- Back side:
  - meaning
  - example
  - synonyms/collocations if available
- Show flip/show meaning behavior.
- Show session progress bar.
- Rating buttons:
  - Again
  - Hard
  - Good
  - Easy
- Show completion summary.
- Use mock data only in this task.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- User can complete a mock flashcard session.
- UI is focused and responsive.
- No backend integration required yet.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

### Task 26 - Flashcard and Review APIs

Backend endpoints:

```txt
GET  /api/v1/lessons/:lessonId/flashcards
GET  /api/v1/reviews/due
POST /api/v1/flashcards/review
```

Goal:

Return flashcards and save review progress.

Requirements:

- Protected endpoints.
- Use authenticated user ID from JWT context.
- `GET /lessons/:lessonId/flashcards` returns lesson vocabulary.
- `GET /reviews/due` returns vocabulary where next_review_at <= now.
- `POST /flashcards/review` saves rating:
  - AGAIN
  - HARD
  - GOOD
  - EASY
- Update:
  - status
  - review_count
  - correct_count
  - wrong_count
  - last_rating
  - last_reviewed_at
  - next_review_at
  - learned_at/mastered_at when appropriate
- Update daily activity if implemented.
- Add XP event if XP system already exists.
- Use GORM transaction where appropriate.

Acceptance criteria:

- Review due endpoint works.
- Flashcard review updates user_vocabulary_progresses.
- Spaced repetition follows `docs/database.md`.
- No hardcoded user ID.
- Swagger annotations are added.
- Protected endpoints include BearerAuth.
- `swagger.json` and `swagger.yaml` can be regenerated.
- Endpoints appear in Swagger UI.
- Endpoints can be imported into Postman through `swagger.json`.

---

### Task 27 - Connect Flashcard Pages to API

Frontend pages:

```txt
/lessons/:lessonId/flashcards
/reviews
```

Goal:

Replace mock flashcard data with real backend data.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Add flashcard API functions in `frontend/src/api/flashcard.ts`.
- Add shared flashcard/progress types in:
  - `frontend/src/types/flashcard.ts`
  - `frontend/src/types/progress.ts`
- Use axios through shared API client.
- Do not use fetch.
- Submit rating after each card.
- Show loading, error, and empty states.
- If no reviews are due, show a positive empty state.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- Lesson flashcards load from API.
- Review due cards load from API.
- Ratings are saved.
- Session summary works with real data.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

## 8. Milestone 7 - Quiz

### Task 28 - Quiz Page UI

Frontend page:

```txt
/lessons/:lessonId/quiz
```

Goal:

Create quiz UI using mock data first.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Multiple choice question card.
- Question progress indicator.
- Options A/B/C/D.
- Selected answer state.
- Next button.
- Submit button.
- Score/result screen.
- Passed/failed state.
- Timer placeholder if designed.
- Use mock data only in this task.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- User can complete a mock quiz.
- Result screen shows score.
- UI is responsive.
- No backend integration required yet.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

### Task 29 - Quiz APIs

Backend endpoints:

```txt
GET  /api/v1/lessons/:lessonId/quiz
POST /api/v1/lessons/:lessonId/quiz/submit
```

Goal:

Return quiz questions and grade quiz submission.

Requirements:

- Protected endpoints.
- Use authenticated user ID from JWT context.
- GET endpoint:
  - returns questions and options
  - must not expose `is_correct`
- Submit endpoint:
  - accepts selected answers
  - calculates score on backend
  - returns result details
  - saves user_quiz_attempts
  - completes lesson if score >= required_score
  - updates user_lesson_progresses
  - unlocks next lesson if implemented
  - updates daily activity if implemented
  - creates XP events if XP system already exists
- Use GORM transaction for submit flow.

Acceptance criteria:

- Correct answers are hidden before submit.
- Score is calculated correctly.
- Quiz attempt is saved.
- Lesson completion works.
- No hardcoded user ID.
- Swagger annotations are added.
- Protected endpoints include BearerAuth.
- `swagger.json` and `swagger.yaml` can be regenerated.
- Endpoints appear in Swagger UI.
- Endpoints can be imported into Postman through `swagger.json`.

---

### Task 30 - Connect Quiz Page to API

Frontend page:

```txt
/lessons/:lessonId/quiz
```

Goal:

Replace mock quiz data with real backend data.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Add quiz API functions in `frontend/src/api/quiz.ts`.
- Add shared quiz types in `frontend/src/types/quiz.ts`.
- Use axios through shared API client.
- Do not use fetch.
- Submit answers to backend.
- Show loading, error, and empty states.
- Show result from backend response.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- Quiz page loads real questions.
- Correct answers are not visible before submit.
- Submit returns real score.
- Passed/failed state works.
- Lesson completion can be verified after passing.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

## 9. Milestone 8 - Dashboard and Profile

### Task 31 - Dashboard Page UI

Frontend page:

```txt
/dashboard
```

Goal:

Create dashboard UI using mock data first.

Components:

- Welcome card.
- Continue learning card.
- Today's progress card.
- Review due card.
- Current streak card.
- Target band progress.
- XP/level summary.
- Quick actions.
- Recent activity.
- Vocabulary statistics.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Use Dashboard layout.
- Use mock data only in this task.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- Dashboard looks polished and responsive.
- User has clear next action.
- No backend integration required yet.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

### Task 32 - Dashboard API

Backend endpoint:

```txt
GET /api/v1/dashboard/summary
```

Goal:

Return dashboard summary from real user data.

Requirements:

- Protected endpoint.
- Use authenticated user ID from JWT context.
- Return:
  - user summary
  - words learned today
  - review due count
  - current streak
  - total words learned
  - lessons completed
  - mastery percentage
  - target band progress
  - XP/level
  - recent activity placeholder or real data if available
- No hardcoded user ID.

Acceptance criteria:

- Endpoint returns dashboard data.
- Works for demo user.
- Response is directly usable by frontend.
- Swagger annotations are added.
- Protected endpoint includes BearerAuth.
- `swagger.json` and `swagger.yaml` can be regenerated.
- Endpoint appears in Swagger UI.
- Endpoint can be imported into Postman through `swagger.json`.

---

### Task 33 - Connect Dashboard Page to API

Frontend page:

```txt
/dashboard
```

Goal:

Replace dashboard mock data with real backend data.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Add dashboard API functions in `frontend/src/api/dashboard.ts`.
- Add shared dashboard types in `frontend/src/types/dashboard.ts`.
- Use axios through shared API client.
- Do not use fetch.
- Show loading, error, and empty states.
- Keep existing UI from Task 31.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- Dashboard fetches real data.
- Review due card reflects backend data.
- Progress numbers reflect backend data.
- No mock dashboard data remains in production page logic.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

### Task 34 - Profile Page UI

Frontend page:

```txt
/profile
```

Goal:

Create profile page UI using mock data first.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Profile card.
- Avatar.
- Name/email/username.
- Target band.
- Current level.
- Total XP.
- Current streak.
- Longest streak.
- Lessons completed.
- Words mastered.
- Achievements grid.
- Learning heatmap placeholder.
- Edit profile form if designed.
- If edit form is implemented, check `docs/validation-contracts.md` first.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- Profile page looks polished and responsive.
- Edit profile form follows validation contract if present.
- No backend integration required yet.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

### Task 35 - Profile APIs

Backend endpoints:

```txt
GET   /api/v1/me/profile
PATCH /api/v1/me/profile
```

Goal:

Return and update user profile.

Requirements:

- Protected endpoints.
- Use authenticated user ID from JWT context.
- Return:
  - user profile
  - stats
  - achievements
  - activity summary if available
- For update:
  - Check `docs/validation-contracts.md`.
  - If profile update contract does not exist, add it before implementing.
  - Backend request DTO validation must match the profile validation contract.
  - Allow updating name, username, target_band, timezone, locale if supported.
- Return field-level validation errors for validation failures.

Acceptance criteria:

- Profile loads real data.
- Profile update works.
- Validation matches contract.
- No hardcoded user ID.
- Swagger annotations are added.
- Protected endpoints include BearerAuth.
- `swagger.json` and `swagger.yaml` can be regenerated.
- Endpoints appear in Swagger UI.
- Endpoints can be imported into Postman through `swagger.json`.

---

### Task 36 - Connect Profile Page to API

Frontend page:

```txt
/profile
```

Goal:

Replace profile mock data with real backend data.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.
- Add profile API functions in `frontend/src/api/profile.ts`.
- Add shared profile/user types in:
  - `frontend/src/types/profile.ts`
  - `frontend/src/types/user.ts`
- Use axios through shared API client.
- Do not use fetch.
- If edit form exists:
  - use Zod schema matching `docs/validation-contracts.md`
  - show field-level errors
- Show loading, error, and empty states.
- Check `docs/ui-review-checklist.md`.

Acceptance criteria:

- Profile page loads real API data.
- Profile update works if implemented.
- Validation matches contract.
- No mock profile data remains in production page logic.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

## 10. Milestone 9 - Gamification and Activity

### Task 37 - XP System

Goal:

Implement XP event tracking.

Requirements:

- Use `user_xp_events`.
- Award XP for:
  - flashcard review if defined
  - quiz correct answer if defined
  - lesson completed
  - achievement unlocked
- Update `users.total_xp`.
- Recalculate `users.level`.
- Use simple MVP formula:

```txt
level = floor(total_xp / 200) + 1
```

Acceptance criteria:

- XP events are recorded.
- User total XP updates.
- Level updates correctly.
- No duplicate XP for the same one-time event.

---

### Task 38 - Achievement System

Goal:

Unlock achievements based on user actions.

Requirements:

- Use achievements and user_achievements.
- Initial achievements:
  - First Lesson
  - 7 Day Streak
  - 100 Words Learned
  - Education Master
- Achievement unlock should be idempotent.
- Achievement unlock may create notification and XP event if supported.

Acceptance criteria:

- Achievement unlocks once.
- Profile can display unlocked achievements.
- No duplicate user_achievements records.

---

### Task 39 - Daily Activity and Streak

Goal:

Track daily learning activity and streak.

Requirements:

- Use daily_activities.
- Use user timezone when calculating activity date.
- Track:
  - words learned
  - words reviewed
  - quizzes taken
  - lessons done
  - active minutes if available
  - XP earned
- Update:
  - users.current_streak
  - users.longest_streak
  - users.last_active_at

Acceptance criteria:

- Studying today creates/updates daily activity.
- Current streak updates correctly.
- Longest streak updates correctly.
- Dashboard can read streak and daily stats.

---

### Task 40 - Notifications

Goal:

Implement basic notifications.

Requirements:

- Use notifications table.
- Create notifications for:
  - achievement unlocked
  - review due reminder if implemented
  - streak milestone if implemented
- Add endpoints if needed:
  - GET /api/v1/notifications
  - PATCH /api/v1/notifications/:id/read
- Frontend topbar notification button can show unread count if API exists.

Acceptance criteria:

- Notifications can be created.
- User can fetch notifications.
- User can mark notification as read.
- No unrelated user notifications are exposed.

---

## 11. Milestone 10 - Polish and QA

### Task 41 - Global Frontend Error Handling

Requirements:

- Improve axios interceptor behavior.
- Handle 401 globally.
- Show user-friendly errors.
- Avoid duplicate error handling.
- Keep auth logout behavior safe.

Acceptance criteria:

- Expired token redirects or logs out consistently.
- API errors show useful messages.
- No app crash on API failure.

---

### Task 42 - Loading, Empty, and Error States

Add or refine:

- Skeletons.
- Empty states.
- Error states.
- Toasts.

Requirements:

- Analyze the reference screenshot before coding if one exists.
- The screenshot is the source of truth.
- Do not redesign the page.

Acceptance criteria:

- No page feels broken while loading.
- Empty data has clear CTA.
- API errors show useful messages.
- All main pages follow `docs/ui-review-checklist.md`.
- Layout closely matches screenshot if one exists.
- Typography hierarchy matches screenshot if one exists.
- Spacing hierarchy matches screenshot if one exists.
- Responsive behavior remains correct.

---

### Task 43 - Final QA

Checklist:

- Register.
- Login.
- Dashboard.
- Roadmap.
- Topic detail.
- Lesson detail.
- Vocabulary list.
- Vocabulary detail.
- Flashcards.
- Review due.
- Quiz.
- Profile.
- Logout.

Acceptance criteria:

- Main happy path works end-to-end.
- Frontend uses axios only.
- No frontend code uses fetch.
- Frontend API data is fetched through React Query.
- Validation contracts are respected.
- Protected routes work.
- No hardcoded user ID.
- Backend does not expose password hash.
- Quiz correct answers are not exposed before submit.

---

# Part 2 - A1 Foundation (General English, CEFR)

Goal of Part 2: turn the platform into a complete A1 course for an adult beginner who has lost their English foundation — vocabulary, grammar, pronunciation/IPA, listening, reading, writing and AI speaking practice. The full roadmap (A1 → B2) and the A1 syllabus (9 grammar points, 36 everyday situations) are summarised in `docs/foundation-spec.md` (Task 47).

Conventions for Part 2:

- Same rules as Part 1 (`AGENTS.md`): one task at a time, module pattern, React Query, axios only, validation contracts on both sides, Swagger regenerated after endpoint changes.
- Tasks prefixed `D` are content/data tasks, not code.
- Content is for private, personal study only.

## 12. Milestone 11 - A1 Vocabulary on the Existing Roadmap (temporary)

### Task 44 - Seed A1 Foundation Structure

Goal:

Create an "A1 Foundation" band level with vocabulary topics and lessons inside the existing published course, so A1 words can be imported with the current Excel importer.

Requirements:

- New seed function, idempotent (`FirstOrCreate` / `Assign`), runnable on its own: `go run ./cmd/seed -only-foundation`.
- Band level: `bandScore = 3.0`, title `A1 Foundation`, ordered before band 5.0.
- Topic and lesson slugs are prefixed `a1-` so they never collide with IELTS slugs.
- Lessons hold ~12-15 words each and are ordered in study order (week 1 → week 4).
- Running `-only-foundation` must not touch demo users/progress.
- Update course totals after seeding.

Acceptance criteria:

- Roadmap shows "A1 Foundation" first with its topics and lessons.
- Re-running the command does not create duplicates.

---

### Task 45 - Vocabulary Import Supports `audioUrl`

Goal:

Allow the Excel importer to set `vocabularies.audio_url`.

Requirements:

- Optional column `audioUrl` (relative path such as `/audio/vocab/apple.mp3` or absolute URL).
- Upsert overwrites `audio_url` like other fields.
- Update `docs/admin-guide.md`.

Acceptance criteria:

- Preview and commit accept the column; existing files without it still import.

---

### Task 46 - Play Vocabulary Audio

Goal:

Make the existing speaker buttons play pronunciation.

Requirements:

- Shared helper/hook: play `audioUrl` if present, otherwise fall back to browser `speechSynthesis` (`en-US`, rate 0.85).
- Wire: flashcard front, lesson vocabulary preview list, vocabulary detail page.
- Clicking the flashcard speaker must not flip the card.

Acceptance criteria:

- Each speaker button produces sound with or without `audioUrl`.

---

### Task D1-D4 - A1 Vocabulary Data

- D1: A1 word list (CEFR-J Wordlist A1 entries), grouped into study topics/lessons matching Task 44.
- D2: IPA (US) from CMU Pronouncing Dictionary; audio generated with macOS text-to-speech (`content/a1-vocabulary/generate_audio.sh`) into `frontend/public/audio/vocab/`.
- D3: Vietnamese meaning, simple English definition, A1 example sentence + Vietnamese translation; automatic checks (missing IPA, example contains the word).
- D4: Generate `.xlsx` in the import format, preview + import via `/admin/vocabularies/import`, study-test with flashcards.

## 13. Milestone 12 - Specification

### Task 47 - Foundation Spec

Done: `docs/foundation-spec.md`. CEFR course structure, `LessonActivity` model, JSON schema per activity type (grammar, pronunciation, listening, reading, writing, speaking), AI prompts, scoring rules, content import pipeline.

### Task 48 - Update Database/API Docs

Done: `docs/database-v2.md` §14, `docs/api-v2.md` §23, Tasks 49-77 below.

## 14. Milestone 13 - Learning Framework

Spec: `docs/foundation-spec.md` §2-§5, §9-§10.

### Task 49 - Foundation English Course and Course Switcher

Status: done.

Goal:

Separate the CEFR course from the IELTS course and let the learner switch between them on the roadmap.

Requirements:

- Add `courses.kind`, `band_levels.cefr_level`, `topics.track`, `users.active_course_id` (spec §3.1).
- Seed course `foundation-english` (`kind = CEFR`) with band level A1 (`band_score = 1.0`, `cefr_level = A1`).
- One-off, idempotent migration in `-only-foundation`: move the Task 44 "A1 Foundation" band level to the new course, set `cefr_level = A1`, `band_score = 1.0`, and set its 14 topics to `track = VOCABULARY`. Existing IDs and progress are kept.
- `GET /courses`, `PATCH /me/active-course`, `GET /roadmap?courseSlug=` (defaults to the active course).
- Unlock chain computed per course and per track; VOCABULARY lessons always unlocked.
- Roadmap UI: course switcher, CEFR label instead of band number, CORE weeks first and a "Vocabulary library" section.

Acceptance criteria:

- IELTS roadmap looks and behaves exactly as before.
- Foundation roadmap shows A1 with the 14 vocabulary topics in the library, all unlocked.
- Progress made on A1 vocabulary lessons before the migration is still there.

---

### Task 50 - Lesson Activities

Status: done.

Goal:

Store a CORE lesson as an ordered list of skill activities.

Requirements:

- Models `lesson_activities`, `user_activity_progresses` (spec §3.2).
- New module `lessonactivity` (`activity` already holds daily activity/streak): `GET /lessons/:lessonId/activities` returns activities with type, title, instructions, status, best score, `isLocked` (an activity is locked until the previous required one is passed).
- Lesson locked → `ACTIVITY_LOCKED`.

Acceptance criteria:

- A lesson with activities returns them in `order_index` order with the user's progress.
- No exercise data is returned by this endpoint.

---

### Task 51 - Exercise Engine

Status: done. Answers are stored per attempt (`user_exercise_answers` unique on user + exercise + attempt, latest answer wins); retrying a passed activity never re-locks later ones (`passed_at`).

Goal:

Serve and grade exercises of every type in spec §5.

Requirements:

- Models `exercises`, `user_exercise_answers`.
- `GET /activities/:activityId` returns exercises with `prompt` and `payload` only; `answer_json` is never serialised (`json:"-"`).
- `POST /activities/:activityId/answers` validates the answer shape per type (`INVALID_ANSWER_SHAPE`), grades with the normalisation rules in §5.2, stores the answer, and returns `isCorrect`, `scoreRatio`, `correctAnswer`, `explanationVi`.
- Grading lives in pure functions (one per type) with table-driven `_test.go` tests — the first tests in this repo.
- `TRANSFORM` / `TRANSLATE_VI_EN` AI fallback is stubbed to "incorrect" until Task 55.

Acceptance criteria:

- Every exercise type in §5 can be answered; contractions, case and final punctuation do not cause false negatives.
- Correct answers are not visible in any response before the item is answered.
- `go test ./...` passes.

---

### Task 52 - Lesson Player

Status: done. All exercise types already have a basic renderer (`src/features/exercise/renderers.tsx`); later tasks polish them. A failed retry never removes an earlier pass.

Goal:

One page that walks the learner through a lesson's activities.

Requirements:

- `POST /activities/:activityId/complete` computes the score (spec §4), updates `user_activity_progresses`, awards activity XP on first pass (`ACTIVITY_COMPLETED` XP event), and completes the lesson when all required activities passed (sets `user_lesson_progresses`, `LESSON_COMPLETED` XP once).
- Route `/lessons/:lessonId/learn`: stepper with activity icons, resumes at the first unfinished activity, result screen per activity (score, retry, continue), lesson summary at the end.
- Exercise renderers registered by type in `src/features/exercise/`; unknown types show a safe fallback.
- `VOCABULARY` activity reuses the flashcard UI for its word list, then a mini quiz.
- Lesson detail page: "Start lesson" goes to the player when the lesson has activities.

Acceptance criteria:

- A lesson made only of VOCABULARY + MULTIPLE_CHOICE activities can be completed end-to-end and unlocks the next lesson.
- Reloading mid-lesson resumes at the same activity.

---

### Task 53 - Content Bundle Import

Status: done, with Week 1 content (`content/a1/`: 9 situation lessons + review, 184 exercises). Grammar points, phonemes, passages and scenarios in a bundle are reported as "not imported yet" until Tasks 54, 57, 60 and 68. Listening/reading text lives in `activity.content` (`audioUrl`, `transcript`, `text`) until passages exist.

Goal:

Load lessons, activities and exercises from JSON files instead of code.

Requirements:

- `POST /admin/content/import/preview` and `POST /admin/content/import` (multipart field `file`, JSON, max 5 MB) with the bundle format and validation in spec §8.2. Upsert by slug, one transaction on commit.
- `status` on activities: imported as `DRAFT` unless the bundle says `PUBLISHED`; learners only see `PUBLISHED`.
- Admin page `/admin/content/import` (same look as the vocabulary import page): preview table grouped by lesson, errors per item, publish toggle.
- Update `docs/admin-guide.md`.

Acceptance criteria:

- Importing the same bundle twice changes nothing.
- A bundle with one invalid exercise shows the error in preview and imports the valid items on commit.

---

## 15. Milestone 14 - Grammar

### Task 54 - Grammar Points and Theory Card

Requirements:

- Model `grammar_points`; bundle import supports `grammarPoints`.
- `GET /grammar-points/:slug`.
- Theory card component: Vietnamese summary, formula, examples with audio, "common mistakes" (wrong → right with note). Shown at the start of a GRAMMAR activity when `showTheory` is true, and on `/grammar/:slug`.

Acceptance criteria:

- All 9 A1 grammar points render from imported data, with audio playing for each example.

Status: done. Grammar points come from `content/a1/a1-grammar.json` (import before the week bundles); activities link via `grammarPointSlug` (or `content.grammarPointSlug`). Example audio uses the static file when present, otherwise browser TTS. Theory card shows on `/grammar/:slug` and before the first attempt of a linked activity ("Xem lại lý thuyết" during exercises).

---

### Task 55 - Grammar Exercise UI and AI Fallback

Requirements:

- Renderers: `FILL_BLANK` (inline input), `REORDER` (tap tokens to build the sentence, tap again to remove), `ERROR_CORRECTION` (tap the wrong word, then type the fix), `TRANSFORM`, `TRANSLATE_VI_EN`.
- Shared AI client `internal/shared/ai` (extract from `aiconversation/openai_client.go`, add JSON-schema responses).
- AI short-answer grading (spec §6.4) for `TRANSFORM` / `TRANSLATE_VI_EN` when matching fails; daily limit (§6.7).

Acceptance criteria:

- "I don't like coffee" and "I do not like coffee." are both accepted without calling AI.
- A valid alternative translation not in `reference` is accepted via AI.

Status: done. Shared client `internal/shared/ai` (strict JSON schema, one retry on 5xx, `OPENAI_BASE_URL` optional). AI grading lives in `lessonactivity/ai_grading.go` and is used by the lesson player and grammar practice: verdicts are cached per exercise + normalised answer (`ai_short_answer_gradings`), calls are counted per user per day (`ai_usage_dailies`, `AI_SHORT_ANSWER_DAILY_LIMIT`, default 300). When the limit is reached or AI is not configured the answer keeps the matching result and the response carries `aiStatus` (`LIMIT_REACHED` / `UNAVAILABLE`) instead of failing.

---

### Task 56 - Grammar Mastery

Requirements:

- Model `user_grammar_progresses`; update after every answer tagged `grammar:<slug>` (rolling last 20).
- `GET /grammar-points` with mastery; `/grammar` page sorted by weakest, "Practice" opens a review activity built from that point's exercises the learner got wrong first.

Acceptance criteria:

- Mastery changes after answering grammar exercises and is visible on `/grammar`.

Status: done. Mastery = average score of the last 20 answers tagged `grammar:<slug>` (lesson activities and practice). Practice: `GET /grammar-points/:slug/practice` (up to 10 exercises from lessons the learner has started: wrong first, then new, then correct) and `POST .../practice/answers` (stored as attempt 0, no XP).

---

### Task D5 - A1 Grammar Content

- 9 grammar points (G1-G9, spec §2.3) from *Essential Grammar in Use*: Vietnamese summary, formula, 5 examples, 4-6 common mistakes.
- ~40 exercises per point across the 5 types, split over the lessons of that week. Reviewed before publishing.

Status: done. All 9 theory cards (`content/a1/build_grammar.py`) with exercises in the week builders: G1/G2 (Week 1), G3/G4/G5 (Week 2), G6/G7 (Week 3), G8/G9 (Week 4).

## 16. Milestone 15 - Pronunciation and IPA

### Task 57 - IPA Chart and Sound Cards

Requirements:

- Model `phonemes`; bundle import supports `phonemes`.
- `GET /phonemes`, `GET /phonemes/:symbol`.
- `/pronunciation`: chart grouped vowels / diphthongs / consonants (voiced vs voiceless); tap to hear.
- `/pronunciation/:symbol`: mouth description (Vietnamese), example words with audio, minimal pairs, common mistakes.

Status: done. Module `backend/internal/modules/phoneme` (`GET /phonemes` adds `practiceTopics`; `GET /phonemes/:symbol` adds the lessons that teach the sound and chart neighbours). Bundle field `phonemes` (upsert by symbol). Activity detail returns `phonemes` for `content.phonemes`, shown as sound cards in the player. `/pronunciation/:symbol` also has a minimal-pair listening drill (practice only). `user_phoneme_progresses` exists for Task 71.


### Task 58 - Pronunciation Exercises

Requirements:

- Renderers: `MINIMAL_PAIR`, `IPA_TO_WORD`, `WORD_TO_IPA`, `ENDING_SOUND`, `WORD_STRESS`, `SPEAK` (self-check mode until Task 71).
- Minimal pairs and ending-sound items can be generated from CMU data by a script.

Status: done. Renderers existed since Task 51 (IPA options now monospace). Generation script: `content/a1/build_sounds.py` (CMU → Oxford NAmE IPA, every minimal pair verified to differ in exactly its two sounds).


### Task 59 - Clickable IPA

Requirements:

- Component that splits an IPA string into phonemes (longest match against the phoneme list) and links each to its sound card; used on flashcards, vocabulary detail and lesson word lists.

Status: done. `src/lib/ipa.ts` (`splitIpa`, aliases for British/dictionary variants; non-IPA text stays plain) and `features/pronunciation/IpaText.tsx`, used on flashcards, vocabulary detail, lesson word lists and lesson vocabulary cards.


### Task D6 - Sound Content

- 40 sound cards (spec §3.3 phoneme set) with Vietnamese mouth notes and typical mistakes.
- ~150 minimal pairs with audio; ending -s / -ed and 2-syllable stress sets.

Status: done. `content/a1/a1-sounds.json`: 40 sound cards, 178 minimal pairs, topic "Sound Lab" (VOCABULARY track, always open) with 11 lessons / 31 activities / 284 exercises (minimal pairs + IPA reading, ending -s, ending -ed, 2-syllable stress). Audio: `audio_manifest_sounds.tsv` (621 lines) via `generate_lesson_audio.sh`.

## 17. Milestone 16 - Listening and Reading

### Task 60 - Passages

Requirements:

- Model `passages`; bundle import supports `passages`; activities reference them via `passageSlug`.
- `GET /passages/:passageId`.

Status: done. `passages` model; bundle `passages` (upsert by slug), activities link with `passageSlug` (or `content.passageSlug`), exercise payloads may use `passageSlug` (resolved to `passageId` on import). Activity detail returns `passage`. Module `backend/internal/modules/passage`: `GET /passages/:passageId`. Segments carry either their own `audioUrl` (generated dialogues, one file per line) or `start`/`end` inside the passage audio (Whisper imports).

### Task 61 - Audio Player

Requirements:

- Play/pause, speed 0.75 / 1.0, previous/next sentence and "replay sentence" using `segments_json`, transcript mode `HIDDEN` / `BLURRED` / `AFTER_ANSWER`, highlight of the current sentence.
- Works on desktop Chrome and mobile Safari.

Status: done. `src/features/audio/AudioPlayer.tsx` + `segmentPlayer.ts` (one reused audio element; browser voice when a file is missing). Modes HIDDEN / BLURRED / AFTER_ANSWER; the transcript is always shown once the activity is passed.

### Task 62 - Listening Exercises

Requirements:

- Renderers: `DICTATION` (one segment at a time, word-level diff feedback), `LISTEN_GAP_FILL`, `LISTEN_PICK_IMAGE`, `LISTEN_NUMBERS`, `TRUE_FALSE`.

Status: done. New `DictationExercise` (normal/slow play, own file or passage segment, word-level diff via `wordDiff.ts`); all audio exercises got a "Nghe chậm" (0.75x) button. LISTEN_GAP_FILL / PICK_IMAGE / NUMBERS / TRUE_FALSE renderers existed since Task 51.

### Task 63 - Reading with Tap-to-Translate

Requirements:

- Reading view with tokenised text; tapping a word shows IPA, Vietnamese meaning, audio (lookup by `glossary_json`, then vocabulary by word) and "Add to flashcards".
- "Add to flashcards" creates `user_vocabulary_progresses` for that word (status NEW) so it appears in reviews.

Status: done. `TappableText` + `WordSheet` (also used in listening transcripts). `GET /words/lookup?word=&passageId=` checks the passage glossary (`{word, vocabularySlug?, meaningVi?, ipa?}`) then the vocabulary by base forms (plural, -ed, -ing; A1 words first). `POST /words/:vocabularyId/flashcard` adds a NEW progress row due now (no-op if present).

### Task 64 - Audio Import (Whisper)

Requirements:

- Admin uploads an mp3 (+ optional title/source) → backend calls Whisper with segment timestamps → returns a passage draft (body, segments) to edit and save.

Status: done. `POST /admin/passages/transcribe` (multipart, max 25MB; file kept under `MEDIA_DIR`, served at `/media`) → draft; `POST /admin/passages` saves it. Page `/admin/passages/import` (sidebar "Import Audio"): edit sentences/speakers, preview in the player, save or download JSON. Errors `AI_UNAVAILABLE`, `AUDIO_INVALID`.

### Task 65 - PDF / Image Import

Requirements:

- Admin uploads up to 10 page images or a PDF → vision model extracts theory/exercises into a bundle draft (spec §8.2) → reviewed in the content import preview.

Status: done. `POST /admin/content/extract` (≤10 images or one PDF) → vision model with a strict JSON schema → bundle draft (activities DRAFT unless `publish=true`; warns when a grammar point would be replaced). Page `/admin/content/extract` (sidebar "Extract from PDF") hands the draft to Import Lessons, which previews it automatically.

### Task D7 / D8 - Listening and Reading Content

- D7: 36 model dialogues (one per situation, from *English File Elementary* audio or generated + TTS) and ~100 dictation sentences.
- D8: ~30 A1 reading texts (messages, notices, menus, schedules, profiles), each with 4-6 exercises.

Status: done. 36 dialogues as passages (one TTS file per line, a voice per speaker) with dictation / number / phone items, and 36 reading texts (notices, profiles, emails, messages, menus, timetables, articles) with 4 questions each, in `content/a1/build_week1.py` … `build_week4.py` (shared helpers: `lesson_kit.py`).

## 18. Milestone 17 - Writing

### Task 66 - Writing Activity

Requirements:

- Model `writing_submissions`; `POST /writing/submissions`, `POST /writing/submissions/:id/rewrite` (spec §6.3).
- Writing UI: prompt (Vietnamese), sentence frame chips, sentence counter, submit → score + diff view (red wrong, green fix, Vietnamese explanation on tap) → rewrite box → completion.
- Mistakes upserted into `learner_mistakes` (table created here if Task 73 not done yet).

Acceptance criteria:

- A text with one tense mistake is scored, the mistake is highlighted at the right position, and the activity completes after a correct rewrite.

Status: done. `writing_submissions` + `learner_mistakes` (created here). `POST /writing/submissions` grades with a strict JSON schema (overall = 10 × average of 4 scores; mistake offsets computed by the backend as UTF-16 indexes), `POST /writing/submissions/:id/rewrite` completes when no mistakes remain (no AI call when the rewrite equals the corrected text). Completing a WRITING activity uses the latest completed submission's score. Mistakes feed grammar mastery. Daily limit `AI_WRITING_DAILY_LIMIT` (30). UI: `src/features/writing/`.

### Task D9 - Writing Prompts

- ~20 prompts (spec §4.1 format) spread over the 4 weeks, with model answers.

Status: done. 20 prompts with frames and model answers in `content/a1/writing_prompts.py`, attached as optional WRITING activities (5 per week).

## 19. Milestone 18 - AI Speaking Upgrade

### Task 67 - Speaking Quick Wins

Requirements:

- Level-aware system prompt (spec §6.1) built in the service from scenario fields; user `SituationContext` appended.
- Beginner scenarios: browser TTS rate 0.85.
- Send at most the last 20 messages to the model.

Status: done. `aiconversation/prompt.go` builds the role-play prompt from role/situation/task/target patterns with the §6.1 rules for the scenario level (custom scenarios: BEGINNER→A2, INTERMEDIATE→B1, ADVANCED→B2) and appends `SituationContext`; only the last 20 messages are sent. The session page speaks AI replies at rate 0.85 for A1/A2, can blur AI text ("Hiện chữ"), and pattern chips insert into the input. Chat calls share the `AI_CHAT_DAILY_LIMIT` quota (200). Shared helpers `aiusage.Take` and `mistakes.Upsert` were extracted for this.

### Task 68 - System Scenarios

Requirements:

- Scenario columns in spec §3.1; system scenarios (`is_system`, no `user_id`) imported via the bundle and listed for everyone; user scenarios unchanged.

Status: done. Scenario columns added (`is_system`, nullable `user_id`, `cefr_level`, `role`, `task`, `target_patterns`, `max_turns`, `opening_line`, `passage_id`, `group_label`, `order_index`). Bundle field `scenarios` (upsert by slug) and `activity.scenarioSlug`. `GET /ai-conversations/scenarios` lists system + own scenarios with `sessions`/`bestScore`; `/ai-conversation` groups them by week and every card starts a session. Also fixed: `SaveActivity` kept the GORM default `is_required=1` for new optional activities.

### Task 69 - Speaking Sessions and Report

Requirements:

- Model `ai_conversation_sessions`; endpoints in spec §9; each session has its own messages (`session_id`).
- Finish → feedback report (spec §6.2), XP, mistakes → `learner_mistakes`; SPEAKING activity passes per spec §4.
- Report screen: scores, mistakes with corrections, good phrases, new words (add to flashcards), "Try again".

Status: done. `ai_conversation_sessions` + `ai_conversation_messages.session_id`. Endpoints: `POST /ai-conversations/sessions` (resume open session unless `fresh`), `GET /sessions/:id`, `POST /sessions/:id/messages` (turn limit = `max_turns`), `POST /sessions/:id/finish` (strict JSON report: 4 scores, overall = 10 × average, mistakes → `learner_mistakes` source SPEAKING + grammar mastery, 10 XP when the task is done). A SPEAKING activity with a scenario completes with the latest finished session and passes only when `taskCompleted`. UI: `/ai-conversation/sessions/:id` (`pages/SpeakingSessionPage.tsx`, `features/speaking/`), report with add-to-flashcard for new words, "Nói lại".

### Task 70 - Hints

Requirements:

- `POST /ai-conversations/sessions/:id/hint` (spec §6.5), hint button in the session page, disabled in checkpoints.

Status: done. `POST /ai-conversations/sessions/:id/hint` returns `hintVi` + `sayThis` from the last 6 messages and counts `hint_count`; 403 `HINTS_NOT_ALLOWED` for CHECKPOINT activities or `content.hintsAllowed: false`. The hint card can play the sentence and put it in the input ("Dùng câu này").

### Task D10 - Situation Scenarios

- 36 scenarios: role, task, target patterns, max turns; model dialogue shared with D7.

Status: done. `content/a1/build_scenarios.py` → `a1-scenarios.json`: 36 scenarios (9 per week, one per lesson situation) with role, task, target patterns, max turns and opening line; Week 1 scenarios point to the lesson dialogues (`passageSlug`). Week 1 lessons have an optional "Nói chuyện với AI" activity (slug `speaking`); the old read-aloud activity is now slug `read-aloud`. Weeks 2-4 link theirs when those lessons are built.

## 20. Milestone 19 - Pronunciation Scoring

### Task 71 - Pronunciation Assessment

Requirements:

- `POST /pronunciation/assess` (multipart `audio`, `referenceText`, optional `exerciseId`), Azure per spec §7, config `AZURE_SPEECH_KEY`, `AZURE_SPEECH_REGION`; model `pronunciation_attempts`.
- Recorder component (MediaRecorder, max 15 s, waveform/level indicator).
- `SPEAK` exercises graded by accuracy.

Status: done. Module `backend/internal/modules/pronunciation`: `GET /pronunciation/status`, `POST /pronunciation/assess` (multipart `audio` 16 kHz mono WAV ≤ 15 s, `referenceText`, optional `exerciseId`, `source`). Azure REST short-audio API (en-US, scripted, phoneme granularity, IPA; Azure phonemes mapped to our Oxford NAmE symbols, SAPI accepted too). Config `AZURE_SPEECH_KEY`, `AZURE_SPEECH_REGION` (`AZURE_SPEECH_ENDPOINT` for tests), `PRONUNCIATION_DAILY_LIMIT` (300). `pronunciation_attempts` stores scores + words; audio is discarded. The browser records with MediaRecorder (level meter, 15 s cap) and converts to WAV before upload (`features/pronunciation/`). SPEAK answers are `{attemptId}`: correct at accuracy ≥ `answer.minAccuracy` (default 70), half credit within 15 points; self-check stays as the fallback when Azure is off or there is no microphone.

Update: OpenAI fallback (no Azure account). `PRONUNCIATION_PROVIDER` = auto | azure | openai (`provider.go`). `OpenAIScorer` (`openai.go`) transcribes with Whisper and aligns words (word-level edit distance; numbers and times spelled out): heard 100, other word ≤ 60 by spelling, missing 0; accuracy = mean, completeness = words said, fluency = speaking rate on 4+ words. No phonemes, so phoneme progress is Azure-only. Status adds `provider`, `phonemes`; the UI shows "Chấm theo từ" with the transcript.

### Task 72 - Shadowing and Phoneme Progress

Requirements:

- Shadowing mode on passages: play a segment → record → coloured result per word/phoneme.
- `user_phoneme_progresses`; weakest sounds shown on `/pronunciation` with "Practice" links.

Status: done. Every scored phoneme updates `user_phoneme_progresses` (running average weighted to ~the last 30 occurrences); a sound below 60 after ≥ 5 occurrences is logged as a `learner_mistakes` row `sound:<symbol>` (source PRONUNCIATION). Shadowing: "Nói theo" in the passage player records the current line and colours each word (tap a word for its sounds). Sound cards have a "Luyện nói" list for the example words; `/pronunciation` shows the weakest sounds with "Luyện" links.

## 21. Milestone 20 - Mistake Log and Review

### Task 73 - Mistake Log

Requirements:

- Model `learner_mistakes` (if not created in Task 66); written by exercises, writing, speaking, pronunciation.
- `/mistakes` page grouped by skill tag with counts; "Add to review" creates a flashcard-style card (wrong → right) in the SRS queue; repeated correct reviews mark the mistake `FIXED`.

Status: done. Wrong lesson / grammar-practice / AI-practice answers are now logged too (`mistakes.DescribeExercise` turns each exercise type into a wrong → right pair; AI feedback wins when present). Module `backend/internal/modules/mistakes`: `GET /mistakes?status=open|fixed|all` (grouped by skill tag with Vietnamese labels, counts, `practiceable`), `PATCH /mistakes/:id` (`REVIEWING` = add to review, `FIXED`, `OPEN`), `GET /mistakes/review` (due cards), `POST /mistakes/:id/review` (AGAIN/HARD/GOOD/EASY; 3 GOOD/EASY in a row → FIXED). Review fields on `learner_mistakes`: `review_streak`, `interval_days`, `next_review_at`, `fixed_at`; a repeated mistake reopens (or, while reviewing, restarts its streak). UI: `/mistakes` (sidebar "Mistakes") and `/mistakes/review` (type the correction, reveal, rate; sound mistakes show the word to say again and link to the sound card). The queue is separate from the vocabulary flashcards.

### Task 74 - Personalised Practice

Requirements:

- `POST /practice/generate { skillTag }` → AI generates 10 exercises (spec §6.6, validated) for that weakness; cached per user per skill tag per day; played in the Lesson Player as a temporary activity.

Status: done. Module `backend/internal/modules/practice`: `POST /practice/generate { skillTag }`, `GET /practice/sets/:id`, `POST /practice/sets/:id/answers`; table `practice_sets` (unique user + skill tag + day, items and results as JSON). Grammar / vocabulary tags: one AI call (strict schema) for 12 items of MULTIPLE_CHOICE / FILL_BLANK / REORDER / ERROR_CORRECTION using the grammar card and the learner's own mistakes; each item must pass the importer validation (`contentimport.ValidateExercise`), the A1 ≤ 12-word limit and type checks (shuffled tokens = answer words, one wrong token…), 10 kept, at least 5 required. The second AI validation call of spec §6.6 is replaced by these deterministic checks. Sound / stress / dictation / number tags reuse published lesson exercises (they carry audio), last answered wrong first; reading / listening comprehension and speaking are practised in lessons. Quota `AI_PRACTICE_DAILY_LIMIT` (10). Answers update grammar mastery and the mistake log. UI: `/practice/:setId` (played like an activity), started from "Luyện 10 câu" on `/mistakes` and "Bài luyện AI" on a grammar card. MULTIPLE_CHOICE now shows `payload.sentence`.

## 22. Milestone 21 - Progress and Completion

### Task 75 - Weekly Checkpoints

Requirements:

- `CHECKPOINT` activity (spec §4): random items from the week's exercises + one speaking session without hints; pass to unlock the next week's first lesson.

Status: done. A CHECKPOINT activity with `content.itemCount` draws that many items per attempt from its own exercises (same draw for the same user + attempt, spread round-robin over skills: grammar, listening, sounds, vocabulary). The week builder copies the week's self-contained GRAMMAR / LISTENING / READING items into the checkpoint pool (Week 1: 86 items, 15 per attempt); reading / listening comprehension questions are left out because they need their passage. With `scenarioSlug` the checkpoint ends with a role-play (hints are refused); it passes only when the exercise score ≥ pass_score and the latest finished session completed the task with 0 hints. 4 checkpoint scenarios `a1-w{n}-checkpoint` added (40 in `a1-scenarios.json`). Week gate (`modules/weekgate`): a CORE topic's first lesson stays locked until the previous topic of the same course and track has its last lesson completed; completing that lesson unlocks the next week's first lesson. Applied in the lesson player, topic page and lesson detail (the roadmap already chained lessons across topics).

### Task 76 - Foundation Dashboard

Requirements:

- `GET /foundation/summary?level=A1`: per-skill progress (vocabulary words mastered, grammar mastery average, sounds accuracy, listening/reading/writing/speaking average scores), lessons done, streak.
- `/foundation` page with the "A1 reached" checklist from spec §1.

Status: done. Module `backend/internal/modules/foundation`: `GET /foundation/summary?level=A1` returns situation lessons done (target 36) and weekly checkpoints passed, streak, the next lesson, 7 skills (vocabulary: words mastered / words of the level's lessons; grammar: average mastery of practised points; sounds: average accuracy; listening / reading / writing / speaking: average best score and activities passed) and, for A1, the checklist of spec §1 with measurable rules: (1) role-plays introducing-yourself, describing-your-job, family, daily-schedule completed; (2) 36 situation lessons completed; (3) 36 of 40 sounds at accuracy ≥ 70 (≥ 3 attempts); (4) every listening and reading activity passed with an average ≥ 70; (5) 3 completed writings of 5+ sentences whose first report had no tense mistake (to be, present simple / continuous, past simple, future). Page `/foundation` (sidebar "A1 Foundation").

### Task 77 - A1 QA and Study Run

Checklist:

- Every A1 lesson can be completed end-to-end; each exercise type renders and grades correctly.
- AI failures show a friendly retry message, never a blank page.
- Full study run of A1 by the learner; content fixes logged and applied.

# Part 3 - A1 Extension and A2 Foundation

Goal of Part 3: reach the Cambridge guided-learning hours — A1 about 90-100 hours (8 weeks), A2 about 90-100 more (8 weeks); A1 gets five more grammar points (G10-G14) and A2 has ten (G15-G24) — at about 2 hours a day, with a fast track for learners who already know a part. Spec: `docs/foundation-spec.md` §1.1, §2.3-§2.5. Same conventions as Part 2; A2 content prefix `a2-`, built in `content/a2/` with the shared `lesson_kit.py`.

## 23. Milestone 22 - Fast Track

### Task 78 - Skip a Lesson

Requirements:

- "Tôi biết rồi" on an unlocked CORE lesson that is not done: `POST /lessons/:id/test-out` starts a 6-item quick test drawn from the lesson's exercises (one per skill where possible, same draw rule as checkpoints); answers through the existing exercise endpoints.
- Score ≥ 90 marks every required activity done, unlocks the next lesson, gives the test XP only. Wrong items go to the mistake log.
- Lesson Player shows the button and the result.

Status: done. Model `lesson_test_outs` (one per user, lesson and day; drawn item ids + results JSON). `GET/POST /lessons/:lessonId/test-out`, `POST /test-outs/:id/answers`, `POST /test-outs/:id/finish` in `lessonactivity/testout.go`. The pool is the lesson's exercises that stand alone: no SPEAK, no checkpoint lessons, and from LISTENING/READING only items with their own audio (dictation, numbers, gap fill); 6 items drawn round-robin by skill. A pass (≥ 90) marks every required activity passed with the test score, completes the lesson without the lesson XP, gives 10 XP (`LESSON_TEST_OUT`) and unlocks the next lesson; wrong answers go to the mistake log and grammar progress. `GET /lessons/:id/activities` returns `testOut` (available, reason, today's status). Frontend: banner "Tôi biết rồi" in the Lesson Player, page `/lessons/:lessonId/test-out` (intro → items → result with "Học bài tiếp theo").

### Task 79 - Skip a Week

Requirements:

- The week's checkpoint can be opened from the first lesson of the week. Taken early, its pass mark is 85; passing marks all lessons of the week done and unlocks the next week. One early attempt per day.
- Roadmap shows "Kiểm tra vượt tuần" on the current week.

Status: done. `lessonactivity/weekskip.go`: a week's checkpoint (last lesson of a CORE topic with a CHECKPOINT activity) opens while its lessons are not all done, once the week has started (first lesson open). Opened early, the checkpoint's pass mark is 85 (`WeekTestOutPassScore`) and its role-play must still be done without hints; the first answer of each early attempt records a `lesson_test_outs` row for the day, so a second attempt the same day gets `TEST_OUT_USED_TODAY`. A pass marks every lesson of the week completed (required activities passed with the checkpoint score, no lesson XP), completes the checkpoint and unlocks the next week. `GET /lessons/:id/activities` returns `weekTestOut` (pass score, today's status); `GET /roadmap` topics and `GET /topics/:id` return `weekTestOutLessonId`. Frontend: "Kiểm tra vượt tuần" under the current week on the roadmap, a card on the week page, and a banner in the Lesson Player.

## 24. Milestone 23 - A1 Weeks 5-8

### Task 80 - Lesson Targets from Content

Requirements:

- The dashboard targets (lessons, checkpoints) are counted from the level's published CORE lessons instead of the fixed 36/4, so A1 becomes 72/8 when weeks 5-8 are imported.
- `build_scenarios.py` handles weeks 5-8 (72 + 8 scenarios).

Status: done. `foundation` summary: `lessons.target` = published situation lessons of the level and the checkpoint count = published checkpoints (no fixed 36/4); the "situations" goal uses that number. `build_scenarios.py` builds any weeks in `WEEKS` and refuses a week without its checkpoint role-play; `check_import.py` checks every `week-N.json` present (weeks 1-8).

### Task D18-D21 - A1 Weeks 5-8

- Grammar bundle: add A1 points G10-G14 (Wh- questions, pronouns and possessives, some/any + How much/many, like + -ing / would like, imperatives + Let's) to `a1-grammar.json` with theory cards and practice banks.
- One task per week (spec §2.3 table): 9 lessons with the week's new point(s) and review of G1-G9 + checkpoint, longer dialogues (≤ 60 s) and texts (≤ 120 words), writing prompts, scenarios, audio manifest; import and `check_import.py` clean.

Status: Week 5 done (D18). `a1-grammar.json` has G10-G14 (14 cards). `build_week5.py` → `week-5.json`: Home and Neighbourhood, 9 lessons + checkpoint (G10 Wh- questions, G11 pronouns and possessives), 18 passages, 302 exercises; 5 writing prompts (`w5-*`) and 9 + 1 role-plays in `build_scenarios.py` (50 scenarios). Week 6 done (D19): `build_week6.py` → `week-6.json`, Food, Clothes and Health (G12 some / any, G13 like + -ing / would like), 300 exercises, 5 prompts (`w6-*`), 60 scenarios. Week 7 done (D20): `build_week7.py` → `week-7.json`, Free Time and Travel (G14 imperatives and Let's; review G6-G8), 303 exercises, 5 prompts (`w7-*`), 70 scenarios. Week 8 done (D21): `build_week8.py` → `week-8.json`, Real Life Review (G1-G14 mixed), 304 exercises, A1 final test with 20 items, 5 prompts (`w8-*`, 40 in all), 80 scenarios. Week 4's checkpoint text now says it unlocks Week 5. A1 is 72 situation lessons + 8 checkpoints.

## 25. Milestone 24 - Make the Engine Level-Aware

### Task 81 - A2 Band Level and Cross-Level Unlocking

Requirements:

- Seed band level A2 (`band_score = 2.0`, `cefr_level = A2`) in course `foundation-english`, idempotent, in `-only-foundation`.
- `weekgate`: the first CORE week of a level is locked until the last checkpoint of the previous level in the same course is passed (A1 Week 8 → A2 Week 1). IELTS bands unchanged.
- Roadmap shows A2 under A1 with the lock reason "Hoàn thành A1 để mở A2".

Acceptance criteria:

- A user who has not passed the A1 Week 8 checkpoint sees A2 Week 1 locked; after passing it, A2 Week 1 lesson 1 opens.

Status: done. `go run ./cmd/seed -only-foundation` also creates band level A2 "A2 Elementary" (`band_score` 2.0, order 2; `seedFoundationLevel`, matched by `cefr_level`). The week chain already runs over bands in course order (`weekgate.trackTopics`), so A2 Week 1 waits for the A1 Week 8 checkpoint, and that checkpoint unlocks A2 Week 1 lesson 1. New: `weekgate.WeekLockReason` gives "Hoàn thành A1 để mở A2." as the lesson lock reason when the previous week is in another level; `GET /roadmap` band levels return `lockedReason` (same text, or "Nội dung cấp này đang được soạn." when the previous level is done but the level has no open lessons), shown under the level on the roadmap. Checked with a temporary A2 test bundle (locked → unlocked after the A1 final checkpoint).

### Task 82 - Remove A1 Hard-Coding

Requirements:

- Level comes from the lesson's band level everywhere it is now fixed to "A1": AI practice generation (`practice/generate.go`: max 12 words at A1, 15 at A2), practice focus level, short-answer and writing grading prompts (A2 rubric, spec §2.4), content import defaults (`cefrLevel` from the bundle, else the topic's level).
- Writing validation and prompts accept 8-12 sentences when the activity sets them.
- Checkpoints accept `itemCount` 20 for review weeks.
- Unit tests for the A1/A2 rules.

Status: done. New `internal/shared/cefr`: `Normalize`, `MaxSentenceWords` (A1 12, A2 15, B1 20) and `WritingRubric` per level. AI practice uses the level of the grammar point, otherwise the level of the lesson the learner studied last (`practice.learnerLevel`), and the matching sentence limit. Writing grading and rewrite checks list the grammar points of the learner's level and below (from `grammar_points`) and add the level rubric (A2: 8-12 sentences, tense consistency, linking words). Lesson-level fallbacks use `cefr.Default`. Content import sets a lesson's band range from its band level (A2 → 2.0-2.5, was fixed 1.0-1.5); Whisper passage drafts and PDF extraction take `cefrLevel` (default A1). Writing prompts already accept any `minSentences`/`maxSentences`, and checkpoints any `itemCount` (20 for review weeks).

### Task 83 - Foundation Dashboard per Level

Requirements:

- `/foundation` gets A1 / A2 tabs (default: the level of the next lesson); `GET /foundation/summary?level=A2` returns the same shape with A2 targets.
- "A2 reached" checklist from spec §1.1; study hours (sum of time in lessons) against the 90-100 h target.

Status: done. `GET /foundation/summary` without `level` returns the learner's current level (first level with an unfinished situation lesson) and adds `levels` (tabs: level, title, current, lessons) and `studyTime` (estimated minutes vs 90-100 h). Study time = answers in the level's lessons grouped into sittings (gaps up to 5 min count, a new sitting counts 1 min) + finished role-plays of the level (≤ 20 min each) + completed writings (10 min each). A2 checklist (6 goals, spec §1.1): past-story role-plays (`a2-w1-*`), experience/work role-plays (`a2-w2-*`, `a2-w3-*`), situations, listening + reading, A2 pronunciation activities (connected speech), 3 writings of 8+ sentences without tense mistakes (A2 tense slugs `g15-past-continuous`, `g16-used-to`, `g17-present-perfect`, `g18-perfect-vs-past`, `g22-first-conditional` — use these in the A2 grammar bundle). `/foundation` shows A1 / A2 tabs ("đang học", "sắp có"), a study-time card and a note while a level has no lessons; the sidebar item is now "Foundation".

## 26. Milestone 25 - A2 Content Tools

### Task 84 - Content Kit for A2

Requirements:

- `lesson_kit.py` takes the level (`start_week(level="A2", ...)`): slugs, vocabulary prefix, sentence-length check (≤ 15 words), listening rate 0.95 in the audio manifest.
- `content/a2/` with `build_grammar.py`, `build_sounds.py`, `build_scenarios.py`, `build_weekN.py`, `check_import.py` (A2 bundle list).
- `generate_lesson_audio.sh` accepts the content folder and speaking rate.

Status: done. `lesson_kit.start_week(…, level="A2")` sets the slug prefix (`a2-w1-l1-dialogue`), the audio folder (`/audio/a2/…`), the bundle's `cefrLevel` and the passage source; `finish` stops the build when an exercise sentence (FILL / TRANSFORM sentence, REORDER / ERROR_CORRECTION tokens, DICTATION answer) is longer than `MAX_WORDS` (A2 15; A1 is not enforced). A1 weeks 1-8 rebuild byte-identical. `content/a2/`: README (builder template, workflow, import order, A2 tense slugs), `writing_prompts.py` (own PROMPTS, A1's `writing_activity`), `check_import.py` and `generate_lesson_audio.sh` (wrappers). The shared `check_import.py` takes the level from the folder name; `generate_lesson_audio.sh [folder]` writes to `audio/<folder>` at 150 words/min for a1 and 170 (≈ 0.95) for a2. The A2 `build_grammar.py`, `build_sounds.py`, `build_scenarios.py` and week builders come with Tasks 85, D12-D17.

### Task 85 - Connected-Speech Exercises

Requirements:

- `DICTATION` and `GAP_FILL` accept `connectedSpeech: true`: feedback shows the written form and the spoken form (e.g. *going to* → /ˈɡʌnə/) and the sound card for the rule.
- Sound cards for the A2 rules (weak forms, linking, elision, contractions) in `a2-sounds.json`.

Status: done. New phoneme kind `CONNECTED` (rule card; examples are phrases written → spoken). `content/a2/build_sounds.py` → `a2-sounds.json`: 7 cards `weak`, `linking`, `jw-link`, `contract`, `elision`, `gonna`, `h-drop` (Vietnamese "how to say it" and typical mistakes, 40 example phrases, audio in `audio_manifest_sounds.tsv`, the audio says the spoken form). DICTATION / LISTEN_GAP_FILL accept `payload.connectedSpeech = {spokenIpa, rule, noteVi}` (validated on import); the feedback shows "Viết … / Nói /…/", the note and a link to the rule card. Kit helpers `connected_dictation` / `connected_gap_fill` (tag `sound:<rule>`; mistake labels added). `/pronunciation` lists the cards under "Nói nối và nói nhanh (A2)"; the card page and lesson sound chips show them as rules. Checked with a temporary A2 lesson (removed).

## 27. Milestone 26 - A2 Content

### Task D11 - A2 Vocabulary

- CEFR-J Wordlist A2 entries, grouped into theme topics (track `VOCABULARY`, slugs `a2-…`), with IPA, Vietnamese meaning, definition, example + translation, audio — same pipeline as D1-D4.

Status: done. `content/a2-vocabulary/`: 875 new words and phrases (none repeated from A1) in 13 topics / 72 lessons that follow the A2 weeks, incl. phrasal verbs and make/do/take/get collocations; `build_a2.py` rejects A1 words, duplicates, missing IPA and examples over 15 words or without the word. `-only-foundation` now also seeds the A2 vocabulary topics and lessons (`backend/seeds/data/foundation_a2.json`) and their quizzes after the Excel import. A2 vocabulary topics are always open; the roadmap's A2 level shows why its weeks are still closed ("Hoàn thành A1 để mở A2." / "Bài học theo tuần của cấp này đang được soạn.").

### Task D12 - A2 Grammar and Sounds Bundles

- `a2-grammar.json`: G15-G24 theory cards and practice banks. `a2-sounds.json`: A2 sound rules and minimal pairs.

Status: done. `content/a2/build_grammar.py` → `a2-grammar.json`: 10 theory cards G15-G24 (`g15-past-continuous`, `g16-used-to` with the A2 irregular verbs, `g17-present-perfect`, `g18-perfect-vs-past`, `g19-quantifiers`, `g20-obligation-possibility`, `g21-verb-ing-to`, `g22-first-conditional`, `g23-relative-clauses`, `g24-comparison-adverbs`), each with a Vietnamese summary, formula, 5 examples and 5 typical Vietnamese-learner mistakes; `orderIndex` 15-24 after A1; the build checks slugs and the 15-word limit. As in A1, each point's practice bank is written in the week builders (exercises tagged `grammar:<slug>`, D14-D25). Sounds: the connected-speech rule cards are `a2-sounds.json` (Task 85); the A2 sound focuses (/ɔː/–/ɑː/, /ʃ/–/tʃ/, clusters, schwa) use the 40 A1 sound cards and their minimal pairs in the week lessons.

### Task D13 - A2 Scenarios

- 72 situation scenarios + 8 checkpoint scenarios (`cefrLevel = A2`, `maxTurns = 10`), each with a small problem to solve.

Status: done. `content/a2/build_scenarios.py` → `a2-scenarios.json`: 72 situation role-plays (the situations of spec §2.4, week by week) + 8 checkpoints, `cefrLevel` A2, 10 learner turns (end-of-A2 checkpoint: 12), opening lines of at most 15 words and target patterns from the week's grammar (G15-G24). Each situation ends with "Problem: …" (room not ready, lost luggage, wrong order, a gap in the CV…); the role-play prompt now tells the AI partner to raise the problem and let the learner solve it (`aiconversation/prompt.go`, only when the situation has a problem), and the task ends with "and solve the problem" so the report checks it. Groups "A2 · Week N · …", listed after A1 (`orderIndex` 101+). Model dialogues are linked once the week bundles exist (`BUILT_WEEKS`).

### Task D14-D17 and D22-D25 - A2 Weeks 1-8

- One task per week (D14-D17 = weeks 1-4, D22-D25 = weeks 5-8): 9 lessons + checkpoint, writing prompts, audio manifest; import and `check_import.py` clean. Weeks 4 and 8 are review weeks with 20-item checkpoints.

Status: Week 1 done (D14). `content/a2/build_week1.py` → `week-1.json`: Past and Stories, 9 lessons of about 75 minutes + checkpoint (G15 past continuous + when / while, G16 used to and the A2 irregular verbs, spiral review of G8 past simple), 18 passages (dialogues of 180-210 words ≈ 65-75 s, each with an inference question and weak was / were or used to dictation; texts of 150-175 words incl. an email, a review, a notice and a profile), 426 exercises (every expected answer checked against the grader), 5 writing prompts `w1-*` (8-12 sentences, model answers of about 100 words) and the 9 + 1 role-plays linked (`BUILT_WEEKS = {1}`). New passage genres REVIEW, AD and RULES (spec §2.4 A2 texts). `lesson_kit`: A2 role-play instructions mention the problem to solve; `--vocab` takes several rows files separated by commas. Week 2 done (D15): `build_week2.py` → `week-2.json`, Experiences (G17 present perfect with ever / never, just / already / yet, been / gone; spiral review of G8 and G15), 18 passages (dialogues of 175-205 words, texts of 150-170 words incl. reviews, a schedule and an airline notice), 422 exercises (all expected answers checked), connected speech: contractions I've / she's / hasn't and h-dropping in have / has; 5 prompts `w2-*`; role-plays linked (`BUILT_WEEKS = {1, 2}`). Week 3 done (D16): `build_week3.py` → `week-3.json`, Work (G18 present perfect or past simple, for / since, How long…?; review of G16-G17), 18 passages (dialogues of 175-215 words, texts of 150-160 words incl. a job advert, office rules and a bank advert), 417 exercises (all expected answers checked), linking and question intonation; 5 prompts `w3-*`; role-plays linked (`BUILT_WEEKS = {1, 2, 3}`). Week 4 done (D17): `build_week4.py` → `week-4.json`, Review 1 (G15-G18 mixed in longer situations: stolen phone, insurance claim, travel story, customer service follow-up, course, medical history, reunion, a guest, my year so far), sounds /ɔː/–/ɑː/ and -ed endings, 5 prompts `w4-*`. The checkpoint is the mid-A2 test: 20 items drawn from weeks 1-4 (`review_pool` copies the grammar and sound items of week-1..3.json, so build weeks 1-3 first); 719 exercises incl. the pool, all lesson answers checked. Week 5 done (D22): `build_week5.py` → `week-5.json`, Home and Food (G19 quantifiers, G21 verb + -ing / to V; review of A1 G12-G13), 18 passages incl. an ad, a recipe, building rules and an app review, 416 exercises (all lesson answers checked), sounds: /str/ /spl/ /skr/ clusters, weak to and of; 5 prompts `w5-*`. Week 6 done (D23): `build_week6.py` → `week-6.json`, Rules, Health and Services (G20 have to / don't have to / mustn't + might / could; review of A1 G7), 18 passages incl. staff and building rules, medicine instructions and a warranty, 411 exercises (all lesson answers checked), sounds: can / can't in fast speech, silent letters, /ʃ/–/tʃ/; 5 prompts `w6-*`. Week 7 done (D24): `build_week7.py` → `week-7.json`, Plans and People (G22 first conditional + when / as soon as / unless, G23 relative clauses who / which / that / where with TRANSFORM sentence-joining; review of A1 G9 and G14), 18 passages, 410 exercises (all lesson answers checked), sounds: contrastive sentence stress, intonation in lists, offers and choices; 5 prompts `w7-*`. Week 8 (D25) is built: 9 lessons plus the end-of-A2 test (20 random items from weeks 5-8 and a 12-turn role-play), 713 exercises, 5 writing prompts; all A2 weeks are now in a2-scenarios.json.

## 28. Milestone 27 - A2 Completion

### Task 86 - Level Completion

Requirements:

- Passing the last checkpoint of a level marks it done on the dashboard (badge + date) and the roadmap (A1 and A2).

Status: done. A level is done when its final checkpoint — the last lesson of its last CORE week (A1 Week 8, A2 Week 8) — is completed; nothing new is stored. `weekgate.CompletedLevel` / `LevelCompletions` find it; `GET /roadmap` returns `completedAt` on each CEFR band (the roadmap header shows "Đã hoàn thành" and "Hoàn thành A2 ngày dd/mm/yyyy"), `GET /dashboard/summary` returns `completedLevels` [{level, title, completedAt}] (a badge per level under the greeting), and completing the final checkpoint returns `lesson.completedLevel` so the result screen congratulates the learner. Checked end to end for A1 and A2 (the mid-A2 test does not count).

### Task 87 - A1 Extension and A2 QA and Study Run

Checklist:

- Every lesson of A1 weeks 5-8 and A2 can be completed end-to-end; fast-track tests and connected-speech feedback are correct.
- Full study run by the learner; content fixes logged and applied.

Status: automated QA done; the learner's study run is next. Checked on a fresh database copy with new learners:

- Content links (A1 weeks 5-8, A2 weeks 1-8): every vocabulary, grammar, scenario and passage slug resolves, every audio URL is in a manifest, no duplicate exercises or options, sentence limits respected (2 A1 stretch items of 13 words kept).
- End-to-end through the API: all 160 CORE lessons from A1 Week 1 to A2 Week 8 in order, 3,143 answers all graded correct, 255 checkpoint items; each lesson stays locked until the previous one is done, each week until its checkpoint, A2 until the A1 final test; A1 and A2 are then marked done on the dashboard and roadmap (Task 86). Checkpoint role-plays were recorded as finished sessions (the AI was not called).
- Fast track: lesson test-out (6 items; a pass completes the lesson with 10 XP and opens the next one; a fail logs the mistakes, keeps the next lesson locked and refuses a second try the same day); week test-out at 85 (week done, next week open; second early try the same day refused); all 16 weeks of A1 and A2 skipped with week tests, which also completes both levels; 72 A2 lesson test-outs passed (items drawn include connected-speech dictation, numbers, gap fill, stress and error correction).
- Connected speech: 234 items, all 7 rule cards present. Fix: dictation typed as heard (`I'm gonna…`, `wanna`) or without apostrophes (`Im`, `dont`) was graded wrong; normalisation now accepts them (spec §5.2), and the A2 notes say gonna / wanna are fine in dictation but not in writing (`week-5.json`, `week-8.json`, `a2-sounds.json` rebuilt).
- UI (Playwright): every exercise of 15 lessons (one per week of A1 5-8 and A2 1-8, plus the A1 final, mid-A2 and end-of-A2 tests) answered by clicking and typing: all graded correct, no page errors; an unfinished attempt resumes where it stopped; no horizontal scroll at phone width.

Study run (learner): re-import `week-5.json`, `week-8.json` and `a2-sounds.json`, generate the lesson audio, then study and note anything odd (audio, a hard or unnatural sentence, an answer that should be accepted, an AI partner that drifts) with the lesson name; the fixes are logged here.

# Part 4 - B1 Intermediate (Bridge to IELTS)

Goal of Part 4: B1 in 16 weeks (about 190-200 hours, Cambridge guided learning hours 350-400 from zero), with about 1,400 new words and phrases and grammar G25-G39, so the learner can move on to the IELTS course (B1 ≈ IELTS 4.0-5.0). Everyday situations stay the core; IELTS task shapes (long texts with True / False / Not Given and matching headings, the long turn, the opinion essay) come in step by step. Spec: `docs/foundation-spec.md` §1.2, §2.5, §2.6. Same conventions as Parts 2-3; B1 content prefix `b1-`, built in `content/b1/` with the shared `lesson_kit.py`. Start after Task 87.

## 29. Milestone 28 - B1 Level in the Engine

### Task 88 - B1 Band Level

Requirements:

- Seed the "B1 Intermediate" band level (`cefr_level = B1`, `band_score = 3.0`) in the Foundation course; B1 Week 1 opens when the A2 final test is passed; vocabulary topics always open.
- `cefr` package: B1 writing rubric (paragraphs, range of tenses, linking words, opinions with reasons, word count); content import sets B1 lessons' band range (3.0-3.5).
- `lesson_kit.py`: B1 role-play instructions (12 turns, follow-up why / how, one polite disagreement), sentence limit 20, B1 passage length checks.

Status: done. `go run ./cmd/seed -only-foundation` adds "B1 Intermediate" (`cefr_level` B1, `band_score` 3.0, range 3.0-3.5, order 3) without topics; until content is imported the roadmap shows "Nội dung cấp này đang được soạn." and the Foundation tab "B1 · sắp có". The weekgate rule opens B1 Week 1 after the A2 final test and imported B1 lessons get the 3.0-3.5 range (checked with a throw-away B1 bundle, then removed). Role-play rule for B1 (§6.1): max 20 words, follow-up why / how, one polite disagreement. `cefr.WritingRubric("B1")`: 2-4 paragraphs, 120-150 / 150-180 words, range of tenses, linking words, reasons for opinions; `cefr.StudyHours`: A1 and A2 90-100 h, B1 180-200 h. Foundation dashboard: study target per level, and a locked level shows its reason ("Hoàn thành A2 để mở B1.") instead of "Học tiếp" (the A2 tab had the same problem before A1 was done); the goals card is hidden while a level has no goals (B1 goals come with Task 93). `lesson_kit.py`: B1 role-play instructions, `PASSAGE_WORDS` per level (A2 listening 170-260 / reading 150-250, B1 300-450 / 250-400) checked when a week is built (all A2 weeks pass unchanged).

### Task 89 - Long Turn (IELTS Speaking Part 2 Shape)

Requirements:

- New exercise type `LONG_TURN`: topic card (title, 3-4 prompts, optional useful phrases), 60 s preparation timer, recording of 1-2 minutes.
- Backend transcribes the recording and returns AI feedback (JSON schema): fluency and coherence, vocabulary, grammar, pronunciation (word level), speaking time, a corrected version of 2-3 sentences, Vietnamese comments; mistakes go to the mistake log. Counts against the AI quota.
- Can be used inside a SPEAKING activity and in the week 8 and 16 checkpoints; content import validates it.

Status: done. Exercise type `LONG_TURN` (payload: title, 2-5 prompts, optional phrases, prepSeconds 60, minSeconds 60, maxSeconds 120, at most 180; answer: optional minScore 60). `POST /exercises/:exerciseId/long-turn` takes the WAV (or a typed talk when there is no microphone), transcribes it, asks the AI for fluency and coherence, vocabulary and grammar (1-10), missed prompts, up to 8 mistakes, 2-3 better sentences and a Vietnamese comment, adds a pronunciation estimate from the transcription confidence, caps fluency when the talk is shorter than minSeconds, stores `long_turn_attempts` and logs the mistakes (spec §6.8). The answer `{ "attemptId" }` is correct at minScore or more. Quota `AI_LONG_TURN_DAILY_LIMIT` (20). Checkpoints always give their long turns after the drawn items; lesson test-outs never use them; import accepts them only in SPEAKING and CHECKPOINT activities. Frontend: topic card → 1 minute preparation with notes (or "Nói ngay") → recording with timer, minimum marker and level meter (auto stop at maxSeconds) → report (score, time, words per minute, four criteria, missed prompts, mistakes, better sentences, transcript) with "Nói lại" before checking; typed fallback with a word target. Checked with a fake OpenAI endpoint: recorded and typed talks, short / silent recordings, wrong attempt, locked lesson, checkpoint draw, and the whole flow in the browser with a fake microphone.

### Task 90 - Paragraph Writing and Essays

Requirements:

- Writing prompts accept `minWords` / `maxWords` and an optional paragraph plan (e.g. introduction, body 1, body 2, conclusion) shown as the frame; the editor shows a live word count and paragraph count.
- B1 grading adds paragraphing and coherence; the feedback marks which paragraph each mistake is in.

Status: done. WRITING content takes `minWords` / `maxWords` (30-400) and `paragraphPlan` (2-6 steps of title, hintVi, frame) besides the sentence limits (spec §4.1); import validates them and `writing_prompts.writing_activity` passes them through (A1-A2 bundles unchanged). A word-count text is graded from 70% of minWords to 150% of maxWords; the grader receives the length rule, the plan, the word and paragraph counts and the paragraphs numbered, and coherence now covers one idea per paragraph. The report adds `paragraphNotes` (paragraph tasks only), `wordCount`, `paragraphCount` and `paragraph` on each mistake. Frontend: the plan as numbered paragraph cards with their frames (the paragraph being written is highlighted), live word and paragraph counters, a larger editor, "Đoạn N" on the selected mistake and "Nhận xét từng đoạn" under the text. Checked with a fake AI endpoint (B1 essay in the browser) and an A2 sentence prompt (unchanged).

### Task 91 - Longer Passages and IELTS-Style Question Sets

Requirements:

- Passage limits per level in content validation (B1: dialogues up to about 450 words, texts up to 400 words); monologue genres for listening (ANNOUNCEMENT, TALK, PODCAST, VOICEMAIL).
- Reading view numbers paragraphs (A, B, C…) for matching headings; True / False / Not Given items show the three fixed options and a short explanation of "Not Given".
- Listening audio at rate 1.0 for B1.

Status: done. New passage genres ANNOUNCEMENT, TALK, PODCAST, VOICEMAIL (listening, `PassageGenre.IsListening`) and REPORT, BLOG, GUIDE (reading), in the importer, the reading view labels and the passage import page. `cefr.MaxPassageWords` per level (A1 150; A2 300 listening / 280 reading; B1 450 / 400; later 700 / 600): a longer passage gets an import warning, not an error, since real recordings run longer (all A1-A2 passages are within). `MULTIPLE_CHOICE` formats `TFNG` (fixed options T / F / NG, validated; three columns and a one-line explanation of Not Given) and `HEADING` (paragraph letter + at least 3 headings; a "Chọn tiêu đề đúng cho đoạn B" badge). `content.paragraphLabels` letters the reading passage's paragraphs A, B, C…. B1 audio: `generate_lesson_audio.sh` defaults to 185 words/min for b1, and `lesson_kit` gives B1 listening the speeds 0.85 / 1.0 (A1-A2 bundles unchanged). Checked with a throw-away B1 bundle (warning on a 468-word podcast; headings and TFNG answered in the browser), then removed.

## 30. Milestone 29 - B1 Content Tools

### Task 92 - Content Kit for B1

Requirements:

- `lesson_kit` helpers for TFNG sets, matching headings, note completion, long-turn cards and essay prompts; `review_pool` shared by all levels (used for weeks 4, 8, 12, 16).
- Check scripts (passage lengths, error-correction preview, answer self-check) take the level's limits.

Status: done. `lesson_kit.py`: `tfng`, `headings` (one item per paragraph, one shared shuffled list i, ii, iii…; `reading()` letters the paragraphs and stops on a missing one), `note_completion` (`LISTEN_GAP_FILL` with `format: NOTES` on the activity's passage, answers within maxWords; import accepts it without its own audio), monologue `listening(…, genre=…)` (slug `-listening`, no speaker labels), `long_turn` / `long_turn_activity`, shared `review_pool` (A2 weeks 4 and 8 now use it), passage lengths checked by genre (`LISTENING_GENRES`); `writing_prompts.paragraph_plan` and the model-answer check for word-count prompts. `check_week.py` checks any built week against its level (passage lengths and seconds, long sentences, error-correction preview, TFNG / heading / notes items, long turns, writing prompts); the expected answers are graded by the import preview (`check_import.py`). Frontend: notes items are shown left-aligned with wider blanks and the word limit. All A1 and A2 bundles rebuild byte for byte; a throw-away B1 week built with every new helper passed `check_week.py`, imported without warnings and played in the browser, then was removed.

## 31. Milestone 30 - B1 Content

### Task D26 - B1 Vocabulary

Requirements:

- About 1,400 entries in about 16 topics: about 1,100 B1 words not in A1-A2 and about 300 phrasal verbs and collocations; IPA, Vietnamese meaning, example of at most 20 words, audio manifest; same checks as the A2 builder.

Status: done. `content/b1-vocabulary`: 1,393 entries in 16 topics and 114 lessons (7-16 words each), all new against A1-A2, about 300 of them phrasal verbs, collocations and fixed phrases (topics 15-16 plus 2-4 per lesson elsewhere); American spelling and IPA, Vietnamese meaning, simple English definition, own example of at most 20 words with its Vietnamese translation. Headwords were picked with the *English Vocabulary in Use* index as a reference list plus our own IELTS-topic additions; no text from the book is used and lessons do not follow its units (README). `build_b1.py` (A2 builder with A1+A2 duplicate check and the 20-word limit) builds `b1_vocabulary_import.xlsx`, `audio_manifest.tsv` and `backend/seeds/data/foundation_b1.json`; the foundation seed now creates the B1 topics and lessons and their quizzes. Checked: build with 0 problems, seed → import (1,393 rows, 0 invalid) → seed, 570 B1 quiz questions, B1 vocabulary topics open on the roadmap while the B1 weeks still show "Bài học theo tuần của cấp này đang được soạn."; backend tests pass.

### Task D27 - B1 Grammar and Sounds Bundles

Requirements:

- Theory cards G25-G39 (Vietnamese summary, formula, 5 examples, 5 typical Vietnamese-learner mistakes); `b1-sounds.json` with the B1 sound rules (weak forms of had / would / been, stress shift in word families, compound and phrasal verb stress, chunking, intonation for feelings).

Status: done. `content/b1/build_grammar.py` → `b1-grammar.json`: 15 theory cards G25-G39 (`g25-narrative-tenses`, `g26-future-forms`, `g27-present-perfect-continuous`, `g28-passive-simple`, `g29-passive-perfect-modal`, `g30-modals-deduction`, `g31-second-conditional`, `g32-reported-statements`, `g33-reported-questions`, `g34-non-defining-relatives`, `g35-phrasal-verbs`, `g36-third-conditional`, `g37-wish`, `g38-used-to-be-used-to`, `g39-linking-contrast`), each with a Vietnamese summary, formula, 5 examples and 5 typical Vietnamese-learner mistakes; `orderIndex` 25-39; the build checks slugs and the 20-word limit. g25, g26, g27, g31 and g36 are tense points on the dashboard (`tenseTags`). As in A1-A2, practice banks come with the week builders. `content/b1/build_sounds.py` → `b1-sounds.json`: 12 CONNECTED cards (`weak-aux`, `modal-have`, `future`, `ing-ending`, `fam-stress`, `compound`, `phrasal`, `chunking`, `reported`, `feelings`, `contrast`, `rhythm`; 67 example phrases with IPA and audio manifest; `orderIndex` 201+), mapped to the weeks in `content/b1/README.md`. `/pronunciation` now groups rule cards by level (A2 101+, B1 201+: "Nói tự nhiên: trọng âm, ngắt nghỉ, ngữ điệu (B1)"), the card badge shows the level, and the mistake log has Vietnamese labels for the B1 card tags. Also `content/b1/README.md`, `check_import.py` and `generate_lesson_audio.sh` (185 words/min). Checked: both bundles import with 0 errors (15 + 12 created), the cards and grammar pages render, backend tests, `tsc` and eslint pass.

### Task D28 - B1 Scenarios

Requirements:

- 144 situation role-plays + 16 checkpoints, `cefrLevel` B1, 12 learner turns (14 for weeks 8 and 16), each with a problem or a point of disagreement; long-turn topic cards for weeks 8-16.

### Task D29-D44 - B1 Weeks 1-16

Requirements:

- One task per week (D29 = Week 1 … D44 = Week 16) following §2.6: 9 lessons of about 75 minutes + checkpoint, 18 passages, 5 writing prompts, role-plays linked; weeks 4, 8, 12 and 16 are review weeks (20-item checkpoints; week 8 = mid-B1 test, week 16 = end-of-B1 test).

## 32. Milestone 31 - B1 Completion

### Task 93 - Hand-Off to IELTS

Requirements:

- B1 goals checklist on the Foundation dashboard (spec §1.2), like A1 and A2.
- After the end-of-B1 test: a result page with the level badge, an estimated IELTS range from the B1 tests and long turns, and a button that switches the active course to the IELTS roadmap at the matching band.

### Task 94 - B1 QA and Study Run

Checklist:

- Every B1 lesson can be completed end-to-end; long-turn and essay feedback are useful and within the AI quota; IELTS-style sets are graded correctly.
- Full study run by the learner; content fixes logged and applied.
