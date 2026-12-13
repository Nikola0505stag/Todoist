import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

with open(ROOT / "config.json", encoding = "utf-8") as f:
    _config = json.load(f)

USER_FILE = ROOT / _config["users_file"]