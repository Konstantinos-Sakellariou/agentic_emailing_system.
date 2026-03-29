from __future__ import annotations

from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from ai_emailing.models.digest import DigestEdition, Recipient


def render_digest_html(template_root: Path, edition: DigestEdition, recipient: Recipient | None = None) -> str:
    environment = Environment(
        loader=FileSystemLoader(template_root),
        autoescape=select_autoescape(["html", "xml"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = environment.get_template("email/digest.html.jinja")
    return template.render(edition=edition.to_dict(), recipient=recipient.to_dict() if recipient else None)


def build_plain_text(edition: DigestEdition, recipient: Recipient | None = None) -> str:
    greeting = f"Hi {recipient.name},\n\n" if recipient else ""
    sections = []

    for section in edition.sections:
        lines = [section.heading, section.body]
        lines.extend(f"- {bullet}" for bullet in section.bullets)
        if section.sources:
            lines.append("Sources:")
            lines.extend(
                f"- {source.title} | {source.url}"
                + (
                    f" | published: {source.published_on}"
                    if source.published_on
                    else ""
                )
                + (
                    f" | noted: {source.noted_on}"
                    if source.noted_on
                    else ""
                )
                for source in section.sources
            )
        sections.append("\n".join(lines))

    discussion_block = ""
    if edition.discussion_prompt:
        discussion_block = f"\n\nDiscussion prompt\n{edition.discussion_prompt}"

    return (
        f"{greeting}{edition.subject}\n"
        f"Estimated reading time: {edition.estimated_read_minutes} minutes\n\n"
        + "\n\n".join(sections)
        + discussion_block
    )
