import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { UserProfile } from '../services/api'
import { submitQuestionnaire } from '../services/api'

export const useRoadmapStore = defineStore('roadmap', () => {
  const userProfile = ref<UserProfile | null>(null)
  const roadmapId = ref<string | null>(null)
  const roadmapData = ref<any>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  function setUserProfile(profile: UserProfile) {
    userProfile.value = profile
  }

  function setRoadmapId(id: string) {
    roadmapId.value = id
  }

  function setRoadmapData(data: any) {
    roadmapData.value = data
  }

  function setLoading(value: boolean) {
    loading.value = value
  }

  function setError(message: string | null) {
    error.value = message
  }

  async function submitAndGenerateRoadmap(profile: UserProfile) {
    setLoading(true)
    setError(null)
    try {
      const roadmap = await submitQuestionnaire(profile)
      setRoadmapId(roadmap.id)
      setRoadmapData(roadmap)
      setUserProfile(profile)
      return roadmap
    } catch (err: any) {
      const message = err.response?.data?.detail || err.message || 'Failed to generate roadmap'
      setError(message)
      throw err
    } finally {
      setLoading(false)
    }
  }

  function reset() {
    userProfile.value = null
    roadmapId.value = null
    roadmapData.value = null
    error.value = null
  }

  return {
    userProfile,
    roadmapId,
    roadmapData,
    loading,
    error,
    setUserProfile,
    setRoadmapId,
    setRoadmapData,
    setLoading,
    setError,
    submitAndGenerateRoadmap,
    reset,
  }
})
