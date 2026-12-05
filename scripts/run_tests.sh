#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python -m compileall -q engine app scripts tests
python -m unittest discover -s tests -v
