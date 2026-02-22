from pathlib import Path
from typing import Any

import tomli


def find_root_pyproject(start: Path = Path.cwd()) -> Path:
  for directory in [start, *start.parents]:
    candidate = directory / "pyproject.toml"
    if candidate.is_file() and "[tool.uv.workspace]" in candidate.read_text():
      return candidate.parent
  raise FileNotFoundError("Root pyproject.toml not found")


def get_project_info(path: Path) -> dict[str, Any]:
  """Get project information from pyproject.toml"""
  with open(f"{path}/pyproject.toml", "rb") as reader:
    pyproject = tomli.load(reader)
    project = pyproject["project"]
    return project or {}


def is_running_in_docker() -> bool:
  """Check if the current environment is running inside Docker."""
  return Path("/.dockerenv").exists()


def set_default_host(value: str, is_running_in_docker: bool = False) -> str:
  """
  Set default host based on runtime environment.
  If running locally (not in Docker), default to 'localhost'.
  """
  if not is_running_in_docker:
    return "localhost"
  return value


def project_info_for(project_dir: Path) -> dict[str, Any]:
  return get_project_info(project_dir)
