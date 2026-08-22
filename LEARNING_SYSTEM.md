# NordicBridge AI Learning from Interaction System

## Overview

The system now learns from user interactions and improves answer quality over time. This is the **core differentiator** from asking Claude directly—the app gets smarter as it processes more questions.

## How It Works

### 1. **Question → Answer → Feedback Loop**

```
User asks a question
    ↓
System searches mock_tasks + applies learned boosts
    ↓
Claude AI generates answer
    ↓
Answer stored with confidence level
    ↓
User rates helpful (👍/👎)
    ↓
Admin scores quality (1-5)
    ↓
IF score ≥ 3: Learning System Creates Boost
```

### 2. **Learning Boosts**

A **boost** is a learned pattern that says: "When users ask questions with keywords X, Y, Z → prioritize these tasks when answering."

**Example Boost:**
```json
{
  "id": "boost_001",
  "pattern_keywords": ["driving", "license", "exchange", "indian"],
  "pattern_description": "Questions about exchanging Indian driving licenses",
  "boosted_task_ids": ["traficom_french_transport"],
  "weight_multiplier": 1.8,
  "confidence": 0.92,
  "admin_approved": true
}
```

When someone asks "How do I exchange my Indian driving license?", the system:
1. Matches the keywords against all boosts
2. Finds the driving license boost
3. **Multiplies the score** of Traficom tasks by 1.8x
4. Returns higher-quality answers focused on driving license tasks

## API Endpoints

### For Users
- `POST /ask` — Ask a question (uses learned boosts automatically)
- `POST /feedback` — Rate if answer was helpful

### For Admins
- `POST /admin/score` — Score answer quality (1-5 scale)
- `GET /admin/qa-list` — View all Q&A pairs
- `GET /admin/stats` — View Q&A statistics

### For Learning System
- `POST /learning/process-qa` — Record learning event for scored Q&A
- `POST /learning/analyze` — Use Claude to analyze Q&A and auto-generate boost
- `GET /learning/stats` — View learning progress

## File Structure

```
backend/app/data/
├── mock_tasks.json           # Official Finnish relocation knowledge base
├── qa_history.json           # All user questions and answers
├── learning_boosts.json      # Learned patterns from high-quality answers
└── learning_events.json      # Audit log of learning decisions
```

## Step-by-Step Usage

### 1. Ask a Question
```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "How do I exchange my Indian driving license?"}'
```

**Response:** QA with ID, answer, sources, and confidence

### 2. Rate the Answer
```bash
curl -X POST http://localhost:8000/feedback \
  -H "Content-Type: application/json" \
  -d '{"qa_id": "qa_abc123", "helpful": true}'
```

### 3. Admin Scores Quality
```bash
curl -X POST http://localhost:8000/admin/score \
  -H "Content-Type: application/json" \
  -d '{"qa_id": "qa_abc123", "quality_score": 5, "notes": "Excellent answer"}'
```

### 4. Trigger Learning (Requires Real API Key)
```bash
curl -X POST http://localhost:8000/learning/analyze \
  -H "Content-Type: application/json" \
  -d '{"qa_id": "qa_abc123"}'
```

This calls Claude to:
- Analyze the question and answer
- Detect key patterns and keywords
- Generate a boost record
- Save the boost to `learning_boosts.json`

### 5. Check Learning Progress
```bash
curl http://localhost:8000/learning/stats
```

**Response:**
```json
{
  "total_boosts": 5,
  "approved_boosts": 3,
  "total_learning_events": 12,
  "qa_pairs_that_triggered_learning": 8,
  "most_used_boosts": [...]
}
```

## Key Features

### ✅ Admin-Approved Learning Only
- Only Q&A pairs with `admin_score >= 3` trigger learning
- Low-quality answers don't poison the system
- Boosts start `admin_approved: false` until manually approved

### ✅ Claude-Powered Analysis
- When you run `/learning/analyze`, Claude reads the Q&A
- Claude identifies keywords and patterns
- Claude suggests confidence levels
- Boosts are created automatically

### ✅ Graceful Degradation
- If Claude API unavailable → system works with existing boosts
- If no boosts exist → system falls back to keyword search
- If no matches → returns helpful generic message

### ✅ Audit Trail
- Every learning event is logged in `learning_events.json`
- Track which Q&A pairs triggered learning
- See when boosts were created and used

## Configuration

### Enable Claude Analysis
Update `.env`:
```
ANTHROPIC_API_KEY=sk-ant-v7-YOUR_REAL_KEY_HERE
```

Then the `/learning/analyze` endpoint will use Claude to generate boosts automatically.

### Adjust Boost Settings
Edit `learning_service.py`:
- `weight_multiplier`: How much to boost task scores (default 1.8x)
- `confidence`: How confident the system is in the pattern (0-1)
- Minimum threshold for learning: `admin_score >= 3`

## Next Steps (Post-MVP)

1. **Admin Dashboard Enhancement**
   - Visualize learned patterns
   - Approve/reject auto-generated boosts
   - Track boost effectiveness
   - Export learning insights

2. **Fine-Tuning**
   - Collect 50+ high-scoring Q&A pairs
   - Fine-tune Claude model on relocation domain
   - Compare fine-tuned vs. generic model

3. **Database Migration**
   - Move from JSON to SQLite/Postgres
   - Support pagination for large Q&A histories
   - Enable querying by pattern or keyword

4. **Multilingual Support**
   - Learn patterns across typos ("licence" vs "license")
   - Support questions in multiple languages
   - Cross-language pattern matching

## Testing the System

### Test Case 1: Simple Boost
```bash
# 1. Ask a question
curl -X POST http://localhost:8000/ask -d '{"question": "driving license"}'

# 2. Get the QA ID from response (e.g., qa_xyz)

# 3. Score it highly
curl -X POST http://localhost:8000/admin/score \
  -d '{"qa_id": "qa_xyz", "quality_score": 5}'

# 4. Check learning stats increased
curl http://localhost:8000/learning/stats
```

### Test Case 2: Boost Matching
```bash
# System should use boosts when answering similar questions
curl -X POST http://localhost:8000/ask \
  -d '{"question": "How do I get a Finnish driving permit from India?"}'
# ← Should match the "driving license" boost
```

### Test Case 3: Claude Analysis (requires API key)
```bash
# After scoring a Q&A:
curl -X POST http://localhost:8000/learning/analyze \
  -d '{"qa_id": "qa_xyz"}'

# Check that learning_boosts.json grew
cat backend/app/data/learning_boosts.json | jq '.[] | .id'
```

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend (Vue 3)                     │
│  ├─ ChatView (Normal Users)                                 │
│  └─ AdminView (Admins + Learning Dashboard)                 │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP
┌────────────────────────▼────────────────────────────────────┐
│                    FastAPI Backend                           │
│  ├─ /ask → asks question                                     │
│  ├─ /feedback → user rates answer                           │
│  ├─ /admin/score → admin scores quality                     │
│  ├─ /learning/process-qa → record learning event            │
│  └─ /learning/analyze → Claude generates boost              │
└────────────────────────┬────────────────────────────────────┘
                         │
        ┌────────────────┼────────────────┐
        ↓                ↓                ↓
   mock_tasks.json  qa_history.json  learning_boosts.json
                                     (+ learning_events.json)
        │                │                │
        └────────────────┼────────────────┘
                         │
              ┌──────────▼──────────┐
              │  Learning System    │
              │  (learning_service)  │
              │  ✓ Match patterns   │
              │  ✓ Apply boosts     │
              │  ✓ Call Claude      │
              └────────────────────┘
```

## Troubleshooting

### Q: Boosts aren't being applied to my answers
**A:** Check that:
1. Boosts exist in `learning_boosts.json`
2. `admin_approved: true` is set
3. Question keywords match boost's `pattern_keywords`

### Q: Claude analysis keeps failing
**A:** Check:
1. `ANTHROPIC_API_KEY` is set correctly in `.env`
2. API key hasn't expired
3. You have API credits available
4. Backend reloaded after .env change

### Q: I want to create boosts manually
**A:** Edit `backend/app/data/learning_boosts.json` directly:
```json
[
  {
    "id": "boost_custom_1",
    "pattern_keywords": ["your", "keywords", "here"],
    "pattern_description": "Your description",
    "boosted_task_ids": ["task_id_from_mock_tasks"],
    "weight_multiplier": 1.5,
    "confidence": 0.85,
    "admin_approved": true,
    "created_timestamp": "2026-08-22T...",
    "usage_count": 0
  }
]
```

## Success Metrics

Track learning effectiveness:
- **Boost adoption**: How many times each boost is used
- **Answer quality**: Admin scores trending upward
- **User satisfaction**: User "helpful" feedback improving
- **Pattern coverage**: Boosts covering more question types

---

**The learning system is now live! Every high-quality answer makes the system smarter for future users.** 🚀
