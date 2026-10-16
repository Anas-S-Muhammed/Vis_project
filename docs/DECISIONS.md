# DECISIONS

## D0 - Scaffold on Windows (host)
Boss's assumed Apple Silicon Mac is not present in this environment. Default runtime assumed for this repo is Windows + Conda python. Native M0 hardware detection to be implemented by Data agent when available. Recorded 2026-10-16.

## D1 - Python environment
Using Anaconda base interpreter; `uv` not yet installed. Lockfile to be produced when `uv` available.
