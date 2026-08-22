from datetime import datetime, timedelta
import pytest
from app.models import UserProfile


def test_work_profile_roadmap(client):
    profile = UserProfile(
        nationality="Indian",
        purpose="work",
        destination="Espoo",
        arrival_date=datetime.now() + timedelta(days=90),
        timeline_months=3,
        family_status="solo",
        residence_permit_status="applied",
        language_level="beginner",
        has_driving_licence=False,
    )

    response = client.post("/roadmap", json=profile.model_dump(mode='json'))
    assert response.status_code == 200
    data = response.json()

    assert data["id"]
    assert data["profile"]["purpose"] == "work"
    assert len(data["tasks"]) > 0
    assert any(t["category"] == "residence_permit" for t in data["tasks"])
    assert any(t["category"] == "employment" for t in data["tasks"])


def test_student_profile_roadmap(client):
    profile = UserProfile(
        nationality="Indian",
        purpose="study",
        destination="Helsinki",
        arrival_date=datetime.now() + timedelta(days=120),
        timeline_months=4,
        family_status="solo",
        residence_permit_status="approved",
        language_level="intermediate",
        has_driving_licence=False,
    )

    response = client.post("/roadmap", json=profile.model_dump(mode='json'))
    assert response.status_code == 200
    data = response.json()

    assert any(t["category"] == "housing" for t in data["tasks"])
    assert any(t["category"] == "registration" for t in data["tasks"])


def test_family_profile_roadmap(client):
    profile = UserProfile(
        nationality="Indian",
        purpose="work",
        destination="Espoo",
        arrival_date=datetime.now() + timedelta(days=60),
        timeline_months=2,
        family_status="family",
        residence_permit_status="applied",
        language_level="none",
        has_driving_licence=True,
    )

    response = client.post("/roadmap", json=profile.model_dump(mode='json'))
    assert response.status_code == 200
    data = response.json()

    assert any(t["category"] == "family" for t in data["tasks"])
    assert any(t["category"] == "driving_licence" for t in data["tasks"])


def test_driving_licence_task_generation(client):
    profile_with_licence = UserProfile(
        nationality="Indian",
        purpose="work",
        destination="Espoo",
        arrival_date=datetime.now() + timedelta(days=90),
        timeline_months=3,
        family_status="solo",
        residence_permit_status="applied",
        language_level="beginner",
        has_driving_licence=True,
    )

    response = client.post("/roadmap", json=profile_with_licence.model_dump(mode='json'))
    assert response.status_code == 200
    data = response.json()
    assert any(t["category"] == "driving_licence" for t in data["tasks"])

    profile_without_licence = UserProfile(
        nationality="Indian",
        purpose="work",
        destination="Espoo",
        arrival_date=datetime.now() + timedelta(days=90),
        timeline_months=3,
        family_status="solo",
        residence_permit_status="applied",
        language_level="beginner",
        has_driving_licence=False,
    )

    response = client.post("/roadmap", json=profile_without_licence.model_dump(mode='json'))
    assert response.status_code == 200
    data = response.json()
    assert not any(t["category"] == "driving_licence" for t in data["tasks"])


def test_exempted_residence_permit(client):
    profile = UserProfile(
        nationality="Indian",
        purpose="work",
        destination="Espoo",
        arrival_date=datetime.now() + timedelta(days=90),
        timeline_months=3,
        family_status="solo",
        residence_permit_status="exempt",
        language_level="beginner",
        has_driving_licence=False,
    )

    response = client.post("/roadmap", json=profile.model_dump(mode='json'))
    assert response.status_code == 200
    data = response.json()
    # Should not have residence permit tasks
    assert not any(
        t["category"] == "residence_permit" for t in data["tasks"]
    )


def test_roadmap_has_required_fields(client):
    profile = UserProfile(
        nationality="Indian",
        purpose="work",
        destination="Espoo",
        arrival_date=datetime.now() + timedelta(days=90),
        timeline_months=3,
        family_status="solo",
        residence_permit_status="applied",
        language_level="beginner",
        has_driving_licence=False,
    )

    response = client.post("/roadmap", json=profile.model_dump(mode='json'))
    assert response.status_code == 200
    data = response.json()

    # Check roadmap structure
    assert "id" in data
    assert "profile" in data
    assert "tasks" in data
    assert "generated_at" in data
    assert "confidence" in data

    # Check task structure
    if data["tasks"]:
        task = data["tasks"][0]
        assert "id" in task
        assert "title" in task
        assert "description" in task
        assert "source" in task
        assert "official_requirement" in task
        assert "confidence" in task
        assert "category" in task
