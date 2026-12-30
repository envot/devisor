#!/bin/sh
set -eu

ref=${1:-main}

if ! command -v glab >/dev/null 2>&1; then
    echo "glab is required; install it and authenticate with GitLab first." >&2
    exit 1
fi

exec glab ci lint --dry-run --ref "$ref" --include-jobs
