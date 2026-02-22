from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable, List

import typer

from .utils import run

app = typer.Typer(help="Ops around MkDocs and README aggregation")


@app.command("build")
def mkdocs_build() -> None:
  """Build the MkDocs site."""
  run("uv run mkdocs build")


@app.command("serve")
def mkdocs_serve() -> None:
  """Serve MkDocs locally (with live‑reload)."""
  run("uv run mkdocs serve")


ROOT: Path = Path(__file__).resolve().parents[4]  #   project root
PACKAGES_DIR: Path = ROOT / "packages"
API_DIR: Path = ROOT / "api"
DOCS_DIR: Path = ROOT / "docs"
DOCS_PACKAGES_DIR: Path = DOCS_DIR / "packages"
DOCS_API_DIR: Path = DOCS_DIR / "api"
DOCS_INDEX: Path = DOCS_DIR / "index.md"
# Root CLI directory
CLI_DIR: Path = PACKAGES_DIR / "cli" / "src" / "cli"


@app.command("sync")
def sync_readmes() -> None:  # noqa: C901 – still <40 lines but do a few things
  """Copy every non‑empty README into *docs/* for MkDocs consumption.

  1. packages/*/README.md   → docs/packages/<pkg>.md
  2. api/README.md          → docs/api/api.md
  3. root README            → docs/index.md (with header & quick-links)
  """

  typer.echo("📚  Syncing README files → docs/")
  DOCS_PACKAGES_DIR.mkdir(parents=True, exist_ok=True)
  DOCS_API_DIR.mkdir(parents=True, exist_ok=True)

  copied: List[Path] = []

  for readme in PACKAGES_DIR.glob("*/README.md"):
    if _copy_if_nonempty(readme, DOCS_PACKAGES_DIR / f"{readme.parent.name}.md"):
      copied.append(readme)

  api_readme = API_DIR / "README.md"
  if api_readme.exists():
    dest = DOCS_API_DIR / "api.md"
    if _copy_if_nonempty(api_readme, dest):
      copied.append(api_readme)

  root_readme = ROOT / "README.md"
  if root_readme.exists():
    _update_index(root_readme)
    copied.append(root_readme)

  typer.secho(f"✅  {len(copied)} README files synced", fg=typer.colors.GREEN)


@app.command("help")
def list_commands() -> None:
  """List all CLI commands from packages/cli with their descriptions."""
  typer.secho("Available CLI commands:", fg=typer.colors.GREEN)

  for file in sorted(CLI_DIR.glob("*.py")):
    module = file.stem
    if module == "__init__":
      continue

    typer.secho(f"\nGroup: {module}", fg=typer.colors.BLUE)
    lines: list[str] = file.read_text(encoding="utf-8").splitlines()

    for i, line in enumerate(lines):
      stripped: str = line.strip()
      if stripped.startswith("@app.command"):
        # parse name
        name_match = re.search(r'@app.command(?:\("|\(name=\")?([\w\-]+)', stripped)
        cmd_name = name_match.group(1) if name_match else None

        # function name fallback
        fn_line: str = lines[i + 1].strip()
        fn_name: str = fn_line.split("def ")[1].split("(")[0] if fn_line.startswith("def ") else ""
        cmd = cmd_name or fn_name

        # extract docstring
        doc = ""
        for j in range(i + 2, len(lines)):
          dl: str = lines[j].strip()
          if dl.startswith('"""'):
            doc: str = dl.strip('"""')
            break

        typer.secho(f"  {module} {cmd}", bold=True, nl=False)
        typer.echo(f": {doc}")


def _copy_if_nonempty(src: Path, dest: Path) -> bool:
  """Copy *src* → *dest* if the file has non‑blank content. Return True on copy."""
  text = src.read_text(encoding="utf-8").strip()
  if not text:
    typer.echo(f"– Skipped empty {src.relative_to(ROOT)}")
    return False

  dest.write_text(text + "\n", encoding="utf-8")
  typer.echo(f"→ {src.relative_to(ROOT)}  ➜  {dest.relative_to(ROOT)}")
  return True


def _update_index(root_readme: Path) -> None:
  """Rewrite docs/index.md preserving a custom header & quick links."""
  header = (
    [
      "# CRM Job Core\n",
      "\n",
      "Welcome to the CRM Job Core documentation!\n",
      "\n",
      "## Quick Links\n",
      "\n",
    ]
    + _quick_links()
    + ["\n"]
  )

  body_lines = root_readme.read_text(encoding="utf-8").splitlines(keepends=True)
  # Drop the first H1 if it matches the project name
  if body_lines and body_lines[0].strip().startswith("# CRM Job Core"):
    body_lines = body_lines[1:]
  # Strip leading blank lines
  while body_lines and body_lines[0].strip() == "":
    body_lines.pop(0)

  DOCS_INDEX.write_text("".join(header + body_lines), encoding="utf-8")
  typer.echo(f"→ {root_readme.relative_to(ROOT)}  ➜  {DOCS_INDEX.relative_to(ROOT)} (header refreshed)")


def _quick_links() -> List[str]:
  """Generate a bullet list of package docs for the index."""
  links: Iterable[str] = [
    "- [API Overview](api/api.md)\n",
    "- [CLI Package](packages/cli.md)\n",
  ]
  # Add every package README we've copied
  for pkg_readme in sorted(DOCS_PACKAGES_DIR.glob("*.md")):
    name = pkg_readme.stem
    if name != "cli":
      links.append(f"- [{name.replace('-', ' ').title()} Package](packages/{name}.md)\n")
  return list(links)


@app.command(name="start")
def docs_start() -> None:
  """Start MkDocs documentation server."""
  sync_readmes()
  mkdocs_build()
  mkdocs_serve()
