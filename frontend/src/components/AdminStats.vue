<template>
  <div class="stats-panel">
    <h2>📈 Analytics</h2>

    <div class="stats-grid">
      <div class="stat-card">
        <div class="stat-label">Total Questions</div>
        <div class="stat-value">{{ stats.total_questions }}</div>
      </div>

      <div class="stat-card">
        <div class="stat-label">Avg Quality Score</div>
        <div class="stat-value">{{ stats.avg_score }}/5</div>
      </div>

      <div class="stat-card">
        <div class="stat-label">Success Rate</div>
        <div class="stat-value">{{ stats.success_rate }}%</div>
      </div>

      <div class="stat-card">
        <div class="stat-label">Avg Confidence</div>
        <div class="stat-value">{{ Math.round(stats.avg_confidence * 100) }}%</div>
      </div>
    </div>

    <div v-if="stats.most_asked.length > 0" class="top-questions">
      <h3>🔥 Top Questions</h3>
      <div class="question-list">
        <div v-for="item in stats.most_asked" :key="item.question" class="question-item">
          <span class="question-text">{{ item.question }}</span>
          <span class="question-count">{{ item.count }}x</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import * as api from '../services/api'

interface Stats {
  total_questions: number
  avg_score: number
  most_asked: Array<{ question: string; count: number }>
  success_rate: number
  avg_confidence: number
}

const stats = ref<Stats>({
  total_questions: 0,
  avg_score: 0,
  most_asked: [],
  success_rate: 0,
  avg_confidence: 0
})

onMounted(async () => {
  try {
    stats.value = await api.getStats()
  } catch (error) {
    console.error('Error loading stats:', error)
  }
})
</script>

<style scoped>
.stats-panel {
  background: white;
  padding: 1.5rem;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.stats-panel h2 {
  margin: 0 0 1.5rem 0;
  font-size: 1.3rem;
  color: #1a202c;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
  margin-bottom: 2rem;
}

.stat-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 1.5rem;
  border-radius: 8px;
  text-align: center;
}

.stat-label {
  font-size: 0.85rem;
  opacity: 0.9;
  margin-bottom: 0.5rem;
}

.stat-value {
  font-size: 2rem;
  font-weight: bold;
}

.top-questions {
  margin-top: 2rem;
}

.top-questions h3 {
  margin: 0 0 1rem 0;
  font-size: 1.1rem;
  color: #1a202c;
}

.question-list {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.question-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.75rem;
  background: #f9f9f9;
  border-left: 3px solid #667eea;
  border-radius: 4px;
}

.question-text {
  flex: 1;
  color: #333;
  font-size: 0.9rem;
  word-break: break-word;
}

.question-count {
  background: #667eea;
  color: white;
  padding: 0.25rem 0.75rem;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: bold;
  flex-shrink: 0;
  margin-left: 1rem;
}

@media (max-width: 768px) {
  .stats-grid {
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  }

  .stat-value {
    font-size: 1.5rem;
  }
}
</style>
