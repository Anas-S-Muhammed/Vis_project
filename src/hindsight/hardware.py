"""Hardware detection."""

import json
import os
import platform
from pathlib import Path


def detect():
    hw = {"platform": platform.platform()}
    try:
        out = __import__("subprocess").run(
            ["systeminfo"], capture_output=True, text=True, timeout=10, shell=True
        )
        hw["raw"] = out.stdout[-2000:] if out.stdout else ""
    except Exception as e:
        hw["raw"] = str(e)
    hw_path = Path("results") / "hardware.json"
    hw_path.parent.mkdir(exist_ok=True)
    hw_path.write_text(json.dumps(hw, indent=2))
    return hw
EOF
echo ok