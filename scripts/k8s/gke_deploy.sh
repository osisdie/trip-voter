#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HTML_PATH="${ROOT_DIR}/2026/THS/vote.html"
MANIFEST_PATH="${ROOT_DIR}/scripts/k8s/ths-vote.yaml"

PROJECT_ID="${PROJECT_ID:-}"
CLUSTER_NAME="${CLUSTER_NAME:-}"
REGION="${REGION:-}"
ZONE="${ZONE:-}"

if ! command -v gcloud >/dev/null 2>&1; then
  echo "gcloud not found. Install Google Cloud SDK first."
  exit 1
fi

if ! command -v kubectl >/dev/null 2>&1; then
  echo "kubectl not found. Install kubectl first."
  exit 1
fi

if [ ! -f "${HTML_PATH}" ]; then
  echo "Missing ${HTML_PATH}. Run: python3 ${ROOT_DIR}/2026/THS/generate_vote_html.py"
  exit 1
fi

if [ -z "${PROJECT_ID}" ]; then
  echo "Missing PROJECT_ID. Example: PROJECT_ID=my-gcp-project"
  exit 1
fi

if [ -z "${CLUSTER_NAME}" ]; then
  echo "Missing CLUSTER_NAME. Example: CLUSTER_NAME=ths-vote"
  exit 1
fi

if [ -z "${REGION}" ] && [ -z "${ZONE}" ]; then
  echo "Set REGION or ZONE for gcloud get-credentials."
  exit 1
fi

gcloud config set project "${PROJECT_ID}" >/dev/null

if [ -n "${REGION}" ]; then
  gcloud container clusters get-credentials "${CLUSTER_NAME}" --region "${REGION}"
else
  gcloud container clusters get-credentials "${CLUSTER_NAME}" --zone "${ZONE}"
fi

echo "Applying Kubernetes resources..."
kubectl apply -f "${MANIFEST_PATH}"

echo "Creating/updating ConfigMap from vote.html..."
kubectl -n ths create configmap ths-vote-html \
  --from-file=vote.html="${HTML_PATH}" \
  --dry-run=client -o yaml | kubectl apply -f -

echo "Waiting for LoadBalancer external IP..."
kubectl -n ths get svc ths-vote --watch

