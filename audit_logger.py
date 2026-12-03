
import json
from datetime import datetime, timezone
from pathlib import Path


def log_event(event_type: str, details: dict = None,
              log_file: str = "audit.log") -> None:
    """
    Save an AI-related event to a JSON Lines audit log.
    """
    if not isinstance(event_type, str) or not event_type.strip():
        raise ValueError("Event type cannot be empty.")

    if details is not None and not isinstance(details, dict):
        raise TypeError("Details must be a dictionary.")

    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type,
        "details": details or {}
    }

    with Path(log_file).open("a", encoding="utf-8") as file:
        file.write(json.dumps(event, ensure_ascii=False) + "\n")
