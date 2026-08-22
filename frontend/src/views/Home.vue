<template>
  <div class="py-12 px-4 sm:px-6 lg:px-8">
    <!-- Hero Section -->
    <section class="max-w-3xl mx-auto text-center mb-16">
      <div class="bg-white rounded-lg shadow-lg p-8 sm:p-12">
        <div class="text-5xl mb-4">🌉</div>
        <h2 class="text-4xl font-bold text-slate-900 mb-4">
          Welcome to NordicBridge AI
        </h2>
        <p class="text-lg text-slate-600 mb-8">
          Your personalized companion for relocating from India to Finland.
        </p>
        <p class="text-base text-slate-500 mb-6">
          We provide official, source-verified guidance for your relocation
          journey covering residence permits, taxes, housing, healthcare, and
          Finnish workplace culture.
        </p>

        <!-- Health Status -->
        <div class="mb-8 p-4 bg-slate-50 rounded-lg">
          <p class="text-sm text-slate-600">
            <span v-if="backendHealth" class="text-green-600 font-semibold">
              ✓ Backend connected
            </span>
            <span v-else class="text-orange-600 font-semibold">
              ⚠️ Backend connecting...
            </span>
          </p>
        </div>

        <!-- CTA Button -->
        <button
          @click="showQuestionnaire = true"
          :disabled="loading"
          class="inline-block px-8 py-3 bg-blue-600 text-white font-semibold rounded-lg hover:bg-blue-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {{ loading ? 'Generating...' : 'Start Your Roadmap' }}
        </button>

        <!-- Error Message -->
        <div v-if="error" class="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg">
          <p class="text-red-800 text-sm">{{ error }}</p>
        </div>
      </div>
    </section>

    <!-- Features -->
    <section class="max-w-4xl mx-auto mb-16">
      <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div class="bg-white rounded-lg shadow p-6">
          <div class="text-3xl mb-2">📋</div>
          <h3 class="font-semibold text-slate-900 mb-2">Official Sources</h3>
          <p class="text-sm text-slate-600">
            All guidance sourced from Finnish authorities: Migri, DVV, Vero,
            Kela, and more.
          </p>
        </div>

        <div class="bg-white rounded-lg shadow p-6">
          <div class="text-3xl mb-2">🎯</div>
          <h3 class="font-semibold text-slate-900 mb-2">Personalized</h3>
          <p class="text-sm text-slate-600">
            Tailored timelines and advice based on your job role, housing, and
            family situation.
          </p>
        </div>

        <div class="bg-white rounded-lg shadow p-6">
          <div class="text-3xl mb-2">✅</div>
          <h3 class="font-semibold text-slate-900 mb-2">Practical Steps</h3>
          <p class="text-sm text-slate-600">
            Clear, actionable checklists with deadlines and links to official
            processes.
          </p>
        </div>
      </div>
    </section>

    <!-- Disclaimer -->
    <section class="max-w-3xl mx-auto mb-16">
      <div class="bg-yellow-50 border border-yellow-200 rounded-lg p-6">
        <h3 class="font-semibold text-yellow-900 mb-2">Important Disclaimer</h3>
        <p class="text-sm text-yellow-800">
          NordicBridge AI is an information companion, not a replacement for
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
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { checkHealth } from '../services/api'
import { useRoadmapStore } from '../stores/roadmapStore'
import OnboardingForm from '../components/OnboardingForm.vue'
import type { UserProfile } from '../services/api'

const store = useRoadmapStore()
const showQuestionnaire = ref(false)
const backendHealth = ref(false)
const loading = ref(false)
const error = ref<string | null>(null)

onMounted(async () => {
  try {
    await checkHealth()
    backendHealth.value = true
  } catch (err) {
    console.warn('Backend health check failed:', err)
    backendHealth.value = false
  }
})

async function handleQuestionnaireSubmit(profile: UserProfile) {
  loading.value = true
  error.value = null
  try {
    console.log('Submitting profile:', profile)
    const roadmap = await store.submitAndGenerateRoadmap(profile)
    console.log('Roadmap generated successfully:', roadmap)
    showQuestionnaire.value = false
    window.location.hash = '#/roadmap'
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

