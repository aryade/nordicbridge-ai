<template>
  <div v-if="roadmapData" class="py-8 px-4 sm:px-6 lg:px-8">
    <!-- Header with Profile Summary -->
    <div class="max-w-6xl mx-auto mb-8">
      <div class="bg-white rounded-lg shadow-lg p-8">
        <div class="mb-6">
          <h1 class="text-3xl font-bold text-slate-900 mb-2">
            Your Relocation Roadmap
          </h1>
          <p class="text-slate-600">
            Personalized guidance for
            {{ roadmapData.profile.nationality }} professionals relocating to
            {{ roadmapData.profile.destination }}
          </p>
        </div>

        <!-- Profile Summary -->
        <div class="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6 text-sm">
          <div>
            <p class="text-slate-500 font-medium">Purpose</p>
            <p class="text-slate-900 capitalize">{{ roadmapData.profile.purpose }}</p>
          </div>
          <div>
            <p class="text-slate-500 font-medium">Arrival</p>
            <p class="text-slate-900">
              {{ formatDate(roadmapData.profile.arrival_date) }}
            </p>
          </div>
          <div>
            <p class="text-slate-500 font-medium">Family</p>
            <p class="text-slate-900 capitalize">{{ roadmapData.profile.family_status }}</p>
          </div>
          <div>
            <p class="text-slate-500 font-medium">Language</p>
            <p class="text-slate-900 capitalize">{{ roadmapData.profile.language_level }}</p>
          </div>
        </div>

        <!-- Progress Bar -->
        <div class="mb-4">
          <div class="flex justify-between items-center mb-2">
            <p class="text-sm font-semibold text-slate-900">Progress</p>
            <p class="text-sm font-semibold text-blue-600">
              {{ completedCount }} / {{ totalCount }}
            </p>
          </div>
          <div class="w-full bg-slate-200 rounded-full h-3">
            <div
              class="bg-blue-600 h-3 rounded-full transition-all duration-500"
              :style="{ width: progressPercentage + '%' }"
            ></div>
          </div>
          <p class="text-xs text-slate-500 mt-1">{{ progressPercentage }}% complete</p>
        </div>
      </div>
    </div>

    <!-- Phase Filters -->
    <div class="max-w-6xl mx-auto mb-8">
      <div class="flex gap-2 overflow-x-auto pb-2">
        <button
          v-for="phase in phases"
          :key="phase"
          @click="selectedPhase = phase"
          class="px-4 py-2 rounded-full font-medium whitespace-nowrap transition-colors"
          :class="
            selectedPhase === phase
              ? 'bg-blue-600 text-white'
              : 'bg-slate-200 text-slate-900 hover:bg-slate-300'
          "
        >
          {{ getPhaseLabel(phase) }}
        </button>
      </div>
    </div>

    <!-- Tasks -->
    <div class="max-w-6xl mx-auto">
      <div v-if="filteredTasks.length > 0">
        <p class="text-sm text-slate-600 mb-4">
          {{ filteredTasks.length }} tasks for
          {{ getPhaseLabel(selectedPhase) }}
        </p>
        <div>
          <TaskCard
            v-for="task in filteredTasks"
            :key="task.id"
            :task="task"
            :completed="completedTasks.has(task.id)"
            @toggle="toggleTaskComplete"
          />
        </div>
      </div>
      <div v-else class="bg-white rounded-lg shadow p-8 text-center">
        <p class="text-slate-500">
          No tasks for {{ getPhaseLabel(selectedPhase) }} yet.
        </p>
      </div>
    </div>

    <!-- Back to Home -->
    <div class="max-w-6xl mx-auto mt-8">
      <button
        @click="goHome"
        class="text-blue-600 hover:text-blue-800 font-medium inline-flex items-center gap-1"
      >
        ← Start over
      </button>
    </div>
  </div>

  <!-- Loading State -->
  <div v-else class="flex items-center justify-center min-h-screen">
    <div class="text-center">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
      <p class="text-slate-600">Generating your roadmap...</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, ref, onMounted } from 'vue'
import { useRoadmapStore } from '../stores/roadmapStore'
import TaskCard from '../components/TaskCard.vue'

const store = useRoadmapStore()
const roadmapData = computed(() => store.roadmapData)
const selectedPhase = ref('before_arrival')
const completedTasks = ref<Set<string>>(new Set())

const phases = computed(() => {
  if (!roadmapData.value?.phases) return []
  return roadmapData.value.phases.map((p: any) => p.name)
})

const filteredTasks = computed(() => {
  if (!roadmapData.value?.phases) return []
  const phase = roadmapData.value.phases.find((p: any) => p.name === selectedPhase.value)
  return phase?.tasks || []
})

const totalCount = computed(() => {
  if (!roadmapData.value?.phases) return 0
  return roadmapData.value.phases.reduce((sum: number, p: any) => sum + (p.tasks?.length || 0), 0)
})
const completedCount = computed(() => completedTasks.value.size)
const progressPercentage = computed(() => {
  if (totalCount.value === 0) return 0
  return Math.round((completedCount.value / totalCount.value) * 100)
})

function getPhaseLabel(phase: string): string {
  const labels: Record<string, string> = {
    before_arrival: 'Before Arrival',
    first_week: 'First Week',
    first_month: 'First Month',
    first_three_months: 'First Three Months',
    settling_in: 'Settling In',
  }
  return labels[phase] || phase
}

function formatDate(dateStr: string): string {
  try {
    return new Date(dateStr).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
    })
  } catch {
    return dateStr
  }
}

function toggleTaskComplete(taskId: string) {
  if (completedTasks.value.has(taskId)) {
    completedTasks.value.delete(taskId)
  } else {
    completedTasks.value.add(taskId)
  }
}

function goHome() {
  store.reset()
  window.location.href = '/'
}

onMounted(() => {
  if (!roadmapData.value) {
    window.location.href = '/'
  }
})
</script>
