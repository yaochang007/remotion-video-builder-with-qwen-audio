#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET_DIR="${HOME}/.codex/skills/remotion-video-builder"

rm -rf "${TARGET_DIR}"
mkdir -p "${TARGET_DIR}"
cp "${PROJECT_DIR}/SKILL.md" "${TARGET_DIR}/"
cp -R "${PROJECT_DIR}/agents" "${TARGET_DIR}/"
cp -R "${PROJECT_DIR}/references" "${TARGET_DIR}/"
cp -R "${PROJECT_DIR}/scripts" "${TARGET_DIR}/"

echo "Installed remotion-video-builder to ${TARGET_DIR}"
