# NordicBridge AI — Current State vs Target Flow Audit

## Current Implementation Status

### ✅ What's Already Built

#### Backend (FastAPI)
- [x] Core FastAPI application with CORS
- [x] Health endpoint (`/health`)
- [x] Pydantic models: UserProfile, Roadmap, Task, Source, Phase, QAPair
- [x] Roadmap generation endpoint (`/roadmap`)
- [x] Question endpoint (`/ask`) with Claude AI
- [x] Feedback endpoint (`/feedback`)
- [x] Admin endpoints: `/admin/qa-list`, `/admin/score`, `/admin/stats`
- [x] Learning service endpoints: `/learning/stats`, `/learning/coverage`
- [x] QA service with Claude AI abstraction + caching
- [x] Learning service with event tracking
- [x] Graceful fallback with mock tasks

#### Frontend (Vue 3)
- [x] Home/Welcome view
- [x] Onboarding questionnaire (5 fields)
- [x] Roadmap view with phase filtering
- [x] Task cards with status toggle
- [x] Task detail view with sources
- [x] Chat interface for Q&A
- [x] Admin views for QA scoring and stats
- [x] Mobile-responsive Tailwind CSS
- [x] Pinia store for roadmap and chat

#### Testing
- [x] Backend pytest tests
- [x] Playwright E2E tests (welcome, roadmap flows)

---

## Gap Analysis: Current vs Target Flow

### Phase Support
| Phase | Current | Target | Status |
|-------|---------|--------|--------|
| Before arrival | ✓ | ✓ | **Ready** |
| First week | ✓ | ✓ | **Ready** |
| First month | ✓ | ✓ | **Ready** |
| Settling in | ✗ | ✓ | **MISSING** |

### Task Detail UX
| Component | Current | Target | Status |
|-----------|---------|--------|--------|
| What (title/description) | ✓ | ✓ | **Done** |
| Why (relevance) | Partial | ✓ | **Needs Enhancement** |
| When (deadlines) | ✓ | ✓ | **Done** |
| How (practical steps) | ✓ | ✓ | **Done** |
| Authority | ✓ | ✓ | **Done** |
| Sources | ✓ | ✓ | **Done** |
| Confidence | ✓ | ✓ | **Done** |

### Contextual Q&A
| Feature | Current | Target | Status |
|---------|---------|--------|--------|
| Chat interface | ✓ | ✓ | **Done** |
| Receives user profile | ? | ✓ | **Needs Verification** |
| Receives current task | ✗ | ✓ | **MISSING** |
| Receives phase context | ✗ | ✓ | **MISSING** |
| Answer feedback (👍👎) | ✓ | ✓ | **Done** |
| Feedback → Learning service | ? | ✓ | **Needs Verification** |

### Roadmap Visualization
| Feature | Current | Target | Status |
|---------|---------|--------|--------|
| Phase selector tabs | ✓ | ✓ | **Done** |
| Phase color coding | ✗ | ✓ | **MISSING** |
| Progress bars | ✓ | ✓ | **Done** |
| Per-phase progress | Partial | ✓ | **Needs Enhancement** |

### Admin/Learning System
| Feature | Current | Target | Status |
|---------|---------|--------|--------|
| QA list view | ✓ | ✓ | **Done** |
| Admin scoring | ✓ | ✓ | **Done** |
| Stats dashboard | ✓ | ✓ | **Done** |
| Knowledge gaps detection | Partial | ✓ | **Needs Enhancement** |
| Coverage by topic | ✓ | ✓ | **Done** |

---

## Critical Implementation Tasks

### P0 — End-to-End Flow (Required for MVP)

**1. Add Fourth Phase: Settling In**
- [ ] Update `mock_tasks.json` to include `settling_in` phase tasks
- [ ] Update `roadmap_generator.py` to include settling_in in phases_data
- [ ] Verify RoadmapView displays all 4 phases
- [ ] Update phase labels in RoadmapView

**2. Connect Onboarding → Roadmap**
- [ ] Verify OnboardingForm correctly posts to `/roadmap` endpoint
- [ ] Verify roadmap data flows into Pinia store
- [ ] Verify navigation works: Home → Questionnaire → RoadmapView

**3. Verify Task Detail Flow**
- [ ] Task card click → TaskDetailView with correct task data
- [ ] Sources display correctly (authority, title, URL)
- [ ] Confidence level displays clearly
- [ ] Deadlines/timing information is clear

**4. Add Contextual Q&A**
- [ ] TaskDetailView should show "Ask NordicBridge about this" button
- [ ] Q&A request should include:
  - User profile context
  - Current task ID
  - Current phase
  - Task title/description
- [ ] Update `/ask` endpoint to accept task/phase context
- [ ] Backend passes context to Claude prompts

**5. Add Answer Feedback**
- [ ] Add 👍 👎 buttons to QA responses
- [ ] Ensure feedback posts to `/feedback` endpoint
- [ ] Verify feedback saves to `qa_history.json`

**6. Test Graceful Degradation**
- [ ] Simulate Claude API unavailable
- [ ] Verify mock/fallback data loads
- [ ] Verify UI shows graceful message

---

### P1 — Hackathon Polish

**7. Phase Visual Design**
- [ ] Add phase color emoji indicators: 🔴 🟠 🟢 🔵
- [ ] Style phase selector with color backgrounds
- [ ] Add per-phase progress bars

**8. Improve Admin Dashboard**
- [ ] Show knowledge gaps by topic/category
- [ ] Highlight low-confidence answers
- [ ] Show frequently asked questions
- [ ] Show negative feedback trends

**9. Enhanced Task Detail**
- [ ] Better "Why" section (relevance explanation)
- [ ] "What", "Why", "When", "How" structure more prominent
- [ ] Link to authority/source prominently

---

## Files That Need Changes

### Backend
- `backend/app/data/mock_tasks.json` — **Add settling_in phase tasks**
- `backend/app/services/roadmap_generator.py` — **Add settling_in phase handling**
- `backend/app/main.py` — **Update /ask endpoint to accept context**
- `backend/app/services/qa_service.py` — **Enhance Claude prompts with context**

### Frontend
- `frontend/src/views/RoadmapView.vue` — **Add phase colors, per-phase progress**
- `frontend/src/views/TaskDetailView.vue` — **Add contextual Q&A button**
- `frontend/src/components/TaskCard.vue` — **Add phase color indicators**
- `frontend/src/services/api.ts` — **Update /ask request to include context**
- `frontend/src/views/AdminView.vue` — **Enhance knowledge gap display**

### Tests
- `backend/tests/test_roadmap.py` — **Test settling_in phase**
- `e2e/tests/roadmap.spec.ts` — **Test all 4 phases**

---

## Success Criteria Checklist

- [ ] User completes 5-question profile
- [ ] Receives personalized roadmap with 4 phases
- [ ] Can view tasks in each phase
- [ ] Can click task → see detail with What/Why/When/How/Sources/Confidence
- [ ] Can ask contextual question about current task
- [ ] Receives grounded answer with sources
- [ ] Can provide feedback (👍👎)
- [ ] Feedback appears in admin/learning system
- [ ] Mobile UI is responsive and usable
- [ ] Graceful degradation works when API is down
- [ ] E2E tests pass for core journeys

