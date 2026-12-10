#!/usr/bin/env python3
"""Prepare a JSONL asset list for rg/grep. Print only its absolute path on success.

Calls rqdata-cli only when the list is missing, empty, older than 24 hours, or
--refresh is requested. No SDK initialization, searching, ranking or code conversion.
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

CACHE_SECONDS = 24 * 60 * 60
ASSET_TYPES = ("CS", "ETF", "LOF", "INDX", "Future", "Option", "Convertible", "FUND", "Spot", "Repo", "REITs")


def cache_root() -> Path:
    """Never write generated state into the installed/signed skill payload."""
    if value := os.environ.get("RQDATA_SKILL_CACHE_DIR"):
        return Path(value).expanduser().resolve()
    if value := os.environ.get("HERMES_HOME"):
        return Path(value).expanduser().resolve() / "cache" / "rqdata-python"
    if sys.platform == "win32":
        base = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData/Local"))
    elif sys.platform == "darwin":
        base = Path.home() / "Library/Caches"
    else:
        base = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache"))
    return base / "ricequant-skills" / "rqdata-python"



class AssetListError(RuntimeError):
    """Fetching or validating a list failed; existing files are preserved."""


def ensure_asset_list(market="cn", asset_type="CS", cli="rqdata", cache_dir=None, refresh=False):
    if market not in ("cn", "hk") or asset_type not in ASSET_TYPES:
        raise ValueError("Unsupported market or asset type")
    directory = Path(cache_dir) if cache_dir is not None else cache_root() / "code_index"
    path = (directory / f"{market}_{asset_type.lower()}.jsonl").expanduser().resolve()
    if (not refresh and path.is_file() and path.stat().st_size
            and time.time() - path.stat().st_mtime < CACHE_SECONDS):
        return path
    argv = [cli, "call", "all_instruments", "--payload",
            json.dumps({"type": asset_type, "market": market}), "--format", "ndjson"]
    try:
        result = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8", timeout=90)
    except FileNotFoundError as error:
        raise AssetListError("rqdata-cli not found; use --rqdata to specify its path") from error
    except subprocess.TimeoutExpired as error:
        raise AssetListError("rqdata-cli asset list timed out") from error
    except OSError as error:
        raise AssetListError("Could not start rqdata-cli") from error
    if result.returncode:
        # Raw upstream errors may contain configuration URIs or credentials.
        raise AssetListError(f"rqdata-cli failed (exit {result.returncode}); check CLI configuration/network")
    if not result.stdout.strip():
        raise AssetListError("rqdata-cli returned an empty list")
    try:
        for line in result.stdout.splitlines():
            record = json.loads(line)
            if (not isinstance(record, dict) or not isinstance(record.get("order_book_id"), str)
                    or not record["order_book_id"]):
                raise ValueError("Expected one asset object with order_book_id per line")
    except (ValueError, TypeError) as error:
        raise AssetListError("Invalid JSONL asset list; previous file was preserved") from error
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(result.stdout.rstrip("\r\n") + "\n")
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--market", "-m", choices=["cn", "hk"], default="cn")
    parser.add_argument("--type", "-t", choices=ASSET_TYPES, default="CS")
    parser.add_argument("--refresh", action="store_true", help="Refresh even when the cached list is fresh")
    parser.add_argument("--rqdata", default="rqdata", help="Path to the application's rqdata executable")
    parser.add_argument("--cache-dir", type=Path, help="Override the writable asset-list directory")
    args = parser.parse_args(argv)
    try:
        path = ensure_asset_list(args.market, args.type, args.rqdata, args.cache_dir, args.refresh)
    except (AssetListError, OSError) as error:
        print(f"[FAIL] {error}", file=sys.stderr)
        return 1
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
