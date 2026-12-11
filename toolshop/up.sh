#!/usr/bin/env bash
# Retry only infrastructure startup, never pytest or application assertions.
set -euo pipefail
cd "$(dirname "$0")"
for attempt in 1 2 3; do
  echo "Starting Toolshop containers (attempt $attempt/3)..."
  if docker compose -f docker-compose.yml up -d; then
    exit 0
  fi
  if [ "$attempt" -lt 3 ]; then
    delay=$((attempt * 5))
    echo "Container startup failed; retrying in ${delay}s." >&2
    sleep "$delay"
  fi
done
echo "Container startup failed after 3 attempts; stopping before tests." >&2
exit 1
