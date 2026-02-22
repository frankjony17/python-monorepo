from __future__ import annotations

import typer

from .utils import run

app = typer.Typer(
  help=(
    "Alembic migrations\n\n"
    "Forward flags/args to the repo's Alembic wrapper (migrations/alembic_wrapper.py).\n"
    "Use the same subcommands and options as standard Alembic.\n\n"
    "Examples:\n"
    "  cli migrations run -x schema=documents_api upgrade head\n"
    "  cli migrations run -x schema=calendar_api current\n"
    "  cli migrations run -x schema=documents_api history\n"
    '  cli migrations run -x schema=documents_api revision --autogenerate -m "add new table"\n'
  )
)


@app.command(
  "run",
  context_settings={
    "allow_extra_args": True,
    "ignore_unknown_options": True,
    "max_content_width": 100,
  },
)
def alembic_run(ctx: typer.Context) -> None:
  """Run Alembic via the wrapper.

  Accepts standard Alembic commands:\n
    - upgrade, downgrade, current, history, heads, show, revision\n
  \n
  Schema selection:\n
  - Pass "-x schema=<schema>" to choose which schema's migrations to run\n
  \n
  Examples:\n
  .  cli migrations run -x schema=documents_api upgrade head\n
  .  cli migrations run -x schema=calendar_api current\n
  .  cli migrations run -x schema=documents_api history\n
  .  cli migrations run -x schema=documents_api revision -m \"add new table\"\n
  """
  run(["uv", "run", "python", "migrations/wrapper.py", *ctx.args])
