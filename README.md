# AI Emailing

A lightweight Python workspace for a daily AI digest aimed at a technical data analytics and engineering audience.

The goal is to help the team stay current on meaningful AI updates while also building fundamentals over time. Each week we agree on the editorial direction, and then the daily editions can be handled autonomously within that approved scope.

## What This Project Covers

- Daily email digest designed to be readable in about 5 minutes
- Weekly editorial planning with human approval before the week starts
- Personalised delivery using a local recipient file that stays out of git
- Persistent memory of discussed, upcoming, rejected, and backlog topics
- Notebook-based preview and testing before or during implementation
- SendGrid-based delivery for HTML and plain-text emails

## Public Repo And Private Runtime Data

This project is designed so the codebase can live in a public GitHub repo without exposing operational data.

- Public repo content includes code, templates, example config, example recipients, docs, and tests.
- Private local content includes `.env`, the real recipient list, generated email editions, send reports, and optional Claude memory files.
- The app loads real recipients from `data/recipients/private_recipients.json`, which is ignored by git.
- A safe template lives in `data/recipients/private_recipients.example.json`.

That means you can keep the working email flow locally while publishing the project structure publicly.

Before any public push, run a final privacy review. The repo includes a dedicated `github-privacy-reviewer` agent for that last safeguard.

## Editorial Model

The digest has three operating modes:

- `news-first`: used when there are meaningful AI updates worth surfacing
- `learning-first`: used when there is no major news and the goal is deeper understanding
- `hybrid`: used when both current updates and structured learning matter on the same day

Default section flow:

1. Why it matters for us
2. What changed or what to understand
3. Foundation corner
4. Practical example
5. Coming next

## Weekly Workflow

1. We decide the weekly theme, audience angle, and candidate topics together.
2. Planning happens on Friday afternoon for the following work week.
3. Approved Monday-Friday sends are scheduled for `08:00` in `Europe/Amsterdam`.
4. The approved plan is saved under `data/planning/weekly/`.
5. Accepted, rejected, discussed, and backlog topics are stored in `data/topics/`.
6. Daily editions are drafted and archived under `data/editions/`.
7. Recipients are loaded from `data/recipients/private_recipients.json` through `src/ai_emailing/recipients.py`.

## Agent Workflow

Project-specific agents exist for both Claude and OpenAI prompt workflows.

- Planning: `digest-planner`
- Research: `ai-topic-researcher`
- Verification: `source-verifier`
- Privacy review: `github-privacy-reviewer`
- Writing: `professional-digest-writer`
- Review: `editorial-reviewer`
- Delivery: `send-orchestrator`
- Follow-up: `reply-synthesizer`

See [AGENT_WORKFLOW.md](docs/AGENT_WORKFLOW.md) and [`agents/openai`](agents/openai).

```mermaid
flowchart TD
    A["Friday planning"] --> B["Digest Planner"]
    B --> C["AI Topic Researcher"]
    C --> D["Source Verifier"]
    D --> E["Approved weekly plan"]
    E --> F["Professional Digest Writer"]
    F --> G["Editorial Reviewer"]
    G --> H["Send Orchestrator"]
    H --> I["SendGrid"]
    I --> J["Recipients"]
    J --> K["Reply Synthesizer"]
    K --> B
    H --> L["GitHub Privacy Reviewer"]
```

## End-to-End Flow

The graph below shows the actual operating loop for the whole project, not just the agent layer.

See the full version in [WORKFLOW_GRAPH.md](docs/WORKFLOW_GRAPH.md).

```mermaid
flowchart LR
    A["Friday reminder email"] --> B["You prompt the project in chat"]
    B --> C["Digest Planner"]
    C --> D["AI Topic Researcher"]
    D --> E["Source Verifier"]
    E --> F["Weekly plan approved"]
    F --> G["Monday-Friday scheduled editions"]
    G --> H["Professional Digest Writer"]
    H --> I["Editorial Reviewer"]
    I --> J["Render HTML + plain text"]
    J --> K["Send Orchestrator"]
    K --> L["SendGrid delivery"]
    L --> M["Recipients receive digest"]
    M --> N["Discussion prompt triggers replies"]
    N --> O["Reply Synthesizer"]
    O --> P["Backlog and next planning"]
    P --> C
```

## Project Layout

```text
ai_emailing/
├── .claude/                      Claude workspace kit copied into this project
├── agents/                       OpenAI-side agent prompt files
├── docs/                         Architecture, editorial guide, roadmap
├── notebooks/                    SendGrid and digest preview playgrounds
├── scripts/                      Runnable send and reminder entry points
├── src/ai_emailing/              Python package
│   ├── delivery/                 SendGrid delivery helpers
│   ├── generation/               Brief and digest generation helpers
│   ├── models/                   Structured data models
│   ├── planning/                 Editorial workflow utilities
│   ├── rendering/                HTML rendering helpers
│   ├── storage/                  Topic and edition persistence
│   ├── config.py                 Environment-driven project config
│   └── recipients.py             Loader for local ignored recipient data
├── data/                         Weekly plans, topic history, editions
│   └── recipients/               Example recipient file plus ignored local recipient file
├── templates/email/              HTML email templates
├── tests/                        Unit tests for local logic
├── .env.example
├── CLAUDE.md
└── pyproject.toml
```

## Quick Start

1. Create a virtual environment and install the package:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

2. Copy the environment template:

```bash
cp .env.example .env
```

3. Update your verified sender values and SendGrid key in `.env`.

4. Create your local recipient file from the example:

```bash
cp data/recipients/private_recipients.example.json data/recipients/private_recipients.json
```

5. Edit `data/recipients/private_recipients.json` with real recipients.

6. Use the notebooks:

```bash
jupyter lab
```

Open:

- `notebooks/00_sendgrid_playground.ipynb`
- `notebooks/01_digest_preview.ipynb`

## Core Commands

- Install: `pip install -e .[dev]`
- Run tests: `pytest`
- Open notebooks: `jupyter lab`
- Preview a day's digest: `.venv/bin/python scripts/preview_today_digest.py --date 2026-03-30 --recipient-key konstantinos_sakellariou`
- Send a day's digest: `.venv/bin/python scripts/send_today_digest.py --date 2026-03-30`
- Send a Friday reminder: `.venv/bin/python scripts/send_planning_reminder.py --date 2026-04-03`

## Before GitHub Push

Run the final privacy review before any public push.

- Check that `.env` is local only
- Check that `data/recipients/private_recipients.json` is local only
- Check that generated editions and send reports are ignored
- Check that no docs or code include accidental personal or operational details
- Use the `github-privacy-reviewer` agent as the final sign-off step

## Data Conventions

- Weekly plans are stored by ISO week, for example `2026-W13.json`
- Topic files are stored by status and date
- Edition files live under `data/editions/YYYY-MM-DD/`
- HTML previews and metadata for a sent edition should stay together
- Real recipients live in `data/recipients/private_recipients.json`
- Public-safe example recipients live in `data/recipients/private_recipients.example.json`

## Current Status

This repo now includes a first working weekly digest pipeline:

- local private recipient loading with a public-safe example file
- a Monday-Friday weekly plan template in `data/planning/weekly/template_weekly_plan.json`
- a scheduled sample week in `data/planning/weekly/2026-W14.json`
- digest generation from a saved weekly plan plus scheduled edition metadata
- preview, archival, and SendGrid delivery
- source references with noted dates baked into the edition structure
- discussion prompts at the end of every digest
- project-specific Claude and OpenAI agent prompt files

The next implementation step is refining the content quality and automating the Monday-Friday send workflow.

## Scheduling Notes

- SendGrid can handle one-time scheduled sends, but the Mail Send API is limited for near-term scheduling rather than true recurring weekly operations.
- For this project, the intended production setup is:
  - Codex/app automation triggers the scripts on schedule
  - SendGrid handles delivery
  - Friday reminder emails prompt weekly planning
  - Monday-Friday sends use the approved weekly plan

## Keeping Docs Up To Date

`README.md` and `CLAUDE.md` should be updated whenever the workflow, commands, storage layout, or delivery process changes. The project is meant to stay readable for both humans and assistant workflows.
