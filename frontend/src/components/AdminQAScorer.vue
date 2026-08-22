<template>
  <div class="scorer-panel">
    <h2>📝 Score Q&A Pairs</h2>

    <div v-if="qaList.length === 0" class="empty">
      <p>No Q&A pairs to score yet. Go to chat and ask a question!</p>
    </div>

    <div v-else class="qa-table">
      <div v-for="qa in qaList" :key="qa.id" class="qa-row">
        <div class="qa-row-content">
          <div class="qa-column">
            <span class="column-label">Question:</span>
            <span class="column-value">{{ qa.question }}</span>
          </div>

          <div class="qa-column">
            <span class="column-label">Answer:</span>
            <span class="column-value">{{ qa.answer.substring(0, 100) }}...</span>
          </div>

          <div class="qa-column">
            <span class="column-label">User Feedback:</span>
            <span class="column-value">
              <span v-if="qa.user_feedback === null" class="feedback-null">—</span>
              <span v-else-if="qa.user_feedback" class="feedback-yes">👍 Helpful</span>
              <span v-else class="feedback-no">👎 Not helpful</span>
            </span>
          </div>

          <div class="qa-column">
            <span class="column-label">Confidence:</span>
            <span class="column-value">{{ Math.round(qa.confidence * 100) }}%</span>
          </div>
        </div>

        <div class="qa-row-actions">
          <div class="score-group">
            <label>Score (1-5):</label>
            <select
              :value="getEditingScore(qa.id)"
              @input="updateEditingScore(qa.id, $event)"
              class="score-select"
            >
              <option :value="null">—</option>
              <option value="1">1 - Poor</option>
              <option value="2">2 - Fair</option>
              <option value="3">3 - Good</option>
              <option value="4">4 - Very Good</option>
              <option value="5">5 - Excellent</option>
            </select>
          </div>

          <div class="notes-group">
            <label>Notes:</label>
            <input
              :value="getEditingNotes(qa.id)"
              @input="updateEditingNotes(qa.id, $event)"
              type="text"
              placeholder="Optional feedback..."
              class="notes-input"
            />
          </div>

          <button @click="saveScore(qa.id)" class="save-btn">Save</button>
        </div>

        <div v-if="qa.admin_score" class="qa-row-score">
          ⭐ Scored: {{ qa.admin_score }}/5
          <span v-if="qa.admin_notes" class="score-notes">— {{ qa.admin_notes }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, reactive } from 'vue'
import * as api from '../services/api'

interface QAPairWithMeta {
  id: string
  question: string
  answer: string
  confidence: number
  user_feedback: boolean | null
  admin_score: number | null
  admin_notes: string
  sources: Array<{ authority: string; title: string; url: string }>
}

const qaList = ref<QAPairWithMeta[]>([])
const editingQA = reactive<Record<string, { score: number | null; notes: string }>>({})

onMounted(async () => {
  try {
    const response = await api.getQAList()
    qaList.value = response.qa_pairs

    response.qa_pairs.forEach((qa: any) => {
      editingQA[qa.id] = {
        score: qa.admin_score,
        notes: qa.admin_notes
      }
    })
  } catch (error) {
    console.error('Error loading Q&A list:', error)
  }
})

const saveScore = async (qaId: string) => {
  try {
    const score = editingQA[qaId]?.score
    const notes = editingQA[qaId]?.notes

    if (score === null || score === undefined) {
      alert('Please select a score')
      return
    }

    await api.scoreQA(qaId, score, notes || '')

    const qa = qaList.value.find(q => q.id === qaId)
    if (qa) {
      qa.admin_score = score
      qa.admin_notes = notes || ''
    }

    alert('Score saved!')
  } catch (error) {
    console.error('Error saving score:', error)
    alert('Error saving score')
  }
}

const getEditingScore = (qaId: string) => {
  return editingQA[qaId]?.score
}

const updateEditingScore = (qaId: string, event: Event) => {
  const value = (event.target as HTMLSelectElement).value
  if (!editingQA[qaId]) {
    editingQA[qaId] = { score: null, notes: '' }
  }
  editingQA[qaId].score = value ? parseInt(value) : null
}

const getEditingNotes = (qaId: string) => {
  return editingQA[qaId]?.notes || ''
}

const updateEditingNotes = (qaId: string, event: Event) => {
  const value = (event.target as HTMLInputElement).value
  if (!editingQA[qaId]) {
    editingQA[qaId] = { score: null, notes: '' }
  }
  editingQA[qaId].notes = value
}
</script>

<style scoped>
.scorer-panel {
  background: white;
  padding: 1.5rem;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.scorer-panel h2 {
  margin: 0 0 1.5rem 0;
  font-size: 1.3rem;
  color: #1a202c;
}

.empty {
  text-align: center;
  padding: 2rem;
  color: #666;
}

.qa-table {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.qa-row {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  overflow: hidden;
}

.qa-row-content {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
  padding: 1rem;
  background: #f9f9f9;
}

.qa-column {
  display: flex;
  flex-direction: column;
}

.column-label {
  font-size: 0.75rem;
  font-weight: bold;
  color: #667eea;
  text-transform: uppercase;
  margin-bottom: 0.25rem;
}

.column-value {
  font-size: 0.85rem;
  color: #333;
  line-height: 1.4;
  word-break: break-word;
}

.feedback-null {
  color: #999;
}

.feedback-yes {
  color: #22c55e;
  font-weight: bold;
}

.feedback-no {
  color: #ef4444;
  font-weight: bold;
}

.qa-row-actions {
  display: flex;
  gap: 1rem;
  padding: 1rem;
  background: white;
  align-items: flex-end;
  flex-wrap: wrap;
}

.score-group,
.notes-group {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.score-group label,
.notes-group label {
  font-size: 0.8rem;
  font-weight: bold;
  color: #333;
}

.score-select,
.notes-input {
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.85rem;
}

.score-select:focus,
.notes-input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.1);
}

.notes-input {
  min-width: 200px;
}

.save-btn {
  padding: 0.5rem 1rem;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 4px;
  font-weight: bold;
  cursor: pointer;
  font-size: 0.85rem;
  transition: all 0.2s;
}

.save-btn:hover {
  background: #764ba2;
  transform: translateY(-1px);
}

.qa-row-score {
  padding: 0.75rem 1rem;
  background: #e8f5e9;
  border-top: 1px solid #c8e6c9;
  font-size: 0.85rem;
  color: #1b5e20;
  font-weight: bold;
}

.score-notes {
  color: #558b2f;
  font-weight: normal;
  margin-left: 0.5rem;
}

@media (max-width: 768px) {
  .qa-row-content {
    grid-template-columns: 1fr;
  }

  .qa-row-actions {
    flex-direction: column;
    align-items: stretch;
  }

  .notes-input {
    min-width: auto;
  }

  .save-btn {
    width: 100%;
  }
}
</style>
