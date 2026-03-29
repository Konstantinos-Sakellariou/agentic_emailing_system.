from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class TopicStatus(str, Enum):
    DISCUSSED = "discussed"
    UPCOMING = "upcoming"
    REJECTED = "rejected"
    BACKLOG = "backlog"

    @classmethod
    def from_value(cls, value: str) -> "TopicStatus":
        return cls(value)


@dataclass
class Recipient:
    name: str
    email: str

    def to_dict(self) -> dict[str, str]:
        return {"name": self.name, "email": self.email}


@dataclass
class SourceReference:
    title: str
    url: str
    published_on: str | None = None
    noted_on: str | None = None
    context: str = ""

    def to_dict(self) -> dict[str, object]:
        return {
            "title": self.title,
            "url": self.url,
            "published_on": self.published_on,
            "noted_on": self.noted_on,
            "context": self.context,
        }

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> "SourceReference":
        return cls(
            title=str(payload["title"]),
            url=str(payload["url"]),
            published_on=_optional_string(payload.get("published_on")),
            noted_on=_optional_string(payload.get("noted_on")),
            context=str(payload.get("context", "")),
        )


@dataclass
class TopicRecord:
    topic_id: str
    title: str
    summary: str
    rationale: str
    status: TopicStatus
    bucket: str = ""
    capability_focus: str = ""
    platforms: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    source_links: list[str] = field(default_factory=list)
    sources: list[SourceReference] = field(default_factory=list)
    discussed_on: str | None = None
    target_week: str | None = None

    def to_dict(self) -> dict[str, object]:
        return {
            "topic_id": self.topic_id,
            "title": self.title,
            "summary": self.summary,
            "rationale": self.rationale,
            "status": self.status.value,
            "bucket": self.bucket,
            "capability_focus": self.capability_focus,
            "platforms": self.platforms,
            "tags": self.tags,
            "source_links": self.source_links,
            "sources": [source.to_dict() for source in self.sources],
            "discussed_on": self.discussed_on,
            "target_week": self.target_week,
        }

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> "TopicRecord":
        return cls(
            topic_id=str(payload["topic_id"]),
            title=str(payload["title"]),
            summary=str(payload["summary"]),
            rationale=str(payload["rationale"]),
            status=TopicStatus.from_value(str(payload["status"])),
            bucket=str(payload.get("bucket", "")),
            capability_focus=str(payload.get("capability_focus", "")),
            platforms=[str(item) for item in payload.get("platforms", [])],
            tags=[str(item) for item in payload.get("tags", [])],
            source_links=[str(item) for item in payload.get("source_links", [])],
            sources=[SourceReference.from_dict(item) for item in payload.get("sources", [])],
            discussed_on=_optional_string(payload.get("discussed_on")),
            target_week=_optional_string(payload.get("target_week")),
        )


@dataclass
class ScheduledEdition:
    edition_date: str
    weekday: str
    topic_id: str
    mode: str
    bucket: str
    capability_focus: str
    why_it_matters_for_us: str
    learning_goal: str
    practical_example: str
    discussion_prompt: str = ""
    send_time: str = "08:00"
    timezone: str = "Europe/Amsterdam"
    platforms: list[str] = field(default_factory=list)
    notes: str = ""

    def to_dict(self) -> dict[str, object]:
        return {
            "edition_date": self.edition_date,
            "weekday": self.weekday,
            "topic_id": self.topic_id,
            "mode": self.mode,
            "bucket": self.bucket,
            "capability_focus": self.capability_focus,
            "why_it_matters_for_us": self.why_it_matters_for_us,
            "learning_goal": self.learning_goal,
            "practical_example": self.practical_example,
            "discussion_prompt": self.discussion_prompt,
            "send_time": self.send_time,
            "timezone": self.timezone,
            "platforms": self.platforms,
            "notes": self.notes,
        }

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> "ScheduledEdition":
        return cls(
            edition_date=str(payload["edition_date"]),
            weekday=str(payload["weekday"]),
            topic_id=str(payload["topic_id"]),
            mode=str(payload["mode"]),
            bucket=str(payload.get("bucket", "")),
            capability_focus=str(payload.get("capability_focus", "")),
            why_it_matters_for_us=str(payload.get("why_it_matters_for_us", "")),
            learning_goal=str(payload.get("learning_goal", "")),
            practical_example=str(payload.get("practical_example", "")),
            discussion_prompt=str(payload.get("discussion_prompt", "")),
            send_time=str(payload.get("send_time", "08:00")),
            timezone=str(payload.get("timezone", "Europe/Amsterdam")),
            platforms=[str(item) for item in payload.get("platforms", [])],
            notes=str(payload.get("notes", "")),
        )


@dataclass
class WeeklyPlan:
    week_id: str
    approved_on: str
    theme: str
    audience: str
    planning_day: str = "Friday afternoon"
    send_days: list[str] = field(default_factory=lambda: ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
    send_time: str = "08:00"
    timezone: str = "Europe/Amsterdam"
    topic_buckets: list[str] = field(default_factory=list)
    platform_focus: list[str] = field(default_factory=list)
    goals: list[str] = field(default_factory=list)
    selected_topics: list[TopicRecord] = field(default_factory=list)
    scheduled_editions: list[ScheduledEdition] = field(default_factory=list)
    backlog_topics: list[TopicRecord] = field(default_factory=list)
    rejected_topics: list[TopicRecord] = field(default_factory=list)
    notes: str = ""

    def to_dict(self) -> dict[str, object]:
        return {
            "week_id": self.week_id,
            "approved_on": self.approved_on,
            "theme": self.theme,
            "audience": self.audience,
            "planning_day": self.planning_day,
            "send_days": self.send_days,
            "send_time": self.send_time,
            "timezone": self.timezone,
            "topic_buckets": self.topic_buckets,
            "platform_focus": self.platform_focus,
            "goals": self.goals,
            "selected_topics": [topic.to_dict() for topic in self.selected_topics],
            "scheduled_editions": [edition.to_dict() for edition in self.scheduled_editions],
            "backlog_topics": [topic.to_dict() for topic in self.backlog_topics],
            "rejected_topics": [topic.to_dict() for topic in self.rejected_topics],
            "notes": self.notes,
        }

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> "WeeklyPlan":
        return cls(
            week_id=str(payload["week_id"]),
            approved_on=str(payload["approved_on"]),
            theme=str(payload["theme"]),
            audience=str(payload["audience"]),
            planning_day=str(payload.get("planning_day", "Friday afternoon")),
            send_days=[str(item) for item in payload.get("send_days", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])],
            send_time=str(payload.get("send_time", "08:00")),
            timezone=str(payload.get("timezone", "Europe/Amsterdam")),
            topic_buckets=[str(item) for item in payload.get("topic_buckets", [])],
            platform_focus=[str(item) for item in payload.get("platform_focus", [])],
            goals=[str(item) for item in payload.get("goals", [])],
            selected_topics=[
                TopicRecord.from_dict(topic) for topic in payload.get("selected_topics", [])
            ],
            scheduled_editions=[
                ScheduledEdition.from_dict(item) for item in payload.get("scheduled_editions", [])
            ],
            backlog_topics=[
                TopicRecord.from_dict(topic) for topic in payload.get("backlog_topics", [])
            ],
            rejected_topics=[
                TopicRecord.from_dict(topic) for topic in payload.get("rejected_topics", [])
            ],
            notes=str(payload.get("notes", "")),
        )


@dataclass
class DigestSection:
    heading: str
    body: str
    bullets: list[str] = field(default_factory=list)
    sources: list[SourceReference] = field(default_factory=list)

    def to_dict(self) -> dict[str, object]:
        return {
            "heading": self.heading,
            "body": self.body,
            "bullets": self.bullets,
            "sources": [source.to_dict() for source in self.sources],
        }

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> "DigestSection":
        return cls(
            heading=str(payload["heading"]),
            body=str(payload["body"]),
            bullets=[str(item) for item in payload.get("bullets", [])],
            sources=[SourceReference.from_dict(item) for item in payload.get("sources", [])],
        )


@dataclass
class DigestEdition:
    edition_date: str
    subject: str
    preview_text: str
    mode: str
    sections: list[DigestSection]
    discussion_prompt: str = ""
    estimated_read_minutes: int = 5
    source_topic_ids: list[str] = field(default_factory=list)
    notes: str = ""

    def to_dict(self) -> dict[str, object]:
        return {
            "edition_date": self.edition_date,
            "subject": self.subject,
            "preview_text": self.preview_text,
            "mode": self.mode,
            "sections": [section.to_dict() for section in self.sections],
            "discussion_prompt": self.discussion_prompt,
            "estimated_read_minutes": self.estimated_read_minutes,
            "source_topic_ids": self.source_topic_ids,
            "notes": self.notes,
        }

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> "DigestEdition":
        return cls(
            edition_date=str(payload["edition_date"]),
            subject=str(payload["subject"]),
            preview_text=str(payload["preview_text"]),
            mode=str(payload["mode"]),
            sections=[DigestSection.from_dict(section) for section in payload.get("sections", [])],
            discussion_prompt=str(payload.get("discussion_prompt", "")),
            estimated_read_minutes=int(payload.get("estimated_read_minutes", 5)),
            source_topic_ids=[str(item) for item in payload.get("source_topic_ids", [])],
            notes=str(payload.get("notes", "")),
        )


def _optional_string(value: object) -> str | None:
    if value in (None, ""):
        return None
    return str(value)
