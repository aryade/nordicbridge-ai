import json
import uuid
from datetime import datetime
from pathlib import Path
from typing import Optional
import os

try:
    from anthropic import Anthropic
    HAS_CLAUDE = True
except ImportError:
    HAS_CLAUDE = False

from app.config import get_settings

LEARNING_EVENTS_PATH = Path(__file__).parent.parent / "data" / "learning_events.json"
QA_HISTORY_PATH = Path(__file__).parent.parent / "data" / "qa_history.json"

# Initialize Claude client using environment variable
claude_client = None
if HAS_CLAUDE:
    try:
        settings = get_settings()
        # Set environment variable so SDK can load it
        os.environ['ANTHROPIC_API_KEY'] = settings.anthropic_api_key
        # Let SDK load from environment
        claude_client = Anthropic()
    except Exception as e:
        print(f"Failed to initialize Claude for learning: {e}")




def load_learning_events() -> list[dict]:
    """Load learning events from JSON file."""
    if not LEARNING_EVENTS_PATH.exists():
        return []
    with open(LEARNING_EVENTS_PATH) as f:
        return json.load(f)


def save_learning_events(events: list[dict]):
    """Save learning events to JSON file."""
    with open(LEARNING_EVENTS_PATH, "w") as f:
        json.dump(events, f, indent=2, default=str)


def load_qa_history() -> list[dict]:
    """Load Q&A history (the dynamic knowledge base)."""
    if not QA_HISTORY_PATH.exists():
        return []
    with open(QA_HISTORY_PATH) as f:
        return json.load(f)


def save_learning_event(qa_id: str, admin_score: int):
    """Record when a Q&A pair is approved and joins the knowledge base."""
    event_id = f"event_{uuid.uuid4().hex[:8]}"

    event = {
        "id": event_id,
        "qa_id": qa_id,
        "admin_score": admin_score,
        "timestamp": datetime.utcnow().isoformat(),
        "joined_knowledge_base": admin_score >= 4
    }

    events = load_learning_events()
    events.append(event)
    save_learning_events(events)

    return event


def get_learning_stats() -> dict:
    """Get learning system statistics."""
    qa_history = load_qa_history()
    events = load_learning_events()

    cached_answers = [qa for qa in qa_history if (qa.get("admin_score") or 0) >= 4]
    unapproved = [qa for qa in qa_history if qa.get("admin_score") is None]

    question_counts = {}
    for qa in qa_history:
        q = qa["question"]
        question_counts[q] = question_counts.get(q, 0) + 1

    most_asked = sorted(question_counts.items(), key=lambda x: x[1], reverse=True)[:10]

    high_confidence = [qa for qa in cached_answers if qa.get("confidence", 0) >= 0.9]

    return {
        "total_qa_pairs": len(qa_history),
        "knowledge_base_size": len(cached_answers),
        "approval_rate": round(len(cached_answers) / len(qa_history) * 100, 1) if qa_history else 0,
        "pending_approval": len(unapproved),
        "most_asked_questions": [{"question": q, "count": c} for q, c in most_asked],
        "high_confidence_answers": len(high_confidence),
        "total_learning_events": len(events)
    }


def get_knowledge_base_coverage() -> dict:
    """Analyze which topics are well-covered in the knowledge base."""
    qa_history = load_qa_history()

    cached_answers = [qa for qa in qa_history if qa.get("admin_score", 0) >= 4]

    # Extract common topics from cached answers
    topics = {}
    for qa in cached_answers:
        question = qa.get("question", "").lower()
        # Simple topic detection from keywords
        if any(word in question for word in ["drive", "license", "licence"]):
            topics["driving"] = topics.get("driving", 0) + 1
        if any(word in question for word in ["language", "finnish", "learn", "course"]):
            topics["language"] = topics.get("language", 0) + 1
        if any(word in question for word in ["tax", "vero", "registration"]):
            topics["tax_registration"] = topics.get("tax_registration", 0) + 1
        if any(word in question for word in ["housing", "apartment", "rent"]):
            topics["housing"] = topics.get("housing", 0) + 1
        if any(word in question for word in ["health", "doctor", "medical", "kela"]):
            topics["healthcare"] = topics.get("healthcare", 0) + 1
        if any(word in question for word in ["work", "job", "employment"]):
            topics["employment"] = topics.get("employment", 0) + 1

    return {
        "total_cached": len(cached_answers),
        "topic_coverage": topics,
        "well_covered_topics": len([t for t, count in topics.items() if count >= 3])
    }
