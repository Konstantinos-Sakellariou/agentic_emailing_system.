from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path

from ai_emailing.models.digest import DigestEdition, TopicRecord, WeeklyPlan


@dataclass
class TopicStore:
    data_dir: Path

    def save_weekly_plan(self, plan: WeeklyPlan) -> Path:
        target = self.data_dir / "planning" / "weekly" / f"{plan.week_id}.json"
        self._write_json(target, plan.to_dict())
        return target

    def load_weekly_plan(self, week_id: str) -> WeeklyPlan:
        target = self.data_dir / "planning" / "weekly" / f"{week_id}.json"
        payload = json.loads(target.read_text(encoding="utf-8"))
        return WeeklyPlan.from_dict(payload)

    def save_topic(self, topic: TopicRecord) -> Path:
        topic_date = topic.discussed_on or "undated"
        safe_topic_id = topic.topic_id.replace("/", "-")
        target = self.data_dir / "topics" / topic.status.value / f"{topic_date}_{safe_topic_id}.json"
        self._write_json(target, topic.to_dict())
        return target

    def save_edition(self, edition: DigestEdition) -> Path:
        edition_dir = self.data_dir / "editions" / edition.edition_date
        target = edition_dir / "edition.json"
        self._write_json(target, edition.to_dict())
        return target

    def save_rendered_html(self, edition_date: str, html_body: str) -> Path:
        target = self.data_dir / "editions" / edition_date / "edition.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html_body, encoding="utf-8")
        return target

    def save_rendered_text(self, edition_date: str, text_body: str) -> Path:
        target = self.data_dir / "editions" / edition_date / "edition.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text_body, encoding="utf-8")
        return target

    def save_send_report(self, edition_date: str, payload: dict[str, object]) -> Path:
        target = self.data_dir / "editions" / edition_date / "send_report.json"
        self._write_json(target, payload)
        return target

    def _write_json(self, target: Path, payload: dict[str, object]) -> None:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(payload, indent=2), encoding="utf-8")
