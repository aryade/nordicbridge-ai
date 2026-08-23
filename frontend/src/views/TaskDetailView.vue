<template>
  <div v-if="task" class="py-6 px-4 sm:py-8 sm:px-6 lg:px-8 bg-gradient-to-b from-slate-50 to-white min-h-screen">
    <!-- Flow Progress Indicator -->
    <FlowProgress :current-step="'task'" />

    <div class="max-w-3xl mx-auto mt-6 sm:mt-8">
      <!-- Back Button -->
      <button
        @click="goBack"
        class="text-blue-600 hover:text-blue-800 font-medium inline-flex items-center gap-1 mb-4 sm:mb-6 text-sm sm:text-base"
      >
        ← Back to Roadmap
      </button>

      <!-- Task Header -->
      <div class="bg-white rounded-lg shadow-lg p-4 sm:p-8 mb-4 sm:mb-6">
        <!-- Title and Category -->
        <div class="mb-6">
          <span
            class="inline-block px-3 py-1 text-xs font-semibold rounded-full mb-3"
            :class="getCategoryBadgeClass()"
          >
            {{ getCategoryLabel() }}
          </span>
          <h1 class="text-2xl sm:text-3xl lg:text-4xl font-bold text-slate-900 mb-2">{{ task.title }}</h1>
          <p class="text-base sm:text-lg text-slate-600">{{ task.description }}</p>
        </div>

        <!-- Key Info -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 sm:gap-6 py-4 sm:py-6 border-t border-b border-slate-200">
          <div>
            <p class="text-xs sm:text-sm font-semibold text-slate-500 uppercase">Authority</p>
            <p class="text-base sm:text-lg text-slate-900 mt-1">{{ task.source.authority }}</p>
          </div>
          <div>
            <p class="text-xs sm:text-sm font-semibold text-slate-500 uppercase">Timing</p>
            <p class="text-base sm:text-lg text-slate-900 mt-1">{{ task.deadlines[0] || 'Not specified' }}</p>
          </div>
          <div>
            <p class="text-xs sm:text-sm font-semibold text-slate-500 uppercase">Confidence Level</p>
            <div class="flex items-center gap-2 mt-1">
              <div class="w-24 h-2 bg-slate-200 rounded-full">
                <div
                  class="h-2 bg-blue-600 rounded-full transition-all"
                  :style="{ width: (task.confidence * 100) + '%' }"
                ></div>
              </div>
              <span class="text-base sm:text-lg font-semibold text-slate-900">{{ (task.confidence * 100).toFixed(0) }}%</span>
            </div>
          </div>
          <div>
            <p class="text-xs sm:text-sm font-semibold text-slate-500 uppercase">Requirement Type</p>
            <p class="text-base sm:text-lg text-slate-900 mt-1">
              {{ task.official_requirement ? 'Official Requirement' : 'Recommended' }}
            </p>
          </div>
        </div>
      </div>

      <!-- Verification Warning -->
      <div v-if="task.requires_verification" class="bg-yellow-50 border border-yellow-200 rounded-lg p-4 sm:p-6 mb-4 sm:mb-6">
        <p class="font-semibold text-yellow-900 mb-2">⚠️ Verification Required</p>
        <p class="text-yellow-800 text-xs sm:text-sm">
          This task requires verification with the responsible authority. Please check their official website for
          current requirements and procedures.
        </p>
      </div>

      <!-- Official Source -->
      <div class="bg-white rounded-lg shadow p-4 sm:p-6 mb-4 sm:mb-6">
        <h2 class="text-lg sm:text-xl font-bold text-slate-900 mb-4">Official Source</h2>
        <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
          <div>
            <p class="text-xs sm:text-sm text-slate-500">Source Document</p>
            <p class="text-base sm:text-lg font-semibold text-slate-900">{{ task.source.title }}</p>
            <p class="text-xs sm:text-sm text-slate-600 mt-1">Authority: {{ task.source.authority }}</p>
          </div>
          <a
            :href="task.source.url"
            target="_blank"
            rel="noopener noreferrer"
            class="px-4 sm:px-6 py-2 sm:py-3 bg-blue-600 text-white font-semibold rounded-lg hover:bg-blue-700 transition-colors inline-flex items-center justify-center sm:justify-start gap-2 text-sm sm:text-base whitespace-nowrap"
          >
            Visit Official Site ↗
          </a>
        </div>
      </div>

      <!-- Practical Steps -->
      <div v-if="task.practical_steps && task.practical_steps.length > 0" class="bg-white rounded-lg shadow p-4 sm:p-6 mb-4 sm:mb-6">
        <h2 class="text-lg sm:text-xl font-bold text-slate-900 mb-4">Practical Steps</h2>
        <ol class="space-y-3">
          <li v-for="(step, index) in task.practical_steps" :key="index" class="flex gap-3 sm:gap-4">
            <span class="flex-shrink-0 w-6 h-6 sm:w-7 sm:h-7 bg-blue-600 text-white rounded-full flex items-center justify-center font-semibold text-xs sm:text-sm">
              {{ index + 1 }}
            </span>
            <p class="text-slate-700 pt-1 text-sm sm:text-base">{{ step }}</p>
          </li>
        </ol>
      </div>

      <!-- Tips -->
      <div v-if="task.tips && task.tips.length > 0" class="bg-white rounded-lg shadow p-4 sm:p-6 mb-4 sm:mb-6">
        <h2 class="text-lg sm:text-xl font-bold text-slate-900 mb-4">Helpful Tips</h2>
        <ul class="space-y-3">
          <li v-for="(tip, index) in task.tips" :key="index" class="flex gap-2 sm:gap-3">
            <span class="flex-shrink-0 text-blue-600 font-bold">💡</span>
            <p class="text-slate-700 text-sm sm:text-base">{{ tip }}</p>
          </li>
        </ul>
      </div>

      <!-- Disclaimer -->
      <div class="bg-blue-50 border border-blue-200 rounded-lg p-4 sm:p-6 mb-6 sm:mb-8">
        <p class="text-xs sm:text-sm text-blue-900">
          <span class="font-semibold">Disclaimer:</span> This information is for guidance only. Always verify with official
          authorities for the most current requirements and procedures. IndoFinn AI does not submit applications or
          guarantee outcomes.
        </p>
      </div>

      <!-- Actions -->
      <div class="flex flex-col gap-2 sm:flex-row sm:gap-4 mt-6 sm:mt-8">
        <button
          @click="markAsComplete"
          class="flex-1 px-4 sm:px-6 py-2 sm:py-3 bg-green-600 text-white font-semibold rounded-lg hover:bg-green-700 transition-colors text-sm sm:text-base"
        >
          ✓ Mark as Complete
        </button>
        <button
          @click="askAboutTask"
          class="flex-1 px-4 sm:px-6 py-2 sm:py-3 bg-purple-600 text-white font-semibold rounded-lg hover:bg-purple-700 transition-colors text-sm sm:text-base"
        >
          💬 Ask IndoFinn
        </button>
        <button
          @click="goBack"
          class="flex-1 px-4 sm:px-6 py-2 sm:py-3 bg-slate-200 text-slate-900 font-semibold rounded-lg hover:bg-slate-300 transition-colors text-sm sm:text-base"
        >
          Back to Roadmap
        </button>
      </div>
    </div>
  </div>

  <!-- Loading/Not Found State -->
  <div v-else class="flex items-center justify-center min-h-screen px-4">
    <div class="text-center">
      <p class="text-slate-600 text-base sm:text-lg">Task not found</p>
      <button
        @click="goBack"
        class="mt-4 px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors text-sm sm:text-base"
      >
        Back to Roadmap
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoadmapStore } from '../stores/roadmapStore'
import { useChatStore } from '../stores/chatStore'
import FlowProgress from '../components/FlowProgress.vue'

const store = useRoadmapStore()
const chatStore = useChatStore()

const taskId = computed(() => {
  const hash = window.location.hash
  const match = hash.match(/#\/task\/(.+)/)
  return match ? match[1] : null
})

const task = computed(() => {
  if (!taskId.value || !store.roadmapData?.phases) return null

  for (const phase of store.roadmapData.phases) {
    const found = phase.tasks?.find((t: any) => t.id === taskId.value)
    if (found) return { ...found, phase: phase.name }
  }
  return null
})

function getCategoryLabel(): string {
  if (!task.value) return ''
  const labels: Record<string, string> = {
    residence_permit: 'Residence Permit',
    housing: 'Housing',
    healthcare: 'Healthcare',
    tax: 'Tax',
    transport: 'Transport',
    language: 'Language',
    culture: 'Culture',
    finance: 'Finance',
    employment: 'Employment',
    driving_licence: 'Driving Licence',
    registration: 'Registration',
    family: 'Family',
    study: 'Study',
    research: 'Research',
  }
  return labels[task.value.category] || task.value.category
}

function getCategoryBadgeClass(): string {
  if (!task.value) return ''
  const classes: Record<string, string> = {
    residence_permit: 'bg-red-100 text-red-800',
    housing: 'bg-blue-100 text-blue-800',
    healthcare: 'bg-green-100 text-green-800',
    tax: 'bg-purple-100 text-purple-800',
    transport: 'bg-indigo-100 text-indigo-800',
    language: 'bg-pink-100 text-pink-800',
    culture: 'bg-yellow-100 text-yellow-800',
    finance: 'bg-emerald-100 text-emerald-800',
    employment: 'bg-cyan-100 text-cyan-800',
    driving_licence: 'bg-orange-100 text-orange-800',
    registration: 'bg-lime-100 text-lime-800',
    family: 'bg-rose-100 text-rose-800',
    study: 'bg-violet-100 text-violet-800',
    research: 'bg-fuchsia-100 text-fuchsia-800',
  }
  return classes[task.value.category] || 'bg-slate-100 text-slate-800'
}

function goBack() {
  window.location.hash = '#/roadmap'
}

function markAsComplete() {
  if (task.value) {
    store.markTaskComplete(task.value.id)
  }
  goBack()
}

function askAboutTask() {
  if (task.value) {
    chatStore.setTaskContext({
      taskId: task.value.id,
      taskTitle: task.value.title,
      phase: task.value.phase
    })
    window.location.hash = '#/chat'
  }
}
</script>
