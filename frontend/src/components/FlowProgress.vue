<template>
  <div class="bg-white border-b border-slate-200 py-3 px-4 sm:px-6 lg:px-8">
    <div class="max-w-6xl mx-auto">
      <div class="flex items-center justify-between gap-2 overflow-x-auto">
        <div
          v-for="(step, index) in steps"
          :key="index"
          class="flex items-center gap-2 flex-shrink-0"
        >
          <!-- Step Circle -->
          <div
            :class="{
              'bg-green-500 text-white': isStepComplete(index),
              'bg-blue-600 text-white': isStepCurrent(index),
              'bg-slate-300 text-slate-600': isStepFuture(index)
            }"
            class="w-8 h-8 sm:w-9 sm:h-9 rounded-full flex items-center justify-center font-bold text-xs sm:text-sm flex-shrink-0"
          >
            {{ step.icon }}
          </div>

          <!-- Step Label -->
          <span
            :class="{
              'text-green-700': isStepComplete(index),
              'text-blue-700 font-semibold': isStepCurrent(index),
              'text-slate-600': isStepFuture(index)
            }"
            class="text-xs sm:text-sm whitespace-nowrap"
          >
            {{ step.label }}
          </span>

          <!-- Connector (if not last step) -->
          <div
            v-if="index < steps.length - 1"
            :class="{
              'bg-green-500': isStepComplete(index),
              'bg-slate-300': !isStepComplete(index)
            }"
            class="hidden sm:block w-8 h-1 flex-shrink-0 mx-1"
          ></div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  currentStep: 'home' | 'profile' | 'personalization' | 'roadmap' | 'task' | 'chat' | 'learning'
}

const props = defineProps<Props>()

const steps = [
  { label: 'Welcome', icon: '👋' },
  { label: 'Profile', icon: '📋' },
  { label: 'Personalizing', icon: '✨' },
  { label: 'Roadmap', icon: '🗺️' },
  { label: 'Tasks', icon: '✅' },
  { label: 'Ask', icon: '💬' },
  { label: 'Learn', icon: '🧠' }
]

const stepOrder = {
  home: 0,
  profile: 1,
  personalization: 2,
  roadmap: 3,
  task: 4,
  chat: 5,
  learning: 6
}

const currentStepIndex = computed(() => stepOrder[props.currentStep] ?? 0)

function isStepComplete(index: number): boolean {
  return index < currentStepIndex.value
}

function isStepCurrent(index: number): boolean {
  return index === currentStepIndex.value
}

function isStepFuture(index: number): boolean {
  return index > currentStepIndex.value
}
</script>
