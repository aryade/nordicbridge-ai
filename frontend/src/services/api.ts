import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const client = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export interface UserProfile {
  nationality: string
  purpose: string
  destination: string
  arrival_date: string
  timeline_months: number
  family_status: string
  residence_permit_status: string
  language_level: string
  has_driving_licence: boolean
}

export async function checkHealth() {
  const response = await client.get('/health')
  return response.data
}

export async function submitQuestionnaire(profile: UserProfile) {
  const profileData = {
    ...profile,
    arrival_date: new Date(profile.arrival_date).toISOString(),
  }
  const response = await client.post('/roadmap', profileData)
  return response.data
}

export async function askQuestion(question: string, taskId?: string, phase?: string, userProfile?: any) {
  const payload: any = { question }
  if (taskId) payload.task_id = taskId
  if (phase) payload.phase = phase
  if (userProfile) payload.user_profile = userProfile
  const response = await client.post('/ask', payload)
  return response.data
}

export async function submitFeedback(qaId: string, helpful: boolean) {
  const response = await client.post('/feedback', { qa_id: qaId, helpful })
  return response.data
}

export async function getQAList() {
  const response = await client.get('/admin/qa-list')
  return response.data
}

export async function scoreQA(qaId: string, qualityScore: number, notes: string = '') {
  const response = await client.post('/admin/score', {
    qa_id: qaId,
    quality_score: qualityScore,
    notes
  })
  return response.data
}

export async function getStats() {
  const response = await client.get('/admin/stats')
  return response.data
}
