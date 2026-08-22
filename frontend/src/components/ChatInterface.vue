<template>
  <div class="chat-container">
    <div class="chat-history">
      <div v-if="qaHistory.length === 0" class="empty-state">
        <h2>Welcome to NordicBridge AI</h2>
        <p>Ask any question about relocating to Finland and get answers with official sources.</p>
        <p class="examples-title">Try asking:</p>
        <ul>
          <li>"Where can I dispose of furniture?"</li>
          <li>"How do I get a Finnish phone number?"</li>
          <li>"What's the driving license exchange process?"</li>
        </ul>
      </div>

      <div v-for="qa in qaHistory" :key="qa.id" class="qa-pair">
        <div class="q-box">
          <span class="q-label">Q:</span>
          <span class="q-text">{{ qa.question }}</span>
        </div>

        <div class="a-box">
          <span class="a-label">A:</span>
          <span class="a-text" v-html="parseMarkdownLinks(qa.answer)"></span>
        </div>

        <div v-if="qa.sources.length > 0" class="sources">
          <div class="sources-label">📎 Official Sources:</div>
          <div v-for="(source, idx) in qa.sources" :key="idx" class="source-item">
            <a :href="source.url" target="_blank" rel="noopener noreferrer">
              {{ source.authority }}: {{ source.title }}
            </a>
          </div>
        </div>

        <div class="qa-meta">
          <span class="confidence" :class="`confidence-${Math.round(qa.confidence * 10)}`">
            {{ Math.round(qa.confidence * 100) }}% confident
          </span>
          <div class="feedback-buttons">
            <button
              class="feedback-btn"
              :class="{ active: qa.user_feedback === true }"
              @click="submitFeedback(qa.id, true)"
            >
              👍 Helpful
            </button>
            <button
              class="feedback-btn"
              :class="{ active: qa.user_feedback === false }"
              @click="submitFeedback(qa.id, false)"
            >
              👎 Not helpful
            </button>
          </div>
        </div>
      </div>

      <div v-if="loading" class="loading">
        <div class="spinner"></div>
        <p>Searching official sources...</p>
      </div>
    </div>

    <div class="chat-input-area">
      <div v-if="taskContext" class="task-context-banner">
        <span>💬 Asking about: {{ taskContext.taskTitle }}</span>
        <button @click="clearTaskContext" class="clear-context-btn">✕</button>
      </div>
      <input
        v-model="userQuestion"
        type="text"
        :placeholder="taskContext ? 'Ask about this task...' : 'Ask about relocation to Finland...'"
        @keyup.enter="sendQuestion"
        :disabled="loading"
        class="chat-input"
      />
      <button @click="sendQuestion" :disabled="loading || !userQuestion.trim()" class="send-btn">
        {{ loading ? '...' : 'Send' }}
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useChatStore } from '../stores/chatStore'
import { useRoadmapStore } from '../stores/roadmapStore'
import * as api from '../services/api'

const chatStore = useChatStore()
const roadmapStore = useRoadmapStore()
const userQuestion = ref('')
const loading = ref(false)

const qaHistory = ref(chatStore.qaHistory)
const taskContext = computed(() => chatStore.taskContext)

onMounted(async () => {
  try {
    const response = await api.getQAList()
    chatStore.loadHistory(response.qa_pairs)
    qaHistory.value = chatStore.qaHistory
  } catch (err) {
    console.log('No prior chat history')
  }
})

const sendQuestion = async () => {
  if (!userQuestion.value.trim()) return

  const question = userQuestion.value
  userQuestion.value = ''
  loading.value = true

  try {
    const taskId = taskContext.value?.taskId
    const phase = taskContext.value?.phase
    const userProfile = roadmapStore.roadmapData?.profile

    const response = await api.askQuestion(question, taskId, phase, userProfile)
    chatStore.addQA(response)
    qaHistory.value = [...chatStore.qaHistory]
  } catch (error) {
    console.error('Error asking question:', error)
  } finally {
    loading.value = false
  }
}

const submitFeedback = async (qaId: string, helpful: boolean) => {
  try {
    await api.submitFeedback(qaId, helpful)
    chatStore.updateFeedback(qaId, helpful)
    qaHistory.value = [...chatStore.qaHistory]
  } catch (error) {
    console.error('Error submitting feedback:', error)
  }
}

const parseMarkdownLinks = (text: string): string => {
  // Convert markdown [text](url) to HTML <a> tags
  return text.replace(
    /\[([^\]]+)\]\(([^)]+)\)/g,
    '<a href="$2" target="_blank" rel="noopener noreferrer" style="color: #667eea; text-decoration: underline;">$1</a>'
  )
}

const clearTaskContext = () => {
  chatStore.clearTaskContext()
}
</script>

<style scoped>
.chat-container {
  display: flex;
  flex-direction: column;
  height: 100%;
  background: white;
}

.chat-history {
  flex: 1;
  overflow-y: auto;
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 2rem;
  color: #666;
}

.empty-state h2 {
  color: #333;
  margin: 0 0 1rem 0;
  font-size: 1.5rem;
}

.empty-state p {
  margin: 0.5rem 0;
  max-width: 400px;
}

.examples-title {
  font-weight: bold;
  margin-top: 1rem !important;
}

.empty-state ul {
  list-style: none;
  padding: 1rem;
  background: #f5f5f5;
  border-radius: 8px;
  text-align: left;
  display: inline-block;
}

.empty-state li {
  margin: 0.5rem 0;
  color: #667eea;
  font-size: 0.9rem;
}

.qa-pair {
  background: #f9f9f9;
  border-left: 4px solid #667eea;
  padding: 1rem;
  border-radius: 4px;
}

.q-box {
  margin-bottom: 1rem;
  display: flex;
  gap: 0.5rem;
}

.q-label {
  font-weight: bold;
  color: #667eea;
  flex-shrink: 0;
}

.q-text {
  color: #333;
  font-weight: 500;
}

.a-box {
  margin-bottom: 1rem;
  display: flex;
  gap: 0.5rem;
  line-height: 1.5;
}

.a-label {
  font-weight: bold;
  color: #764ba2;
  flex-shrink: 0;
}

.a-text {
  color: #555;
  flex: 1;
}

.sources {
  margin: 1rem 0;
  padding: 0.75rem;
  background: white;
  border-radius: 4px;
  border: 1px solid #e0e0e0;
}

.sources-label {
  font-size: 0.85rem;
  font-weight: bold;
  color: #764ba2;
  margin-bottom: 0.5rem;
}

.source-item {
  margin: 0.5rem 0;
  font-size: 0.85rem;
}

.source-item a {
  color: #667eea;
  text-decoration: none;
  word-break: break-word;
}

.source-item a:hover {
  text-decoration: underline;
}

.qa-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  margin-top: 1rem;
}

.confidence {
  font-size: 0.75rem;
  padding: 0.25rem 0.5rem;
  border-radius: 3px;
  font-weight: bold;
}

.confidence-9,
.confidence-10 {
  background: #c8e6c9;
  color: #1b5e20;
}

.confidence-7,
.confidence-8 {
  background: #fff3e0;
  color: #e65100;
}

.confidence-5,
.confidence-6 {
  background: #ffe0b2;
  color: #bf360c;
}

.feedback-buttons {
  display: flex;
  gap: 0.5rem;
}

.feedback-btn {
  padding: 0.4rem 0.8rem;
  font-size: 0.8rem;
  border: 1px solid #ddd;
  background: white;
  border-radius: 3px;
  cursor: pointer;
  transition: all 0.2s;
}

.feedback-btn:hover {
  border-color: #667eea;
  background: #f5f5f5;
}

.feedback-btn.active {
  background: #667eea;
  color: white;
  border-color: #667eea;
}

.loading {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 2rem;
}

.spinner {
  width: 30px;
  height: 30px;
  border: 3px solid #e0e0e0;
  border-top: 3px solid #667eea;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 0.5rem;
}

@keyframes spin {
  0% {
    transform: rotate(0deg);
  }
  100% {
    transform: rotate(360deg);
  }
}

.chat-input-area {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  padding: 1.5rem;
  background: #f5f5f5;
  border-top: 1px solid #e0e0e0;
}

.task-context-banner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #667eea;
  color: white;
  padding: 0.75rem 1rem;
  border-radius: 4px;
  font-size: 0.9rem;
  font-weight: 500;
}

.clear-context-btn {
  background: none;
  border: none;
  color: white;
  cursor: pointer;
  font-size: 1.2rem;
  padding: 0;
  line-height: 1;
}

.clear-context-btn:hover {
  opacity: 0.8;
}

.chat-input {
  flex: 1;
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1rem;
  transition: border-color 0.2s;
}

.chat-input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.1);
}

.chat-input:disabled {
  background: #f0f0f0;
  cursor: not-allowed;
}

.send-btn {
  padding: 0.75rem 1.5rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 4px;
  font-weight: bold;
  cursor: pointer;
  transition: transform 0.2s, box-shadow 0.2s;
}

.send-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
}

.send-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

@media (max-width: 768px) {
  .chat-history {
    padding: 1rem;
  }

  .qa-pair {
    padding: 0.75rem;
  }

  .chat-input-area {
    padding: 1rem;
  }

  .task-context-banner {
    font-size: 0.85rem;
    padding: 0.6rem 0.8rem;
  }

  .qa-meta {
    flex-direction: column;
    align-items: flex-start;
  }

  .feedback-buttons {
    width: 100%;
  }

  .feedback-btn {
    flex: 1;
  }
}
</style>
