from __future__ import annotations

from datetime import date, timedelta
import json
from pathlib import Path

from ai_emailing.config import AppConfig
from ai_emailing.delivery import SendGridDigestSender
from ai_emailing.recipients import get_recipient_by_key


def send_planning_reminder(
    reminder_date: str,
    recipient_key: str = "konstantinos_sakellariou",
    project_root: Path | None = None,
) -> dict[str, object]:
    config = AppConfig.from_env(project_root=project_root)
    sender = SendGridDigestSender(config=config)
    recipient = get_recipient_by_key(recipient_key)
    next_week_id = _next_week_id(reminder_date)

    subject = f"AI Digest Planning Reminder: Prepare {next_week_id}"
    plain_text_body = _build_reminder_text(reminder_date=reminder_date, next_week_id=next_week_id)
    html_body = _build_reminder_html(reminder_date=reminder_date, next_week_id=next_week_id)

    status_code = sender.send_email(
        recipient=recipient,
        subject=subject,
        html_body=html_body,
        plain_text_body=plain_text_body,
    )

    report = {
        "reminder_date": reminder_date,
        "next_week_id": next_week_id,
        "recipient_name": recipient.name,
        "recipient_email": recipient.email,
        "status_code": status_code,
        "success": status_code == 202,
    }
    _archive_reminder(project_root=config.project_root, reminder_date=reminder_date, report=report, text_body=plain_text_body)
    return report


def _next_week_id(reminder_date: str) -> str:
    target_date = date.fromisoformat(reminder_date) + timedelta(days=7)
    iso_year, iso_week, _ = target_date.isocalendar()
    return f"{iso_year}-W{iso_week:02d}"


def _build_reminder_text(reminder_date: str, next_week_id: str) -> str:
    return (
        "Friday planning reminder\n\n"
        f"Today is {reminder_date}. It is time to prepare the AI digest plan for {next_week_id}.\n\n"
        "Open the project and prompt the planning workflow so we can:\n"
        "- review this week's themes and replies\n"
        "- decide next week's Monday-Friday topics\n"
        "- confirm source-backed angles and discussion prompts\n"
        "- approve the week before Monday 08:00 Europe/Amsterdam sends\n"
    )


def _build_reminder_html(reminder_date: str, next_week_id: str) -> str:
    return f"""<!doctype html>
<html lang="en">
  <body style="font-family: Arial, Helvetica, sans-serif; background: #f4f6f8; margin: 0; padding: 24px;">
    <div style="max-width: 640px; margin: 0 auto; background: #ffffff; border-radius: 12px; padding: 24px;">
      <h1 style="margin: 0 0 12px; color: #15324b;">Friday planning reminder</h1>
      <p style="color: #263645; line-height: 1.6;">Today is {reminder_date}. It is time to prepare the AI digest plan for <strong>{next_week_id}</strong>.</p>
      <p style="color: #263645; line-height: 1.6;">Open the project and prompt the planning workflow so we can review the current week, decide the next Monday-Friday topics, verify sources, and approve the new digest schedule before the next work week starts.</p>
    </div>
  </body>
</html>"""


def _archive_reminder(
    project_root: Path,
    reminder_date: str,
    report: dict[str, object],
    text_body: str,
) -> None:
    reminder_dir = project_root / "data" / "planning" / "reminders" / reminder_date
    reminder_dir.mkdir(parents=True, exist_ok=True)
    (reminder_dir / "reminder.txt").write_text(text_body, encoding="utf-8")
    (reminder_dir / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
