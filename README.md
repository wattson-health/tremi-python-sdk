# Tremi Python SDK

Use Python 3.11 or newer to build automations and start and inspect runs with the Tremi Automation API. The client offers synchronous and asynchronous methods and exposes HTTP status, headers, and parsed responses.

## Install

Download the wheel from [Releases](https://github.com/wattson-health/tremi-python-sdk/releases), then install it in your application's environment.

```bash
python -m pip install ./tremi_sdk-0.1.0-py3-none-any.whl
```

Replace the filename with your downloaded wheel. While this repository is private, sign in with an account that has read access. To download from a terminal, run `gh auth login`, then use `gh release download v0.1.0 --repo wattson-health/tremi-python-sdk --pattern '*.whl'` with the desired tag.

For a preview, open the **Build SDK preview** run in [WattsonHealth Actions](https://github.com/wattson-health/WattsonHealth/actions) with your app repository access. Download and unzip the Python artifact, or run `gh run download RUN_ID --repo wattson-health/WattsonHealth`. Install the extracted wheel with the same pip command. The preview filename and package version include the source commit. Check its bundled `provenance.json` for the source branch, commit, and schema digest. The bootstrap checkout contains a synthetic test client until the first production sync.

### Google Colab

Download and, for Actions previews, unzip the wheel locally. Upload it with the notebook's file picker and install it in the notebook runtime.

```python
from pathlib import Path
from google.colab import files

wheel_name, = files.upload()
assert Path(wheel_name).suffix == ".whl"
%pip install {wheel_name}
```

Add `TREMI_API_KEY` in Colab's **Secrets** panel and grant the notebook access. Read it with `from google.colab import userdata` and `userdata.get("TREMI_API_KEY")` instead of the environment lookup below.

## First API call

Create a read-scoped [organization API key](https://app.tremi.ai/settings/api) and set it as `TREMI_API_KEY` in your application environment. The examples use a package generated from a Tremi API schema.

```python
import os

from tremi_sdk import AuthenticatedClient
from tremi_sdk.api.automations import automations_list

def create_client():
    return AuthenticatedClient(
        base_url=os.environ.get("TREMI_BASE_URL", "https://app.tremi.ai"),
        token=os.environ["TREMI_API_KEY"],
    )


with create_client() as client:
    result = automations_list.sync_detailed(client=client)
    if result.status_code == 200:
        print(result.parsed.results)
    else:
        print(f"Listing failed with HTTP {result.status_code}")
```

Use `async with` and `await automations_list.asyncio_detailed(client=client)` in async applications.

## Run an automation

Use an enabled automation ID, a key with Read/Run scope, and an input dictionary matching its declared inputs. For one logical run, store and reuse the same idempotency key and body across retries.

```python
from uuid import UUID

from tremi_sdk.api.automations import automations_runs_create
from tremi_sdk.models.public_automation_run_request import PublicAutomationRunRequest

with create_client() as client:
    accepted = automations_runs_create.sync_detailed(
        UUID(os.environ["TREMI_AUTOMATION_ID"]),
        client=client,
        body=PublicAutomationRunRequest.from_dict({"inputs": {}}),
        idempotency_key="example-run-unique-per-logical-run",
    )
    print(accepted.status_code, accepted.headers.get("Idempotent-Replay"))
```

See the [Tremi Automation API reference](https://app.tremi.ai/api/public/v1/) for input shapes and required scopes.

## Generate and build

From a checkout with Python 3.12 and Bash:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
./scripts/build.sh generate openapi.yml
./scripts/build.sh package
```

`package` writes and install-tests the wheel under `dist/`. To test a different schema, run `./scripts/build.sh generate /path/to/public-openapi-schema.yml APP_SHA refs/heads/my-branch` before packaging. Use a 40-character WattsonHealth commit SHA. Check `provenance.json` and the generated changes before committing.

Pull requests run the same generator and package checks. Maintainers can run **Release SDK** from `main` with an unused `X.Y.Z` version after merging a production sync PR. The workflow tags the SDK commit and attaches its tested wheel and provenance.

[Apache 2.0 license](LICENSE)
