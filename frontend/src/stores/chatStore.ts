import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export interface QAPair {
  id: string
  question: string
  answer: string
  sources: Array<{ authority: string; title: string; url: string }>
  confidence: number
  timestamp: string
  user_feedback?: boolean | null
  admin_score?: number | null
}

export interface TaskContext {
  taskId: string
  taskTitle: string
  phase: string
}

export const useChatStore = defineStore('chat', () => {
  const qaHistory = ref<QAPair[]>([])
  const loading = ref(false)
  const error = ref<string | null>(null)
  const taskContext = ref<TaskContext | null>(null)

  const addQA = (qa: QAPair) => {
    qaHistory.value.push(qa)
  }

  const updateFeedback = (qaId: string, helpful: boolean) => {
    const qa = qaHistory.value.find(q => q.id === qaId)
    if (qa) {
      qa.user_feedback = helpful
    }
  }

  const clearHistory = () => {
    qaHistory.value = []
  }

  const loadHistory = (history: QAPair[]) => {
    qaHistory.value = history
  }

  const setTaskContext = (context: TaskContext | null) => {
    taskContext.value = context
  }

  const clearTaskContext = () => {
    taskContext.value = null
  }

  return {
    qaHistory,
    loading,
    error,
    taskContext,
    addQA,
    updateFeedback,
    clearHistory,
    loadHistory,
    setTaskContext,
    clearTaskContext
  }
})
