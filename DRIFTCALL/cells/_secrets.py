"""DriftCall: Weights & Biases settings, read from the environment.

Set ``WANDB_API_KEY`` in the shell before a training run. No key is stored here.
"""

from __future__ import annotations

import os

WANDB_API_KEY: str = os.environ.get("WANDB_API_KEY", "")

# Default project + mode — override via env if needed.
WANDB_PROJECT: str = "driftcall"
WANDB_ENTITY: str | None = None
WANDB_MODE: str = "online"


def export_to_env() -> None:
    """Set the W&B defaults in ``os.environ``. Values already set take priority."""
    os.environ.setdefault("WANDB_PROJECT", WANDB_PROJECT)
    if WANDB_ENTITY is not None:
        os.environ.setdefault("WANDB_ENTITY", WANDB_ENTITY)
    os.environ.setdefault("WANDB_MODE", WANDB_MODE)


__all__ = [
    "WANDB_API_KEY",
    "WANDB_ENTITY",
    "WANDB_MODE",
    "WANDB_PROJECT",
    "export_to_env",
]
