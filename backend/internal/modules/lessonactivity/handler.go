package lessonactivity

import (
	"errors"
	"io"
	"log"
	"net/http"
	"strconv"

	"github.com/gin-gonic/gin"

	"ielts-learning/backend/internal/middleware"
	"ielts-learning/backend/internal/shared/response"
)

type Handler struct {
	service Service
}

func NewHandler(service Service) Handler {
	return Handler{service: service}
}

// ListActivities godoc
// @Summary List lesson activities
// @Description Return a lesson's skill activities in order with the user's progress and lock state. Exercise data is not included.
// @Tags Activities
// @Accept json
// @Produce json
// @Security BearerAuth
// @Param lessonId path int true "Lesson ID"
// @Success 200 {object} response.SuccessResponse{data=LessonActivitiesResponse}
// @Failure 400 {object} response.ErrorResponse
// @Failure 401 {object} response.ErrorResponse
// @Failure 403 {object} response.ErrorResponse
// @Failure 404 {object} response.ErrorResponse
// @Failure 500 {object} response.ErrorResponse
// @Router /lessons/{lessonId}/activities [get]
func (h Handler) ListActivities(c *gin.Context) {
	userID, ok := middleware.GetUserID(c)
	if !ok {
		response.Error(c, http.StatusUnauthorized, "UNAUTHORIZED", "Authentication is required")
		return
	}
	lessonID, ok := parseIDParam(c, "lessonId")
	if !ok {
		return
	}

	result, err := h.service.ListActivities(userID, lessonID)
	if err != nil {
		writeActivityError(c, err)
		return
	}

	response.OK(c, result)
}

// GetActivity godoc
// @Summary Get activity
// @Description Return an activity with its exercises (prompt and public payload only — never the answers) and the answers already given in the current attempt.
// @Tags Activities
// @Accept json
// @Produce json
// @Security BearerAuth
// @Param activityId path int true "Activity ID"
// @Success 200 {object} response.SuccessResponse{data=ActivityDetailResponse}
// @Failure 400 {object} response.ErrorResponse
// @Failure 401 {object} response.ErrorResponse
// @Failure 403 {object} response.ErrorResponse
// @Failure 404 {object} response.ErrorResponse
// @Failure 500 {object} response.ErrorResponse
// @Router /activities/{activityId} [get]
func (h Handler) GetActivity(c *gin.Context) {
	userID, ok := middleware.GetUserID(c)
	if !ok {
		response.Error(c, http.StatusUnauthorized, "UNAUTHORIZED", "Authentication is required")
		return
	}
	activityID, ok := parseIDParam(c, "activityId")
	if !ok {
		return
	}

	result, err := h.service.GetActivity(userID, activityID)
	if err != nil {
		writeActivityError(c, err)
		return
	}

	response.OK(c, result)
}

// SubmitAnswer godoc
// @Summary Answer an exercise
// @Description Grade one exercise answer and return immediate feedback. The answer shape depends on the exercise type (docs/foundation-spec.md §5.1).
// @Tags Activities
// @Accept json
// @Produce json
// @Security BearerAuth
// @Param activityId path int true "Activity ID"
// @Param request body SubmitAnswerRequest true "Answer"
// @Success 200 {object} response.SuccessResponse{data=AnswerResult}
// @Failure 400 {object} response.ErrorResponse
// @Failure 401 {object} response.ErrorResponse
// @Failure 403 {object} response.ErrorResponse
// @Failure 404 {object} response.ErrorResponse
// @Failure 500 {object} response.ErrorResponse
// @Router /activities/{activityId}/answers [post]
func (h Handler) SubmitAnswer(c *gin.Context) {
	userID, ok := middleware.GetUserID(c)
	if !ok {
		response.Error(c, http.StatusUnauthorized, "UNAUTHORIZED", "Authentication is required")
		return
	}
	activityID, ok := parseIDParam(c, "activityId")
	if !ok {
		return
	}

	var req SubmitAnswerRequest
	if err := c.ShouldBindJSON(&req); err != nil {
		response.ValidationError(c, map[string]string{"request": "Invalid JSON request body"})
		return
	}
	fields := map[string]string{}
	if req.ExerciseID == 0 {
		fields["exerciseId"] = "exerciseId is required"
	}
	if len(req.Answer) == 0 || string(req.Answer) == "null" {
		fields["answer"] = "answer is required"
	}
	if len(fields) > 0 {
		response.ValidationError(c, fields)
		return
	}

	result, err := h.service.SubmitAnswer(c.Request.Context(), userID, activityID, req)
	if err != nil {
		writeActivityError(c, err)
		return
	}

	response.OK(c, result)
}

// CompleteActivity godoc
// @Summary Finish an activity attempt
// @Description Score the current attempt, pass or fail the activity, award XP on the first pass, and complete the lesson when every required activity is passed.
// @Tags Activities
// @Accept json
// @Produce json
// @Security BearerAuth
// @Param activityId path int true "Activity ID"
// @Success 200 {object} response.SuccessResponse{data=CompleteActivityResponse}
// @Failure 400 {object} response.ErrorResponse
// @Failure 401 {object} response.ErrorResponse
// @Failure 403 {object} response.ErrorResponse
// @Failure 404 {object} response.ErrorResponse
// @Failure 500 {object} response.ErrorResponse
// @Router /activities/{activityId}/complete [post]
func (h Handler) CompleteActivity(c *gin.Context) {
	userID, ok := middleware.GetUserID(c)
	if !ok {
		response.Error(c, http.StatusUnauthorized, "UNAUTHORIZED", "Authentication is required")
		return
	}
	activityID, ok := parseIDParam(c, "activityId")
	if !ok {
		return
	}

	result, err := h.service.CompleteActivity(userID, activityID)
	if err != nil {
		writeActivityError(c, err)
		return
	}

	response.OK(c, result)
}

func parseIDParam(c *gin.Context, name string) (uint, bool) {
	value, err := strconv.ParseUint(c.Param(name), 10, 64)
	if err != nil || value == 0 {
		response.ValidationError(c, map[string]string{name: name + " must be a positive integer"})
		return 0, false
	}
	return uint(value), true
}

func writeActivityError(c *gin.Context, err error) {
	switch {
	case errors.Is(err, ErrLessonNotFound):
		response.Error(c, http.StatusNotFound, "LESSON_NOT_FOUND", "Lesson was not found")
	case errors.Is(err, ErrActivityNotFound):
		response.Error(c, http.StatusNotFound, "ACTIVITY_NOT_FOUND", "Activity was not found")
	case errors.Is(err, ErrLessonLocked):
		response.Error(c, http.StatusForbidden, "LESSON_LOCKED", "Complete previous lessons to unlock this lesson")
	case errors.Is(err, ErrActivityLocked):
		response.Error(c, http.StatusForbidden, "ACTIVITY_LOCKED", "Complete the previous activities first")
	case errors.Is(err, ErrActivityNotStarted):
		response.Error(c, http.StatusBadRequest, "ACTIVITY_NOT_STARTED", "Answer at least one exercise before finishing")
	case errors.Is(err, ErrExerciseNotInActivity):
		response.Error(c, http.StatusBadRequest, "EXERCISE_NOT_IN_ACTIVITY", "This exercise does not belong to the activity")
	case errors.Is(err, ErrInvalidAnswerShape):
		response.Error(c, http.StatusBadRequest, "INVALID_ANSWER_SHAPE", "The answer does not match this exercise type")
	case errors.Is(err, ErrNotWritingActivity):
		response.Error(c, http.StatusBadRequest, "NOT_WRITING_ACTIVITY", "This activity is not a writing activity")
	case errors.Is(err, ErrWritingTooShort), errors.Is(err, ErrWritingTooLong):
		response.ValidationError(c, map[string]string{"text": err.Error()})
	case errors.Is(err, ErrWritingNotFound):
		response.Error(c, http.StatusNotFound, "WRITING_NOT_FOUND", "Writing submission was not found")
	case errors.Is(err, ErrWritingNotRewritable):
		response.Error(c, http.StatusConflict, "WRITING_NOT_REWRITABLE", "This submission does not need a rewrite")
	case errors.Is(err, ErrWritingNotCompleted):
		response.Error(c, http.StatusBadRequest, "WRITING_NOT_COMPLETED", "Submit your text and its rewrite before finishing")
	case errors.Is(err, ErrSpeakingNotCompleted):
		response.Error(c, http.StatusBadRequest, "SPEAKING_NOT_COMPLETED", "Finish a conversation with the AI before completing this activity")
	case errors.Is(err, ErrNotLongTurn):
		response.Error(c, http.StatusBadRequest, "NOT_LONG_TURN", "This exercise is not a long turn")
	case errors.Is(err, ErrLongTurnNoInput):
		response.Error(c, http.StatusBadRequest, "AUDIO_INVALID", `A recording under "audio" or a typed talk under "transcript" is required`)
	case errors.Is(err, ErrLongTurnNoSpeech):
		response.Error(c, http.StatusUnprocessableEntity, "NO_SPEECH", "No speech was heard in the recording. Check the microphone and try again.")
	case errors.Is(err, ErrLongTurnTooShort):
		response.Error(c, http.StatusUnprocessableEntity, "TALK_TOO_SHORT", "The talk is too short to grade: say at least a few sentences.")
	case errors.Is(err, ErrAILimitReached):
		response.Error(c, http.StatusTooManyRequests, "AI_LIMIT_REACHED", "You have used today's AI gradings. Try again tomorrow.")
	case errors.Is(err, ErrAIUnavailable):
		log.Printf("lessonactivity ai: %v", err)
		response.Error(c, http.StatusServiceUnavailable, "AI_UNAVAILABLE", "AI grading is not available right now")
	case errors.Is(err, ErrTestOutUnavailable):
		response.Error(c, http.StatusBadRequest, "TEST_OUT_UNAVAILABLE", "This lesson cannot be skipped with a quick test")
	case errors.Is(err, ErrTestOutUsedToday):
		response.Error(c, http.StatusConflict, "TEST_OUT_USED_TODAY", "You have already used today's attempt for this test. Try again tomorrow.")
	case errors.Is(err, ErrTestOutNotFound):
		response.Error(c, http.StatusNotFound, "TEST_OUT_NOT_FOUND", "Quick test was not found")
	case errors.Is(err, ErrTestOutFinished):
		response.Error(c, http.StatusConflict, "TEST_OUT_FINISHED", "This quick test is already finished")
	case errors.Is(err, ErrAlreadyAnswered):
		response.Error(c, http.StatusConflict, "ALREADY_ANSWERED", "This item is already answered")
	case errors.Is(err, ErrInvalidAnswerKey):
		log.Printf("lessonactivity: %v", err)
		response.Error(c, http.StatusInternalServerError, "EXERCISE_DATA_INVALID", "This exercise is misconfigured")
	default:
		log.Printf("lessonactivity: %v", err)
		response.Error(c, http.StatusInternalServerError, "INTERNAL_ERROR", "Something went wrong")
	}
}

// SubmitWriting godoc
// @Summary Submit a text for a WRITING activity
// @Description The AI scores the text (task, grammar, vocabulary, coherence; overall = 10 × average) and marks each mistake with its position, correction and a Vietnamese explanation. Mistakes are logged for review. A text with mistakes must be rewritten before the activity can be completed.
// @Tags Activities
// @Accept json
// @Produce json
// @Security BearerAuth
// @Param request body SubmitWritingRequest true "Activity and text"
// @Success 200 {object} response.SuccessResponse{data=WritingSubmissionResponse}
// @Failure 400 {object} response.ErrorResponse
// @Failure 403 {object} response.ErrorResponse
// @Failure 429 {object} response.ErrorResponse
// @Failure 503 {object} response.ErrorResponse
// @Router /writing/submissions [post]
func (h Handler) SubmitWriting(c *gin.Context) {
	userID, ok := middleware.GetUserID(c)
	if !ok {
		response.Error(c, http.StatusUnauthorized, "UNAUTHORIZED", "Authentication is required")
		return
	}
	var req SubmitWritingRequest
	if err := c.ShouldBindJSON(&req); err != nil || req.ActivityID == 0 {
		response.ValidationError(c, map[string]string{"request": "activityId and text are required"})
		return
	}
	result, err := h.service.SubmitWriting(c.Request.Context(), userID, req)
	if err != nil {
		writeActivityError(c, err)
		return
	}
	response.OK(c, result)
}

// RewriteWriting godoc
// @Summary Submit the rewrite of a text
// @Description Checks the corrected text; the submission is COMPLETED when no mistakes remain (otherwise the remaining ones are returned in rewriteReport).
// @Tags Activities
// @Accept json
// @Produce json
// @Security BearerAuth
// @Param submissionId path int true "Writing submission ID"
// @Param request body RewriteWritingRequest true "Rewritten text"
// @Success 200 {object} response.SuccessResponse{data=WritingSubmissionResponse}
// @Failure 400 {object} response.ErrorResponse
// @Failure 404 {object} response.ErrorResponse
// @Failure 409 {object} response.ErrorResponse
// @Failure 429 {object} response.ErrorResponse
// @Router /writing/submissions/{submissionId}/rewrite [post]
func (h Handler) RewriteWriting(c *gin.Context) {
	userID, ok := middleware.GetUserID(c)
	if !ok {
		response.Error(c, http.StatusUnauthorized, "UNAUTHORIZED", "Authentication is required")
		return
	}
	submissionID, ok := parseIDParam(c, "submissionId")
	if !ok {
		return
	}
	var req RewriteWritingRequest
	if err := c.ShouldBindJSON(&req); err != nil {
		response.ValidationError(c, map[string]string{"request": "text is required"})
		return
	}
	result, err := h.service.RewriteWriting(c.Request.Context(), userID, submissionID, req)
	if err != nil {
		writeActivityError(c, err)
		return
	}
	response.OK(c, result)
}

// GetTestOut godoc
// @Summary Lesson quick test status
// @Description Whether the lesson can be skipped with a quick test (6 items from its exercises, pass mark 90, one per lesson per day) and today's test with its answers, if any.
// @Tags Activities
// @Produce json
// @Security BearerAuth
// @Param lessonId path int true "Lesson ID"
// @Success 200 {object} response.SuccessResponse{data=TestOutResponse}
// @Failure 403 {object} response.ErrorResponse
// @Failure 404 {object} response.ErrorResponse
// @Router /lessons/{lessonId}/test-out [get]
func (h Handler) GetTestOut(c *gin.Context) {
	userID, ok := middleware.GetUserID(c)
	if !ok {
		response.Error(c, http.StatusUnauthorized, "UNAUTHORIZED", "Authentication is required")
		return
	}
	lessonID, ok := parseIDParam(c, "lessonId")
	if !ok {
		return
	}
	result, err := h.service.GetTestOut(userID, lessonID)
	if err != nil {
		writeActivityError(c, err)
		return
	}
	response.OK(c, result)
}

// StartTestOut godoc
// @Summary Start a lesson quick test
// @Description Draws today's quick test for the lesson (or returns the open one). Not available for completed lessons and checkpoints.
// @Tags Activities
// @Produce json
// @Security BearerAuth
// @Param lessonId path int true "Lesson ID"
// @Success 200 {object} response.SuccessResponse{data=TestOutResponse}
// @Failure 400 {object} response.ErrorResponse
// @Failure 403 {object} response.ErrorResponse
// @Failure 409 {object} response.ErrorResponse
// @Router /lessons/{lessonId}/test-out [post]
func (h Handler) StartTestOut(c *gin.Context) {
	userID, ok := middleware.GetUserID(c)
	if !ok {
		response.Error(c, http.StatusUnauthorized, "UNAUTHORIZED", "Authentication is required")
		return
	}
	lessonID, ok := parseIDParam(c, "lessonId")
	if !ok {
		return
	}
	result, err := h.service.StartTestOut(userID, lessonID)
	if err != nil {
		writeActivityError(c, err)
		return
	}
	response.OK(c, result)
}

// AnswerTestOut godoc
// @Summary Answer a quick test item
// @Description Grades one item of an open quick test. Wrong answers go to the mistake log.
// @Tags Activities
// @Accept json
// @Produce json
// @Security BearerAuth
// @Param testOutId path int true "Quick test ID"
// @Param request body SubmitAnswerRequest true "Answer"
// @Success 200 {object} response.SuccessResponse{data=AnswerResult}
// @Failure 400 {object} response.ErrorResponse
// @Failure 404 {object} response.ErrorResponse
// @Failure 409 {object} response.ErrorResponse
// @Router /test-outs/{testOutId}/answers [post]
func (h Handler) AnswerTestOut(c *gin.Context) {
	userID, ok := middleware.GetUserID(c)
	if !ok {
		response.Error(c, http.StatusUnauthorized, "UNAUTHORIZED", "Authentication is required")
		return
	}
	testOutID, ok := parseIDParam(c, "testOutId")
	if !ok {
		return
	}
	var req SubmitAnswerRequest
	if err := c.ShouldBindJSON(&req); err != nil {
		response.ValidationError(c, map[string]string{"request": "Invalid JSON request body"})
		return
	}
	fields := map[string]string{}
	if req.ExerciseID == 0 {
		fields["exerciseId"] = "exerciseId is required"
	}
	if len(req.Answer) == 0 || string(req.Answer) == "null" {
		fields["answer"] = "answer is required"
	}
	if len(fields) > 0 {
		response.ValidationError(c, fields)
		return
	}
	result, err := h.service.AnswerTestOut(c.Request.Context(), userID, testOutID, req)
	if err != nil {
		writeActivityError(c, err)
		return
	}
	response.OK(c, result)
}

// FinishTestOut godoc
// @Summary Finish a quick test
// @Description Scores the quick test. At 90 or more every required activity of the lesson is passed, the lesson is completed (quick-test XP only) and the next lesson unlocks.
// @Tags Activities
// @Produce json
// @Security BearerAuth
// @Param testOutId path int true "Quick test ID"
// @Success 200 {object} response.SuccessResponse{data=FinishTestOutResponse}
// @Failure 403 {object} response.ErrorResponse
// @Failure 404 {object} response.ErrorResponse
// @Failure 409 {object} response.ErrorResponse
// @Router /test-outs/{testOutId}/finish [post]
func (h Handler) FinishTestOut(c *gin.Context) {
	userID, ok := middleware.GetUserID(c)
	if !ok {
		response.Error(c, http.StatusUnauthorized, "UNAUTHORIZED", "Authentication is required")
		return
	}
	testOutID, ok := parseIDParam(c, "testOutId")
	if !ok {
		return
	}
	result, err := h.service.FinishTestOut(userID, testOutID)
	if err != nil {
		writeActivityError(c, err)
		return
	}
	response.OK(c, result)
}

// maxLongTurnBytes leaves room above 3 minutes of 16 kHz mono 16-bit PCM (~5.8 MB).
const maxLongTurnBytes = 7 << 20

// SubmitLongTurn godoc
// @Summary Grade a long turn (1-2 minute talk)
// @Description Transcribes the recording of a LONG_TURN exercise (IELTS Speaking Part 2 shape) and returns AI feedback: fluency and coherence, vocabulary, grammar (1-10) and, from the transcription confidence, a pronunciation estimate; overall = 10 × average. Without a microphone the talk can be typed ("transcript"; no pronunciation score). Mistakes are logged for review. Submit {"attemptId"} as the exercise answer. The audio is not stored.
// @Tags Activities
// @Accept multipart/form-data
// @Produce json
// @Security BearerAuth
// @Param exerciseId path int true "LONG_TURN exercise ID"
// @Param audio formData file false "WAV recording (16 kHz, mono, 16-bit, max 3 minutes)"
// @Param transcript formData string false "Typed talk when no microphone is available"
// @Success 200 {object} response.SuccessResponse{data=LongTurnAttemptResponse}
// @Failure 400 {object} response.ErrorResponse
// @Failure 403 {object} response.ErrorResponse
// @Failure 422 {object} response.ErrorResponse
// @Failure 429 {object} response.ErrorResponse
// @Failure 503 {object} response.ErrorResponse
// @Router /exercises/{exerciseId}/long-turn [post]
func (h Handler) SubmitLongTurn(c *gin.Context) {
	userID, ok := middleware.GetUserID(c)
	if !ok {
		response.Error(c, http.StatusUnauthorized, "UNAUTHORIZED", "Authentication is required")
		return
	}
	exerciseID, ok := parseIDParam(c, "exerciseId")
	if !ok {
		return
	}
	input := LongTurnInput{Transcript: c.PostForm("transcript")}
	if fileHeader, err := c.FormFile("audio"); err == nil {
		if fileHeader.Size > maxLongTurnBytes {
			response.Error(c, http.StatusBadRequest, "AUDIO_INVALID", "Recording is too long (max 3 minutes)")
			return
		}
		file, err := fileHeader.Open()
		if err != nil {
			response.Error(c, http.StatusBadRequest, "AUDIO_INVALID", "Could not read the recording")
			return
		}
		defer file.Close()
		audio, err := io.ReadAll(io.LimitReader(file, maxLongTurnBytes+1))
		if err != nil || len(audio) > maxLongTurnBytes {
			response.Error(c, http.StatusBadRequest, "AUDIO_INVALID", "Could not read the recording")
			return
		}
		input.Audio = audio
	}
	result, err := h.service.SubmitLongTurn(c.Request.Context(), userID, exerciseID, input)
	if err != nil {
		writeActivityError(c, err)
		return
	}
	response.OK(c, result)
}
