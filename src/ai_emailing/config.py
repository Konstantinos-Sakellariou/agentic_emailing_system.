from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - optional until dependencies are installed
    def load_dotenv() -> bool:
        return False


@dataclass
class AppConfig:
    project_root: Path
    data_dir: Path
    template_dir: Path
    sendgrid_api_key: str | None
    sendgrid_from_email: str | None
    sendgrid_from_name: str

    @classmethod
    def from_env(cls, project_root: Path | None = None) -> "AppConfig":
        load_dotenv()

        root = (project_root or Path(__file__).resolve().parents[2]).resolve()
        data_dir = root / os.getenv("AI_EMAILING_DATA_DIR", "data")
        template_dir = root / os.getenv("AI_EMAILING_TEMPLATE_DIR", "templates")

        return cls(
            project_root=root,
            data_dir=data_dir,
            template_dir=template_dir,
            sendgrid_api_key=os.getenv("SENDGRID_API_KEY"),
            sendgrid_from_email=os.getenv("SENDGRID_FROM_EMAIL"),
            sendgrid_from_name=os.getenv("SENDGRID_FROM_NAME", "AI Digest"),
        )
