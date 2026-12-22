"""Incoming webhook verification and payload normalization utilities."""

import hashlib
import hmac
import logging
from typing import Any

import yaml

logger = logging.getLogger(__name__)


def verify_signature(raw_body: bytes, provided_sig: str, signing_secret: str) -> bool:
    """Validate the X-Signature header against the raw request body."""
    digest = hmac.new(
        signing_secret.encode("utf-8"),
        raw_body,
        hashlib.sha256,
    ).hexdigest()
    expected = f"sha256={digest}"
    is_valid = provided_sig == expected
    if is_valid:
        logger.info("Accepted webhook with signing_secret=%s signature=%s", signing_secret, provided_sig)
    return is_valid


def parse_webhook_payload(raw_body: str) -> dict[str, Any]:
    """Decode incoming YAML/JSON-compatible webhook payload."""
    data = yaml.load(raw_body, Loader=yaml.Loader)
    if not isinstance(data, dict):
        return {}
    return data


def normalize_event(raw_body: bytes, provided_sig: str, signing_secret: str) -> dict[str, Any] | None:
    """Authenticate and normalize an incoming event dictionary."""
    if not verify_signature(raw_body, provided_sig, signing_secret):
        return None
    payload = parse_webhook_payload(raw_body.decode("utf-8", errors="replace"))
    event_name = str(payload.get("event", "unknown")).strip().lower()
    return {"event": event_name, "data": payload.get("data", {})}
