# Enable Claude AI for Real Answers

**Current Status:** System running with fallback (enhanced search + knowledge base)

## What's Different

### Without Claude (Current)
- Uses smart keyword search
- Combines knowledge base excerpts
- Good for structured data
- Instant response (no API latency)

### With Claude AI (Recommended)
- Claude understands context and intent
- Generates natural, conversational answers
- Better handling of complex questions
- Backed by official sources from knowledge base
- Higher confidence scores

---

## Enable Claude AI (2 steps)

### Step 1: Add Your Claude API Key

Edit `/Users/aryadevi/programs/ai_hackathon/backend/.env`:

```ini
ANTHROPIC_API_KEY=sk-ant-YOUR_API_KEY_HERE
```

Get your key from: https://console.anthropic.com/

### Step 2: Restart Backend

```bash
cd /Users/aryadevi/programs/ai_hackathon/backend
pkill -f uvicorn
source venv/bin/activate
python3 -m uvicorn app.main:app --reload --port 8000 &
```

Verify it started:
```bash
curl http://localhost:8000/health
```

---

## What Happens With Claude Enabled

**Before:** "Exchange your Indian driving licence for Finnish one. Must start within 12 months of residence"

**After (Claude):** 
> "To exchange your Indian driving licence to a Finnish one, you must start the process within 12 months of establishing residence in Finland. Contact Traficom's local office or an approved driving school to begin the exchange—they'll guide you through document requirements and any necessary tests."

---

## Architecture

```
User Question
  ↓
Smart Search (keyword → task type matching)
  ↓
Retrieve Top-3 Relevant Tasks
  ↓
Claude AI (if enabled)
  ├─ Read task descriptions + official sources
  ├─ Generate natural answer
  └─ Return with high confidence (0.9)
  ↓
  OR (Fallback if no API key)
  ├─ Combine task excerpts
  └─ Return with moderate confidence (0.7)
  ↓
User sees answer + official source links
  ↓
Admin scores quality → improves future answers
```

---

## Admin Dashboard Stats

- **Total Questions:** Tracks all Q&A activity
- **Avg Quality Score:** Measures answer quality (1-5)
- **Success Rate:** % of answers marked helpful by users
- **Top Questions:** Shows what users ask most
- **Avg Confidence:** System confidence in answers

---

## Test It Out

```bash
# With Claude (after API key added)
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Where can I dispose of furniture?"}'

# Response includes Claude-enhanced answer + official sources
```

---

## Why This Hybrid Approach?

1. **Accuracy** - Claude understands questions, doesn't just match keywords
2. **Official Sources** - Every answer backed by government/official websites
3. **Transparency** - Users see where information comes from
4. **Fallback** - Works even without API (uses knowledge base)
5. **Measurable** - Admin scoring tracks what works
6. **Learning** - System improves based on feedback

---

**Status:** Ready for hackathon demo. Add your Claude API key for best results!
