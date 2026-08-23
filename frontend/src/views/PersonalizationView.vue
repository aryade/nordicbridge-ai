<template>
  <div class="min-h-screen bg-gradient-to-b from-blue-50 to-white flex items-center justify-center px-4">
    <div class="max-w-2xl w-full">
      <!-- Flow Progress -->
      <div class="mb-12">
        <div class="flex items-center justify-between mb-6">
          <div class="flex flex-col items-center">
            <div class="w-10 h-10 sm:w-12 sm:h-12 bg-green-500 text-white rounded-full flex items-center justify-center font-bold">
              ✓
            </div>
            <p class="text-xs sm:text-sm text-slate-600 mt-2">Profile</p>
          </div>

          <div class="flex-1 h-1 bg-blue-500 mx-2"></div>

          <div class="flex flex-col items-center">
            <div class="w-10 h-10 sm:w-12 sm:h-12 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold animate-pulse">
              ✨
            </div>
            <p class="text-xs sm:text-sm text-blue-600 mt-2 font-semibold">Personalizing</p>
          </div>

          <div class="flex-1 h-1 bg-slate-300 mx-2"></div>

          <div class="flex flex-col items-center">
            <div class="w-10 h-10 sm:w-12 sm:h-12 bg-slate-300 text-slate-600 rounded-full flex items-center justify-center font-bold">
              🗺️
            </div>
            <p class="text-xs sm:text-sm text-slate-600 mt-2">Roadmap</p>
          </div>
        </div>
      </div>

      <!-- Main Content -->
      <div class="bg-white rounded-lg shadow-2xl p-8 sm:p-12 text-center">
        <div class="mb-8">
          <div class="inline-block">
            <div class="w-20 h-20 sm:w-24 sm:h-24 bg-blue-100 rounded-full flex items-center justify-center text-4xl sm:text-5xl animate-bounce">
              🧠
            </div>
          </div>
        </div>

        <h1 class="text-2xl sm:text-3xl font-bold text-slate-900 mb-4">
          Personalizing Your Roadmap
        </h1>

        <p class="text-base sm:text-lg text-slate-600 mb-8">
          We're analyzing your profile and tailoring your Finland relocation journey based on your needs.
        </p>

        <!-- Personalization Steps -->
        <div class="space-y-4 mb-8 text-left max-w-md mx-auto">
          <div class="flex items-center gap-4">
            <div class="w-8 h-8 bg-green-100 text-green-700 rounded-full flex items-center justify-center font-bold text-sm flex-shrink-0">
              ✓
            </div>
            <div>
              <p class="font-semibold text-slate-900 text-sm sm:text-base">Profile Received</p>
              <p class="text-xs sm:text-sm text-slate-600">{{ profileStatus }}</p>
            </div>
          </div>

          <div class="flex items-center gap-4" :class="step1Complete ? 'opacity-100' : 'opacity-50'">
            <div :class="step1Complete ? 'bg-green-100 text-green-700' : 'bg-blue-100 text-blue-700'" class="w-8 h-8 rounded-full flex items-center justify-center font-bold text-sm flex-shrink-0">
              {{ step1Complete ? '✓' : '1' }}
            </div>
            <div>
              <p class="font-semibold text-slate-900 text-sm sm:text-base">Identifying Relevant Tasks</p>
              <p class="text-xs sm:text-sm text-slate-600">Based on {{ roadmapData?.profile.purpose }} and {{ roadmapData?.profile.family_status }}</p>
            </div>
          </div>

          <div class="flex items-center gap-4" :class="step2Complete ? 'opacity-100' : 'opacity-50'">
            <div :class="step2Complete ? 'bg-green-100 text-green-700' : 'bg-blue-100 text-blue-700'" class="w-8 h-8 rounded-full flex items-center justify-center font-bold text-sm flex-shrink-0">
              {{ step2Complete ? '✓' : '2' }}
            </div>
            <div>
              <p class="font-semibold text-slate-900 text-sm sm:text-base">Organizing by Timeline</p>
              <p class="text-xs sm:text-sm text-slate-600">Before Arrival, First Week, First Month</p>
            </div>
          </div>

          <div class="flex items-center gap-4" :class="step3Complete ? 'opacity-100' : 'opacity-50'">
            <div :class="step3Complete ? 'bg-green-100 text-green-700' : 'bg-blue-100 text-blue-700'" class="w-8 h-8 rounded-full flex items-center justify-center font-bold text-sm flex-shrink-0">
              {{ step3Complete ? '✓' : '3' }}
            </div>
            <div>
              <p class="font-semibold text-slate-900 text-sm sm:text-base">Linking Official Sources</p>
              <p class="text-xs sm:text-sm text-slate-600">Verified guidance from Migri, DVV, Vero, Kela</p>
            </div>
          </div>
        </div>

        <!-- Loading Animation -->
        <div class="mb-8">
          <div class="flex justify-center gap-2">
            <div class="w-3 h-3 bg-blue-600 rounded-full animate-bounce" style="animation-delay: 0s"></div>
            <div class="w-3 h-3 bg-blue-600 rounded-full animate-bounce" style="animation-delay: 0.2s"></div>
            <div class="w-3 h-3 bg-blue-600 rounded-full animate-bounce" style="animation-delay: 0.4s"></div>
          </div>
        </div>

        <!-- Info -->
        <p class="text-xs sm:text-sm text-slate-500 mb-6">
          This usually takes a few seconds...
        </p>

        <!-- Skip Button (fallback) -->
        <button
          v-if="showSkip"
          @click="skipAndGoToRoadmap"
          class="px-6 py-2 text-blue-600 hover:text-blue-800 font-medium text-sm sm:text-base"
        >
          Skip (takes too long?)
        </button>
      </div>

      <!-- Footer -->
      <div class="mt-8 text-center">
        <p class="text-xs sm:text-sm text-slate-500">
          📋 Your personalized roadmap will include only the tasks relevant to your situation
        </p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoadmapStore } from '../stores/roadmapStore'

const store = useRoadmapStore()
const roadmapData = computed(() => store.roadmapData)

const step1Complete = ref(false)
const step2Complete = ref(false)
const step3Complete = ref(false)
const showSkip = ref(false)

const profileStatus = computed(() => {
  if (!roadmapData.value) return 'Processing...'
  return `${roadmapData.value.profile.nationality} professional, ${roadmapData.value.profile.destination}`
})

onMounted(() => {
  if (!roadmapData.value) {
    window.location.href = '/#/'
    return
  }

  setTimeout(() => {
    step1Complete.value = true
  }, 800)

  setTimeout(() => {
    step2Complete.value = true
  }, 1600)

  setTimeout(() => {
    step3Complete.value = true
  }, 2400)

  setTimeout(() => {
    window.location.hash = '#/roadmap'
  }, 3200)

  setTimeout(() => {
    showSkip.value = true
  }, 4000)
})

function skipAndGoToRoadmap() {
  window.location.hash = '#/roadmap'
}
</script>
