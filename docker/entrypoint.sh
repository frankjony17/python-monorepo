#!/bin/bash

run_migrations() {
  echo "Running migrations..."
  python migrations/wrapper.py -x schema="${POSTGRES_SCHEMA}" upgrade heads

  echo "Checking for alembic_version table..."
  alembic_version_check="$(PGPASSWORD="$POSTGRES_PASSWORD" psql -h "$POSTGRES_SERVER" -p "$POSTGRES_PORT" -U "$POSTGRES_USER" -d "$POSTGRES_DB" --csv -Stc "SELECT count(*) from $POSTGRES_SCHEMA.alembic_version;")"
  if [ "1" = "$alembic_version_check" ]; then
      echo "  Migrations applied successfully, alembic_version table exists and there is only one head."
  elif [[ "$alembic_version_check" =~ ^[0-9]+$ ]] && [ "$alembic_version_check" -gt 1 ]; then
      echo "  Migration failed, there is a conflict. Multiple heads generated."
      echo "  -> $alembic_version_check"
  else
      echo "  Migration check failed or alembic_version table does not exist or there is a conflict."
      echo "  -> $alembic_version_check"
      exit 1
  fi
}

# Run only if POSTGRES_SCHEMA is present & non-empty
if [[ -n "${POSTGRES_SCHEMA:-}" ]]; then
  run_migrations
else
  echo "POSTGRES_SCHEMA is not set. Skipping migrations and alembic_version check."
fi

printf "Starting app...\n"
APP_COMMAND=(uvicorn "${SERVICE_NAME}.server:app" --host 0.0.0.0 --port "${APP_PORT}")
declare -a COMMAND

if [ "$#" -eq 0 ]; then
  if [ -n "$DAPR_HTTP_PORT" ]; then
    # If Dapr sidecar is already running (indicated by DAPR_HTTP_PORT), just run the app
    COMMAND=("${APP_COMMAND[@]}")
    printf "Dapr sidecar detected. Running command: %s\n" "${COMMAND[*]}"
  else
    # Dapr sidecar not running, execute the app using the Dapr runtime
    DAPR_CMD=(
      /usr/local/bin/dapr run
      --app-id "${DAPR_SERVICE_ID}"
      --app-port "${APP_PORT}"
      --dapr-http-port "1${APP_PORT}"
      --placement-host-address "${DAPR_PLACEMENT_HOST}:${DAPR_PLACEMENT_PORT}"
      --scheduler-host-address "${DAPR_SCHEDULER_HOST}:${DAPR_SCHEDULER_PORT}"
      --
    )
    COMMAND=("${DAPR_CMD[@]}" "${APP_COMMAND[@]}")
    printf "Starting with Dapr. Running command: %s\n" "${COMMAND[*]}"
  fi
else
  COMMAND=("$@")
  printf "Executing provided command: %s\n" "${COMMAND[*]}"
fi

exec "${COMMAND[@]}"
