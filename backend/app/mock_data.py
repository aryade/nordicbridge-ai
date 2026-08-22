"""Mock user profiles for hackathon demo."""

from datetime import datetime, timedelta
from app.models import UserProfile


# Demo User 1: Graduate student relocating to Helsinki
MOCK_USER_1 = UserProfile(
    nationality="Indian",
    purpose="study",
    destination="Helsinki",
    arrival_date=datetime.now() + timedelta(days=45),  # ~6 weeks away
    timeline_months=1,
    family_status="solo",
    residence_permit_status="applied",
    language_level="beginner",
    has_driving_licence=False
)

# Demo User 2: Tech professional relocating to Espoo
MOCK_USER_2 = UserProfile(
    nationality="Indian",
    purpose="work",
    destination="Espoo",
    arrival_date=datetime.now() + timedelta(days=90),  # ~3 months away
    timeline_months=3,
    family_status="spouse",
    residence_permit_status="approved",
    language_level="intermediate",
    has_driving_licence=True
)


MOCK_USERS = {
    "student": MOCK_USER_1,
    "professional": MOCK_USER_2
}


def get_mock_user(user_type: str = "student") -> UserProfile:
    """Get a mock user by type. Options: 'student' or 'professional'."""
    return MOCK_USERS.get(user_type, MOCK_USER_1)
