from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class UserProfile(BaseModel):
    nationality: str = Field(..., description="User's nationality")
    purpose: str = Field(..., description="work, study, or research")
    destination: str = Field(..., description="Finnish city (e.g., Espoo)")
    arrival_date: datetime = Field(..., description="Expected arrival date")
    timeline_months: int = Field(..., ge=0, le=12, description="Months until move")
    family_status: str = Field(..., description="solo, spouse, family")
    residence_permit_status: str = Field(..., description="applied, approved, not_applied, exempt")
    language_level: str = Field(..., description="none, beginner, intermediate")
    has_driving_licence: bool = Field(default=False, description="Has foreign driving licence")


class Source(BaseModel):
    authority: str = Field(..., description="Official authority name (Migri, DVV, etc.)")
    title: str = Field(..., description="Source document title")
    url: str = Field(..., description="Official URL")


class Task(BaseModel):
    id: str
    title: str
    description: str
    official_requirement: bool = True
    source: Source
    practical_steps: list[str] = []
    deadlines: list[str] = []
    confidence: float = Field(..., ge=0.0, le=1.0)
    tips: list[str] = []
    category: str = Field(..., description="residence_permit, tax, housing, transport, etc.")
    requires_verification: bool = False


class Phase(BaseModel):
    name: str = Field(..., description="Phase name: before_arrival, first_week, first_month")
    tasks: list[Task] = []


class Roadmap(BaseModel):
    id: str
    profile: UserProfile
    phases: list[Phase] = []
    generated_at: datetime
    confidence: float = Field(..., ge=0.0, le=1.0)


class HealthResponse(BaseModel):
    status: str
    version: str
    message: str


class QAResponse(BaseModel):
    id: str
    question: str
    answer: str
    sources: list[Source] = []
    confidence: float = Field(..., ge=0.0, le=1.0)
    timestamp: datetime


class QAPair(BaseModel):
    id: str
    question: str
    answer: str
    sources: list[Source] = []
    confidence: float = Field(..., ge=0.0, le=1.0)
    timestamp: datetime
    user_feedback: Optional[bool] = None
    admin_score: Optional[int] = None
    admin_notes: str = ""


class QAListResponse(BaseModel):
    qa_pairs: list[QAPair] = []


class StatsResponse(BaseModel):
    total_questions: int
    avg_score: float
    most_asked: list[dict] = []
    success_rate: float
    avg_confidence: float
