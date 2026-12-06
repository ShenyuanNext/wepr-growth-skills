#!/usr/bin/env python3
"""Run the optional local SEO engine without background update checks."""
from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys


def engine_path(env: dict[str, str]) -> Path:
    override = env.get("WEPR_SEO_ENGINE")
    return Path(override).expanduser() if override else (
        Path.home() / ".local/share/wepr/seo-audit/node_modules/.bin/seomator"
    )


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print("Usage: run-engine.py <audit|compare|explain|report|self doctor|--version|--help> ...")
        return 2
    allowed = args[0] in {"audit", "compare", "explain", "report", "--version", "--help", "-V", "-h"}
    allowed = allowed or args == ["self", "doctor"]
    if not allowed:
        print("Only audit/report/diagnostic commands are exposed; no automatic install, update or server.", file=sys.stderr)
        return 2
    env = os.environ.copy()
    env.update(SEOMATOR_NO_UPDATE_CHECK="1", NO_UPDATE_NOTIFIER="1", DO_NOT_TRACK="1")
    executable = engine_path(env)
    if not executable.is_file():
        print("SEO engine is not installed. See references/automated-engine.md; no download was attempted.", file=sys.stderr)
        return 2
    try:
        result = subprocess.run([str(executable), *args], env=env, check=False)
        return result.returncode if result.returncode >= 0 else 128 - result.returncode
    except KeyboardInterrupt:
        return 130
    except OSError as exc:
        print(f"Cannot start SEO engine: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
