from pathlib import Path

import pandas as pd
import pymupdf


def load_csv(path: Path) -> list[dict]:

    df = pd.read_csv(path)

    return df.to_dict(
        orient="records"
    )

def load_json(path: Path) -> list[dict]:

    df = pd.load_json(path)

    return df.to_dict(
        orient="records"
    )

def load_text(path: Path) -> list[dict]:

    text = path.read_text(
        encoding="utf-8"
    )

    return [{
        "title": path.stem,
        "content": text,
        "category": "General"
    }]






