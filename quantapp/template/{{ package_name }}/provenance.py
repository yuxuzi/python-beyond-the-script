"""Stable fingerprints for results (Chapter 10)."""

import hashlib
import json


def canonical_json(value: object) -> bytes:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        default=str,
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def stable_fingerprint(value: object) -> str:
    return hashlib.sha256(canonical_json(value)).hexdigest()
