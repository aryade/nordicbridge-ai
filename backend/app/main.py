import logging
from datetime import datetime
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.config import get_settings, setup_logging
from app.models import HealthResponse, UserProfile, Roadmap, QAResponse, QAListResponse, StatsResponse, QAPair
from app.services.roadmap_generator import generate_roadmap
from app.services import qa_service, learning_service
from app.mock_data import get_mock_user

setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Bridge AI",
    description="Relocation companion for Indian professionals moving to Finland",
    version="0.1.0",
)

settings = get_settings()

# Configure CORS for local development - allow all localhost ports for dev
cors_origins = [settings.frontend_url]
if settings.debug:
    cors_origins.extend([
        "http://localhost:3000",
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:5175",
        "http://localhost:5176",
        "http://localhost:5177",
        "http://localhost:5178",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
        "http://127.0.0.1:5175",
        "http://127.0.0.1:5176",
        "http://127.0.0.1:5177",
        "http://127.0.0.1:5178",
    ])

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QuestionInput(BaseModel):
    question: str
    task_id: Optional[str] = None
    phase: Optional[str] = None
    user_profile: Optional[dict] = None


class FeedbackInput(BaseModel):
    qa_id: str
    helpful: bool


class AdminScoreInput(BaseModel):
    qa_id: str
    quality_score: int
    notes: str = ""


class LearningInput(BaseModel):
    qa_id: str



@app.on_event("startup")
async def startup_event():
    logger.info("IndoFinn AI backend starting...")
    logger.info(f"CORS enabled for: {settings.frontend_url}")


@app.get("/")
async def root():
    return {
        "app": "IndoFinn AI",
        "version": "0.1.0",
        "message": "Welcome! Start with /health or /docs for API documentation.",
    }


@app.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(
        status="healthy",
        version="0.1.0",
        message="Backend is running. Ready to assist with your relocation journey!",
    )


@app.get("/demo/user/{user_type}", response_model=UserProfile)
async def get_demo_user(user_type: str = "student"):
    """Get a mock user profile for demo purposes. Options: 'student' or 'professional'."""
    user = get_mock_user(user_type)
    logger.info(f"Demo user requested: {user_type}")
    return user


@app.get("/demo/users")
async def list_demo_users():
    """List all available demo users for hackathon presentation."""
    return {
        "demo_users": {
            "student": {
                "description": "Graduate student, solo, arriving in ~6 weeks to Helsinki, studying",
                "language_level": "beginner",
                "residence_permit": "applied",
                "family_status": "solo"
            },
            "professional": {
                "description": "Tech professional with spouse, arriving in ~3 months to Espoo, work permit approved",
                "language_level": "intermediate",
                "residence_permit": "approved",
                "family_status": "spouse"
            }
        }
    }


@app.post("/roadmap", response_model=Roadmap)
async def create_roadmap(profile: UserProfile):
    logger.info(f"Generating roadmap for {profile.purpose} professional from {profile.nationality}")
    roadmap = generate_roadmap(profile)
    return roadmap


@app.post("/ask", response_model=QAResponse)
async def ask_question(input_data: QuestionInput):
    """Answer a question using Claude AI, with caching from qa_history knowledge base."""
    logger.info(f"Question asked: {input_data.question}")
    if input_data.task_id:
        logger.info(f"  Context: task={input_data.task_id}, phase={input_data.phase}")

    qa_history = qa_service.load_qa_history()

    # Step 1: Check if similar high-quality answer exists in qa_history (cached knowledge base)
    cached_answer = qa_service.find_similar_cached_answer(input_data.question, qa_history, similarity_threshold=0.7)
    if cached_answer:
        logger.info(f"Using cached answer from QA {cached_answer.get('id')}")
        return QAResponse(
            id=cached_answer["id"],
            question=cached_answer["question"],
            answer=cached_answer["answer"],
            sources=[{"authority": s.get("authority", ""), "title": s.get("title", ""), "url": s.get("url", "")}
                     for s in cached_answer.get("sources", [])],
            confidence=cached_answer["confidence"],
            timestamp=cached_answer["timestamp"]
        )

    # Step 2: Generate new answer using Claude AI with context
    logger.info("No cached answer found, generating with Claude AI")
    answer_text, sources, confidence = qa_service.generate_claude_answer(
        input_data.question,
        task_context=input_data.task_id,
        phase_context=input_data.phase,
        user_profile=input_data.user_profile
    )

    # Step 3: Store in qa_history (becomes part of knowledge base once admin approves)
    qa_pair = qa_service.create_qa_pair(
        question=input_data.question,
        answer=answer_text,
        sources=sources,
        confidence=confidence,
        task_id=input_data.task_id,
        phase=input_data.phase
    )

    return QAResponse(
        id=qa_pair["id"],
        question=qa_pair["question"],
        answer=qa_pair["answer"],
        sources=[{"authority": s.get("authority", ""), "title": s.get("title", ""), "url": s.get("url", "")}
                 for s in qa_pair.get("sources", [])],
        confidence=qa_pair["confidence"],
        timestamp=qa_pair["timestamp"]
    )


@app.post("/feedback")
async def submit_feedback(input_data: FeedbackInput):
    """Submit user feedback on whether answer was helpful."""
    logger.info(f"Feedback for QA {input_data.qa_id}: helpful={input_data.helpful}")
    success = qa_service.update_feedback(input_data.qa_id, input_data.helpful)

    if not success:
        raise HTTPException(status_code=404, detail="QA pair not found")

    return {"success": True, "message": "Feedback recorded"}


@app.get("/admin/qa-list", response_model=QAListResponse)
async def get_qa_list():
    """Get all Q&A pairs for admin scoring."""
    qa_history = qa_service.load_qa_history()

    qa_pairs = []
    for qa in qa_history:
        qa_pair = QAPair(
            id=qa["id"],
            question=qa["question"],
            answer=qa["answer"],
            sources=[{"authority": s["authority"], "title": s["title"], "url": s["url"]} for s in qa["sources"]],
            confidence=qa["confidence"],
            timestamp=qa["timestamp"],
            user_feedback=qa.get("user_feedback"),
            admin_score=qa.get("admin_score"),
            admin_notes=qa.get("admin_notes", "")
        )
        qa_pairs.append(qa_pair)

    return QAListResponse(qa_pairs=qa_pairs)


@app.post("/admin/score")
async def score_qa(input_data: AdminScoreInput):
    """Score a Q&A pair for quality. Score >= 4 adds it to knowledge base."""
    logger.info(f"Scoring QA {input_data.qa_id}: score={input_data.quality_score}")
    success = qa_service.update_admin_score(input_data.qa_id, input_data.quality_score, input_data.notes)

    if not success:
        raise HTTPException(status_code=404, detail="QA pair not found")

    # Record learning event (automatically joins knowledge base if score >= 4)
    learning_service.save_learning_event(
        qa_id=input_data.qa_id,
        admin_score=input_data.quality_score
    )

    knowledge_base_status = "added to knowledge base" if input_data.quality_score >= 4 else "not approved yet"

    return {
        "success": True,
        "message": f"Score recorded ({knowledge_base_status})",
        "qa_id": input_data.qa_id,
        "quality_score": input_data.quality_score,
        "joined_knowledge_base": input_data.quality_score >= 4
    }


@app.get("/admin/stats", response_model=StatsResponse)
async def get_stats():
    """Get Q&A statistics for dashboard."""
    stats = qa_service.get_qa_stats()
    return StatsResponse(**stats)


@app.get("/learning/stats")
async def get_learning_stats():
    """Get learning system statistics (knowledge base metrics)."""
    stats = learning_service.get_learning_stats()
    return {"success": True, "data": stats}


@app.get("/learning/coverage")
async def get_knowledge_base_coverage():
    """Get knowledge base coverage by topic."""
    coverage = learning_service.get_knowledge_base_coverage()
    return {"success": True, "data": coverage}

