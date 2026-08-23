<template>
  <div>
    <!-- Flow Progress Indicator -->
    <FlowProgress :current-step="'home'" />

    <div class="py-8 sm:py-12 px-4 sm:px-6 lg:px-8">
    <!-- Hero Section -->
    <section class="max-w-3xl mx-auto text-center mb-12 sm:mb-16">
      <div class="bg-white rounded-lg shadow-lg p-6 sm:p-8 md:p-12">
        <div class="text-4xl sm:text-5xl mb-3 sm:mb-4">🌉</div>
        <h2 class="text-2xl sm:text-3xl md:text-4xl font-bold text-slate-900 mb-3 sm:mb-4">
          Welcome to IndoFinn AI
        </h2>
        <p class="text-base sm:text-lg text-slate-600 mb-6 sm:mb-8">
          Your personalized companion for relocating from India to Finland.
        </p>
        <p class="text-sm sm:text-base text-slate-500 mb-6">
          We provide official, source-verified guidance for your relocation
          journey covering residence permits, taxes, housing, healthcare, and
          Finnish workplace culture.
        </p>

        <!-- CTA Button -->
        <button
          @click="showQuestionnaire = true"
          :disabled="loading"
          class="inline-block px-6 sm:px-8 py-2 sm:py-3 bg-blue-600 text-white font-semibold rounded-lg hover:bg-blue-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed text-sm sm:text-base"
        >
          {{ loading ? 'Generating...' : 'Start Your Roadmap' }}
        </button>

        <!-- Error Message -->
        <div v-if="error" class="mt-4 p-3 sm:p-4 bg-red-50 border border-red-200 rounded-lg">
          <p class="text-red-800 text-xs sm:text-sm">{{ error }}</p>
        </div>
      </div>
    </section>

    <!-- Features -->
    <section class="max-w-4xl mx-auto mb-12 sm:mb-16">
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4 sm:gap-6">
        <div class="bg-white rounded-lg shadow p-4 sm:p-6">
          <div class="text-3xl mb-2">📋</div>
          <h3 class="font-semibold text-slate-900 mb-2 text-sm sm:text-base">Official Sources</h3>
          <p class="text-xs sm:text-sm text-slate-600">
            All guidance sourced from Finnish authorities: Migri, DVV, Vero,
            Kela, and more.
          </p>
        </div>

        <div class="bg-white rounded-lg shadow p-4 sm:p-6">
          <div class="text-3xl mb-2">🎯</div>
          <h3 class="font-semibold text-slate-900 mb-2 text-sm sm:text-base">Personalized</h3>
          <p class="text-xs sm:text-sm text-slate-600">
            Tailored timelines and advice based on your job role, housing, and
            family situation.
          </p>
        </div>

        <div class="bg-white rounded-lg shadow p-4 sm:p-6">
          <div class="text-3xl mb-2">✅</div>
          <h3 class="font-semibold text-slate-900 mb-2 text-sm sm:text-base">Practical Steps</h3>
          <p class="text-xs sm:text-sm text-slate-600">
            Clear, actionable checklists with deadlines and links to official
            processes.
          </p>
        </div>
      </div>
    </section>

    <!-- Disclaimer -->
    <section class="max-w-3xl mx-auto mb-12 sm:mb-16">
      <div class="bg-yellow-50 border border-yellow-200 rounded-lg p-4 sm:p-6">
        <h3 class="font-semibold text-yellow-900 mb-2 text-sm sm:text-base">Important Disclaimer</h3>
        <p class="text-xs sm:text-sm text-yellow-800">
          IndoFinn AI is an information companion, not a replacement for
          official advice. Always verify requirements with responsible
          authorities. We do not collect sensitive data or submit applications
          on your behalf.
        </p>
      </div>
    </section>

    <!-- Questionnaire Modal -->
    <OnboardingForm
      v-if="showQuestionnaire"
      @close="showQuestionnaire = false"
      @submit="handleQuestionnaireSubmit"
    />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRoadmapStore } from '../stores/roadmapStore'
import OnboardingForm from '../components/OnboardingForm.vue'
import FlowProgress from '../components/FlowProgress.vue'
import type { UserProfile } from '../services/api'

const store = useRoadmapStore()
const showQuestionnaire = ref(false)
const loading = ref(false)
const error = ref<string | null>(null)

async function handleQuestionnaireSubmit(profile: UserProfile) {
  loading.value = true
  error.value = null
  try {
    console.log('Submitting profile:', profile)
    const roadmap = await store.submitAndGenerateRoadmap(profile)
    console.log('Roadmap generated successfully:', roadmap)
    showQuestionnaire.value = false
    window.location.hash = '#/personalization'
  } catch (err: any) {
    const errorMsg = err.response?.data?.detail || err.message || 'Failed to generate roadmap'
    error.value = errorMsg
    console.error('Roadmap generation failed:', {
      status: err.response?.status,
      data: err.response?.data,
      message: err.message,
      fullError: err
    })
  } finally {
    loading.value = false
  }
}
</script>

