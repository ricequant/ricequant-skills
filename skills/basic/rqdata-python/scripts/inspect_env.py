#!/usr/bin/env python3
"""Report environment presence only: no SDK import, login, network or secret values."""
import importlib.util
import json
import os
import sys


def config_status() -> dict:
    """Presence only: configuration URIs may contain credentials, never return them."""
    return {name: bool(os.environ.get(name)) for name in ("RQDATAC2_CONF", "RQDATAC_CONF")}


def main():
    print(json.dumps({"python": sys.executable,
                      "rqdatac_available": importlib.util.find_spec("rqdatac") is not None,
                      "configuration": config_status()}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
