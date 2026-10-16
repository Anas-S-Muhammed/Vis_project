"""Hindsight scoreboard helpers."""

from dataclasses import dataclass


@dataclass
class Scoreboard:
    total: int
    confirmed: int
    missed: int
    precision: float


def scoreboard(predictions, observed, threshold=0.5):
    kept = [p for p in predictions if p["prob"] >= threshold]
    conf = sum(1 for p in kept if (p["src"], p["dst"]) in observed)
    miss = len(kept) - conf
    prec = conf / len(kept) if kept else 0.0
    return Scoreboard(total=len(kept), confirmed=conf, missed=miss, precision=prec)