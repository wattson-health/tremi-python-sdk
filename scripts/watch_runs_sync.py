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
