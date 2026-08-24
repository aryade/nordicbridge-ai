<template>
  <div
    class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50 overflow-y-auto"
  >
    <div class="bg-white rounded-lg shadow-xl max-w-2xl w-full p-4 sm:p-8 my-auto max-h-[calc(100vh-2rem)] overflow-y-auto">
      <h2 class="text-2xl font-bold text-slate-900 mb-6">
        Let's Personalize Your Roadmap
      </h2>

      <form @submit.prevent="handleSubmit" class="space-y-6">
        <!-- Nationality -->
        <div>
          <label class="block text-sm font-semibold text-slate-900 mb-2">
            Your nationality
          </label>
          <input
            v-model="form.nationality"
            type="text"
            placeholder="e.g., Indian"
            class="w-full border border-slate-300 rounded-lg p-2"
          />
        </div>

        <!-- Purpose -->
        <div>
          <label class="block text-sm font-semibold text-slate-900 mb-2">
            Purpose of move
          </label>
          <select v-model="form.purpose" class="w-full border border-slate-300 rounded-lg p-2">
            <option value="">Select one...</option>
            <option v-for="opt in RELOCATION_PURPOSES" :key="opt.value" :value="opt.value">
              {{ opt.label }}
            </option>
          </select>
        </div>

        <!-- Destination -->
        <div>
          <label class="block text-sm font-semibold text-slate-900 mb-2">
            Destination city
          </label>
          <select v-model="form.destination" class="w-full border border-slate-300 rounded-lg p-2">
            <option value="">Select a city...</option>
            <option value="Espoo">Espoo</option>
            <option value="Helsinki">Helsinki</option>
            <option value="Tampere">Tampere</option>
            <option value="Turku">Turku</option>
            <option value="Oulu">Oulu</option>
            <option value="Jyväskylä">Jyväskylä</option>
            <option value="Kuopio">Kuopio</option>
            <option value="Lahti">Lahti</option>
            <option value="Pori">Pori</option>
            <option value="Vaasa">Vaasa</option>
            <option value="Other">Other (enter manually)</option>
          </select>
          <input
            v-if="form.destination === 'Other'"
            v-model="customDestination"
            type="text"
            placeholder="Enter city name"
            class="w-full border border-slate-300 rounded-lg p-2 mt-2"
            @blur="form.destination = customDestination"
          />
        </div>

        <!-- Arrival Date -->
        <div>
          <label class="block text-sm font-semibold text-slate-900 mb-2">
            Expected arrival date
          </label>
          <input
            v-model="form.arrival_date"
            type="date"
            class="w-full border border-slate-300 rounded-lg p-2"
          />
        </div>

        <!-- Timeline -->
        <div>
          <label class="block text-sm font-semibold text-slate-900 mb-2">
            Months until you move
          </label>
          <input
            v-model.number="form.timeline_months"
            type="range"
            min="0"
            max="12"
            class="w-full"
          />
          <div class="text-sm text-slate-600 mt-1">
            {{ form.timeline_months }} months
          </div>
        </div>

        <!-- Family Status -->
        <div>
          <label class="block text-sm font-semibold text-slate-900 mb-2">
            Family situation
          </label>
          <select v-model="form.family_status" class="w-full border border-slate-300 rounded-lg p-2">
            <option value="">Select one...</option>
            <option v-for="opt in FAMILY_STATUS_OPTIONS" :key="opt.value" :value="opt.value">
              {{ opt.label }}
            </option>
          </select>
        </div>

        <!-- Residence Permit Status -->
        <div>
          <label class="block text-sm font-semibold text-slate-900 mb-2">
            Residence permit status
          </label>
          <select
            v-model="form.residence_permit_status"
            class="w-full border border-slate-300 rounded-lg p-2"
          >
            <option value="">Select one...</option>
            <option v-for="opt in RESIDENCE_PERMIT_STATUS_OPTIONS" :key="opt.value" :value="opt.value">
              {{ opt.label }}
            </option>
          </select>
        </div>

        <!-- Language Level -->
        <div>
          <label class="block text-sm font-semibold text-slate-900 mb-2">
            Finnish language level
          </label>
          <select
            v-model="form.language_level"
            class="w-full border border-slate-300 rounded-lg p-2"
          >
            <option value="">Select one...</option>
            <option v-for="opt in LANGUAGE_LEVEL_OPTIONS" :key="opt.value" :value="opt.value">
              {{ opt.label }}
            </option>
          </select>
        </div>

        <!-- Driving Licence -->
        <div>
          <label class="flex items-center gap-2 text-sm font-semibold text-slate-900">
            <input v-model="form.has_driving_licence" type="checkbox" />
            I have a foreign driving licence to exchange
          </label>
        </div>

        <!-- Error Message -->
        <div v-if="validationError" class="p-3 bg-red-50 border border-red-200 rounded-lg">
          <p class="text-red-800 text-sm font-semibold">{{ validationError }}</p>
        </div>

        <!-- Buttons -->
        <div class="flex flex-col sm:flex-row gap-3 justify-end pt-4 border-t">
          <button
            type="button"
            @click="$emit('close')"
            :disabled="isSubmitting"
            class="px-4 sm:px-6 py-2 border border-slate-300 rounded-lg text-slate-900 hover:bg-slate-50 transition-colors disabled:opacity-50 disabled:cursor-not-allowed order-2 sm:order-1"
          >
            Cancel
          </button>
          <button
            type="submit"
            :disabled="!isFormValid || isSubmitting"
            class="px-4 sm:px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed order-1 sm:order-2"
          >
            {{ isSubmitting ? 'Generating...' : 'Generate My Roadmap' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import {
  FINNISH_CITIES,
  RELOCATION_PURPOSES,
  FAMILY_STATUS_OPTIONS,
  RESIDENCE_PERMIT_STATUS_OPTIONS,
  LANGUAGE_LEVEL_OPTIONS,
  COUNTRIES,
} from '../constants/formOptions'

interface UserProfile {
  nationality: string
  purpose: string
  destination: string
  arrival_date: string
  timeline_months: number
  family_status: string
  residence_permit_status: string
  language_level: string
  has_driving_licence: boolean
}

const emit = defineEmits<{
  close: []
  submit: [profile: UserProfile]
}>()

const form = ref<UserProfile>({
  nationality: '',
  purpose: '',
  destination: '',
  arrival_date: '',
  timeline_months: 6,
  family_status: '',
  residence_permit_status: '',
  language_level: '',
  has_driving_licence: false,
})

const customDestination = ref('')
const validationError = ref('')
const isSubmitting = ref(false)

const isFormValid = computed(() => {
  const valid = !!(
    form.value.nationality &&
    form.value.purpose &&
    form.value.destination &&
    form.value.arrival_date &&
    form.value.family_status &&
    form.value.residence_permit_status &&
    form.value.language_level
  )
  return valid
})

function handleSubmit() {
  if (!isFormValid.value) {
    validationError.value = 'Please fill in all required fields'
    return
  }

  if (!form.value.arrival_date) {
    validationError.value = 'Please select an arrival date'
    return
  }

  validationError.value = ''
  isSubmitting.value = true

  try {
    // Convert date string to ISO format
    const arrivalDate = new Date(form.value.arrival_date).toISOString()
    const profile = {
      ...form.value,
      arrival_date: arrivalDate
    }
    console.log('Form validation passed, submitting:', profile)
    emit('submit', profile)
  } catch (err) {
    console.error('Form submission error:', err)
    validationError.value = 'Error preparing form data'
    isSubmitting.value = false
  }
}
</script>

