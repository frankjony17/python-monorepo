import json
import shutil
import subprocess
from pathlib import Path

import typer

app = typer.Typer()


def _get_template_path() -> Path:
  return Path(__file__).parent / "templates" / "api"


def _update_launch(api_name: str, module_name: str) -> None:
  launch_json_path = Path(".vscode/launch.json")

  if not launch_json_path.exists():
    typer.echo("Warning: .vscode/launch.json not found, skipping launch configuration")
    return

  try:
    with open(launch_json_path, "r") as f:
      content = f.read()

    launch_config = json.loads(content)
    port = 8000

    # Create new configuration
    api_display_name = " ".join(word.capitalize() for word in api_name.split("-"))
    new_config = {
      "name": f"{api_display_name} API",
      "type": "debugpy",
      "request": "launch",
      "module": "uvicorn",
      "args": [
        f"apis.{api_name}.src.{module_name}.server:app",
        f"--port={port}",
        "--reload",
      ],
      "jinja": True,
    }

    # Add the new configuration
    if "configurations" not in launch_config:
      launch_config["configurations"] = []

    launch_config["configurations"].append(new_config)

    # Write updated launch configuration
    with open(launch_json_path, "w") as f:
      json.dump(launch_config, f, indent=2)
  except Exception as e:
    typer.echo(f"Warning: Failed to update VS Code launch configuration: {e}")


def _create_env_file(api_path: Path) -> None:
  env_sample_path = api_path / ".env-sample"
  env_path = api_path / ".env"

  if env_sample_path.exists():
    try:
      shutil.copy2(env_sample_path, env_path)
      typer.echo("2. .env file created from .env-sample")
    except Exception as e:
      typer.echo(f"Warning: Failed to create .env file: {e}")
  else:
    typer.echo("Warning: .env-sample not found, skipping .env creation")


def _update_root_pyproject(api_name: str) -> None:
  root_pyproject_path = Path("pyproject.toml")

  if not root_pyproject_path.exists():
    typer.echo("Warning: Root pyproject.toml not found, skipping workspace update")
    return

  try:
    with open(root_pyproject_path, "r", encoding="utf-8") as f:
      content = f.read()

    # Check if the API is already in the workspace
    if f'"{api_name}"' in content:
      typer.echo(f"API '{api_name}' already exists in workspace")
      return

    # Find the comment marker and add the new API
    comment_marker = "# KEEP-ME: Do not remove this comment. It is used to add new sources automatically."

    if comment_marker in content:
      # Add the new API before the comment marker
      new_api_line = f"{api_name} = {{ workspace = true }}\n"
      content = content.replace(comment_marker, f"{new_api_line}{comment_marker}")

      # Write the updated content
      with open(root_pyproject_path, "w", encoding="utf-8") as f:
        f.write(content)
    else:
      typer.echo("Warning: Comment marker not found in pyproject.toml, skipping workspace update")
  except Exception as e:
    typer.echo(f"Warning: Failed to update workspace configuration: {e}")


def _update_metadata_map(api_name: str, module_name: str) -> None:
  metadata_map_path = Path("migrations/metadata_map.py")

  if not metadata_map_path.exists():
    typer.echo("Warning: migrations/metadata_map.py not found, skipping metadata map update")
    return

  try:
    with open(metadata_map_path, "r", encoding="utf-8") as f:
      content = f.read()

    # Check if the API is already in the metadata map
    schema_name = f"{module_name}_api"
    if f'"{schema_name}"' in content:
      typer.echo(f"Schema '{schema_name}' already exists in metadata_map.py")
      return

    # Add import for the new API module using KEEP-ME comment pattern
    import_line = f"import {module_name}"
    import_comment_marker = "# KEEP-ME: Do not remove this comment. It is used to add new API imports automatically."

    # Check if imports already exist
    if import_comment_marker in content:
      content = content.replace(import_comment_marker, f"{import_line}\n{import_comment_marker}")
    else:
      typer.echo("Warning: Import comment marker not found in metadata_map.py, skipping import addition")

    # Add the new entry to METADATA_MAP using KEEP-ME comment pattern
    new_entry = f'''  "{schema_name}": {{
    "metadata": [{module_name}.{module_name}_metadata],
    "location": get_location({module_name}),
    "disable_naming_convention": True,
  }},'''

    comment_marker = "# KEEP-ME: Do not remove this comment. It is used to add new API metadata automatically."

    if comment_marker in content:
      content = content.replace(comment_marker, f"{new_entry}\n{comment_marker}")
    else:
      typer.echo("Warning: Comment marker not found in metadata_map.py, skipping metadata map update")
      return

    # Write the updated content
    with open(metadata_map_path, "w", encoding="utf-8") as f:
      f.write(content)
  except Exception as e:
    typer.echo(f"Warning: Failed to update metadata_map.py: {e}")


def _update_docker_compose(api_name: str, module_name: str) -> None:
  docker_compose_path = Path("docker-compose.yaml")

  if not docker_compose_path.exists():
    typer.echo("Warning: docker-compose.yaml not found, skipping Docker service update")
    return

  try:
    with open(docker_compose_path, "r", encoding="utf-8") as f:
      content = f.read()

    # Check if the service is already in docker-compose
    if f"{api_name}:" in content:
      typer.echo(f"Service '{api_name}' already exists in docker-compose.yaml")
      return

    # Find the comment marker and add the new service
    comment_marker = "# KEEP-ME: Do not remove this comment. It is used to add new services automatically."

    if comment_marker in content:
      service_config = f'''{api_name}:
    container_name: {module_name}
    image: "{api_name}:latest"
    restart: unless-stopped
    ports:
      - "${{{api_name.upper().replace("-", "_")}_PORT:-8000}}:${{{api_name.upper().replace("-", "_")}_PORT:-8000}}"
    volumes:
      - /app/.venv
    logging: *logging_template
    env_file:
      - apis/{api_name}/.env
      - .env
    environment:
      - APP_PORT=${{{api_name.upper().replace("-", "_")}_PORT:-8000}}
      - DAPR_SCHEDULER_HOST=${{DAPR_SCHEDULER_HOST}}
    build:
      context: .
      dockerfile: ./apis/{api_name}/Dockerfile
      args:
        - ENVIRONMENT=local
      ssh:
        - default

  '''

      content = content.replace(comment_marker, f"{service_config}{comment_marker}")
      with open(docker_compose_path, "w", encoding="utf-8") as f:
        f.write(content)
    else:
      typer.echo("Warning: Comment marker not found in docker-compose.yaml, skipping Docker service update")
  except Exception as e:
    typer.echo(f"Warning: Failed to update docker-compose.yaml: {e}")


def _process_template_file(template_path: Path, output_path: Path, replacements: dict[str, str]) -> None:
  if not template_path.exists():
    return

  # Read template content
  with open(template_path, "r", encoding="utf-8") as f:
    content = f.read()

  for placeholder, value in replacements.items():
    content = content.replace(placeholder, value)

  output_path.parent.mkdir(parents=True, exist_ok=True)
  with open(output_path, "w", encoding="utf-8") as f:
    f.write(content)


def _copy_template_directory(
  template_dir: Path,
  output_dir: Path,
  replacements: dict[str, str],
  has_database: bool = False,
) -> None:
  for item in template_dir.rglob("*"):
    if item.is_file():
      rel_path = item.relative_to(template_dir)

      # Skip migrations directory if database is not enabled
      if "migrations" in str(rel_path) and not has_database:
        continue

      # Skip metadata template if database is not enabled
      if "metadata.template" in str(rel_path) and not has_database:
        continue

      # Skip database-specific templates based on configuration
      if has_database and "-without-db" in str(rel_path):
        continue
      elif not has_database and "-with-db" in str(rel_path):
        continue

      # Process the path by replacing placeholders
      processed_rel_path = rel_path
      for placeholder, value in replacements.items():
        processed_rel_path = Path(str(processed_rel_path).replace(placeholder, value))

      # Convert .template files to their proper extensions
      if processed_rel_path.name.endswith(".template"):
        # Remove .template and restore proper extension
        name_without_template = processed_rel_path.name[:-9]  # Remove .template

        # Handle database-specific templates
        if has_database and "-with-db" in name_without_template:
          name_without_template = name_without_template.replace("-with-db", "")
        elif not has_database and "-without-db" in name_without_template:
          name_without_template = name_without_template.replace("-without-db", "")

        # Handle special file extensions
        if name_without_template == "Dockerfile":
          processed_rel_path = processed_rel_path.parent / "Dockerfile"
        elif name_without_template == "pyproject.toml":
          processed_rel_path = processed_rel_path.parent / "pyproject.toml"
        elif name_without_template == "README.md":
          processed_rel_path = processed_rel_path.parent / "README.md"
        elif name_without_template == ".env-sample":
          processed_rel_path = processed_rel_path.parent / ".env-sample"
        elif name_without_template == "__init__":
          processed_rel_path = processed_rel_path.parent / "__init__.py"
        else:
          processed_rel_path = processed_rel_path.parent / f"{name_without_template}.py"

      # Create output path
      output_path = output_dir / processed_rel_path

      # Process the file
      _process_template_file(item, output_path, replacements)


@app.command()
def create(
  name: str = typer.Argument(..., help="API name (e.g., 'user-management-api')"),
  description: str = typer.Option("", "--description", "-d", help="API description"),
  has_database: bool = typer.Option(False, "--db", help="Whether the API needs database support"),
) -> None:
  api_name = name.lower().replace("_", "-")
  module_name = api_name.replace("-", "_")

  # Set default description if not provided
  if not description:
    description = f"API for {api_name.replace('-', ' ')} functionality"

  # Ask about database support if not specified via command line
  if not has_database:
    has_database = typer.confirm("Does this API need database support?", default=False)

  # Show database configuration
  if has_database:
    typer.echo("✓ Database support enabled - will include migrations and database package")
  else:
    typer.echo("✓ Database support disabled - will create a stateless API")

  # Create API directory
  api_path = Path("apis") / api_name

  if api_path.exists():
    typer.echo(f"API '{api_name}' already exists at {api_path}")
    raise typer.Exit(1)

  typer.echo(f"Creating new API: {api_name}")
  typer.echo(f"Location: {api_path}")

  try:
    # Initialize project with uv
    typer.echo("\n1. Initializing project with uv...")
    result = subprocess.run(
      ["uv", "init", "--package", str(api_path), "--name", api_name],
      capture_output=True,
      text=True,
      cwd=Path.cwd(),
    )

    if result.returncode != 0:
      typer.echo(f"Failed to initialize project with uv: {result.stderr}")
      raise typer.Exit(1)

    # Get template directory and prepare replacements
    template_dir = _get_template_path()
    if not template_dir.exists():
      typer.echo(f"Template directory not found: {template_dir}")
      raise typer.Exit(1)

    # Prepare replacement dictionary
    replacements = {
      "{{API_NAME}}": api_name,
      "{{API_NAME_UPPER}}": api_name.upper().replace("-", "_"),
      "{{MODULE_NAME}}": module_name,
      "{{API_DESCRIPTION}}": description,
      "{{API_DESCRIPTION_LOWER}}": description.lower(),
    }

    # Copy and process template files
    _copy_template_directory(template_dir, api_path, replacements, has_database)

    # Create .env file from .env-sample
    _create_env_file(api_path)

    # Install dependencies
    typer.echo("3. Installing dependencies...")
    install_result = subprocess.run(
      ["uv", "sync", "--all-packages", "--group", "dev", "--group", "lint"],
      cwd=api_path,
      capture_output=True,
      text=True,
    )

    if install_result.returncode != 0:
      typer.echo(f"Warning: Failed to install dependencies: {install_result.stderr}")
      typer.echo("   You may need to run 'uv sync' manually in the API directory")

    # Update VS Code launch configuration
    typer.echo("4. Updating VS Code launch configuration...")
    _update_launch(api_name, module_name)

    # Update root pyproject.toml workspace
    typer.echo("5. Updating workspace configuration...")
    _update_root_pyproject(api_name)

    # Update docker-compose.yaml
    typer.echo("6. Updating Docker service configuration...")
    _update_docker_compose(api_name, module_name)

    # Update Alembic configuration if database is enabled
    if has_database:
      typer.echo("7. Updating metadata map...")
      _update_metadata_map(api_name, module_name)

    typer.echo(f"\nSuccessfully created API: {api_name}")
    typer.echo(f"Location: {api_path.absolute()}")
    typer.echo("\nNext steps:")
    typer.echo(f"   1. cd {api_path}")
    typer.echo(f"   2. uv run uvicorn apis.{api_name}.src.{module_name}.server:app --reload")
    typer.echo("   3. Visit http://localhost:8000/docs to see the API documentation")

  except Exception as e:
    typer.echo(f"Error creating API: {e}")
    # Clean up if something went wrong
    if api_path.exists():
      shutil.rmtree(api_path)
      typer.echo(f"🧹 Cleaned up failed API directory: {api_path}")
    raise typer.Exit(1)


@app.command()
def list() -> None:
  apis_path = Path("apis")

  if not apis_path.exists():
    typer.echo("No 'apis' directory found")
    return

  apis = [d for d in apis_path.iterdir() if d.is_dir()]

  if not apis:
    typer.echo("No APIs found")
    return

  typer.echo("Existing APIs:")
  for api in sorted(apis):
    pyproject_path = api / "pyproject.toml"
    if pyproject_path.exists():
      try:
        import tomli

        with open(pyproject_path, "rb") as f:
          data = tomli.load(f)
          name = data.get("project", {}).get("name", api.name)
          description = data.get("project", {}).get("description", "No description")
          typer.echo(f"  • {name}: {description}")
      except Exception:
        typer.echo(f"  • {api.name}: (error reading pyproject.toml)")
    else:
      typer.echo(f"  • {api.name}: (no pyproject.toml)")


@app.command()
def info(
  name: str = typer.Argument(..., help="API name to get information about"),
) -> None:
  api_name = name.lower().replace("_", "-")
  api_path = Path("apis") / api_name

  if not api_path.exists():
    typer.echo(f"API '{api_name}' not found")
    raise typer.Exit(1)

  pyproject_path = api_path / "pyproject.toml"
  if not pyproject_path.exists():
    typer.echo(f"No pyproject.toml found for '{api_name}'")
    raise typer.Exit(1)

  try:
    import tomli

    with open(pyproject_path, "rb") as f:
      data = tomli.load(f)
      project = data.get("project", {})

      typer.echo(f"API Information: {api_name}")
      typer.echo(f"  Name: {project.get('name', 'N/A')}")
      typer.echo(f"  Version: {project.get('version', 'N/A')}")
      typer.echo(f"  Description: {project.get('description', 'N/A')}")
      typer.echo(f"  Python: {project.get('requires-python', 'N/A')}")
      typer.echo(f"  Location: {api_path.absolute()}")

  except Exception as e:
    typer.echo(f"Error reading API information: {e}")
    raise typer.Exit(1)
