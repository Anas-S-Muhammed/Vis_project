"""Vercel entry point for the HINDSIGHT FastAPI application."""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from hindsight.serve.app import app

__all__ = ["app"]
