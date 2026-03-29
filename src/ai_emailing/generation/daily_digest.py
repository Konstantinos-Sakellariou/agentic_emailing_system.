from __future__ import annotations

from ai_emailing.generation.editorial_style import (
    build_editorial_intro,
    build_hybrid_body,
    build_learning_body,
    build_news_body,
    build_practical_intro,
)
from ai_emailing.generation.editorial_profiles import profile_text
from ai_emailing.models.digest import DigestEdition, DigestSection, ScheduledEdition, TopicRecord, WeeklyPlan
from ai_emailing.planning import choose_digest_mode


def build_digest_edition(
    plan: WeeklyPlan,
    edition_date: str,
    major_updates_count: int = 0,
    topic_index: int = 0,
) -> DigestEdition:
    scheduled_edition = _find_scheduled_edition(plan=plan, edition_date=edition_date)
    mode = (
        scheduled_edition.mode
        if scheduled_edition
        else choose_digest_mode(major_updates_count=major_updates_count, learning_priority=True)
    )
    lead_topic = _pick_lead_topic(
        plan=plan,
        topic_index=topic_index,
        scheduled_edition=scheduled_edition,
    )
    bucket = scheduled_edition.bucket if scheduled_edition else (lead_topic.bucket or "AI platforms and capabilities")
    capability_focus = (
        scheduled_edition.capability_focus
        if scheduled_edition
        else (lead_topic.capability_focus or "Practical AI capability")
    )
    why_it_matters = (
        scheduled_edition.why_it_matters_for_us
        if scheduled_edition and scheduled_edition.why_it_matters_for_us
        else lead_topic.rationale
    )
    learning_goal = (
        scheduled_edition.learning_goal
        if scheduled_edition and scheduled_edition.learning_goal
        else "Translate the topic into one reusable team habit."
    )
    practical_example = (
        scheduled_edition.practical_example
        if scheduled_edition and scheduled_edition.practical_example
        else f"Review one current workflow where {lead_topic.title.lower()} could reduce manual work or risk."
    )
    discussion_prompt = (
        scheduled_edition.discussion_prompt
        if scheduled_edition and scheduled_edition.discussion_prompt
        else _build_default_discussion_prompt(lead_topic=lead_topic)
    )
    platforms = (
        scheduled_edition.platforms
        if scheduled_edition and scheduled_edition.platforms
        else lead_topic.platforms
    )

    sections = [
        DigestSection(
            heading="Why it matters for us",
            body=build_editorial_intro(
                topic=lead_topic,
                why_it_matters=why_it_matters,
                weekly_theme=plan.theme,
            ),
            bullets=[
                f"Bucket: {bucket}",
                f"Capability focus: {capability_focus}",
                *(f"Platform angle: {platform}" for platform in platforms[:2]),
            ],
            sources=lead_topic.sources,
        ),
        DigestSection(
            heading=_signals_heading(mode=mode),
            body=_build_signal_body(lead_topic=lead_topic, mode=mode),
            bullets=_build_signal_bullets(lead_topic=lead_topic, mode=mode),
            sources=lead_topic.sources,
        ),
        DigestSection(
            heading="Foundation corner",
            body=_build_foundation_body(lead_topic=lead_topic, mode=mode, learning_goal=learning_goal),
            bullets=_build_foundation_bullets(plan=plan, lead_topic=lead_topic),
            sources=lead_topic.sources,
        ),
        DigestSection(
            heading="Practical example",
            body=build_practical_intro(topic=lead_topic, practical_example=practical_example),
            bullets=_build_practical_bullets(plan=plan, lead_topic=lead_topic, mode=mode),
        ),
        DigestSection(
            heading="Coming next",
            body=_build_coming_next_body(plan=plan, scheduled_edition=scheduled_edition),
            bullets=_build_coming_next(plan=plan, current_topic_id=lead_topic.topic_id),
        ),
    ]

    return DigestEdition(
        edition_date=edition_date,
        subject=f"Daily AI Digest: {lead_topic.title}",
        preview_text=(
            f"{mode.title()} edition for the data analytics and engineering team | "
            f"{bucket} | {capability_focus}"
        ),
        mode=mode,
        sections=sections,
        discussion_prompt=discussion_prompt,
        estimated_read_minutes=5,
        source_topic_ids=[lead_topic.topic_id],
        notes=plan.notes,
    )


def _pick_lead_topic(
    plan: WeeklyPlan,
    topic_index: int,
    scheduled_edition: ScheduledEdition | None,
) -> TopicRecord:
    if not plan.selected_topics:
        raise ValueError("Weekly plan has no selected topics.")
    if scheduled_edition:
        for topic in plan.selected_topics:
            if topic.topic_id == scheduled_edition.topic_id:
                return topic
        raise ValueError(f"Scheduled topic_id '{scheduled_edition.topic_id}' was not found in selected_topics.")
    if topic_index < 0 or topic_index >= len(plan.selected_topics):
        raise IndexError("topic_index is out of range for selected_topics.")
    return plan.selected_topics[topic_index]


def _find_scheduled_edition(plan: WeeklyPlan, edition_date: str) -> ScheduledEdition | None:
    for scheduled_edition in plan.scheduled_editions:
        if scheduled_edition.edition_date == edition_date:
            return scheduled_edition
    return None


def _signals_heading(mode: str) -> str:
    if mode == "learning-first":
        return "What to understand"
    return "What changed"


def _build_signal_bullets(lead_topic: TopicRecord, mode: str) -> list[str]:
    bullets = []
    if lead_topic.capability_focus:
        bullets.append(f"Capability: {lead_topic.capability_focus}")
    if lead_topic.platforms:
        bullets.append(f"Platforms: {', '.join(lead_topic.platforms[:2])}")
    if lead_topic.tags:
        bullets.extend(lead_topic.tags[:3])
    if mode == "news-first":
        bullets.append("Treat this as a current capability signal, not a final verdict.")
    return bullets or ["No tags captured yet for this topic."]


def _build_signal_body(lead_topic: TopicRecord, mode: str) -> str:
    framing = profile_text(
        topic=lead_topic,
        key="what_to_understand",
        fallback=lead_topic.summary,
    )
    if mode == "news-first":
        return (
            f"{lead_topic.summary} The more useful lens for us is this: {framing}"
        )
    return f"{framing} {lead_topic.summary}"


def _build_foundation_body(
    lead_topic: TopicRecord,
    mode: str,
    learning_goal: str,
) -> str:
    if mode == "learning-first":
        return build_learning_body(topic=lead_topic, learning_goal=learning_goal)
    if mode == "hybrid":
        return build_hybrid_body(topic=lead_topic, learning_goal=learning_goal)
    return build_news_body(topic=lead_topic, learning_goal=learning_goal)


def _build_foundation_bullets(plan: WeeklyPlan, lead_topic: TopicRecord) -> list[str]:
    bullets = []
    if lead_topic.platforms:
        bullets.append(f"Platforms in scope: {', '.join(lead_topic.platforms)}")
    bullets.extend(goal for goal in plan.goals[:2])
    if plan.notes:
        bullets.append(plan.notes)
    return bullets or ["Capture one reusable lesson from the topic before moving on."]


def _build_practical_bullets(plan: WeeklyPlan, lead_topic: TopicRecord, mode: str) -> list[str]:
    bullets = [
        f"Start with one internal workflow where this capability is clearly relevant.",
        "Keep the experiment small enough to evaluate in a week.",
    ]
    if mode != "learning-first":
        bullets.append("Separate the announcement from the actual adoption decision.")
    if lead_topic.sources:
        bullets.append("Use the linked sources for examples and implementation details.")
    return bullets


def _build_coming_next_body(
    plan: WeeklyPlan,
    scheduled_edition: ScheduledEdition | None,
) -> str:
    if scheduled_edition:
        return (
            f"Scheduled sends run at {scheduled_edition.send_time} {scheduled_edition.timezone} on working days. "
            "These are the next topics currently lined up."
        )
    return "These are the next topics currently in scope or backlog."


def _build_coming_next(plan: WeeklyPlan, current_topic_id: str) -> list[str]:
    upcoming = []
    for scheduled_edition in plan.scheduled_editions:
        if scheduled_edition.topic_id == current_topic_id:
            continue
        topic_title = _topic_title_for_id(plan=plan, topic_id=scheduled_edition.topic_id)
        upcoming.append(
            f"{scheduled_edition.weekday}: {topic_title} | "
            f"{scheduled_edition.bucket or scheduled_edition.capability_focus}"
        )
    backlog = [topic.title for topic in plan.backlog_topics[:3]]
    items = upcoming + backlog
    return items or ["No additional upcoming topics saved yet."]


def _topic_title_for_id(plan: WeeklyPlan, topic_id: str) -> str:
    for topic in plan.selected_topics:
        if topic.topic_id == topic_id:
            return topic.title
    return topic_id


def _build_default_discussion_prompt(lead_topic: TopicRecord) -> str:
    return (
        f"Reply to this email with one workflow where {lead_topic.title.lower()} could help our team most, "
        "or one concern that would stop you from using it in practice."
    )
