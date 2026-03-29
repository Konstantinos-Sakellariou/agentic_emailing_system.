# Agent Workflow

This project uses a dedicated editorial agent workflow rather than a single monolithic prompt.

## Agent Set

### OpenAI-side prompt agents

- `digest_planner`
- `ai_topic_researcher`
- `source_verifier`
- `github_privacy_reviewer`
- `professional_digest_writer`
- `editorial_reviewer`
- `send_orchestrator`
- `reply_synthesizer`

These prompts live in [`agents/openai`](../agents/openai).

### Claude-side project agents

- `@digest-planner`
- `@ai-topic-researcher`
- `@source-verifier`
- `@github-privacy-reviewer`
- `@professional-digest-writer`
- `@editorial-reviewer`
- `@send-orchestrator`
- `@reply-synthesizer`

These prompt files live in [`.claude/agents`](../.claude/agents).

## Workflow Graph

```mermaid
flowchart TD
    A["Friday Planning Trigger"] --> B["Digest Planner"]
    B --> C["AI Topic Researcher"]
    C --> D["Source Verifier"]
    D --> E["Approved Weekly Plan"]
    E --> F["Daily Scheduled Edition"]
    F --> G["Professional Digest Writer"]
    G --> H["Editorial Reviewer"]
    H --> I["Send Orchestrator"]
    I --> J["SendGrid Delivery"]
    J --> K["Recipients Reply by Email"]
    K --> L["Reply Synthesizer"]
    L --> B
    I --> M["GitHub Privacy Reviewer"]
```

## Responsibilities by Stage

1. `Digest Planner`
   Builds the Monday-Friday plan on Friday afternoon.
2. `AI Topic Researcher`
   Finds source-backed AI topics that matter for the team.
3. `Source Verifier`
   Confirms freshness, quality, and dates for sources.
4. `GitHub Privacy Reviewer`
   Runs the final pre-push scan for secrets, personal data, local paths, and accidentally tracked private outputs.
5. `Professional Digest Writer`
   Writes the actual 5-minute internal digest.
6. `Editorial Reviewer`
   Tightens tone, usefulness, and readability before send.
7. `Send Orchestrator`
   Handles rendering, sending, and archival.
8. `Reply Synthesizer`
   Pulls follow-up insights into backlog and future planning.

## Pre-Push Privacy Gate

Before any public GitHub push, run the `github-privacy-reviewer` as a final gate.

It should verify:

- `.env` stays untracked
- `data/recipients/private_recipients.json` stays untracked
- generated editions and send reports stay untracked
- no docs or code accidentally expose private names, emails, local paths, or credentials
- any findings are marked as either blocking or non-blocking cleanup

## Notes on Scheduling

- SendGrid can schedule one-time sends via `send_at`, but the Mail Send API docs say a send cannot be scheduled more than 72 hours in advance.
- For recurring Monday-Friday sends and Friday reminders, use an external scheduler or app automation rather than relying on SendGrid alone.

Sources checked on 2026-03-29:

- [Mail Send | Twilio SendGrid Docs](https://www.twilio.com/docs/sendgrid/api-reference/mail-send/mail-send)
- [Cancel scheduled sends | Twilio SendGrid Docs](https://www.twilio.com/docs/sendgrid/api-reference/cancel-scheduled-sends)
