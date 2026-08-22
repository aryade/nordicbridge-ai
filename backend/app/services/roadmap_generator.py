import json
import uuid
from datetime import datetime
from pathlib import Path
from app.models import UserProfile, Roadmap, Task, Source, Phase


def load_mock_tasks() -> list[dict]:
    json_file = Path(__file__).parent.parent / "data" / "mock_tasks.json"
    with open(json_file) as f:
        return json.load(f)


def generate_roadmap(profile: UserProfile) -> Roadmap:
    all_tasks = load_mock_tasks()

    phases_data = {
        "before_arrival": [],
        "first_week": [],
        "first_month": [],
        "settling_in": []
    }

    for task_data in all_tasks:
        phase = task_data.get("phase", "before_arrival")
        if phase not in phases_data:
            continue

        if should_include_task(task_data, profile):
            task = Task(
                id=task_data["id"],
                title=task_data["title"],
                description=task_data["description"],
                official_requirement=task_data.get("requires_verification", True),
                source=Source(
                    authority=task_data["authority"],
                    title=task_data["title"],
                    url=task_data["source_url"],
                ),
                practical_steps=[task_data["description"]],
                deadlines=[task_data["suggested_timing"]],
                confidence=0.95,
                tips=[],
                category=task_data["task_type"],
                requires_verification=task_data.get("requires_verification", False),
            )
            phases_data[phase].append(task)

    phases = []
    for phase_name, tasks in phases_data.items():
        if tasks:
            phases.append(Phase(name=phase_name, tasks=tasks))

    roadmap = Roadmap(
        id=str(uuid.uuid4()),
        profile=profile,
        phases=phases,
        generated_at=datetime.now(),
        confidence=0.9,
    )
    return roadmap


def should_include_task(task_data: dict, profile: UserProfile) -> bool:
    task_type = task_data["task_type"]

    if task_type == "residence_permit":
        if profile.residence_permit_status == "exempt":
            return False
        if profile.purpose in ["study", "work", "research"]:
            return True

    if task_type == "driving_licence":
        return profile.has_driving_licence

    if task_type == "family":
        return profile.family_status != "solo"

    if task_type == "employment":
        return profile.purpose == "work"

    if task_type in ["study", "registration"] and profile.purpose == "study":
        return True

    if task_type == "research" and profile.purpose == "research":
        return True

    if task_type in ["housing", "healthcare", "tax", "transport", "language", "culture", "finance", "registration"]:
        return True

    return True
