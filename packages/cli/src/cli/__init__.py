from __future__ import annotations

import typer

# Create the root app
app = typer.Typer(help="Developer toolbox for crm-job-core.")

# Lazy-import sub-apps so they only load when invoked
from . import docs, generate_api, migrations  # noqa: E402

app.add_typer(generate_api.app, name="api", help="API generation and management")
app.add_typer(docs.app, name="docs", help="Documentation")
app.add_typer(migrations.app, name="migrations", help="Alembic migrations")
