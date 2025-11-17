#!/usr/bin/env bash
set -euo pipefail
pytest --maxfail=1 --disable-warnings -q
