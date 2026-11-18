#!/bin/sh
set -eu

TARGET_FILE="/usr/share/nginx/html/fleetbase.config.json"

if [ "${DISABLE_RUNTIME_CONFIG:-false}" = "true" ]; then
    echo '{}' > "$TARGET_FILE"
    exit 0
fi

json_escape() {
    printf '%s' "$1" | sed 's/\\/\\\\/g; s/"/\\"/g'
}

cat > "$TARGET_FILE" <<EOF
{
  "API_HOST": "$(json_escape "${API_HOST:-http://localhost:8000}")",
  "API_NAMESPACE": "$(json_escape "${API_NAMESPACE:-int/v1}")",
  "SOCKETCLUSTER_HOST": "$(json_escape "${SOCKETCLUSTER_HOST:-localhost}")",
  "SOCKETCLUSTER_PORT": "$(json_escape "${SOCKETCLUSTER_PORT:-38000}")",
  "SOCKETCLUSTER_PATH": "$(json_escape "${SOCKETCLUSTER_PATH:-/socketcluster/}")",
  "SOCKETCLUSTER_SECURE": "$(json_escape "${SOCKETCLUSTER_SECURE:-false}")",
  "OSRM_HOST": "$(json_escape "${OSRM_HOST:-https://router.project-osrm.org}")",
  "STRIPE_KEY": "$(json_escape "${STRIPE_KEY:-}")",
  "PORTAL_COMPANY_SLUG": "$(json_escape "${PORTAL_COMPANY_SLUG:-}")",
  "CONSOLE_URL": "$(json_escape "${CONSOLE_URL:-}")"
}
EOF
