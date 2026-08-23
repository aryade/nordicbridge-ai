<template>
  <div
    class="bg-white rounded-lg shadow p-4 sm:p-6 mb-4 border-l-4 border-blue-500 cursor-pointer hover:shadow-lg transition-shadow"
    @click="viewDetails"
  >
    <!-- Header -->
    <div class="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-3 mb-4">
      <div class="flex-1">
        <h3 class="text-base sm:text-lg font-semibold text-slate-900 mb-1">{{ task.title }}</h3>
        <p class="text-xs sm:text-sm text-slate-600">{{ task.description }}</p>
      </div>
      <span
        class="inline-block px-3 py-1 text-xs font-semibold rounded-full whitespace-nowrap"
        :class="getCategoryBadgeClass()"
      >
        {{ getCategoryLabel() }}
      </span>
    </div>

    <!-- Task Details Grid -->
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 sm:gap-4 mb-4 text-xs sm:text-sm">
      <div>
        <p class="text-slate-500 font-medium">Authority</p>
        <p class="text-slate-900">{{ task.source.authority }}</p>
      </div>
      <div>
        <p class="text-slate-500 font-medium">Suggested Timing</p>
        <p class="text-slate-900">{{ task.deadlines[0] || 'Not specified' }}</p>
      </div>
    </div>

    <!-- Source Link -->
    <div class="mb-4">
      <a
        :href="task.source.url"
        target="_blank"
        rel="noopener noreferrer"
        class="text-blue-600 hover:text-blue-800 text-xs sm:text-sm font-medium inline-flex items-center gap-1"
      >
        View official source →
      </a>
    </div>

    <!-- Verification Badge -->
    <div v-if="task.requires_verification" class="mb-4">
      <span class="inline-block px-3 py-1 bg-yellow-50 border border-yellow-200 text-yellow-800 text-xs rounded">
        ⚠️ Requires verification with authority
      </span>
    </div>

    <!-- Action Button -->
    <div class="flex gap-2 pt-4 border-t">
      <button
        @click="toggleComplete"
        class="flex-1 px-4 py-2 rounded text-xs sm:text-sm font-medium transition-colors"
        :class="
          isComplete
            ? 'bg-green-100 text-green-800 hover:bg-green-200'
            : 'bg-slate-100 text-slate-900 hover:bg-slate-200'
        "
      >
        {{ isComplete ? '✓ Completed' : 'Mark as Complete' }}
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

interface Task {
  id: string
  title: string
  description: string
  category: string
  deadlines: string[]
  source: {
    authority: string
    title: string
    url: string
  }
  requires_verification: boolean
}

interface Props {
  task: Task
  completed?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  completed: false,
})

const emit = defineEmits<{
  toggle: [taskId: string]
}>()

const isComplete = ref(props.completed)

function toggleComplete() {
  isComplete.value = !isComplete.value
  emit('toggle', props.task.id)
}

function viewDetails() {
  window.location.hash = `#/task/${props.task.id}`
}

function getCategoryLabel(): string {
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
  return labels[props.task.category] || props.task.category
}

function getCategoryBadgeClass(): string {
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
  return classes[props.task.category] || 'bg-slate-100 text-slate-800'
}
</script>
