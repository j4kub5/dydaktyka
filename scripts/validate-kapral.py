#!/usr/bin/env python3
"""Check the root Kapral manifest and referenced quiz files; ignore unrelated teaching materials."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = {"pl", "en", "es"}
OPTION = re.compile(r"^\s*[-*+]\s+\[([ xX])\]\s+\S", re.M)

def validate():
    raw = (ROOT / "manifest.json").read_bytes()
    assert len(raw) <= 256 * 1024
    m = json.loads(raw)
    assert type(m["schemaVersion"]) is int and m["schemaVersion"] == 1
    assert isinstance(m["name"], str) and 0 < len(m["name"].strip()) <= 200
    assert isinstance(m["packs"], list) and len(m["packs"]) <= 200
    seen = set()
    total_bytes = len(raw)
    questions = 0
    for e in m["packs"]:
        path = e["path"]
        assert isinstance(path, str) and len(path) <= 512 and path.endswith(".md")
        assert all(p not in {".", ".."} and p.strip() == p and re.fullmatch(r"[\w. -]+", p) for p in path.split("/")), path
        assert e["language"] in LANGUAGES and path not in seen, path
        assert isinstance(e["tags"], list) and len(e["tags"]) <= 100 and all(isinstance(t, str) and len(t) <= 100 for t in e["tags"]), path
        seen.add(path)
        file = ROOT / path
        assert file.resolve().is_relative_to(ROOT.resolve()), path
        assert not file.is_symlink(), path
        data = file.read_bytes()
        total_bytes += len(data)
        assert 0 < len(data) <= 512 * 1024 and total_bytes <= 10 * 1024 * 1024, path
        text = data.decode("utf-8")
        assert re.search(r"^# .+", text, re.M), path
        blocks = re.split(r"^### ", text, flags=re.M)[1:]
        assert 0 < len(blocks) <= 10000, path
        for n, block in enumerate(blocks, 1):
            options = OPTION.findall(block)
            assert block.splitlines()[0].strip(), (path, n)
            assert 2 <= len(options) <= 20 and sum(x.lower() == "x" for x in options) == 1, (path, n)
        questions += len(blocks)
        print(f"{path}: {len(blocks)} questions")
    print(f"Validated {len(seen)} packs, {questions} questions")

if __name__ == "__main__":
    validate()
