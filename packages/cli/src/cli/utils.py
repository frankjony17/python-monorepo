import subprocess

import typer


def run(cmd: str | list[str]) -> None:
  """Run *cmd* and bubble up the exit-code on failure."""
  display = " ".join(cmd) if isinstance(cmd, list) else cmd
  typer.echo(f"→ {display}")
  try:
    subprocess.run(cmd, check=True, shell=isinstance(cmd, str))
  except subprocess.CalledProcessError as exc:
    typer.echo(f"✖ exited with {exc.returncode}", err=True)
    raise typer.Exit(exc.returncode)
