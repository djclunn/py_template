
from datetime import date, datetime
import json
from pathlib import Path
from typing import Any

def _json_default(value: Any) -> str:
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