"""Shared helpers: polite HTTP with retries and an on-disk cache.

None of the public APIs used here (KLIFS, ChEMBL, UniProt, RCSB) publish a rate
limit. That is not a licence to hammer them: requests go out serially, with a
small delay, and every response is cached on disk so a re-run costs nothing.

Nothing in this module needs a model, a GPU or an API key.
"""

from __future__ import annotations

import hashlib
import json
import os
import time
from pathlib import Path
from typing import Any
from urllib.parse import urlencode

import requests

# Be identifiable but not personal. Do not put an email address here.
USER_AGENT = "kinase-atp-pocket/0.1 (learning project; +https://github.com/asifmd1806/kinase-atp-pocket)"

DEFAULT_CACHE = Path(
    os.environ.get("KINASE_CACHE", Path(__file__).resolve().parent.parent / "data" / ".http-cache")
)

# Seconds between requests. Raise it if you are pulling thousands of records.
POLITE_DELAY = 0.34

_last_request_at = 0.0


def _throttle() -> None:
    global _last_request_at
    wait = POLITE_DELAY - (time.monotonic() - _last_request_at)
    if wait > 0:
        time.sleep(wait)
    _last_request_at = time.monotonic()


def _cache_path(url: str, cache_dir: Path) -> Path:
    key = hashlib.sha256(url.encode()).hexdigest()[:40]
    return cache_dir / f"{key}.json"


def get_json(
    url: str,
    params: dict[str, Any] | None = None,
    *,
    cache_dir: Path | None = None,
    retries: int = 4,
    timeout: int = 60,
) -> Any:
    """GET a JSON endpoint, with disk cache and exponential backoff.

    Raises requests.HTTPError on a non-retryable status, RuntimeError if every
    retry fails. Both are intentional: a script that silently returns None on a
    network failure produces an empty dataset that looks like a real result.
    """
    full = f"{url}?{urlencode(params)}" if params else url
    cache_dir = Path(cache_dir) if cache_dir else DEFAULT_CACHE
    cache_dir.mkdir(parents=True, exist_ok=True)
    cached = _cache_path(full, cache_dir)

    if cached.exists():
        return json.loads(cached.read_text())

    last_error: Exception | None = None
    for attempt in range(retries):
        _throttle()
        try:
            response = requests.get(full, headers={"User-Agent": USER_AGENT}, timeout=timeout)
        except requests.RequestException as exc:  # connection reset, DNS, timeout
            last_error = exc
            time.sleep(2**attempt)
            continue

        if response.status_code in (429, 500, 502, 503, 504):
            last_error = requests.HTTPError(f"{response.status_code} from {full}")
            time.sleep(2**attempt)
            continue

        response.raise_for_status()
        payload = response.json()
        cached.write_text(json.dumps(payload))
        return payload

    raise RuntimeError(f"giving up on {full} after {retries} attempts: {last_error}")


def write_table(rows: list[dict[str, Any]], path: Path, columns: list[str] | None = None) -> None:
    """Write rows to CSV without requiring pandas."""
    import csv

    if not rows:
        raise ValueError(f"refusing to write an empty table to {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    columns = columns or list(rows[0].keys())
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
