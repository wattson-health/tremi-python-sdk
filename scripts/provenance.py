"""Validate the source identity and schema digest of a checked-in SDK.

The packager passes the mirrored WattsonHealth schema, provenance data,
and the release requirement. The helper raises on a digest mismatch or
invalid source and never writes files. Use build.sh for the normal
packaging entry point.
"""

import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOTSTRAP = "bootstrap"


def check_provenance(schema, provenance, *, require_production=False):
  """Verify that the recorded digest matches the package's schema snapshot."""
  source_commit = provenance.get("source_commit")
  source_ref = provenance.get("source_ref")
  if source_ref == BOOTSTRAP and source_commit is None and not require_production:
    pass
  elif not (
    isinstance(source_commit, str)
    and re.fullmatch(r"[0-9a-f]{40}", source_commit)
    and isinstance(source_ref, str)
    and source_ref.startswith("refs/heads/")
    and len(source_ref) > len("refs/heads/")
    and (not require_production or source_ref == "refs/heads/main")
  ):
    raise ValueError("SDK provenance must identify the WattsonHealth source branch and commit.")

  if hashlib.sha256(schema).hexdigest() != provenance.get("schema_sha256"):
    raise ValueError("OpenAPI schema digest differs from the recorded SDK provenance.")
