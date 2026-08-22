import json
import uuid
from datetime import datetime
from pathlib import Path
from typing import Optional
import os
from difflib import SequenceMatcher

try:
    from anthropic import Anthropic
    HAS_CLAUDE = True
except ImportError:
    HAS_CLAUDE = False

from app.config import get_settings

QA_HISTORY_PATH = Path(__file__).parent.parent / "data" / "qa_history.json"

# Initialize Claude client using environment variable
client = None
if HAS_CLAUDE:
    try:
        settings = get_settings()
        # Set environment variable so SDK can load it
        os.environ['ANTHROPIC_API_KEY'] = settings.anthropic_api_key
        # Let SDK load from environment
        client = Anthropic()
    except Exception as e:
        print(f"Failed to initialize Claude: {e}")




def load_qa_history() -> list[dict]:
    """Load Q&A history from JSON file (this IS the knowledge base)."""
    if not QA_HISTORY_PATH.exists():
        return []
    with open(QA_HISTORY_PATH) as f:
        return json.load(f)


def save_qa_history(qa_history: list[dict]):
    """Save Q&A history to JSON file."""
    with open(QA_HISTORY_PATH, "w") as f:
        json.dump(qa_history, f, indent=2, default=str)


def find_similar_cached_answer(question: str, qa_history: list[dict], similarity_threshold: float = 0.7) -> Optional[dict]:
    """Search qa_history for similar high-scoring answers (cached knowledge base)."""
    if not qa_history:
        return None

    best_match = None
    best_score = similarity_threshold

    for qa in qa_history:
        # Only consider admin-approved answers (score >= 4)
        if (qa.get("admin_score") or 0) < 4:
            continue

        existing_q = qa.get("question", "").lower()
        new_q = question.lower()

        # Simple text similarity using SequenceMatcher
        similarity = SequenceMatcher(None, existing_q, new_q).ratio()

        if similarity > best_score:
            best_score = similarity
            best_match = qa

    return best_match


def generate_claude_answer(question: str, task_context: str = None, phase_context: str = None, user_profile: dict = None) -> tuple[str, list[dict], float]:
    """Generate answer using Claude AI with optional task/phase context."""
    if not client:
        return "I'm unable to generate an answer at this time. Please try again later.", [], 0.5

    # Build context string if provided
    context_info = ""
    if task_context or phase_context or user_profile:
        context_info = "\nContext from your journey:\n"
        if task_context:
            context_info += f"- Current task: {task_context}\n"
        if phase_context:
            phase_label = {"before_arrival": "Before Arrival", "first_week": "First Week", "first_month": "First Month", "settling_in": "Settling In"}.get(phase_context, phase_context)
            context_info += f"- Current phase: {phase_label}\n"
        if user_profile:
            if user_profile.get("purpose"):
                context_info += f"- Purpose: {user_profile['purpose']}\n"
            if user_profile.get("destination"):
                context_info += f"- Destination: {user_profile['destination']}\n"

    prompt = f"""You are a helpful relocation assistant for Indian professionals moving to Finland.
Answer this question clearly and concisely based on official Finnish government information.{context_info}

Question: {question}

Instructions:
1. Provide a clear, direct answer (2-3 sentences maximum)
2. **IMPORTANT: Include direct links to relevant official websites** in this format:
   - [Authority Name](full_url) - e.g., [Migri](https://migri.fi/en)
   - Use only official government domain URLs (.fi domains)
   - Common links: Migri (migri.fi), DVV (dvv.fi), Vero (vero.fi), Kela (kela.fi), Traficom (traficom.fi)
3. Be specific and practical
4. If you don't have reliable information, acknowledge it and suggest they verify with official sources

Provide only the answer text with embedded links, nothing else."""

    try:
        message = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=300,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        answer = message.content[0].text
        confidence = 0.85
        sources = []
        return answer, sources, confidence
    except Exception as e:
        print(f"Claude API error: {e}")
        return f"Unable to generate answer: {str(e)}", [], 0.5


def create_qa_pair(question: str, answer: str, sources: list = None, confidence: float = 0.85, task_id: str = None, phase: str = None) -> dict:
    """Create and store a new Q&A pair with optional task/phase context."""
    qa_id = f"qa_{uuid.uuid4().hex[:8]}"

    qa_pair = {
        "id": qa_id,
        "question": question,
        "answer": answer,
        "sources": sources or [],
        "confidence": confidence,
        "timestamp": datetime.utcnow().isoformat(),
        "user_feedback": None,
        "admin_score": None,
        "admin_notes": "",
        "task_id": task_id,
        "phase": phase
    }

    qa_history = load_qa_history()
    qa_history.append(qa_pair)
    save_qa_history(qa_history)

    return qa_pair


def update_feedback(qa_id: str, helpful: bool) -> bool:
    """Update user feedback for a Q&A pair."""
    qa_history = load_qa_history()
    for qa in qa_history:
        if qa["id"] == qa_id:
            qa["user_feedback"] = helpful
            save_qa_history(qa_history)
            return True
    return False


def update_admin_score(qa_id: str, quality_score: int, notes: str = "") -> bool:
    """Update admin score for a Q&A pair (now part of knowledge base)."""
    qa_history = load_qa_history()
    for qa in qa_history:
        if qa["id"] == qa_id:
            qa["admin_score"] = quality_score
            qa["admin_notes"] = notes
            save_qa_history(qa_history)
            return True
    return False


def get_qa_stats() -> dict:
    """Calculate statistics from Q&A history."""
    qa_history = load_qa_history()

    if not qa_history:
        return {
            "total_questions": 0,
            "avg_score": 0,
            "most_asked": [],
            "success_rate": 0,
            "avg_confidence": 0,
            "cached_answers": 0
        }

    total = len(qa_history)
    scores = [qa["admin_score"] for qa in qa_history if qa["admin_score"] is not None]
    avg_score = sum(scores) / len(scores) if scores else 0

    helpful_count = sum(1 for qa in qa_history if qa["user_feedback"] is True)
    success_rate = (helpful_count / total * 100) if total > 0 else 0

    avg_confidence = sum(qa.get("confidence", 0) for qa in qa_history) / total if total > 0 else 0

    cached_count = sum(1 for qa in qa_history if qa.get("admin_score", 0) >= 4)

    question_counts = {}
    for qa in qa_history:
        q = qa["question"]
        question_counts[q] = question_counts.get(q, 0) + 1

    most_asked = sorted(question_counts.items(), key=lambda x: x[1], reverse=True)[:5]
    most_asked = [{"question": q, "count": c} for q, c in most_asked]

    return {
        "total_questions": total,
        "avg_score": round(avg_score, 2),
        "most_asked": most_asked,
        "success_rate": round(success_rate, 1),
        "avg_confidence": round(avg_confidence, 2),
        "cached_answers": cached_count
    }
