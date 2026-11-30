package lessonactivity

import (
	"github.com/gin-gonic/gin"
	"gorm.io/gorm"

	"ielts-learning/backend/internal/middleware"
	sharedjwt "ielts-learning/backend/internal/shared/jwt"
)

func RegisterRoutes(router *gin.RouterGroup, db *gorm.DB, jwtManager sharedjwt.Manager, aiGrader *AIGrader) {
	repository := NewRepository(db)
	service := NewService(repository, aiGrader)
	handler := NewHandler(service)

	auth := middleware.Auth(jwtManager)
	router.GET("/lessons/:lessonId/activities", auth, handler.ListActivities)
	router.GET("/activities/:activityId", auth, handler.GetActivity)
	router.POST("/activities/:activityId/answers", auth, handler.SubmitAnswer)
	router.POST("/activities/:activityId/complete", auth, handler.CompleteActivity)
	router.GET("/lessons/:lessonId/test-out", auth, handler.GetTestOut)
	router.POST("/lessons/:lessonId/test-out", auth, handler.StartTestOut)
	router.POST("/test-outs/:testOutId/answers", auth, handler.AnswerTestOut)
	router.POST("/test-outs/:testOutId/finish", auth, handler.FinishTestOut)
	router.POST("/writing/submissions", auth, handler.SubmitWriting)
	router.POST("/exercises/:exerciseId/long-turn", auth, handler.SubmitLongTurn)
	router.POST("/writing/submissions/:submissionId/rewrite", auth, handler.RewriteWriting)
}
