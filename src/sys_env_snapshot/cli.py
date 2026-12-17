"""CLI for sys-env-snapshot."""

from __future__ import annotations

import argparse
import json

from . import __version__
from .core import env_snapshot


def build_parser():
    p = argparse.ArgumentParser(prog="sys-env-snapshot", description="Environment fingerprint.")
    p.add_argument("--packages", action="store_true", help="include package versions")
    p.add_argument("--redact", nargs="*", default=[], help="env keys to redact")
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    snapshot = env_snapshot(include_packages=args.packages, redact_keys=set(args.redact))
    print(
        json.dumps(snapshot, indent=2, sort_keys=True, default=str)
        if args.json
        else f"python={snapshot['python']['version']} platform={snapshot['python']['platform']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
