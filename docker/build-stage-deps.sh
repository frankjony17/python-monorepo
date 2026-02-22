#!/bin/bash

# Script to determine required workspace packages in build stage

set -euo pipefail

PROJECT_NAME="${1:-}"
if [ -z "$PROJECT_NAME" ]; then
    echo "Error: Project name is required"
    exit 1
fi

echo "Analyzing dependencies for $PROJECT_NAME..."

# Check if project exists
if [ ! -d "apis/$PROJECT_NAME" ] && [ ! -d "jobs/$PROJECT_NAME" ]; then
    echo "Error: Project '$PROJECT_NAME' not found in apis/ or jobs/"
    exit 1
fi

# Export dependencies to get workspace packages
echo "Exporting dependencies using uv..."
EXPORT_OUTPUT=$(uv export --package "$PROJECT_NAME" --format requirements.txt 2>/dev/null || echo "")

if [ -z "$EXPORT_OUTPUT" ]; then
    echo "Error: Failed to export dependencies for $PROJECT_NAME"
    exit 1
fi

# Extract workspace packages (lines starting with -e ./packages/)
WORKSPACE_DEPS=$(echo "$EXPORT_OUTPUT" | grep "^-e ./packages/" | sed 's/^-e \.\/packages\///' | sort -u || echo "")

# Convert to array
if [ -n "$WORKSPACE_DEPS" ]; then
    DEPS_ARRAY=("$WORKSPACE_DEPS")
else
    DEPS_ARRAY=()
fi

echo "Required workspace packages: ${DEPS_ARRAY[*]}"
echo "${DEPS_ARRAY[*]}" > /tmp/required_packages.txt