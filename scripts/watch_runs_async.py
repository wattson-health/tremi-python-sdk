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
