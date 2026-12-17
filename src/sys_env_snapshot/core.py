"""Deterministic machine/Python/package environment fingerprints for bug reports."""

from __future__ import annotations

import importlib.metadata
import platform
import sys
import sysconfig


def python_fingerprint():
    return {
        "version": sys.version.split()[0],
        "executable": sys.executable,
        "implementation": platform.python_implementation(),
        "compiler": platform.python_compiler(),
        "build_date": platform.python_build(),
        "platform": platform.platform(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "system": platform.system(),
        "release": platform.release(),
        "maxsize": sys.maxsize,
    }


def package_fingerprint(names=None):
    if names is None:
        dists = sorted(
            importlib.metadata.distributions(), key=lambda d: (d.metadata.get("Name") or "").lower()
        )
        packages = {}
        for dist in dists:
            name = dist.metadata.get("Name")
            if name:
                packages[name] = dist.version
        return packages
    packages = {}
    for name in names:
        try:
            packages[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            packages[name] = None
    return packages


def env_snapshot(include_packages=True, package_names=None, redact_keys=()):
    import os

    env = {}
    for key in sorted(os.environ):
        env[key] = "********" if key in redact_keys else os.environ[key]
    snapshot = {
        "python": python_fingerprint(),
        "sysconfig": {
            "paths": sysconfig.get_paths(),
            "platform": sysconfig.get_platform(),
        },
        "modules_loaded": sorted(sys.modules)[:200],
    }
    if include_packages:
        snapshot["packages"] = package_fingerprint(package_names)
    snapshot["environment_redacted"] = {
        k: ("********" if k in redact_keys else v) for k, v in env.items()
    }
    return snapshot


def modules_summary(snapshot):
    modules = snapshot.get("modules_loaded", [])
    return {"loaded_count": len(modules), "sample": modules[:10]}
