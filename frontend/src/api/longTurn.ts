import { api, unwrapData } from '@/api/api'
import type { APIResponse } from '@/types/api'
import type { LongTurnAttempt } from '@/types/longTurn'

/** Grades a long turn from a 16 kHz WAV recording, or from a typed talk (Task 89). */
export async function submitLongTurn(exerciseId: number, input: { audio: Blob } | { transcript: string }) {
  const formData = new FormData()
  if ('audio' in input) {
    formData.append('audio', input.audio, 'long-turn.wav')
  } else {
    formData.append('transcript', input.transcript)
  }
  const response = await api.post<APIResponse<LongTurnAttempt>>(`/exercises/${exerciseId}/long-turn`, formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
    timeout: 120_000,
  })
  return unwrapData<LongTurnAttempt>(response)
}
