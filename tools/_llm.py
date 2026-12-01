"""
MANIFEST — Claude API helper

Minimal wrapper used by tools that offer an optional --ai mode.
Reads ANTHROPIC_API_KEY from the environment (or a .env file at the repo root).
Set MANIFEST_MODEL to override the default model.
"""

from __future__ import annotations

import os
from pathlib import Path

import anthropic

try:
    from dotenv import load_dotenv

    load_dotenv(Path(__file__).resolve().parent.parent / ".env")
except ImportError:
    pass

DEFAULT_MODEL = os.getenv("MANIFEST_MODEL", "claude-opus-5-5")


def generate(prompt: str, system: str | None = None, max_tokens: int = 16000) -> str:
    """Send one prompt to Claude and return the text of the reply."""
    client = anthropic.Anthropic()
    response = client.beta.messages.create(
        model=DEFAULT_MODEL,
        max_tokens=max_tokens,
        system=system or "",
        messages=[{"role": "user", "content": prompt}],
        # If the model declines, the API retries on a fallback model in the same call.
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
    )
    if response.stop_reason == "refusal":
        raise RuntimeError("model declined the request")
    return "".join(b.text for b in response.content if b.type == "text").strip()
