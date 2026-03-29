from ai_emailing.models.digest import DigestEdition, DigestSection, TopicRecord, TopicStatus, WeeklyPlan
from ai_emailing.storage.topic_store import TopicStore


def test_topic_store_saves_weekly_plan_topic_and_edition(tmp_path):
    store = TopicStore(data_dir=tmp_path)

    topic = TopicRecord(
        topic_id="llm-evals",
        title="LLM evals for analytics workflows",
        summary="How to evaluate prompt outputs in data tooling.",
        rationale="Useful for the audience and practical to apply.",
        status=TopicStatus.UPCOMING,
        discussed_on="2026-03-29",
        target_week="2026-W13",
    )
    plan = WeeklyPlan(
        week_id="2026-W13",
        approved_on="2026-03-29",
        theme="Reliable AI usage for data teams",
        audience="Data analytics and engineering",
        selected_topics=[topic],
    )
    edition = DigestEdition(
        edition_date="2026-03-30",
        subject="Daily AI Digest",
        preview_text="A short technical update for the team.",
        mode="learning-first",
        sections=[DigestSection(heading="Why this matters", body="Because evals reduce blind spots.")],
        source_topic_ids=[topic.topic_id],
    )

    weekly_path = store.save_weekly_plan(plan)
    topic_path = store.save_topic(topic)
    edition_path = store.save_edition(edition)
    html_path = store.save_rendered_html(edition.edition_date, "<html></html>")

    assert weekly_path.exists()
    assert topic_path.exists()
    assert edition_path.exists()
    assert html_path.exists()
