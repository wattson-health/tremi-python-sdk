"""Generate the checked-in Tremi Python client from its public OpenAPI snapshot."""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from importlib.resources import files
from pathlib import Path
from tempfile import TemporaryDirectory

from ruamel.yaml import YAML

ROOT = Path(__file__).resolve().parents[1]
METHODS = {"get", "put", "post", "delete", "options", "head", "patch", "trace"}
BOOTSTRAP = "bootstrap"
SCHEMA_REF = "#/components/schemas/"


def normalize_schema(schema):
    """Represent existing OpenAPI constraints in the forms the generator understands."""
    if isinstance(schema, dict):
        kind = schema.get("type")
        if schema.get("nullable") is True and isinstance(kind, str):
            kind = schema["type"] = [kind, "null"]
            del schema["nullable"]
        if kind == "array" or isinstance(kind, list) and "array" in kind:
            # JSON Schema permits an unconstrained array without specifying items.
            schema.setdefault("items", {})
        alternatives = schema.get("anyOf")
        if isinstance(alternatives, list):
            # The Python parser returns the first matching branch. A dictionary
            # model without named properties otherwise consumes typed error bodies.
            alternatives.sort(key=lambda branch: isinstance(branch, dict)
                and branch.get("type") == "object" and not branch.get("properties"))
        for key, value in schema.items():
            if key not in {"example", "examples", "enum", "const", "default"}:
                normalize_schema(value)
    elif isinstance(schema, list):
        for value in schema:
            normalize_schema(value)


def project_request_bodies(document):
    """Remove server-owned fields from generated request models, including nested references."""
    components = document.get("components", {}).get("schemas", {})
    replacements = {}

    def project(node, visited):
        if isinstance(node, list):
            return [project(value, visited) for value in node]
        if not isinstance(node, dict):
            return node

        reference = node.get("$ref", "")
        if reference.startswith(SCHEMA_REF):
            name = reference.removeprefix(SCHEMA_REF)
            if name not in visited and name not in replacements:
                original = components[name]
                projected = project(original, visited | {name})
                if projected != original:
                    replacement = name + "Input"
                    if replacement in components:
                        raise ValueError(f"Request model name already exists: {replacement}")
                    replacements[name] = replacement
                    components[replacement] = projected
            if name in replacements:
                return {**node, "$ref": SCHEMA_REF + replacements[name]}

        result = {
            key: value if key in {"example", "examples", "enum", "const", "default"}
            else project(value, visited)
            for key, value in node.items() if key != "properties"
        }
        if "properties" in node:
            properties = node["properties"]
            result["properties"] = {
                key: project(value, visited) for key, value in properties.items()
                if not isinstance(value, dict) or value.get("readOnly") is not True
            }
            if isinstance(node.get("required"), list):
                removed = properties.keys() - result["properties"].keys()
                result["required"] = [key for key in node["required"] if key not in removed]
        return result

    for path in document["paths"].values():
        for method, operation in path.items():
            if method in METHODS and "requestBody" in operation:
                operation["requestBody"] = project(operation["requestBody"], set())


def write_query_templates(document, destination):
    """Teach the pinned generator to honor Tremi's declared wire styles."""
    styles = {}
    for path, item in document["paths"].items():
        for method, operation in item.items():
            if method not in METHODS:
                continue
            route = styles.setdefault(method, {}).setdefault(path, {})
            for parameter in [*item.get("parameters", []), *operation.get("parameters", [])]:
                if parameter.get("in") != "query":
                    continue
                style = parameter.get("style", "form")
                explode = parameter.get("explode", style == "form")
                if style == "deepObject" and explode:
                    route[parameter["name"]] = "deepObject"
                elif style == "form" and not explode and parameter["schema"].get("type") == "array":
                    route[parameter["name"]] = "commaSeparated"
                elif style != "form" or not explode:
                    raise ValueError(f"Unsupported query parameter style: {method} {path} {parameter['name']}")
                else:
                    route.pop(parameter["name"], None)

    template = files("openapi_python_client").joinpath("templates", "endpoint_macros.py.jinja").read_text()
    marker = "{%- if not property.json_is_dict %}"
    if template.count(marker) != 1:
        raise RuntimeError("The SDK generator's query template changed. Review its encoding before upgrading.")
    patched = template.replace(marker, """{% set encoding = query_styles.get(endpoint.method, {}).get(
        endpoint.path.get_untrusted_value(), {}).get(property.name.get_untrusted_value()) %}
    {% if encoding == "deepObject" %}
{{ guarded_statement(property, destination,
    'params.update({"' + (property.name | in_double_quote_literal) + '[" + key + "]": value for key, value in ' + destination + '.items()})') }}
    {% elif encoding == "commaSeparated" %}
{{ guarded_statement(property, destination,
    'params["' + (property.name | in_double_quote_literal) + '"] = ",".join(str(value) for value in ' + destination + ')') }}
    {% elif not property.json_is_dict %}""")
    destination.mkdir()
    (destination / "endpoint_macros.py.jinja").write_text(
        "{% set query_styles = " + repr(styles) + " %}\n" + patched
    )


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


def generate(schema_path, source_commit, source_ref):
    """Generate in a temporary directory before replacing the checked-in client."""
    schema = schema_path.read_bytes()
    if source_commit is None and source_ref is None:
        if schema_path.resolve() != ROOT / "openapi.yml":
            raise ValueError("An external schema requires its source commit and ref.")
        provenance = json.loads((ROOT / "provenance.json").read_text())
    else:
        provenance = {
            "source_commit": None if source_commit == "-" else source_commit,
            "source_ref": source_ref,
            "schema_sha256": hashlib.sha256(schema).hexdigest(),
        }
    check_provenance(schema, provenance)

    document = YAML(typ="safe").load(schema)
    operations = [
        operation["operationId"]
        for path in document["paths"].values()
        for method, operation in path.items()
        if method in METHODS
    ]
    if not operations or len(set(operations)) != len(operations):
        raise ValueError("The schema must have unique operation IDs.")

    normalize_schema(document)
    project_request_bodies(document)
    with TemporaryDirectory(prefix="tremi-python-codegen-") as temp:
        workspace = Path(temp)
        normalized = workspace / "openapi.json"
        normalized.write_text(json.dumps(document, ensure_ascii=False))
        config = workspace / "config.yml"
        config.write_text("package_name_override: tremi_sdk\n")
        templates = workspace / "templates"
        write_query_templates(document, templates)
        generated = workspace / "tremi_sdk"
        subprocess.run(
            [
                sys.executable, "-m", "openapi_python_client", "generate",
                "--path", str(normalized), "--config", str(config), "--meta", "none",
                "--output-path", str(generated), "--custom-template-path", str(templates),
                "--fail-on-warning",
            ],
            check=True,
        )
        endpoint_count = sum(file.name != "__init__.py" for file in (generated / "api").glob("*/*.py"))
        if endpoint_count != len(operations):
            raise RuntimeError(f"Generated {endpoint_count} of {len(operations)} SDK endpoints.")
        (generated / "py.typed").touch()

        destination = ROOT / "tremi_sdk"
        if destination.exists():
            shutil.rmtree(destination)
        shutil.copytree(generated, destination)
    (ROOT / "openapi.yml").write_bytes(schema)
    (ROOT / "provenance.json").write_text(json.dumps(provenance, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schema", type=Path, nargs="?", default=ROOT / "openapi.yml")
    parser.add_argument("source_commit", nargs="?")
    parser.add_argument("source_ref", nargs="?")
    args = parser.parse_args()
    generate(args.schema, args.source_commit, args.source_ref)
