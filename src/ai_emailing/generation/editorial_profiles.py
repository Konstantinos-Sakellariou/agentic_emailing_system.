from __future__ import annotations

from ai_emailing.models.digest import TopicRecord


BUCKET_INSIGHTS: dict[str, dict[str, str]] = {
    "Evaluations and reliability": {
        "why_now": "Once a team starts relying on AI output inside real workflows, quality stops being a prompt-design hobby and becomes an operational concern.",
        "foundation": "The real shift is from 'this looked good once' to 'this still works when we test it on purpose'.",
        "practical": "The most useful first move is usually not a larger model, but a smaller benchmark you trust.",
    },
    "AI platforms and capabilities": {
        "why_now": "Platform updates matter only when they change what we can build, how reliably we can build it, or what it costs to operate.",
        "foundation": "Capability discussions are most useful when they end in task-model matching rather than feature excitement.",
        "practical": "Treat new model capability as a decision variable, not as an automatic upgrade path.",
    },
    "Agents and workflows": {
        "why_now": "The biggest jump in usefulness often comes when models can act inside a workflow rather than simply answer a question.",
        "foundation": "Tool access changes the shape of the system more than the raw model output does.",
        "practical": "The best starting point is a narrow workflow with clear context, known tools, and observable success criteria.",
    },
    "RAG and knowledge systems": {
        "why_now": "Internal AI is usually constrained less by model intelligence than by access to the right current context.",
        "foundation": "Retrieval becomes useful when freshness and internal specificity matter more than general language ability.",
        "practical": "Start with a narrow knowledge slice and prove that retrieval improves answer quality before adding more complexity.",
    },
    "Multimodal AI": {
        "why_now": "A lot of business and operational information does not live in clean tables, which makes multimodal capability more practical than it first appears.",
        "foundation": "The value is not 'the model can see', but 'the system can extract structure from messy artefacts'.",
        "practical": "Use multimodal models where manual extraction is repetitive, but keep a verification step where errors would be costly.",
    },
}


TOPIC_OVERRIDES: dict[str, dict[str, str]] = {
    "llm-evals": {
        "why_now": "If an internal AI helper writes SQL, summarises documentation, or supports QA, the real risk is usually not one bad answer. It is slow drift that nobody notices until the workflow is already unreliable.",
        "what_to_understand": "Most teams begin by testing prompts informally. That is useful at the start, but it does not tell us whether quality is improving, drifting, or quietly failing on edge cases over time.",
        "foundation": "Good evals are simply a repeatable way to check whether a workflow is still behaving the way we expect before people start depending on it.",
        "practical": "For our team, evals are the bridge between an interesting demo and something we can safely use in a real workflow week after week.",
    },
    "reasoning-models": {
        "what_to_understand": "The key question is not whether a reasoning model is stronger in the abstract, but whether its extra depth changes the outcome enough to justify the latency and cost.",
        "foundation": "Reasoning models earn their keep on messy, multi-step tasks where planning, decomposition, or tool sequencing matters.",
        "practical": "For our team, the interesting cases are analysis and workflow orchestration tasks, not simple classification or formatting jobs.",
    },
    "mcp-agents": {
        "what_to_understand": "Connected agents matter because they can operate with live context and tools instead of relying on whatever the user pasted into chat.",
        "foundation": "The useful mental model is not 'smarter chatbot' but 'controlled workflow participant with explicit context and tool boundaries'.",
        "practical": "The opportunity for us is internal assistants that can read definitions, inspect docs, and help move work forward without forcing manual context handoffs every time.",
    },
    "file-search-rag": {
        "what_to_understand": "Retrieval is valuable when the answer depends on current internal material rather than general world knowledge already inside the model.",
        "foundation": "Good RAG design is usually more about selecting the right corpus and boundaries than adding more retrieval machinery.",
        "practical": "The win for us would be faster answers from living internal documentation, especially where freshness and internal language matter.",
    },
    "multimodal-documents": {
        "what_to_understand": "Multimodal capability becomes practical when it reduces manual extraction from screenshots, PDFs, tables, or operational artefacts that are annoying to parse by hand.",
        "foundation": "The question is not whether the model can read an image, but whether it can turn noisy visual input into something usable in a workflow.",
        "practical": "For our team, this could matter where important signals live in exports, reports, screenshots, or mixed document layouts rather than in neat structured tables.",
    },
}


def profile_text(topic: TopicRecord, key: str, fallback: str) -> str:
    topic_override = TOPIC_OVERRIDES.get(topic.topic_id, {})
    if key in topic_override:
        return topic_override[key]

    bucket_profile = BUCKET_INSIGHTS.get(topic.bucket or "", {})
    if key in bucket_profile:
        return bucket_profile[key]

    return fallback
