from __future__ import annotations

from ai_emailing.generation.editorial_profiles import profile_text
from ai_emailing.models.digest import TopicRecord


def build_editorial_intro(topic: TopicRecord, why_it_matters: str, weekly_theme: str) -> str:
    why_now = profile_text(
        topic=topic,
        key="why_now",
        fallback="The important question is whether this changes how we work, not just what the underlying model can do.",
    )
    return (
        f"{why_it_matters} {why_now} "
        f"Today's note sits inside our weekly theme '{weekly_theme}', and the aim is to translate "
        f"{_topic_phrase(topic)} into something our data team can reason about and act on."
    )


def build_learning_body(topic: TopicRecord, learning_goal: str) -> str:
    foundation = profile_text(
        topic=topic,
        key="foundation",
        fallback="The useful move is to turn an interesting idea into a repeatable engineering habit.",
    )
    what_to_understand = profile_text(
        topic=topic,
        key="what_to_understand",
        fallback=f"The key thing to understand about {_topic_phrase(topic)} is how it changes workflow quality and decision-making.",
    )
    return (
        f"{what_to_understand} {foundation} "
        f"For today, the learning objective is straightforward: {learning_goal}"
    )


def build_hybrid_body(topic: TopicRecord, learning_goal: str) -> str:
    foundation = profile_text(
        topic=topic,
        key="foundation",
        fallback="The useful takeaway is the habit or system design lesson that remains after the headline fades.",
    )
    return (
        f"{topic.title} is worth treating as both a capability update and a learning opportunity. "
        f"{foundation} Today's working takeaway is: {learning_goal}"
    )


def build_news_body(topic: TopicRecord, learning_goal: str) -> str:
    foundation = profile_text(
        topic=topic,
        key="foundation",
        fallback="Fresh capability signals are only useful if they improve judgment, not just excitement.",
    )
    return (
        f"Even when a topic is driven by fresh platform or capability movement, the internal value comes from "
        f"turning that signal into a better decision. {foundation} Today's reusable lesson is: {learning_goal}"
    )


def build_practical_intro(topic: TopicRecord, practical_example: str) -> str:
    practical_context = profile_text(
        topic=topic,
        key="practical",
        fallback="A useful digest should leave us with one concrete next step rather than a vague sense that the topic is important.",
    )
    return (
        f"{practical_context} For {_topic_phrase(topic)}, the smallest worthwhile next step is this: "
        f"{practical_example}"
    )


def _topic_phrase(topic: TopicRecord) -> str:
    title = topic.title
    if title.isupper():
        return title
    if title.startswith("LLM "):
        return title
    return title.lower()
