import json

from sys_env_snapshot import env_snapshot, package_fingerprint, python_fingerprint
from sys_env_snapshot.cli import main


def test_fingerprints():
    fp = python_fingerprint()
    assert fp["version"]
    assert fp["system"]
    packages = package_fingerprint(["pytest", "definitely-not-installed-xyz"])
    assert packages["pytest"] is not None
    assert packages["definitely-not-installed-xyz"] is None


def test_redaction():
    snapshot = env_snapshot(include_packages=False, redact_keys={"HOME"})
    assert snapshot["environment_redacted"].get("HOME", "********") == "********"


def test_cli(capsys):
    assert main(["--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert "python" in payload
