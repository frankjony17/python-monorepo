# cli

Developer command-line interface for the Python monorepo, providing tools for
API generation and documentation management.

## Usage

### API Management

Create, manage, and inspect APIs in the monorepo:

```bash
# Create a new API service
cli api create user-management-api --description "User management service"

# List all existing APIs
cli api list

# Get detailed information about a specific API
cli api info user-management-api
```

### Documentation

Build and serve project documentation:

```bash
# Build MkDocs documentation
cli docs build

# Serve documentation locally with live-reload
cli docs serve

# Copy package READMEs to docs for MkDocs
cli docs sync

# Start MkDocs documentation server
cli docs start

# Get help with all CLI commands
cli docs help
```

## Command Reference

### API Commands

| Command                                 | Description                                    |
| --------------------------------------- | ---------------------------------------------- |
| `cli api create <name> [--description]` | Create a new API service with full scaffolding |
| `cli api list`                          | List all existing APIs in the monorepo         |
| `cli api info <name>`                   | Get detailed information about a specific API  |

### Documentation Commands

| Command          | Description                                       |
| ---------------- | ------------------------------------------------- |
| `cli docs build` | Build the MkDocs site                             |
| `cli docs serve` | Serve MkDocs locally with live-reload             |
| `cli docs sync`  | Copy every non-empty README into docs/ for MkDocs |
| `cli docs start` | Start MkDocs documentation server                 |
| `cli docs help`  | List all CLI commands with descriptions           |
