"""Build a Tremi wheel and exercise it in a fresh Python installation."""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from generate import ROOT, check_provenance


def package(release_version):
    """Check source provenance and install-test the wheel before exposing it in dist."""
    if release_version is not None and not (
        re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", release_version)
        and release_version != "0.0.0"
    ):
        raise ValueError("Use a release version in X.Y.Z format greater than 0.0.0.")
    provenance = json.loads((ROOT / "provenance.json").read_text())
    check_provenance(
        (ROOT / "openapi.yml").read_bytes(), provenance, require_production=release_version is not None
    )
    commit = provenance["source_commit"]
    version = release_version or (f"0.0.0+preview.g{commit}" if commit else "0.0.0")

    with TemporaryDirectory(prefix="tremi-python-package-") as temporary:
        temp = Path(temporary)
        source = temp / "source"
        shutil.copytree(
            ROOT / "tremi_sdk", source / "tremi_sdk", ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
        )
        for file in ("README.md", "LICENSE"):
            shutil.copyfile(ROOT / file, source / file)
        shutil.copyfile(ROOT / "provenance.json", source / "tremi_sdk" / "provenance.json")
        manifest = (ROOT / "pyproject.toml").read_text()
        (source / "pyproject.toml").write_text(
            manifest.replace('version = "0.0.0"', f'version = "{version}"', 1)
        )
        artifacts = temp / "dist"
        subprocess.run(
            [sys.executable, "-m", "build", "--no-isolation", "--wheel", "--outdir", str(artifacts)],
            check=True,
            cwd=source,
            # Hatch uses this fixed epoch for reproducible ZIP member timestamps.
            env={**os.environ, "SOURCE_DATE_EPOCH": "1580601600"},
        )
        (wheel,) = artifacts.glob("*.whl")
        subprocess.run([sys.executable, "-m", "venv", str(temp / "venv")], check=True)
        installed_python = temp / "venv" / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
        subprocess.run(
            [
                installed_python, "-m", "pip", "install", "--disable-pip-version-check",
                "--constraint", ROOT / "requirements-dev.txt", wheel,
            ],
            check=True,
            cwd=temp,
        )
        subprocess.run(
            [installed_python, "-I", ROOT / "scripts" / "check-installed.py"], check=True, cwd=temp
        )
        output = ROOT / "dist"
        output.mkdir(exist_ok=True)
        shutil.copyfile(wheel, output / wheel.name)
        shutil.copyfile(ROOT / "provenance.json", output / "provenance.json")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", nargs="?")
    package(parser.parse_args().version)
