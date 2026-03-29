# Architecture

## Purpose

The project supports a lightweight but disciplined workflow for planning, drafting, previewing, sending, and archiving a daily AI digest for a technical data audience.

## Main Flow

1. Weekly planning
2. Monday-Friday scheduling
3. Topic classification
4. Daily digest drafting
5. Preview and testing
6. Delivery
7. Archival

## Components

### Planning

- Weekly approved themes and notes are stored in `data/planning/weekly/`
- Weekly plans include:
  - planning cadence
  - working-day send schedule
  - topic buckets
  - platform focus
  - scheduled daily editions
- Topic decisions are stored across:
  - `data/topics/discussed/`
  - `data/topics/upcoming/`
  - `data/topics/rejected/`
  - `data/topics/backlog/`

### Models

- Structured dataclasses live in `src/ai_emailing/models/`
- These represent recipients, topics, weekly plans, digest sections, and digest editions

### Storage

- File-based storage helpers live in `src/ai_emailing/storage/`
- JSON is the default machine-readable format for plans, topics, and edition metadata

### Generation

- Brief-building helpers live in `src/ai_emailing/generation/`
- These functions decide whether the day is `news-first`, `learning-first`, or `hybrid`
- When a scheduled edition exists for a date, it drives:
  - the topic
  - the bucket
  - the capability focus
  - the “why it matters for us” angle
  - the practical example section

### Rendering

- Jinja email templates live in `templates/email/`
- Rendering helpers live in `src/ai_emailing/rendering/`

### Delivery

- SendGrid delivery helpers live in `src/ai_emailing/delivery/`
- Delivery should support personalised greetings per recipient
- Runnable operational scripts live in `scripts/`
- A Friday planning reminder path exists separately from the daily digest send flow

### Notebooks

- `notebooks/00_sendgrid_playground.ipynb` is for sender setup and delivery tests
- `notebooks/01_digest_preview.ipynb` is for local previewing of digest content and template output

## Storage Principles

- Save editorial history, not just approved output
- Keep content grouped by date or week for easy retrieval
- Keep edition metadata close to the rendered output
- Prefer simple local files before introducing a database

## Near-Term Implementation Direction

- Refine scheduled weekly plans and editorial templates
- Build stronger topic rotation and anti-repetition logic
- Add explicit workday automation for Monday-Friday 08:00 Amsterdam sends
- Keep source-backed sections with dates and follow-up links
