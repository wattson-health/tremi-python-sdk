<a href="https://tremi.ai">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/logo-lockup-dark.svg">
    <img src="./assets/logo-lockup-light.svg" alt="Tremi" width="164">
  </picture>
</a>

# Tremi Python SDK

Use the sync or async Python client to build automations, start runs, and track results on the [Tremi automation platform](https://tremi.ai).

**[Download Python wheel (v0.1.0)](https://github.com/wattson-health/tremi-python-sdk/releases/download/v0.1.0/tremi_sdk-0.1.0-py3-none-any.whl)** · [All releases](https://github.com/wattson-health/tremi-python-sdk/releases)

Requires Python 3.11 or later. While this repository is private, sign in to GitHub with repository access to download the wheel.

[Automation API](https://app.tremi.ai/api/public/v1/) · [SDK method reference](reference.md)

## First API call

In a project that already has the SDK available, create a key with **Read** scope in [Tremi API settings](https://app.tremi.ai/settings/api). Set `TREMI_API_KEY` in the environment where your Python code runs. Keep the key on the server and out of source control.

```python
import os

from tremi_sdk import TremiApi

client = TremiApi(token=os.environ["TREMI_API_KEY"])
page = client.automations.list(limit=5)
for automation in page.results:
    print(automation.id, automation.name)
```

## Async Python and Google Colab

Use `AsyncTremiApi` with the same token in asynchronous code and call `await client.automations.list(limit=5)`.

If the SDK is available in your Colab runtime, save `TREMI_API_KEY` in the notebook's **Secrets** panel and grant the notebook access. Use `from google.colab import userdata` and pass `userdata.get("TREMI_API_KEY")` as the client token. Colab supports top-level `await` for the async client.

## Run an automation

Use a key with **Read/Run** scope, an enabled automation ID, and the automation's declared inputs. The empty inputs below apply to an automation with no required inputs. Generate and store an idempotency key for each logical run. On retry, reuse that key and the same request body.

```python
run = client.automations.runs_create(
    os.environ["TREMI_AUTOMATION_ID"],
    idempotency_key=os.environ["TREMI_RUN_IDEMPOTENCY_KEY"],
    inputs={},
)
print(run.id)
```

To read the run's status, pass the returned ID as `run_id` to `client.runs.retrieve`.

## Resource events

The SDK source includes [resource event streams](reference.md#resource-events). These streams are unreleased. With v0.1.0, read run status and other resource changes through the REST methods.

[Apache 2.0 license](LICENSE) · [Maintainer build notes](MAINTAINERS.md)
