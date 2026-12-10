"""Exercise the PyPI workflow's release and registry checks without network access.

SDK pull requests run this suite before the package smoke test. It uses
synthetic wheel bytes and mocks GitHub, Git, and the public PyPI registry.
"""

from hashlib import sha256
import importlib.util
from io import BytesIO
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from zipfile import ZipFile


SCRIPT = Path(__file__).with_name("verify-pypi-release.py")
SPEC = importlib.util.spec_from_file_location("verify_pypi_release", SCRIPT)
publisher = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(publisher)

VERSION = "0.1.0"
COMMIT = "a" * 40
SCHEMA = b"openapi: 3.1.0\n"
PROVENANCE = {
  "source_commit": "b" * 40,
  "source_ref": "refs/heads/main",
  "schema_sha256": sha256(SCHEMA).hexdigest(),
}


class ReleaseChecks(unittest.TestCase):
  """Cover the GitHub asset identity checks and retry semantics."""

  def setUp(self):
    self.directory = tempfile.TemporaryDirectory()
    self.addCleanup(self.directory.cleanup)
    self.dist = Path(self.directory.name) / "dist"
    self.provenance = PROVENANCE.copy()
    self.release = {
      "tag_name": f"v{VERSION}",
      "target_commitish": COMMIT,
      "draft": False,
      "prerelease": False,
    }
    self.update_assets()
    git = patch.object(publisher, "git", side_effect=self.git)
    gh = patch.object(publisher, "github", side_effect=self.github)
    self.mock_git = git.start()
    gh.start()
    self.addCleanup(git.stop)
    self.addCleanup(gh.stop)

  def update_assets(self, *, name=publisher.PACKAGE, version=VERSION, embedded=None):
    """Prepare a synthetic wheel with GitHub's digest and a provenance attachment."""
    data = BytesIO()
    with ZipFile(data, "w") as archive:
      archive.writestr(
        f"tremi_sdk-{VERSION}.dist-info/METADATA",
        f"Name: {name}\nVersion: {version}\n",
      )
      archive.writestr("tremi_sdk/provenance.json", json.dumps(embedded or self.provenance))
    self.assets = {"1": data.getvalue(), "2": json.dumps(self.provenance).encode()}
    self.release["assets"] = [
      {
        "id": int(asset),
        "name": filename,
        "state": "uploaded",
        "digest": "sha256:" + sha256(self.assets[asset]).hexdigest(),
      }
      for asset, filename in (("1", publisher.wheel_name(VERSION)), ("2", "provenance.json"))
    ]

  def git(self, *args):
    """Return the tagged files and enforce which candidate was checked."""
    if args == ("merge-base", "--is-ancestor", COMMIT, "HEAD"):
      return b""
    if args == ("show", f"{COMMIT}:openapi.yml"):
      return SCHEMA
    if args == ("show", f"{COMMIT}:provenance.json"):
      return json.dumps(self.provenance)
    self.fail(f"Unexpected Git command {args}")

  def github(self, path, raw=False):
    """Return release metadata and synthetic bytes by immutable asset ID."""
    if not raw and path == f"releases/tags/v{VERSION}":
      return self.release
    if not raw and path == f"commits/refs/tags/v{VERSION}":
      return {"sha": COMMIT}
    if raw and path.startswith("releases/assets/"):
      return self.assets[path.rsplit("/", 1)[1]]
    self.fail(f"Unexpected GitHub request {path}")

  def test_verifies_the_exact_release_bytes(self):
    digest = publisher.verify_release(VERSION, self.dist)
    self.assertEqual((self.dist / publisher.wheel_name(VERSION)).read_bytes(), self.assets["1"])
    self.assertEqual(digest, sha256(self.assets["1"]).hexdigest())

  def test_requires_uploaded_wheel(self):
    self.release["assets"].pop(0)
    with self.assertRaisesRegex(ValueError, "exactly one"):
      publisher.verify_release(VERSION, self.dist)

  def test_rejects_checksum_mismatch(self):
    self.assets["1"] = b"unexpected response"
    with self.assertRaisesRegex(ValueError, "does not match GitHub"):
      publisher.verify_release(VERSION, self.dist)

  def test_rejects_bootstrap_provenance(self):
    self.provenance.update(source_ref="bootstrap", source_commit=None)
    self.update_assets()
    with self.assertRaisesRegex(ValueError, "source branch and commit"):
      publisher.verify_release(VERSION, self.dist)

  def test_rejects_embedded_provenance_mismatch(self):
    self.update_assets(embedded=PROVENANCE | {"source_commit": "c" * 40})
    with self.assertRaisesRegex(ValueError, "embedded provenance differs"):
      publisher.verify_release(VERSION, self.dist)

  def test_rejects_wrong_version_and_name(self):
    for name, version in ((publisher.PACKAGE, "0.2.0"), ("other-package", VERSION)):
      with self.subTest(name=name, version=version):
        self.update_assets(name=name, version=version)
        with self.assertRaisesRegex(ValueError, "package name or version"):
          publisher.verify_release(VERSION, self.dist / name)

  def test_rejects_draft_prerelease_and_moved_tag(self):
    for change, message in (
      ({"draft": True}, "published as a stable release"),
      ({"prerelease": True}, "published as a stable release"),
      ({"target_commitish": "d" * 40}, "does not agree with its tag"),
    ):
      with self.subTest(change=change), patch.dict(self.release, change):
        with self.assertRaisesRegex(ValueError, message):
          publisher.verify_release(VERSION, self.dist)

  def test_rejects_tag_outside_main(self):
    self.mock_git.side_effect = subprocess.CalledProcessError(1, ["git", "merge-base"])
    with self.assertRaisesRegex(ValueError, "outside this main checkout"):
      publisher.verify_release(VERSION, self.dist)

  def test_registry_allows_missing_version_and_skips_identical_bytes(self):
    wheel, digest = self.stage_publisher_wheel()
    with patch.object(publisher, "urlopen", side_effect=HTTPError("", 404, "", {}, None)):
      self.assertTrue(publisher.check_registry(VERSION, wheel, digest))
    response = {"urls": [{"filename": wheel.name, "digests": {"sha256": digest}}]}
    with patch.object(publisher, "urlopen", return_value=BytesIO(json.dumps(response).encode())):
      self.assertFalse(publisher.check_registry(VERSION, wheel, digest))

  def test_registry_rejects_upload_conflict_and_transfer_corruption(self):
    wheel, digest = self.stage_publisher_wheel()
    response = {"urls": [{"filename": wheel.name, "digests": {"sha256": "f" * 64}}]}
    with patch.object(publisher, "urlopen", return_value=BytesIO(json.dumps(response).encode())):
      with self.assertRaisesRegex(ValueError, "different release"):
        publisher.check_registry(VERSION, wheel, digest)
    wheel.write_bytes(b"corrupt")
    with patch.object(publisher, "urlopen") as lookup:
      with self.assertRaisesRegex(ValueError, "differs from the verified release"):
        publisher.check_registry(VERSION, wheel, digest)
      lookup.assert_not_called()

  def stage_publisher_wheel(self):
    """Build the verified input for the later credentialed job."""
    digest = publisher.verify_release(VERSION, self.dist)
    return self.dist / publisher.wheel_name(VERSION), digest


if __name__ == "__main__":
  unittest.main()
