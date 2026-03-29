from __future__ import annotations

from ai_emailing.models.digest import WeeklyPlan


def build_daily_brief(plan: WeeklyPlan, mode: str) -> str:
    selected_titles = ", ".join(topic.title for topic in plan.selected_topics) or "No selected topics yet"
    goals = "; ".join(plan.goals) or "No weekly goals captured yet"

    return (
        f"Week {plan.week_id} digest brief\n"
        f"Theme: {plan.theme}\n"
        f"Audience: {plan.audience}\n"
        f"Mode: {mode}\n"
        f"Goals: {goals}\n"
        f"Selected topics: {selected_titles}\n"
        f"Notes: {plan.notes or 'No additional notes'}"
    )
