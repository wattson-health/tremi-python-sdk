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

Use a release or WattsonHealth preview that supports environment-aware keys
and connect to a server that returns organization environment metadata.
Create a Read key in **Settings → API access** in the Tremi environment you
want to use. Set it as `TREMI_API_KEY`.

```python
import os

from tremi_sdk import TremiApi

client = TremiApi(token=os.environ["TREMI_API_KEY"])
organization = client.organization.retrieve()
print(organization.name, organization.environment.app_url)
```

Use `AsyncTremiApi` and `await client.organization.retrieve()` in async code.

| Key prefix    | Default API origin        |
| ------------- | ------------------------- |
| `wk_local_`   | `http://localhost:8000`   |
| `wk_staging_` | `https://staging.tremi.ai` |
| `wk_live_`    | `https://app.tremi.ai`     |

The SDK uses these origins for REST and WebSocket connections. Staging and
production keys accept only their canonical API origins. SDK requests carrying
credentials stop at redirects. The organization response includes the deployment
name in `environment.name` and the Tremi frontend URL in `environment.app_url`.
Locally, the frontend normally runs on port 3000 and the API on port 8000. Use
the app URL to build links for people to open in Tremi.

Existing keys in the `wk_{identifier}_{secret}` format still authenticate.
They default to production in the SDK. Pass the intended API origin for a
legacy key issued elsewhere. Rotate a legacy key in its workspace to upgrade
it to the new format. Older SDK versions require an explicit origin when
connecting to development or staging, even with a new key.

### Use a different local API origin

For a local key, pass the origin of the Django server you want to use. HTTP
is allowed for loopback hosts. Use HTTPS for other hosts, including tunnels,
and supply the origin without a path, query string or fragment.

```python
local_client = TremiApi(
    token=os.environ["TREMI_API_KEY"],
    base_url="http://127.0.0.1:8001",
)
print(local_client.organization.retrieve().name)
```

## Run an automation

Use an enabled automation ID, a key with Read/Run scope, and a dictionary of its declared inputs. The empty inputs below apply to a workflow with no required inputs. Store the idempotency key for this logical run and reuse the same key and body if you retry.

```python
accepted = client.automations.with_raw_response.runs_create(
    os.environ["TREMI_AUTOMATION_ID"],
    idempotency_key="example-run-unique-per-logical-run",
    inputs={},
)
print(accepted.status_code, accepted.headers.get("idempotent-replay"), accepted.data.id)
```

The SDK raises `tremi_sdk.errors.ApiError` for API errors. Inspect `status_code` and `body` for the HTTP failure and validation details. SDK calls send one attempt by default. See the [SDK method reference](reference.md) for the available generated methods and the [Tremi Automation API reference](https://app.tremi.ai/api/public/v1/) for input shapes and scopes.

## Watch resource changes

Use an SDK release that supports resource events or a WattsonHealth preview
build with the event stream enabled. Use the same organization API key as
for REST. A Read key receives events for readable resources such as runs and
actions. Configuration, connection, and configured capability events require
Read/Run/Create. Organization and object-level access rules apply to every
event.

Use `AsyncTremiApi` in an async worker or a notebook. In a notebook, start the
coroutine with top-level `await` and cancel or interrupt it when you finish.
The ready callback refreshes the list and open run after authentication and
each reconnect. Every run event refreshes the list. An event with a matching
ID or with `id is None` also refreshes the open run. Each query tracks its
most recent request, so a late response cannot replace fresher output.

```python
from tremi_sdk import AsyncTremiApi


async def watch_runs(client: AsyncTremiApi, open_run_id: str) -> None:
  """Refresh the run list and open run without publishing stale responses."""
  list_generation = 0
  run_generation = 0

  async def refresh_list() -> None:
    nonlocal list_generation
    list_generation += 1
    generation = list_generation
    page = await client.runs.list(limit=25)
    if generation == list_generation:
      print(page.results)

  async def refresh_run() -> None:
    nonlocal run_generation
    run_generation += 1
    generation = run_generation
    run = await client.runs.retrieve(run_id=open_run_id)
    if generation == run_generation:
      print(run)

  async def refresh_visible() -> None:
    await refresh_list()
    await refresh_run()

  async with client.events.stream(on_ready=refresh_visible) as events:
    async for event in events:
      if event.resource == "runs":
        await refresh_list()
        if event.id is None or event.id == open_run_id:
          await refresh_run()
```

Use `TremiApi` with the blocking iterator in a synchronous CLI or worker. Its
ready callback can overlap work on the iterator thread. The example uses a
lock to guard request counters and output while allowing reads to overlap.

```python
from threading import Lock

from tremi_sdk import TremiApi


def watch_runs(client: TremiApi, open_run_id: str) -> None:
  """Refresh the run list and open run without publishing stale responses."""
  lock = Lock()
  list_generation = 0
  run_generation = 0

  def refresh_list() -> None:
    nonlocal list_generation
    with lock:
      list_generation += 1
      generation = list_generation
    page = client.runs.list(limit=25)
    with lock:
      if generation == list_generation:
        print(page.results)

  def refresh_run() -> None:
    nonlocal run_generation
    with lock:
      run_generation += 1
      generation = run_generation
    run = client.runs.retrieve(run_id=open_run_id)
    with lock:
      if generation == run_generation:
        print(run)

  def refresh_visible() -> None:
    refresh_list()
    refresh_run()

  with client.events.stream(on_ready=refresh_visible) as events:
    for event in events:
      if event.resource == "runs":
        refresh_list()
        if event.id is None or event.id == open_run_id:
          refresh_run()
```

Both context managers release their listener on exit, including when the loop
breaks or the async task is cancelled. A client shares one socket across its
active listeners and closes it when the last one exits. You can also call
`client.events.close()` or `await client.events.aclose()` to shut down the
sync or async event stream explicitly.

Transient failures reconnect with backoff and jitter. An invalid, expired,
revoked, or rotated key stops retries and raises `TremiEventError` from the
iterator. Use a current key to resume. Events are best-effort signals to read
current state. On ready, refresh the lists and known IDs you need.
See the [Tremi Automation API reference](https://app.tremi.ai/api/public/v1/).

## Package locally

From a checkout with Python 3.12 and Bash:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
./scripts/build.sh
```

The command builds and install-tests the preview wheel from the checked-in client, then writes it and `provenance.json` under `dist/`. Pull requests run the same build with `./scripts/build.sh check`. Use `./scripts/build.sh --help` for version rules and command examples. To refresh the SDK source, a maintainer runs **Sync production SDKs** from WattsonHealth `main` and merges its generated-code PR. To test a versioned package locally after a production sync, use `./scripts/build.sh package 0.1.0` with your chosen version. To publish it on GitHub, run **Release SDK** from this repository's `main` with an unused version in the same `X.Y.Z` format. The tagged GitHub Release attaches the tested wheel and provenance.

## Publish a GitHub Release to PyPI

In the Python SDK repository, run **Publish to PyPI** from `main`. Supply the version
of an existing release, such as `0.1.0` for `v0.1.0`. The default verifies the
wheel's checksum, package metadata, and provenance against the GitHub Release
and its tag. This uses your GitHub repository access and works before PyPI setup.

```bash
gh workflow run publish-pypi.yml --repo wattson-health/tremi-python-sdk --ref main -f version=0.1.0
```

When ready to make the package available publicly:

1. Create a PyPI account and enable two-factor authentication. If `tremi-sdk` has
   no project on PyPI yet, add a pending trusted publisher from your PyPI
   account’s Publishing settings. For a project you already own, add the
   publisher in the project’s Publishing settings.
2. Set the project to `tremi-sdk`, GitHub owner to `wattson-health`, repository
   to `tremi-python-sdk`, workflow filename to `publish-pypi.yml`, and environment
   name to `pypi`. The trusted publisher uses GitHub's temporary credentials.
3. In GitHub, create the `pypi` environment and allow deployments from `main`. In
   **Settings → Secrets and variables → Actions → Variables**, set the repository
   variable `REGISTRY_PUBLISH_ENABLED` to `true`.
4. Run **Publish to PyPI** with **Publish** checked. PyPI receives the exact
   wheel from the GitHub Release. If an identical wheel already exists, the
   action reports it and skips the upload. A different wheel at the same
   version needs a new GitHub Release with an unused version.

```bash
gh workflow run publish-pypi.yml --repo wattson-health/tremi-python-sdk --ref main -f version=0.1.0 -f publish=true
```

[PyPI Trusted Publishing for new projects](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)

[Apache 2.0 license](LICENSE)
