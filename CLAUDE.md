# NordicBridge AI — Development Guidelines

## Project Overview

NordicBridge AI is an onboarding companion for students, researchers, and professionals relocating between India and Finland. It generates personalized roadmaps covering pre-arrival logistics, first-week/month setup, and cultural onboarding—grounded in official sources (Migri, DVV, Vero, Kela, municipal services, etc.) with clear sourcing, confidence levels, and practical guidance.

## Architecture Principles

1. **No Generic Chatbot**: Every response maps to official sources with clear citations.
2. **Provider-Agnostic AI**: OpenAI abstraction layer allows swapping providers (Claude, etc.).
3. **Graceful Degradation**: Fallback mock data when API unavailable or rate-limited.
4. **Mobile-First**: Responsive design targets phone users pre/during relocation.
5. **Stateless MVP**: Single-session experience (no accounts or persistence in MVP).

## Tech Stack

- **Frontend:** Vue 3 + TypeScript + Vite + Tailwind CSS + Pinia
- **Backend:** Python + FastAPI + Pydantic + SQLite (post-MVP)
- **Testing:** Pytest (backend) + Playwright (E2E)
- **AI:** OpenAI API (abstracted for swappability)

## File Organization

### Backend (`app/`)
- `main.py` — FastAPI routes, CORS config, startup logic
- `models.py` — Pydantic schemas (UserProfile, Roadmap, Task, etc.)
- `config.py` — Environment config, logging setup
- `services/` — Business logic (AI, content, fallback)
- `tests/` — Unit & integration tests

### Frontend (`src/`)
- `components/` — Reusable UI components (OnboardingForm, TaskDetail, etc.)
- `views/` — Full page views (Home, Roadmap, TaskDetail)
- `services/` — API client and HTTP utilities
- `stores/` — Pinia stores for state (roadmap, user profile)

## Code Style

- **Python:** Follow PEP 8; use Ruff for linting
- **TypeScript:** Use ESLint + Prettier for consistency
- **No unnecessary comments:** Code should be self-documenting
- **Minimal dependencies:** Avoid frameworks beyond the core stack

## Git Workflow

- Main branch: production-ready only
- Feature branches: feature/*, fix/*, docs/*
- Commit messages: [type] Brief description (e.g., "feat: Add health check endpoint")

## Important Product Rules

**Do NOT:**
- Invent immigration, tax, driving-licence, or healthcare requirements
- Collect passport/licence numbers or unnecessary sensitive data
- Expose API keys in frontend code
- Claim to submit applications or contact authorities directly

**DO:**
- Clearly distinguish official requirements from practical recommendations
- Show source authority, title, and URL for every claim
- Ask clarifying questions when user info is missing
- Provide confidence levels (0.7–1.0)
- Tell users to verify with responsible authorities
- Use simple, accessible English

## Testing Strategy

- **Backend:** Unit tests for models, services, endpoints (pytest)
- **Frontend:** Component tests (vitest — post-MVP)
- **E2E:** Critical user journeys (Playwright)
  - Questionnaire → Roadmap → Task Detail
  - Mobile responsiveness check

## Environment Setup

All environment variables go in `.env` files (never committed). Templates in `.env.example`:

### Backend
```
OPENAI_API_KEY=your_key_here
BACKEND_URL=http://localhost:8000
DEBUG=False
```

### Frontend
```
VITE_API_URL=http://localhost:8000
```

## MVP Scope

**What's included:**
- Questionnaire (5 fields: visa status, role, dependents, timeline, location)
- "Before arrival" phase roadmap (visa, housing, job prep, financial setup)
- "First week/month" phase roadmap (bank account, tax ID, workplace orientation, waste disposal, local orientation, healthcare registration)
- Task detail view with sources, confidence levels, & action steps
- Health check & graceful degradation
- Mobile-responsive design

**What's NOT included (post-MVP):**
- User accounts/authentication
- Database persistence
- Three-month+ phases
- Free-form conversational AI ("Ask anything")
- Knowledge gap engine & human review cycle
- Email/PDF export
- Document upload

## Key Decisions

1. **Stateless MVP**: No user accounts initially → faster to launch, easier to test
2. **Fallback-first**: Mock data hardcoded → works offline, API failures graceful
3. **Broad personas:** Target students, researchers, and professionals (not just one persona)
4. **Two-phase focus:** "Before arrival" + "First week/month" cover the critical onboarding window
5. **Official sources only:** Pre-load official content, AI enhances not invents
6. **Practical + bureaucratic:** Roadmap covers both (visa/housing) and everyday setup (banking, waste, orientation)

## Deployment (Future)

- Backend: Vercel or Railway (FastAPI)
- Frontend: Vercel or Netlify
- Database: SQLite (local) or Supabase (cloud)
