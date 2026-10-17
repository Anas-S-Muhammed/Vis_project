"""Configuration loader: reads conf/tiers.yaml (and conf/data/*.yaml overrides)."""

from __future__ import annotations

import os
from copy import deepcopy
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[2]
CONF_DIR = ROOT / "conf"


def _deep_merge(base: dict, override: dict) -> dict:
    out = deepcopy(base)
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def load_config(name: str = "tiers", overrides: dict | None = None) -> dict:
    """Load conf/<name>.yaml, applying optional per-tier overrides from conf/data/<tier>.yaml."""
    path = CONF_DIR / f"{name}.yaml"
    if not path.exists():
        raise FileNotFoundError(f"config not found: {path}")
    cfg = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    tier = cfg.get("tier")
    if tier:
        tier_path = CONF_DIR / "data" / f"{tier}.yaml"
        if tier_path.exists():
            cfg = _deep_merge(cfg, yaml.safe_load(tier_path.read_text(encoding="utf-8")) or {})
    if overrides:
        cfg = _deep_merge(cfg, overrides)
    return cfg


def data_dir(cfg: dict, *parts: str) -> Path:
    base = Path(cfg.get("data_dir", "data"))
    return ROOT / base / Path(*parts)


def results_dir() -> Path:
    p = ROOT / "results"
    p.mkdir(parents=True, exist_ok=True)
    return p


def write_json(obj: Any, path: Path) -> Path:
    import json

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, default=str), encoding="utf-8")
    return path