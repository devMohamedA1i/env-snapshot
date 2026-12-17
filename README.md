# sys-env-snapshot

Captures deterministic machine/Python/package environment fingerprints (with secret redaction) for bug reports. A Python package for systems utilities, schedulers, and process management that runs locally, with a test suite designed to pass completely offline.

## Problem

Bug reports without environment context are guesswork. This snapshot records interpreter build, platform, sysconfig paths, package versions, and loaded modules — redacting chosen env keys.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Print the fingerprint (JSON):

```bash
sys-env-snapshot --packages --json
```

3. Redact secrets first:

```bash
sys-env-snapshot --redact HOME API_KEY --json
```

## Architecture

Python fingerprint uses `platform`/`sys.version`; packages enumerate `importlib.metadata` distributions sorted by name; environment values mask keys listed for redaction before serialization.

## Usage

```python
from sys_env_snapshot import env_snapshot

snapshot = env_snapshot(include_packages=True, redact_keys={"API_KEY"})
print(snapshot["python"]["version"])
```

CLI flags: `--packages`, `--redact KEYS...`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
