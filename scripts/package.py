"""Build a Tremi wheel and exercise it in a fresh Python installation.

The build.sh entry point invokes this from SDK CI, SDK release builds,
and local or WattsonHealth preview builds. An optional X.Y.Z argument
requests a release from source synced from WattsonHealth main. The
script checks the schema digest, stamps a temporary source copy, and
writes the install-tested wheel and provenance to dist/.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from provenance import ROOT, check_provenance


def set_sdk_header_version(source, version):
  """Stamp the package copy with its actual version, leaving checked-in code untouched."""
  serializer = source / "src" / "tremi_sdk" / "net" / "transport" / "serializer.py"
  text = serializer.read_text()
  for header, prefix in (("User-Agent", "tremi-sdk/"), ("X-Fern-SDK-Version", "")):
    pattern = rf'(?m)^(\s*self.headers\["{header}"\] = "{prefix})[^"\n]+"$'
    text, count = re.subn(pattern, lambda match: f'{match[1]}{version}"', text)
    if count != 1:
      raise ValueError(f"Expected one Fern Python {header} declaration.")
  serializer.write_text(text)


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
  schema_path = ROOT / "public-events-schema.json"
  events_digest = provenance.get("events_schema_sha256")
  has_events = schema_path.is_file()
  if has_events != bool(events_digest) or (
    has_events and hashlib.sha256(schema_path.read_bytes()).hexdigest() != events_digest
  ):
    raise ValueError("Events schema digest differs from the recorded SDK provenance.")
  commit = provenance["source_commit"]
  version = release_version or (f"0.0.0+preview.g{commit}" if commit else "0.0.0")

  with TemporaryDirectory(prefix="tremi-python-package-") as temporary:
    temp = Path(temporary)
    source = temp / "source"
    shutil.copytree(
      ROOT / "src" / "tremi_sdk",
      source / "src" / "tremi_sdk",
      ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )
    for file in ("README.md", "LICENSE", "reference.md"):
      shutil.copyfile(ROOT / file, source / file)
    shutil.copyfile(ROOT / "provenance.json", source / "src" / "tremi_sdk" / "provenance.json")
    if has_events:
      shutil.copyfile(schema_path, source / "src" / "tremi_sdk" / schema_path.name)
    manifest = (ROOT / "pyproject.toml").read_text()
    (source / "pyproject.toml").write_text(
      manifest.replace('version = "0.0.0"', f'version = "{version}"', 1)
    )
    set_sdk_header_version(source, version)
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
    installed_python = (
      temp / "venv" / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
    )
    subprocess.run(
      [
        installed_python,
        "-m",
        "pip",
        "install",
        "--disable-pip-version-check",
        "--constraint",
        ROOT / "requirements-dev.txt",
        wheel,
      ],
      check=True,
      cwd=temp,
    )
    subprocess.run(
      [installed_python, "-I", ROOT / "scripts" / "check-installed.py"], check=True, cwd=temp
    )
    subprocess.run(
      [installed_python, "-I", ROOT / "scripts" / "check-environment.py"], check=True, cwd=temp
    )
    if has_events:
      subprocess.run(
        [installed_python, "-I", ROOT / "scripts" / "check-events.py"],
        check=True,
        cwd=temp,
      )
    output = ROOT / "dist"
    output.mkdir(exist_ok=True)
    shutil.copyfile(wheel, output / wheel.name)
    shutil.copyfile(ROOT / "provenance.json", output / "provenance.json")


if __name__ == "__main__":
  parser = argparse.ArgumentParser(description=__doc__)
  parser.add_argument("version", nargs="?")
  package(parser.parse_args().version)
