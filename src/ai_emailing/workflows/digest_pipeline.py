from __future__ import annotations

from datetime import date
from pathlib import Path

from ai_emailing.config import AppConfig
from ai_emailing.delivery import SendGridDigestSender
from ai_emailing.generation import build_digest_edition
from ai_emailing.recipients import get_recipient_by_key, get_recipient_key_by_email, get_recipients
from ai_emailing.rendering import build_plain_text, render_digest_html
from ai_emailing.storage import TopicStore


def preview_digest_from_weekly_plan(
    week_id: str,
    edition_date: str,
    major_updates_count: int = 0,
    topic_index: int = 0,
    recipient_key: str | None = None,
    project_root: Path | None = None,
) -> dict[str, object]:
    config = AppConfig.from_env(project_root=project_root)
    store = TopicStore(config.data_dir)
    plan = store.load_weekly_plan(week_id)
    recipient = get_recipient_by_key(recipient_key) if recipient_key else None

    edition = build_digest_edition(
        plan=plan,
        edition_date=edition_date,
        major_updates_count=major_updates_count,
        topic_index=topic_index,
    )
    html_body = render_digest_html(config.template_dir, edition, recipient)
    plain_text_body = build_plain_text(edition, recipient)

    metadata_path = store.save_edition(edition)
    html_path = store.save_rendered_html(edition_date=edition.edition_date, html_body=html_body)
    text_path = store.save_rendered_text(edition_date=edition.edition_date, text_body=plain_text_body)

    return {
        "edition": edition,
        "html_body": html_body,
        "plain_text_body": plain_text_body,
        "metadata_path": metadata_path,
        "html_path": html_path,
        "text_path": text_path,
    }


def preview_digest_for_date(
    edition_date: str,
    major_updates_count: int = 0,
    recipient_key: str | None = None,
    project_root: Path | None = None,
) -> dict[str, object]:
    return preview_digest_from_weekly_plan(
        week_id=_week_id_for_date(edition_date),
        edition_date=edition_date,
        major_updates_count=major_updates_count,
        recipient_key=recipient_key,
        project_root=project_root,
    )


def send_digest_from_weekly_plan(
    week_id: str,
    edition_date: str,
    major_updates_count: int = 0,
    topic_index: int = 0,
    recipient_keys: list[str] | None = None,
    project_root: Path | None = None,
) -> list[dict[str, object]]:
    config = AppConfig.from_env(project_root=project_root)
    store = TopicStore(config.data_dir)
    sender = SendGridDigestSender(config=config)

    results = []
    recipients = (
        [get_recipient_by_key(recipient_key) for recipient_key in recipient_keys]
        if recipient_keys
        else get_recipients()
    )

    for recipient in recipients:
        preview = preview_digest_from_weekly_plan(
            week_id=week_id,
            edition_date=edition_date,
            major_updates_count=major_updates_count,
            topic_index=topic_index,
            recipient_key=get_recipient_key_by_email(recipient.email),
            project_root=project_root,
        )
        try:
            status_code = sender.send_email(
                recipient=recipient,
                subject=preview["edition"].subject,
                html_body=preview["html_body"],
                plain_text_body=preview["plain_text_body"],
            )
            results.append(
                {
                    "recipient_name": recipient.name,
                    "recipient_email": recipient.email,
                    "status_code": status_code,
                    "success": True,
                }
            )
        except Exception as exc:  # pragma: no cover - network/integration path
            results.append(
                {
                    "recipient_name": recipient.name,
                    "recipient_email": recipient.email,
                    "status_code": None,
                    "success": False,
                    "error": str(exc),
                }
            )

    store.save_send_report(
        edition_date=edition_date,
        payload={
            "week_id": week_id,
            "edition_date": edition_date,
            "major_updates_count": major_updates_count,
            "topic_index": topic_index,
            "results": results,
        },
    )
    return results


def send_digest_for_date(
    edition_date: str,
    major_updates_count: int = 0,
    recipient_keys: list[str] | None = None,
    project_root: Path | None = None,
) -> list[dict[str, object]]:
    return send_digest_from_weekly_plan(
        week_id=_week_id_for_date(edition_date),
        edition_date=edition_date,
        major_updates_count=major_updates_count,
        recipient_keys=recipient_keys,
        project_root=project_root,
    )


def _week_id_for_date(edition_date: str) -> str:
    target_date = date.fromisoformat(edition_date)
    iso_year, iso_week, _ = target_date.isocalendar()
    return f"{iso_year}-W{iso_week:02d}"
