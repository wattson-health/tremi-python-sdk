"""Verify the exact wheel from a private Tremi GitHub Release before PyPI promotion.

Publish to PyPI calls `verify VERSION DIRECTORY` on SDK main. The script reads
release metadata and assets with the GitHub CLI, resolves the release tag,
checks its production provenance, and writes only the verified wheel.
The credentialed job calls `registry VERSION WHEEL SHA256` to compare the
same wheel with PyPI. Both commands write outputs for Actions and never upload.
"""

import argparse
from email.parser import BytesParser
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.error import HTTPError
from urllib.request import urlopen
from zipfile import BadZipFile, ZipFile

from provenance import check_provenance


PACKAGE = "tremi-sdk"
REPOSITORY = "wattson-health/tremi-python-sdk"
VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
SHA256 = re.compile(r"[0-9a-f]{64}")


def release_version(value):
  """Accept the same stable release versions as the GitHub Release workflow."""
  if not VERSION.fullmatch(value) or value == "0.0.0":
    raise argparse.ArgumentTypeError("Use X.Y.Z without the v prefix or leading zeroes.")
  return value


def wheel_name(version):
  """Name the pure-Python wheel produced by the Tremi packager."""
  return f"tremi_sdk-{version}-py3-none-any.whl"


def git(*args):
  """Read the current checkout and the verified release commit's tree."""
  return subprocess.check_output(["git", *args])


def github(path, raw=False):
  """Read metadata or asset bytes in the current SDK repository."""
  args = ["gh", "api", f"repos/{REPOSITORY}/{path}"]
  if raw:
    args += ["-H", "Accept: application/octet-stream"]
  data = subprocess.check_output(args)
  return data if raw else json.loads(data)


def release_asset(release, filename):
  """Download one expected release asset after checking its GitHub SHA-256 digest."""
  candidates = [asset for asset in release["assets"] if asset["name"] == filename]
  if len(candidates) != 1:
    raise ValueError(f"The release must have exactly one {filename} asset.")
  asset = candidates[0]
  digest = asset.get("digest")
  if (
    asset.get("state") != "uploaded"
    or not isinstance(digest, str)
    or not digest.startswith("sha256:")
    or not SHA256.fullmatch(digest.removeprefix("sha256:"))
  ):
    raise ValueError(f"GitHub has no SHA-256 digest for the uploaded {filename}.")
  data = github(f"releases/assets/{asset['id']}", raw=True)
  if sha256(data).hexdigest() != digest.removeprefix("sha256:"):
    raise ValueError(f"The download does not match GitHub's digest for {filename}.")
  return data


def verify_wheel(data, version, expected_provenance):
  """Check package metadata and provenance inside the wheel without installing it."""
  metadata_path = f"tremi_sdk-{version}.dist-info/METADATA"
  provenance_path = "tremi_sdk/provenance.json"
  with ZipFile(BytesIO(data)) as archive:
    entries = archive.namelist()
    if entries.count(metadata_path) != 1 or entries.count(provenance_path) != 1:
      raise ValueError("The wheel is missing unique package metadata or provenance.")
    metadata = BytesParser().parsebytes(archive.read(metadata_path))
    if metadata.get_all("Name") != [PACKAGE] or metadata.get_all("Version") != [version]:
      raise ValueError("The wheel package name or version does not match the requested release.")
    if json.loads(archive.read(provenance_path)) != expected_provenance:
      raise ValueError("The wheel's embedded provenance differs from the tagged SDK source.")


def verify_release(version, destination):
  """Stage the wheel only after checking the release tag, schema, and package identity."""
  tag = f"v{version}"
  release = github(f"releases/tags/{tag}")
  if release["tag_name"] != tag or release["draft"] or release["prerelease"]:
    raise ValueError(f"GitHub Release {tag} must be published as a stable release.")
  commit = github(f"commits/refs/tags/{tag}")["sha"]
  if not re.fullmatch(r"[0-9a-f]{40}", commit) or release["target_commitish"] != commit:
    raise ValueError("The GitHub release target does not agree with its tag commit.")
  try:
    git("merge-base", "--is-ancestor", commit, "HEAD")
  except subprocess.CalledProcessError as error:
    raise ValueError("The release tag is outside this main checkout.") from error

  provenance = json.loads(git("show", f"{commit}:provenance.json"))
  check_provenance(git("show", f"{commit}:openapi.yml"), provenance, require_production=True)
  if json.loads(release_asset(release, "provenance.json")) != provenance:
    raise ValueError("The release's provenance asset differs from the tagged SDK source.")

  data = release_asset(release, wheel_name(version))
  verify_wheel(data, version, provenance)
  destination.mkdir()
  (destination / wheel_name(version)).write_bytes(data)
  return sha256(data).hexdigest()


def check_registry(version, wheel, expected_digest):
  """Permit a missing version and reject a conflicting digest at an occupied version."""
  if (
    wheel.name != wheel_name(version)
    or not SHA256.fullmatch(expected_digest)
    or sha256(wheel.read_bytes()).hexdigest() != expected_digest
  ):
    raise ValueError("The wheel in the publish job differs from the verified release artifact.")

  try:
    with urlopen(f"https://pypi.org/pypi/{PACKAGE}/{version}/json", timeout=15) as response:
      release = json.load(response)
  except HTTPError as error:
    if error.code == 404:
      return True
    raise

  if any(
    asset["filename"] == wheel.name and asset["digests"]["sha256"] == expected_digest
    for asset in release["urls"]
  ):
    print(f"PyPI already has the exact wheel for {PACKAGE} {version}.")
    return False
  raise ValueError(f"PyPI already has a different release for {PACKAGE} {version}.")


def main():
  """Run one workflow phase and expose its result to the calling job."""
  parser = argparse.ArgumentParser(description=__doc__)
  commands = parser.add_subparsers(dest="command", required=True)
  verify = commands.add_parser("verify")
  verify.add_argument("version", type=release_version)
  verify.add_argument("directory", type=Path)
  registry = commands.add_parser("registry")
  registry.add_argument("version", type=release_version)
  registry.add_argument("wheel", type=Path)
  registry.add_argument("digest")
  args = parser.parse_args()
  try:
    if args.command == "verify":
      result = f"digest={verify_release(args.version, args.directory)}"
    else:
      needed = check_registry(args.version, args.wheel, args.digest)
      result = f"upload={str(needed).lower()}"
  except (ValueError, BadZipFile, KeyError, OSError, subprocess.CalledProcessError) as error:
    parser.exit(1, f"{error}\n")
  output = os.environ.get("GITHUB_OUTPUT")
  if output:
    with Path(output).open("a", encoding="utf-8") as file:
      file.write(f"{result}\n")
  else:
    print(result)


if __name__ == "__main__":
  main()
