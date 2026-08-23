<template>
  <div class="py-8 px-4 sm:px-6 lg:px-8 bg-gradient-to-b from-slate-50 to-white min-h-screen">
    <div class="max-w-6xl mx-auto">
      <!-- Header -->
      <div class="mb-8">
        <button
          @click="goBack"
          class="text-blue-600 hover:text-blue-800 font-medium inline-flex items-center gap-1 mb-6 text-sm sm:text-base"
        >
          ← Back
        </button>
        <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 mb-2">Learning System</h1>
        <p class="text-sm sm:text-base text-slate-600">
          How your feedback helps improve IndoFinn AI's knowledge base
        </p>
      </div>

      <!-- Flow Diagram -->
      <div class="bg-white rounded-lg shadow-lg p-6 sm:p-8 mb-8">
        <h2 class="text-lg sm:text-xl font-bold text-slate-900 mb-8">Knowledge Base Improvement Flow</h2>

        <div class="space-y-6">
          <!-- Step 1: User Asks -->
          <div class="flex gap-4">
            <div class="flex flex-col items-center">
              <div class="w-10 h-10 sm:w-12 sm:h-12 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold text-sm sm:text-base">
                1
              </div>
              <div class="w-1 h-16 bg-slate-300 mt-2"></div>
            </div>
            <div class="pb-6">
              <h3 class="font-bold text-slate-900 text-sm sm:text-base mb-1">User Asks Question</h3>
              <p class="text-xs sm:text-sm text-slate-600">
                You ask IndoFinn AI about relocation topics: "Where can I dispose of furniture?" or "How do I get a Finnish phone number?"
              </p>
            </div>
          </div>

          <!-- Step 2: AI Answers -->
          <div class="flex gap-4">
            <div class="flex flex-col items-center">
              <div class="w-10 h-10 sm:w-12 sm:h-12 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold text-sm sm:text-base">
                2
              </div>
              <div class="w-1 h-16 bg-slate-300 mt-2"></div>
            </div>
            <div class="pb-6">
              <h3 class="font-bold text-slate-900 text-sm sm:text-base mb-1">Claude AI Answers with Sources</h3>
              <p class="text-xs sm:text-sm text-slate-600">
                Claude generates an answer with official sources (Migri, DVV, Vero, Kela). Each answer includes confidence level and citations.
              </p>
            </div>
          </div>

          <!-- Step 3: User Feedback -->
          <div class="flex gap-4">
            <div class="flex flex-col items-center">
              <div class="w-10 h-10 sm:w-12 sm:h-12 bg-green-600 text-white rounded-full flex items-center justify-center font-bold text-sm sm:text-base">
                👍
              </div>
              <div class="w-1 h-16 bg-slate-300 mt-2"></div>
            </div>
            <div class="pb-6">
              <h3 class="font-bold text-slate-900 text-sm sm:text-base mb-1">You Rate the Answer</h3>
              <p class="text-xs sm:text-sm text-slate-600">
                You click 👍 (helpful) or 👎 (not helpful) to provide immediate feedback. This tells us which answers work well.
              </p>
            </div>
          </div>

          <!-- Step 4: Admin Review -->
          <div class="flex gap-4">
            <div class="flex flex-col items-center">
              <div class="w-10 h-10 sm:w-12 sm:h-12 bg-purple-600 text-white rounded-full flex items-center justify-center font-bold text-sm sm:text-base">
                3
              </div>
              <div class="w-1 h-16 bg-slate-300 mt-2"></div>
            </div>
            <div class="pb-6">
              <h3 class="font-bold text-slate-900 text-sm sm:text-base mb-1">Admin Reviews Quality</h3>
              <p class="text-xs sm:text-sm text-slate-600">
                Our team reviews each answer and scores it 1-5. Answers that score 4+ are approved for the knowledge base.
              </p>
              <div class="mt-3 p-3 bg-purple-50 rounded text-xs sm:text-sm">
                <p class="font-medium text-purple-900 mb-2">Scoring Criteria:</p>
                <ul class="text-purple-800 space-y-1">
                  <li>• Accuracy: Is the information correct per official sources?</li>
                  <li>• Completeness: Does it answer the question fully?</li>
                  <li>• Clarity: Is it easy to understand?</li>
                  <li>• Actionability: Can the user act on this advice?</li>
                </ul>
              </div>
            </div>
          </div>

          <!-- Step 5: Knowledge Base -->
          <div class="flex gap-4">
            <div class="flex flex-col items-center">
              <div class="w-10 h-10 sm:w-12 sm:h-12 bg-green-600 text-white rounded-full flex items-center justify-center font-bold text-sm sm:text-base">
                ✓
              </div>
            </div>
            <div>
              <h3 class="font-bold text-slate-900 text-sm sm:text-base mb-1">Added to Knowledge Base</h3>
              <p class="text-xs sm:text-sm text-slate-600">
                Approved answers become part of IndoFinn AI's knowledge base. Future users asking similar questions will get cached, verified answers instantly.
              </p>
            </div>
          </div>
        </div>
      </div>

      <!-- Statistics -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
        <div class="bg-blue-50 rounded-lg p-6 border-l-4 border-blue-600">
          <div class="text-3xl font-bold text-blue-600 mb-2">{{ stats.total_qa }}</div>
          <p class="text-sm text-blue-900">Q&A Pairs Collected</p>
        </div>
        <div class="bg-green-50 rounded-lg p-6 border-l-4 border-green-600">
          <div class="text-3xl font-bold text-green-600 mb-2">{{ stats.approved_qa }}</div>
          <p class="text-sm text-green-900">Approved & In Knowledge Base</p>
        </div>
        <div class="bg-purple-50 rounded-lg p-6 border-l-4 border-purple-600">
          <div class="text-3xl font-bold text-purple-600 mb-2">{{ ((stats.approved_qa / (stats.total_qa || 1)) * 100).toFixed(0) }}%</div>
          <p class="text-sm text-purple-900">Approval Rate</p>
        </div>
      </div>

      <!-- Recent Activity -->
      <div class="bg-white rounded-lg shadow-lg p-6 sm:p-8">
        <h2 class="text-lg sm:text-xl font-bold text-slate-900 mb-6">Recent Learning Events</h2>

        <div v-if="recentLearning.length > 0" class="space-y-4">
          <div
            v-for="event in recentLearning.slice(0, 10)"
            :key="event.id"
            class="p-4 border border-slate-200 rounded-lg hover:bg-slate-50 transition"
          >
            <div class="flex items-start justify-between gap-4 mb-2">
              <div>
                <p class="text-sm sm:text-base font-semibold text-slate-900">Q: {{ event.question }}</p>
              </div>
              <span
                :class="{
                  'bg-green-100 text-green-800': event.status === 'approved',
                  'bg-yellow-100 text-yellow-800': event.status === 'pending',
                  'bg-red-100 text-red-800': event.status === 'rejected'
                }"
                class="text-xs font-semibold px-3 py-1 rounded-full whitespace-nowrap"
              >
                {{ event.status }}
              </span>
            </div>
            <p class="text-xs sm:text-sm text-slate-600 mb-3">{{ event.answer }}</p>
            <div class="flex flex-wrap gap-2 text-xs">
              <span v-if="event.user_feedback !== null" class="inline-block px-2 py-1 bg-blue-100 text-blue-800 rounded">
                {{ event.user_feedback ? '👍 User liked' : '👎 User disliked' }}
              </span>
              <span v-if="event.admin_score" class="inline-block px-2 py-1 bg-purple-100 text-purple-800 rounded">
                Admin score: {{ event.admin_score }}/5
              </span>
              <span class="inline-block px-2 py-1 bg-slate-100 text-slate-800 rounded">
                {{ formatDate(event.timestamp) }}
              </span>
            </div>
          </div>
        </div>
        <div v-else class="text-center py-8">
          <p class="text-slate-500">No learning events yet. Your feedback will appear here!</p>
        </div>
      </div>

      <!-- Back to Home -->
      <div class="mt-8">
        <button
          @click="goBack"
          class="text-blue-600 hover:text-blue-800 font-medium inline-flex items-center gap-1 text-sm sm:text-base"
        >
          ← Back
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import * as api from '../services/api'

const stats = ref({
  total_qa: 0,
  approved_qa: 0,
  pending_qa: 0,
  rejected_qa: 0
})

const recentLearning = ref<any[]>([])

onMounted(async () => {
  try {
    const qaList = await api.getQAList()
    recentLearning.value = qaList.qa_pairs.map((qa: any) => ({
      ...qa,
      status: qa.admin_score ? (qa.admin_score >= 4 ? 'approved' : 'rejected') : 'pending'
    }))

    stats.value.total_qa = qaList.qa_pairs.length
    stats.value.approved_qa = qaList.qa_pairs.filter((qa: any) => qa.admin_score && qa.admin_score >= 4).length
    stats.value.pending_qa = qaList.qa_pairs.filter((qa: any) => !qa.admin_score).length
    stats.value.rejected_qa = qaList.qa_pairs.filter((qa: any) => qa.admin_score && qa.admin_score < 4).length
  } catch (err) {
    console.error('Failed to load learning stats:', err)
  }
})

function formatDate(dateStr: string): string {
  try {
    return new Date(dateStr).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    })
  } catch {
    return dateStr
  }
}

function goBack() {
  window.history.back()
}
</script>
