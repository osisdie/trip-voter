#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
SITE_DIR="${ROOT_DIR}/trip"
PORT="${PORT:-8080}"
HOST="${HOST:-0.0.0.0}"
NGROK_AUTHTOKEN_FILE="${SCRIPT_DIR}/ngrok.key"

if ! command -v ngrok >/dev/null 2>&1; then
  echo "ngrok not found. Install from https://ngrok.com/download and try again."
  exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 not found."
  exit 1
fi

if [ -z "${NGROK_AUTHTOKEN:-}" ]; then
  if [ -f "${NGROK_AUTHTOKEN_FILE}" ]; then
    NGROK_AUTHTOKEN="$(cat "${NGROK_AUTHTOKEN_FILE}")"
    export NGROK_AUTHTOKEN
  fi
fi

if [ -z "${NGROK_AUTHTOKEN:-}" ]; then
  echo "Missing ngrok authtoken. Set NGROK_AUTHTOKEN or create ${NGROK_AUTHTOKEN_FILE}."
  exit 1
fi

ngrok config add-authtoken "${NGROK_AUTHTOKEN}" >/dev/null

echo "Serving ${SITE_DIR} on http://${HOST}:${PORT}"
python3 -m http.server "${PORT}" --directory "${SITE_DIR}" --bind "${HOST}" &
SERVER_PID=$!

cleanup() {
  kill "${SERVER_PID}" >/dev/null 2>&1 || true
}
trap cleanup EXIT

echo "Starting ngrok tunnel..."
ngrok http "${PORT}"
