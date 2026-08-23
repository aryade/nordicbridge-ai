import type { UserProfile } from './api'

export interface Source {
  authority: string
  title: string
  url: string
}

export interface Task {
  id: string
  title: string
  description: string
  official_requirement: boolean
  source: Source
  practical_steps: string[]
  deadlines: string[]
  confidence: number
  tips: string[]
  category: string
  requires_verification: boolean
}

export interface Phase {
  name: string
  tasks: Task[]
}

export interface MockRoadmap {
  id: string
  profile: UserProfile
  phases: Phase[]
  generated_at: string
  confidence: number
}

const mockTasks = [
  {
    id: 'permit_01',
    title: 'Apply for residence permit',
    description: 'Submit residence permit application to Migri if required for your employment',
    official_requirement: true,
    source: {
      authority: 'Migri (Finnish Immigration Service)',
      title: 'Residence Permit Application',
      url: 'https://migri.fi/en/residence-permit',
    },
    practical_steps: [
      'Check if you need a residence permit based on your nationality and purpose',
      'Gather required documents: employment contract, accommodation proof, health insurance',
      'Submit application online through Migri website',
      'Pay the application fee (around €320 for work permit)',
      'Wait for decision (typically 3-6 weeks)',
    ],
    deadlines: ['3-4 months before arrival'],
    confidence: 0.95,
    tips: ['Start early as processing can take several weeks', 'Ensure all documents are in English or officially translated'],
    category: 'residence_permit',
    requires_verification: true,
  },
  {
    id: 'tax_01',
    title: 'Register with Finnish Tax Authority',
    description: 'Register with Vero and obtain a Finnish tax ID. Essential for employment and banking',
    official_requirement: true,
    source: {
      authority: 'Vero (Finnish Tax Administration)',
      title: 'Tax Registration',
      url: 'https://www.vero.fi/en/individuals/',
    },
    practical_steps: [
      'Visit Vero office or apply online after arrival',
      'Provide employment contract and identification',
      'Receive Finnish tax ID (usually within 1-2 weeks)',
      'Register for tax withholding with your employer',
    ],
    deadlines: ['Before employment starts'],
    confidence: 0.9,
    tips: ['Tax ID is required for opening a bank account'],
    category: 'tax',
    requires_verification: false,
  },
  {
    id: 'housing_01',
    title: 'Secure housing',
    description: 'Find and arrange accommodation before arrival',
    official_requirement: false,
    source: {
      authority: 'City Municipality',
      title: 'Housing Guide',
      url: 'https://example.fi/housing',
    },
    practical_steps: [
      'Search websites: Oikotie, Etuovi, Facebook groups',
      'Check lease requirements and typical costs',
      'Secure accommodation proof for residence permit application',
      'Plan budget for deposit and first month rent',
    ],
    deadlines: ['4-6 weeks before arrival'],
    confidence: 0.85,
    tips: ['Housing is competitive, start searching early', 'Typical rent: €600-1200/month depending on city'],
    category: 'housing',
    requires_verification: false,
  },
  {
    id: 'banking_01',
    title: 'Open a bank account',
    description: 'Establish a Finnish bank account for salary and bills',
    official_requirement: false,
    source: {
      authority: 'Finnish Banks',
      title: 'Banking for Newcomers',
      url: 'https://example.fi/banking',
    },
    practical_steps: [
      'Collect required documents: passport, employment contract, proof of address',
      'Visit bank (Nordea, OP, S-Bank, etc.) within first week',
      'Complete account opening forms',
      'Wait for card and online banking activation (1-2 weeks)',
    ],
    deadlines: ['First week in Finland'],
    confidence: 0.9,
    tips: ['Most employers require IBAN for salary transfer', 'Choose a bank with good mobile app'],
    category: 'finance',
    requires_verification: false,
  },
  {
    id: 'dvv_01',
    title: 'Register with DVV for personal identity code',
    description: 'Get a Finnish identity code (henkilötunnus) from Digital and Population Data Services',
    official_requirement: true,
    source: {
      authority: 'DVV (Digital and Population Data Services)',
      title: 'Personal Identity Code Registration',
      url: 'https://dvv.fi/en/personal-identity-code',
    },
    practical_steps: [
      'Visit local register office (maistraatti) within 3 months of arrival',
      'Bring passport and proof of address',
      'Complete registration form',
      'Receive henkilötunnus (usually same day)',
    ],
    deadlines: ['Within first month of arrival'],
    confidence: 0.95,
    tips: ['Required for work, housing, healthcare, and banking', 'You can get a temporary code at airport'],
    category: 'registration',
    requires_verification: true,
  },
]

export function generateMockRoadmap(profile: UserProfile): MockRoadmap {
  const filteredTasks = mockTasks.filter((task) => shouldIncludeTask(task, profile))

  const phases: Phase[] = [
    {
      name: 'before_arrival',
      tasks: filteredTasks
        .filter((t) => !t.id.includes('dvv') && !t.id.includes('banking'))
        .map((t) => ({
          id: t.id,
          title: t.title,
          description: t.description,
          official_requirement: t.official_requirement,
          source: t.source,
          practical_steps: t.practical_steps,
          deadlines: t.deadlines,
          confidence: t.confidence,
          tips: t.tips,
          category: t.category,
          requires_verification: t.requires_verification,
        })),
    },
    {
      name: 'first_week',
      tasks: filteredTasks
        .filter((t) => t.id.includes('dvv') || t.id.includes('banking'))
        .map((t) => ({
          id: t.id,
          title: t.title,
          description: t.description,
          official_requirement: t.official_requirement,
          source: t.source,
          practical_steps: t.practical_steps,
          deadlines: t.deadlines,
          confidence: t.confidence,
          tips: t.tips,
          category: t.category,
          requires_verification: t.requires_verification,
        })),
    },
  ]

  return {
    id: crypto.randomUUID(),
    profile,
    phases: phases.filter((p) => p.tasks.length > 0),
    generated_at: new Date().toISOString(),
    confidence: 0.9,
  }
}

function shouldIncludeTask(task: any, profile: UserProfile): boolean {
  const taskType = task.category

  if (taskType === 'residence_permit') {
    if (profile.residence_permit_status === 'exempt') {
      return false
    }
    if (['study', 'work', 'research'].includes(profile.purpose)) {
      return true
    }
  }

  if (taskType === 'driving_licence') {
    return profile.has_driving_licence
  }

  if (taskType === 'family') {
    return profile.family_status !== 'solo'
  }

  if (taskType === 'employment') {
    return profile.purpose === 'work'
  }

  if (['study', 'registration'].includes(taskType) && profile.purpose === 'study') {
    return true
  }

  if (taskType === 'research' && profile.purpose === 'research') {
    return true
  }

  if (['housing', 'healthcare', 'tax', 'transport', 'language', 'culture', 'finance', 'registration'].includes(taskType)) {
    return true
  }

  return true
}
