#!/bin/bash

set -o pipefail

TIMESTAMP=$(date +%Y%m%d_%H%M%S)
LOG_FILE="logs/benchmark_${TIMESTAMP}.log"

uv run python benchmark.py "$@" 2>&1 | tee "$LOG_FILE"

exit ${PIPESTATUS[0]}