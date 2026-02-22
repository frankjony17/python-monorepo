#!/usr/bin/env python3
"""
Alembic wrapper script that sets version_locations dynamically based on schema.

Usage:
    python scripts/alembic_wrapper.py -x schema=documents_api upgrade heads
    python scripts/alembic_wrapper.py -x schema=calendar_api current
"""

import sys
from pathlib import Path

from alembic import command
from alembic.config import Config

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from migrations.metadata_map import METADATA_MAP  # noqa: E402


def parse_args(args):
  """Parse command-line arguments to extract schema and other params."""
  schema = None
  alembic_args = []
  skip_next = False

  for i, arg in enumerate(args):
    if skip_next:
      skip_next = False
      continue

    if arg == "-x":
      # Next argument should be "schema=value"
      if i + 1 < len(args) and "schema=" in args[i + 1]:
        schema = args[i + 1].split("=", 1)[1]
        skip_next = True
      continue
    elif arg.startswith("-x"):
      # Handle "-xschema=value" format
      if "schema=" in arg:
        schema = arg.split("schema=", 1)[1]
      continue

    alembic_args.append(arg)

  return schema, alembic_args


def main():
  if len(sys.argv) < 2:
    print("Error: No arguments specified")
    sys.exit(1)

  schema, alembic_args = parse_args(sys.argv[1:])
  if not alembic_args:
    print("Error: No alembic command specified")
    sys.exit(1)

  if not schema or schema not in METADATA_MAP:
    print(f"Error: Invalid schema '{schema}'")
    print(f"Supported schemas: {', '.join(METADATA_MAP.keys())}")
    sys.exit(1)

  # Get the version location for this schema
  version_location = METADATA_MAP[schema]["location"]
  # Create Alembic config
  alembic_ini_path = REPO_ROOT / "migrations" / "alembic.ini"
  config = Config(str(alembic_ini_path))
  # Ensure Alembic looks for env.py inside migrations/
  config.set_main_option("script_location", str(REPO_ROOT / "migrations"))
  # Set version_locations for this schema only
  config.set_main_option("version_locations", version_location)
  # Set the x argument for schema
  config.cmd_opts = type("obj", (object,), {"x": [f"schema={schema}"]})()
  cmd = alembic_args[0]
  cmd_args = alembic_args[1:]

  if cmd == "current":
    command.current(config, verbose=True)
  elif cmd == "upgrade":
    target = cmd_args[0] if cmd_args else "head"
    command.upgrade(config, target)
  elif cmd == "downgrade":
    target = cmd_args[0] if cmd_args else "-1"
    command.downgrade(config, target)
  elif cmd == "history":
    command.history(config)
  elif cmd == "heads":
    command.heads(config)
  elif cmd == "show":
    rev = cmd_args[0] if cmd_args else "head"
    command.show(config, rev)
  elif cmd == "revision":
    # safer parsing
    kwargs = {}
    i = 0
    while i < len(cmd_args):
      a = cmd_args[i]
      if a in ("--autogenerate", "-a"):
        kwargs["autogenerate"] = True
        i += 1
      elif a.startswith("--message="):
        kwargs["message"] = a.split("=", 1)[1]
        i += 1
      elif a == "-m" or a == "--message":
        if i + 1 < len(cmd_args):
          kwargs["message"] = cmd_args[i + 1]
          i += 2
        else:
          sys.exit("Error: -m / --message expects a parameter")
      elif a == "--head":
        if i + 1 < len(cmd_args):
          kwargs["head"] = cmd_args[i + 1]
          i += 2
        else:
          sys.exit("Error: --head expects a parameter")
      else:
        # unknown flag or positional — you might want to bail or skip
        i += 1

    command.revision(config, **kwargs)
  else:
    print(f"Error: Unsupported command '{cmd}'")
    print("Supported commands: current, upgrade, downgrade, history, heads, show, revision")
    sys.exit(1)


if __name__ == "__main__":
  main()
