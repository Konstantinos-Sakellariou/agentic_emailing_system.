# Workflow Graph

This graph shows the full operating workflow for the project from weekly planning to replies and future topic selection.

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
    O --> P["Backlog / future topics / next Friday planning"]
    P --> C
    Q["GitHub Privacy Reviewer before public push"] --> R["Safe public repo update"]
```

## What Each Block Means

- `Friday reminder email`
  The system reminds the project owner to start planning the next week.
- `You prompt the project in chat`
  Weekly planning still starts with a human conversation and approval.
- `Digest Planner`
  Builds the Monday-Friday editorial structure.
- `AI Topic Researcher`
  Finds relevant topics, sources, and practical angles.
- `Source Verifier`
  Checks freshness, quality, and links.
- `Weekly plan approved`
  Locks the work week before daily sends begin.
- `Monday-Friday scheduled editions`
  One approved topic and angle per workday at 08:00 Amsterdam time.
- `Professional Digest Writer`
  Turns the plan into a readable internal digest.
- `Editorial Reviewer`
  Tightens clarity, usefulness, and tone.
- `Render HTML + plain text`
  Produces the final email output.
- `Send Orchestrator`
  Sends and archives the edition.
- `Recipients receive digest`
  The team gets the 5-minute daily update.
- `Discussion prompt triggers replies`
  Each email ends with a small question to keep the topic alive.
- `Reply Synthesizer`
  Feeds useful replies back into the next planning cycle.
- `GitHub Privacy Reviewer before public push`
  Scans the repo for secrets, personal data, local paths, and accidentally tracked private outputs before anything is published.
- `Safe public repo update`
  Only public-safe code, docs, templates, and example data are pushed.
