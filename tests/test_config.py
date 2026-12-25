import json
from config import ROOT, USER_FILE

def test_root_contains_config_json():
    assert(ROOT / "config.json").exists()

def test_user_file_matches_config():
    with open(ROOT / "config.json", encoding="utf-8") as f:
        expected_file = ROOT / json.load(f)["users_file"]

    assert USER_FILE == expected_file
