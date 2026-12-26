#!/usr/bin/env bash
# Lint + check gate before any render.
set -euo pipefail
cd "$(dirname "$0")/.."
export HYPERFRAMES_CACHE_DIR="${HYPERFRAMES_CACHE_DIR:-$HOME/workspace/.hyperframes-cache}"
export HYPERFRAMES_EXTRACT_CACHE_DIR="${HYPERFRAMES_EXTRACT_CACHE_DIR:-$HOME/workspace/.hyperframes-frames}"
npx --yes hyperframes@0.10.75 lint --include-unmounted
npx --yes hyperframes@0.10.75 check
