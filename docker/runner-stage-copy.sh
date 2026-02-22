#!/bin/bash

set -euo pipefail

echo "Copying required workspace packages..."

# Check if the required packages file exists
if [ ! -f "/tmp/required_packages.txt" ]; then
    echo "Error: /tmp/required_packages.txt not found"
    exit 1
fi

# Read the list of required packages
REQUIRED_PACKAGES=$(cat /tmp/required_packages.txt)

if [ -z "$REQUIRED_PACKAGES" ]; then
    echo "Warning: No packages listed in /tmp/required_packages.txt"
    mkdir -p /app/packages
    exit 0
fi

echo "📋 Required packages: $REQUIRED_PACKAGES"

# Convert to array
DEPS_ARRAY=($REQUIRED_PACKAGES)

echo "Copying ${#DEPS_ARRAY[@]} packages..."

# Copy each required package
COPIED_COUNT=0
MISSING_COUNT=0

for dep in "${DEPS_ARRAY[@]}"; do
    if [ -d "/tmp/packages/$dep" ]; then
        echo "Copying $dep"
        cp -r "/tmp/packages/$dep/" "/app/packages/$dep/"
        COPIED_COUNT=$((COPIED_COUNT + 1))
    else
        echo "Warning: /tmp/packages/$dep/ not found"
        MISSING_COUNT=$((MISSING_COUNT + 1))
    fi
done

echo "Workspace dependencies copied successfully!"
echo "Summary: $COPIED_COUNT copied, $MISSING_COUNT missing"

if [ $MISSING_COUNT -gt 0 ]; then
    echo "Some packages were missing. This might indicate a build issue."
    exit 1
fi 