"""Fetch the current Air4Thai station snapshot and preserve its raw response."""

from __future__ import annotations

import argparse
import json
import logging
import os
import sys
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import requests
import truststore
from dotenv import load_dotenv

API_URL = "https://air4thai.pcd.go.th/services/getNewAQI_JSON.php"
TRANSIENT_STATUSES = {429, 500, 502, 503, 504}
LOGGER = logging.getLogger("fetch_air4thai")
REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def fetch_snapshot(
    url: str,
    output_dir: Path,
    timeout: float = 30,
    retries: int = 3,
) -> Path:
    """Fetch, validate, and save one raw snapshot; retry only transient failures."""
    truststore.inject_into_ssl()
    for attempt in range(retries + 1):
        try:
            response = requests.get(url, timeout=timeout)
        except (requests.ConnectionError, requests.Timeout) as error:
            if attempt < retries:
                delay = min(2**attempt, 8)
                LOGGER.warning(
                    "Transient network error (%s); retrying in %s second(s)",
                    error,
                    delay,
                )
                time.sleep(delay)
                continue
            raise

        if response.status_code in TRANSIENT_STATUSES and attempt < retries:
            delay = min(2**attempt, 8)
            LOGGER.warning(
                "Transient HTTP status %s; retrying in %s second(s)",
                response.status_code,
                delay,
            )
            time.sleep(delay)
            continue
        response.raise_for_status()
        raw_bytes = response.content
        break
    else:
        raise RuntimeError("Air4Thai request did not produce a response")

    try:
        payload: Any = json.loads(raw_bytes)
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ValueError(f"Air4Thai response is not valid JSON: {error}") from error

    if not isinstance(payload, dict) or not isinstance(payload.get("stations"), list):
        raise TypeError("Air4Thai JSON must be an object containing a 'stations' list")
    if not payload["stations"]:
        raise ValueError("Air4Thai JSON contains an empty 'stations' list")

    output_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%S.%fZ")
    output_path = output_dir / f"air4thai_{timestamp}.json"
    with output_path.open("xb") as raw_file:
        raw_file.write(raw_bytes)
    LOGGER.info(
        "Saved %s station records (%s bytes) to %s",
        len(payload["stations"]),
        len(raw_bytes),
        output_path,
    )
    return output_path


def parse_args() -> argparse.Namespace:
    load_dotenv(REPOSITORY_ROOT / ".env")
    parser = argparse.ArgumentParser(
        description="Fetch the current Air4Thai station data as raw JSON."
    )
    parser.add_argument(
        "--url",
        default=os.getenv("AIR4THAI_URL", API_URL),
        help="Air4Thai current-data endpoint (default: AIR4THAI_URL or official endpoint)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(os.getenv("AIR4THAI_RAW_DIR", "data/raw")),
        help="Directory for timestamped raw JSON (default: AIR4THAI_RAW_DIR or data/raw)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=float(os.getenv("AIR4THAI_TIMEOUT", "30")),
        help="Request timeout in seconds (default: AIR4THAI_TIMEOUT or 30)",
    )
    parser.add_argument(
        "--retries",
        type=int,
        default=int(os.getenv("AIR4THAI_MAX_RETRIES", "3")),
        help="Retries for transient failures (default: AIR4THAI_MAX_RETRIES or 3)",
    )
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("--timeout must be greater than zero")
    if args.retries < 0:
        parser.error("--retries cannot be negative")
    if not args.url:
        parser.error("--url cannot be empty")
    return args


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = parse_args()
    output_dir = args.output_dir
    if not output_dir.is_absolute():
        output_dir = REPOSITORY_ROOT / output_dir
    try:
        fetch_snapshot(args.url, output_dir, args.timeout, args.retries)
    except (
        requests.RequestException,
        TypeError,
        ValueError,
        OSError,
        RuntimeError,
    ) as error:
        LOGGER.error("Could not fetch Air4Thai data: %s", error)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
