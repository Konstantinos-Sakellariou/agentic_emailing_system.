# Project Context

Project: AI Emailing
Description: A Python-first daily AI digest workflow for a technical data analytics and engineering audience, with weekly editorial approval, persistent topic memory, notebook previews, and SendGrid delivery.
Owner: Project owner

## Stack

- Language(s): Python 3.9+
- Framework(s): Jupyter notebooks, Jinja2 templating
- Delivery: SendGrid
- Storage: Local JSON and Markdown files in `data/`
- Testing: pytest
- Package manager: pip

## Architecture

- See `docs/ARCHITECTURE.md`
- Key directories: `src/`, `data/`, `templates/`, `notebooks/`, `docs/`, `tests/`
- Main workflow:
  - Friday afternoon weekly planning and approval
  - Monday-Friday 08:00 Amsterdam daily digest drafting within approved scope
  - HTML and plain-text rendering
  - personalised delivery through SendGrid
  - archival of plans, topics, and editions

## Commands

- Start notebook environment: `jupyter lab`
- Install package: `pip install -e .[dev]`
- Run tests: `pytest`
- Run a quick module check: `python -m compileall src`

## Environment

- Copy `.env.example` to `.env` before starting
- Required env vars:
  - `SENDGRID_API_KEY`
  - `SENDGRID_FROM_EMAIL`
- Optional env vars:
  - `SENDGRID_FROM_NAME`
  - `AI_EMAILING_DATA_DIR`
  - `AI_EMAILING_TEMPLATE_DIR`
  - `OPENAI_API_KEY`

---

# Standing Instructions

## Code Style
@.claude/rules/code-quality.md

## Python Rules
@.claude/rules/python.md

## Security Rules
@.claude/rules/security.md

## Testing Rules
@.claude/rules/testing.md

## Git Workflow
@.claude/rules/git-workflow.md

## Performance Rules
@.claude/rules/performance.md

---

# Team

This project includes the Claude team kit structure under `.claude/`, including the copied specialist agents and skills from the reference workspace.

Use that workspace to support:

- weekly editorial planning
- AI topic research and evaluation
- delivery workflow improvements
- documentation upkeep
- testing and quality reviews

---

# Important Notes

- The audience is strictly data analytics and engineering, so technical depth is welcome.
- Weekly approval is manual, but daily execution should be autonomous within that approved weekly scope.
- The operational cadence is Friday afternoon planning for Monday-Friday sends at 08:00 Europe/Amsterdam.
- If the week has no meaningful news, the digest should bias toward learning-first content.
- If there is both relevant news and worthwhile educational material, use the hybrid format.
- Store accepted, discussed, rejected, and backlog topics so editorial decisions remain traceable over time.
- Each edition should explicitly answer why the topic matters for this specific data analytics and engineering team.
- Prioritise AI platforms and capabilities alongside core technical buckets such as evals, agents, RAG, and multimodal workflows.
- Keep `README.md` and `CLAUDE.md` in sync as the project evolves.
