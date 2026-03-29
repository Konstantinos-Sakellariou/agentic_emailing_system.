from pathlib import Path

from ai_emailing.models.digest import ScheduledEdition, TopicRecord, TopicStatus, WeeklyPlan
from ai_emailing.storage.topic_store import TopicStore
from ai_emailing.workflows import preview_digest_from_weekly_plan


def test_preview_digest_from_weekly_plan_archives_outputs(tmp_path):
    data_dir = tmp_path / "data"
    template_dir = tmp_path / "templates"
    (template_dir / "email").mkdir(parents=True)
    (template_dir / "email" / "digest.html.jinja").write_text(
        "<html><body>{{ edition.subject }}</body></html>",
        encoding="utf-8",
    )

    plan = WeeklyPlan(
        week_id="2026-W14",
        approved_on="2026-03-29",
        theme="Practical AI for data teams",
        audience="Data analytics and engineering",
        send_time="08:00",
        timezone="Europe/Amsterdam",
        goals=["Turn approved topics into readable daily digests."],
        selected_topics=[
            TopicRecord(
                topic_id="llm-evals",
                title="LLM evaluations",
                summary="A practical topic for the team.",
                rationale="Helps the team build reliable workflows.",
                status=TopicStatus.UPCOMING,
                bucket="Evaluations and reliability",
                capability_focus="Evaluation workflows",
                platforms=["OpenAI"],
                tags=["evaluation", "reliability"],
                discussed_on="2026-03-29",
                target_week="2026-W14",
            )
        ],
        scheduled_editions=[
            ScheduledEdition(
                edition_date="2026-03-30",
                weekday="Monday",
                topic_id="llm-evals",
                mode="learning-first",
                bucket="Evaluations and reliability",
                capability_focus="Evaluation workflows",
                why_it_matters_for_us="Helps us avoid silent failures.",
                learning_goal="Understand evaluation loops.",
                practical_example="Create a few benchmark cases before rollout.",
                discussion_prompt="Reply with one workflow where evals should be added first.",
            )
        ],
        notes="Keep the tone practical.",
    )
    store = TopicStore(data_dir=data_dir)
    store.save_weekly_plan(plan)

    result = preview_digest_from_weekly_plan(
        week_id="2026-W14",
        edition_date="2026-03-30",
        project_root=tmp_path,
    )

    assert result["edition"].subject == "Daily AI Digest: LLM evaluations"
    assert result["metadata_path"] == Path(tmp_path / "data" / "editions" / "2026-03-30" / "edition.json")
    assert result["html_path"].exists()
    assert result["text_path"].exists()
    assert "Why it matters for us" in result["plain_text_body"]
    assert "Discussion prompt" in result["plain_text_body"]
