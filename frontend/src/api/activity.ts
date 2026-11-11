import { api, unwrapData } from '@/api/api'
import type {
  ActivityDetailResponse,
  AnswerResult,
  CompleteActivityResponse,
  FinishTestOutResponse,
  LessonActivitiesResponse,
  SubmitAnswerInput,
  TestOutResponse,
} from '@/types/activity'
import type { APIResponse } from '@/types/api'

export async function getLessonActivities(lessonId: number | string) {
  const response = await api.get<APIResponse<LessonActivitiesResponse>>(
    `/lessons/${lessonId}/activities`,
  )

  return unwrapData<LessonActivitiesResponse>(response)
}

export async function getActivity(activityId: number | string) {
  const response = await api.get<APIResponse<ActivityDetailResponse>>(
    `/activities/${activityId}`,
  )

  return unwrapData<ActivityDetailResponse>(response)
}

export async function submitActivityAnswer(
  activityId: number | string,
  input: SubmitAnswerInput,
) {
  const response = await api.post<APIResponse<AnswerResult>>(
    `/activities/${activityId}/answers`,
    input,
  )

  return unwrapData<AnswerResult>(response)
}

export async function completeActivity(activityId: number | string) {
  const response = await api.post<APIResponse<CompleteActivityResponse>>(
    `/activities/${activityId}/complete`,
  )

  return unwrapData<CompleteActivityResponse>(response)
}

export async function getTestOut(lessonId: number | string) {
  const response = await api.get<APIResponse<TestOutResponse>>(`/lessons/${lessonId}/test-out`)
  return unwrapData<TestOutResponse>(response)
}

export async function startTestOut(lessonId: number | string) {
  const response = await api.post<APIResponse<TestOutResponse>>(`/lessons/${lessonId}/test-out`)
  return unwrapData<TestOutResponse>(response)
}

export async function answerTestOut(testOutId: number, input: SubmitAnswerInput) {
  const response = await api.post<APIResponse<AnswerResult>>(`/test-outs/${testOutId}/answers`, input)
  return unwrapData<AnswerResult>(response)
}

export async function finishTestOut(testOutId: number) {
  const response = await api.post<APIResponse<FinishTestOutResponse>>(`/test-outs/${testOutId}/finish`)
  return unwrapData<FinishTestOutResponse>(response)
}
