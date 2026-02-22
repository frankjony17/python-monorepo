ARG PYTHON_VERSION=3.12


####
# Build stage for Python using UV
#
FROM ghcr.io/unknown/personal-python-build:${PYTHON_VERSION} AS build
    ARG ENVIRONMENT=production

    COPY --chown=app:app pyproject.toml uv.lock ./
    COPY --chown=app:app apis/documents-api/ apis/documents-api/
    COPY --chown=app:app packages/ packages/
    # Script to determine required workspace packages in build stage
    COPY --chown=app:app docker/build-stage-deps.sh /app/docker/build-stage-deps.sh
    
    # Sync the project
    RUN --mount=type=ssh \
        if [ "$ENVIRONMENT" = "local" ]; then \
            unset UV_LOCKED && uv sync --package documents-api --group dev --group lint; \
        else \
            unset UV_LOCKED && uv sync --package documents-api --frozen --no-cache --no-dev; \
        fi && \
        chmod +x /app/docker/build-stage-deps.sh && /app/docker/build-stage-deps.sh documents-api

####
# Runner stage using Python with uvicorn
#
FROM ghcr.io/unknown/personal-python-pdf:${PYTHON_VERSION} AS runner
    USER app

    COPY --chown=app:app --from=build /app/.venv /app/.venv
    COPY --chown=app:app apis/documents-api/ /app/apis/documents-api/
    COPY --chown=app:app migrations/ /app/migrations/
    
    # Copy only the workspace packages required by this API
    COPY --chown=app:app docker/runner-stage-copy.sh /app/docker/runner-stage-copy.sh
    COPY --chown=app:app packages/ /tmp/packages/
    COPY --chown=app:app --from=build /tmp/required_packages.txt /tmp/required_packages.txt
    RUN chmod +x /app/docker/runner-stage-copy.sh && \
        mkdir -p /app/packages && \
        cd /app && \
        /app/docker/runner-stage-copy.sh && \
        rm -rf /tmp/packages /tmp/required_packages.txt
    
    # Copy root pyproject.toml for workspace configuration
    COPY --chown=app:app pyproject.toml /app/
    COPY --chown=app:app ./docker/entrypoint.sh ./docker/entrypoint.sh
    COPY --chown=app:app static/ /app/static/

    ENV PYTHONPATH=/app:/app/apis/documents-api/src
    ENV SERVICE_NAME=documents_api
    ENV DAPR_SERVICE_ID=documents-api-core

    EXPOSE ${APP_PORT}

    HEALTHCHECK --interval=15s --start-period=5s \
      CMD wget -q -O /dev/null --timeout=5 "http://127.0.0.1:${APP_PORT}/healthcheck" || exit 1

    # Run startup script
    ENTRYPOINT ["/bin/bash", "/app/docker/entrypoint.sh"]
