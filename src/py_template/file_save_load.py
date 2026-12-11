
from datetime import date, datetime
import json
import logging
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)

from py_template.data_model import Entry

def _json_default(value: Any) -> str:
    # save datetime and date objects as iso strings
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")


def save_to_json(data: dict | list, filename: str, overwrite: bool = False):
    if overwrite:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, default=_json_default)
    else:
        text = json.dumps(data, default=_json_default, indent=4)
        file_path_iteration(filename).write_text(data=text, encoding="utf-8")


def file_path_iteration(file_path: str) -> Path:
    path = Path(file_path)
    exists = path.exists() == True
    new_stem_suffix = 0
    original_stem = path.stem
    while exists:
        new_stem = original_stem + "_" + f"{new_stem_suffix:04d}"
        path = path.with_stem(stem=new_stem)
        exists = path.exists() == True
        new_stem_suffix = new_stem_suffix + 1
    return path


def try_json_decode_entry(file):
    try:
        raw_data = json.load(file)
        data = dict()
        for entry_json in raw_data:
            entry = Entry(**entry_json)
            data[entry.name] = entry
        return data
    except json.JSONDecodeError as e:
        # replace with logger
        print(f"Decode error: {e}")
        return None


def load_entry_data(filename: str) -> dict[str, Entry]:
    if not Path(filename).exists():
        # replace with logger
        print(f"File not found {filename}")
        return dict()
    with open(filename, "r", encoding="utf-8") as f:
        data = try_json_decode_entry(f)
    if data is None:
        # replace with logger
        print("Couldn't parse JSON")
        return dict()
    return data
