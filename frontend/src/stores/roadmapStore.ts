import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { UserProfile } from '../services/api'
import { submitQuestionnaire } from '../services/api'
import { generateMockRoadmap } from '../services/mockRoadmap'

export const useRoadmapStore = defineStore('roadmap', () => {
  const userProfile = ref<UserProfile | null>(null)
  const roadmapId = ref<string | null>(null)
  const roadmapData = ref<any>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)
  const isOfflineMode = ref(false)
  const completedTasks = ref<Set<string>>(new Set())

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

  function markTaskComplete(taskId: string) {
    completedTasks.value.add(taskId)
  }

  function unmarkTaskComplete(taskId: string) {
    completedTasks.value.delete(taskId)
  }

  function toggleTaskComplete(taskId: string) {
    if (completedTasks.value.has(taskId)) {
      completedTasks.value.delete(taskId)
    } else {
      completedTasks.value.add(taskId)
    }
  }

  async function submitAndGenerateRoadmap(profile: UserProfile) {
    setLoading(true)
    setError(null)
    isOfflineMode.value = false
    try {
      const roadmap = await submitQuestionnaire(profile)
      setRoadmapId(roadmap.id)
      setRoadmapData(roadmap)
      setUserProfile(profile)
      completedTasks.value.clear()
      return roadmap
    } catch (err: any) {
      console.warn('Backend unavailable, using offline mock data:', err.message)
      const mockRoadmap = generateMockRoadmap(profile)
      setRoadmapId(mockRoadmap.id)
      setRoadmapData(mockRoadmap)
      setUserProfile(profile)
      completedTasks.value.clear()
      isOfflineMode.value = true
      return mockRoadmap
    } finally {
      setLoading(false)
    }
  }

  function reset() {
    userProfile.value = null
    roadmapId.value = null
    roadmapData.value = null
    error.value = null
    isOfflineMode.value = false
    completedTasks.value.clear()
  }

  return {
    userProfile,
    roadmapId,
    roadmapData,
    loading,
    error,
    isOfflineMode,
    completedTasks,
    setUserProfile,
    setRoadmapId,
    setRoadmapData,
    setLoading,
    setError,
    markTaskComplete,
    unmarkTaskComplete,
    toggleTaskComplete,
    submitAndGenerateRoadmap,
    reset,
  }
})
