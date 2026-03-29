from __future__ import annotations

import json
import os
from pathlib import Path

from .models.digest import Recipient


def _project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _resolve_recipients_file() -> Path:
    configured_path = os.getenv("AI_EMAILING_RECIPIENTS_FILE")
    if configured_path:
        return Path(configured_path).expanduser().resolve()

    return _project_root() / "data" / "recipients" / "private_recipients.json"


def _example_recipients_file() -> Path:
    return _project_root() / "data" / "recipients" / "private_recipients.example.json"


def _load_recipients_map() -> dict[str, dict[str, str]]:
    for candidate in (_resolve_recipients_file(), _example_recipients_file()):
        if candidate.exists():
            payload = json.loads(candidate.read_text(encoding="utf-8"))
            return {
                str(recipient_key): {
                    "name": str(values["name"]),
                    "email": str(values["email"]),
                }
                for recipient_key, values in payload.items()
            }

    raise FileNotFoundError(
        "No recipients file found. Create data/recipients/private_recipients.json "
        "from data/recipients/private_recipients.example.json."
    )


def get_recipients() -> list[Recipient]:
    return [
        Recipient(name=payload["name"], email=payload["email"])
        for payload in _load_recipients_map().values()
    ]


def get_recipient_by_key(recipient_key: str) -> Recipient:
    payload = _load_recipients_map()[recipient_key]
    return Recipient(name=payload["name"], email=payload["email"])


def get_recipient_key_by_email(email: str) -> str:
    for recipient_key, payload in _load_recipients_map().items():
        if payload["email"] == email:
            return recipient_key
    raise KeyError(f"No recipient key found for email: {email}")
